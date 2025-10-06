# Automação de Curtidas e Comentários no Instagram

## 📝 Descrição

Esta é uma ferramenta automatizada construída com Selenium WebDriver que interage com posts do Instagram de forma humanizada. O bot pode automaticamente curtir e comentar em posts de páginas específicas do Instagram, simulando o comportamento natural de um usuário.

## 🚀 Funcionalidades

- Curtidas automáticas em posts do Instagram
- Comentários aleatórios de uma lista predefinida
- Simulação de digitação humanizada
- Tempo configurável entre ações
- Tratamento de erros e mecanismo de tentativas
- Acompanhamento de progresso com contadores regressivos
- Suporte para múltiplas páginas do Instagram

## ⚙️ Pré-requisitos

- Python 3.x
- Navegador Firefox
- Selenium WebDriver
- Firefox WebDriver (geckodriver)
- Uma conta válida do Instagram

## 📦 Bibliotecas Necessárias

```bash
pip install selenium
```

## ⚡ Configuração

1. Atualize o `PROFILE_PATH` no script com o caminho do seu perfil Firefox:
```python
PROFILE_PATH = r"C:\Users\SeuUsuario\AppData\Roaming\Mozilla\Firefox\Profiles\seu_perfil"
```

2. Personalize as páginas alvo na lista `PAGINAS`:
```python
PAGINAS = [
    "https://www.instagram.com/pagina1/",
    "https://www.instagram.com/pagina2/"
]
```

3. Modifique a lista `COMENTARIOS` para incluir seus comentários preferidos:
```python
COMENTARIOS = [
    "gostei muito disso",
    "nossa muito bom",
    "ameeiii muito bom",
    # Adicione mais comentários...
]
```

## 🔧 Como Usar

1. Certifique-se de ter todos os pré-requisitos instalados
2. Configure o script com suas configurações
3. Execute o script:
```bash
python LikePost.py
```
4. Na primeira execução, o script aguardará o login manual
5. Após o login, a automação começará a processar as páginas configuradas

## ⚠️ Notas Importantes

- Use esta ferramenta de forma responsável e de acordo com os termos de serviço do Instagram
- Evite automação excessiva para prevenir restrições na conta
- O script inclui delays aleatórios para simular comportamento humano
- É necessário login manual na primeira execução por questões de segurança
- A ferramenta processa os 3 primeiros posts de cada página configurada

## 🛡️ Recursos de Segurança

- Tempo aleatório entre ações
- Simulação de digitação humanizada
- Tratamento de erros e sistema de tentativas
- Fechamento seguro das sessões do navegador
- Acompanhamento de progresso e feedback ao usuário

## ⚠️ Aviso Legal

Esta ferramenta é apenas para fins educacionais. Use por sua conta e risco e esteja ciente de que a automação de ações no Instagram pode violar seus termos de serviço.

## 💡 Funcionamento

O script funciona da seguinte forma:
1. Abre o Firefox com seu perfil configurado
2. Aguarda login manual (se necessário)
3. Para cada página configurada:
   - Acessa a página
   - Processa os 3 primeiros posts
   - Curte e comenta em cada post
   - Adiciona delays aleatórios entre ações
4. Possui sistema de tratamento de erros e feedback em tempo real