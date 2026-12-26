"""Provider adapters.

These are deliberately read-only placeholders. Implement each method against the
provider's current official API documentation and add tests before enabling writes.
"""

class ProviderNotConfigured(RuntimeError):
    pass

class HetznerService:
    def __init__(self, token: str):
        self.token = token

    async def list_servers(self):
        if not self.token:
            raise ProviderNotConfigured("توکن Hetzner تنظیم نشده است.")
        raise NotImplementedError("اتصال API هتزنر در مرحله بعد پیاده‌سازی می‌شود.")

class ArvanService:
    def __init__(self, token: str):
        self.token = token

    async def list_resources(self):
        if not self.token:
            raise ProviderNotConfigured("توکن آروان تنظیم نشده است.")
        raise NotImplementedError("اتصال API آروان در مرحله بعد پیاده‌سازی می‌شود.")

class CloudflareService:
    def __init__(self, token: str):
        self.token = token

    async def list_zones(self):
        if not self.token:
            raise ProviderNotConfigured("توکن Cloudflare تنظیم نشده است.")
        raise NotImplementedError("اتصال API کلودفلر در مرحله بعد پیاده‌سازی می‌شود.")

class PasarGuardService:
    def __init__(self, base_url: str, username: str, password: str):
        self.base_url, self.username, self.password = base_url, username, password

    async def health(self):
        if not all([self.base_url, self.username, self.password]):
            raise ProviderNotConfigured("اطلاعات اتصال PasarGuard کامل نیست.")
        raise NotImplementedError("اتصال API پاسارگارد در مرحله بعد پیاده‌سازی می‌شود.")
