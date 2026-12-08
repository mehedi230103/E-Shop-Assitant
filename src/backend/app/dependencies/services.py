"""Day 1 account-service dependencies. Feature factories arrive with their modules."""
from __future__ import annotations

from collections.abc import Generator
from datetime import timedelta

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.db.session import get_db, get_session_factory
from app.db.unit_of_work import SqlAlchemyUnitOfWork
from app.security.passwords import PasswordManager
from app.security.tokens import TokenService
from app.services.authentication import AuthenticationService, LoginService, RefreshService
from app.services.email_outbox import EmailOutboxService
from app.services.rate_limiting import RateLimitService
from app.services.registration import CustomerRegistrationService, PasswordRecoveryService
from app.services.sessions import SessionService
from app.services.staff_administration import StaffAdministrationService


def get_unit_of_work(db: Session = Depends(get_db)) -> SqlAlchemyUnitOfWork:
    """Share the request session; only business services commit writes."""
    return SqlAlchemyUnitOfWork(db)

def get_login_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> LoginService:
    """Build login orchestration with one shared request transaction."""
    settings = request.app.state.settings
    authentication = AuthenticationService(
        users=uow.users,
        passwords=PasswordManager(
            allow_legacy_plaintext=settings.auth_allow_legacy_plaintext_passwords
        ),
        commit=uow.commit,
    )
    return LoginService(
        uow=uow,
        authentication=authentication,
        tokens=TokenService(settings),
        require_verified_customer_email=settings.auth_require_verified_email,
    )

def get_refresh_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> RefreshService:
    """Provide refresh orchestration on the request-scoped Unit of Work."""
    return RefreshService(uow=uow, tokens=TokenService(request.app.state.settings))

def get_session_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> SessionService:
    """Provide persisted-session validation and revocation use cases."""
    return SessionService(uow=uow, tokens=TokenService(request.app.state.settings))

def get_customer_registration_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> CustomerRegistrationService:
    settings = request.app.state.settings
    return CustomerRegistrationService(
        uow=uow,
        passwords=PasswordManager(),
        verification_ttl=timedelta(hours=settings.email_verification_token_hours),
        email_outbox=EmailOutboxService(settings),
    )

def get_password_recovery_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> PasswordRecoveryService:
    settings = request.app.state.settings
    return PasswordRecoveryService(
        uow=uow,
        passwords=PasswordManager(),
        reset_ttl=timedelta(minutes=settings.password_reset_token_minutes),
        email_outbox=EmailOutboxService(settings),
    )

def get_staff_administration_service(
    request: Request,
    uow: SqlAlchemyUnitOfWork = Depends(get_unit_of_work),
) -> StaffAdministrationService:
    settings = request.app.state.settings
    return StaffAdministrationService(
        uow=uow,
        passwords=PasswordManager(),
        invitation_ttl=timedelta(hours=settings.staff_invitation_token_hours),
        email_outbox=EmailOutboxService(settings),
    )

def get_rate_limit_service(request: Request) -> Generator[RateLimitService, None, None]:
    """Provide a dedicated limiter session only when the feature is enabled.

    Keeping the limiter session separate prevents its counter commit from
    committing or rolling back a business transaction. Local/test configurations
    with rate limiting disabled do not initialize a PostgreSQL driver/session.
    """
    settings = request.app.state.settings
    if not settings.rate_limit_enabled:
        yield RateLimitService(session=None, settings=settings)
        return

    session = get_session_factory()()
    try:
        yield RateLimitService(session=session, settings=settings)
    finally:
        session.close()
