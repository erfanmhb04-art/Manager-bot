from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    bot_token: str = ""
    admin_ids: str = ""
    database_path: str = "data/netplus.sqlite3"
    timezone: str = "Asia/Tehran"
    hetzner_token: str = ""
    arvan_token: str = ""
    cloudflare_api_token: str = ""
    pasarguard_base_url: str = ""
    pasarguard_username: str = ""
    pasarguard_password: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def admins(self) -> set[int]:
        result = set()
        for item in self.admin_ids.split(","):
            item = item.strip()
            if item.isdigit():
                result.add(int(item))
        return result

settings = Settings()
