import os 
from dotenv import load_dotenv

load_dotenv()
chave = os.getenv("NVIDIA_API_KEY")

from openai import OpenAI

cliente = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=chave
)

with open("site.html", "r", encoding="utf-8") as f:
    site_atual = f.read()

pedido = "deixe o card maior e centralizado com um outline onde ficaria legal a foto do produto (para termos uma ideia)"

conteudo = f"""Este é o codigo atual do meu site:

{site_atual}

faça só essa mudança: {pedido}
Responda apenas com o HTML completo. """


resposta = cliente.chat.completions.create(
    model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
    messages=[
        {"role": "user", "content": conteudo}
    ]
)

texto = resposta.choices[0].message.content

with open("site_novo.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(texto)