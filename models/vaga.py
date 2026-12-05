class Vaga:

    def __init__(self, empresa, cargo, link, status="Candidatado", id=None):
        self.id = id
        self.empresa = empresa
        self.cargo = cargo
        self.link = link
        self.status = status

    def __str__(self):
        return f"[{self.id}] {self.cargo} na {self.empresa} - Status: {self.status}"

    def para_dicionario(self):
        return {
            "id": self.id,
            "empresa": self.empresa,
            "cargo": self.cargo,
            "link": self.link,
            "status": self.status
        }