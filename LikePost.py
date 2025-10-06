# para criar automaçoes, é necessario anotar os passos manuais
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException
import time
import random

# paginas que irei entrar para curtir e comentar os posts
# adicione mais paginas se quiser
PAGINAS = [
    "https://www.instagram.com/fatosdesconhecidos/",
    "https://www.instagram.com/showmusicall/"
]


# ✅ Lista de comentários para escolher aleatoriamente
COMENTARIOS = [
    "gostei muito disso",
    "nossa muito bom",
    "ameeiii muito  bom",
    "Queria saber mais sobre isso",
    "muito interessante",
]

# Caminho do PERFIL do Firefox
PROFILE_PATH = r"'C:\Users\SeuUsuario\AppData\Roaming\Mozilla\Firefox\Profiles\seu_perfil'"

# Configurar opções do Firefox
options = Options()
options.profile = webdriver.FirefoxProfile(PROFILE_PATH)

# Inicializar o Firefox
print("Abrindo Firefox com seu perfil...")
driver = webdriver.Firefox(options=options)
wait = WebDriverWait(driver, 20)

def digitar_como_humano(elemento, texto):
    """Digita o texto letra por letra com intervalo aleatório"""
    for letra in texto:
        elemento.send_keys(letra)
        time.sleep(random.uniform(0.1, 0.3))

def curtir_post():
    # Espera um tempo aleatório antes de curtir
    tempo_espera = random.randint(2, 5)
    esperar_com_contador(tempo_espera, "Esperando antes de curtir")
    """Curte o post atual"""
    try:
        like_button = wait.until(EC.element_to_be_clickable((
            By.XPATH,
            "/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[2]/div/article/div/div[2]/div/div/div[2]/section[1]/span[1]/div/div/div/span/svg/path[not(contains(@aria-label, 'Descurtir'))]"
        )))
        like_button.click()
        print("✓ Post curtido com sucesso!")
        time.sleep(random.uniform(1, 3))
        return True
    except Exception as e:
        print(f"Erro ao curtir: {e}")
        return False

def postar_comentario():
    """Posta um comentário no Instagram"""
    tentativas = 0
    max_tentativas = 3
    
    comentario_escolhido = random.choice(COMENTARIOS)
    
    while tentativas < max_tentativas:
        try:
            comment_area = wait.until(EC.element_to_be_clickable((
                By.XPATH, 
                "//textarea[@aria-label='Adicione um comentário...' or @placeholder='Adicione um comentário...' or contains(@aria-label, 'Add a comment')]"
            )))
            comment_area.click()
            time.sleep(random.uniform(2, 4))
            
            comment_area = driver.find_element(By.XPATH, 
                "//textarea[@aria-label='Adicione um comentário...' or @placeholder='Adicione um comentário...' or contains(@aria-label, 'Add a comment')]"
            )
            
            digitar_como_humano(comment_area, comentario_escolhido)
            time.sleep(random.uniform(1, 4))
            
            try:
                post_button = wait.until(EC.element_to_be_clickable((
                    By.XPATH, 
                    "//button[@type='submit' and (contains(text(), 'Publicar') or contains(text(), 'Post') or contains(text(), 'Postar'))]"
                )))
                post_button.click()
                time.sleep(random.uniform(1, 3))
            except:
                comment_area.send_keys(Keys.CONTROL, Keys.RETURN)
            
            print("✓ Comentário publicado com sucesso!")
            time.sleep(2)
            return True
            
        except StaleElementReferenceException:
            tentativas += 1
            print(f"Elemento ficou stale. Tentativa {tentativas}/{max_tentativas}...")
            time.sleep(2)
        except Exception as e:
            print(f"Erro ao postar: {e}")
            return False
    
    return False

def esperar_com_contador(segundos, mensagem="Aguardando"):
    """Espera o tempo especificado mostrando um contador regressivo"""
    for i in range(segundos, 0, -1):
        print(f"\r{mensagem}: {i} segundos...", end="", flush=True)
        time.sleep(1)
    print("\r" + " " * 50 + "\r", end="", flush=True)  # Limpa a linha

try:
    # Acessar Instagram
    print("Acessando Instagram...")
    esperar_com_contador(4, "Iniciando")
    
    # Verificar se precisa fazer login
    try:
        username_input = driver.find_element(By.NAME, "username")
        print("Não está logado. Por favor, faça login manualmente.")
        esperar_com_contador(45, "Aguardando login manual")
    except:
        print("✓ Já está logado no Instagram!")
    
    # Para cada página na lista
    for pagina in PAGINAS:
        print(f"\nAcessando página: {pagina}")
        driver.get(pagina)
        tempo_espera = random.randint(15, 30)
        esperar_com_contador(tempo_espera, "Carregando página")
        
        
        # Processar os posts 1, 2 e 3 usando o XPath específico
        for post_num in range(1, 4):  # vai processar posts 1, 2 e 3
            print(f"\nAcessando post {post_num}/3")  # Ajustado para mostrar post 1/3, 2/3, 3/3
            try:
                # XPath específico para cada post, mudando apenas o número final
                post = wait.until(EC.element_to_be_clickable((
                    By.XPATH,
                    f"/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[2]/div[1]/section/main/div/div/div[2]/div/div/div/div/div[1]/div[{post_num}]"
                )))
                
                # Clicar diretamente no post para abrir o modal
                post.click()
                esperar_com_contador(3, "Aguardando modal abrir")
                
                # Curtir o post
                if curtir_post():
                    # Comentar no post
                    if postar_comentario():
                        print(f"✓ Post {post_num}/3 processado com sucesso!")

                    else:
                        print(f"❌ Falha ao comentar no post {post_num}/3")
                else:
                    print(f"❌ Falha ao curtir o post {post_num}/3")

                # Fechar o modal do post usando ESC
                webdriver.ActionChains(driver).send_keys(Keys.ESCAPE).perform()
                esperar_com_contador(30, "Fechando modal")
                
            except Exception as e:
                print(f"Erro ao processar post {post_num}/5: {e}")
            
            tempo_entre_posts = random.uniform(10, 20)
            esperar_com_contador(int(tempo_entre_posts), "Aguardando para próximo post")
        
        tempo_entre_paginas = random.uniform(30, 60)
        esperar_com_contador(int(tempo_entre_paginas), "Aguardando próxima página")

except KeyboardInterrupt:
    print("\n\n" + "="*60)
    print("⚠️  BOT PARADO PELO USUÁRIO")
    print("="*60)
    
except Exception as e:
    print(f"\n❌ Erro fatal: {e}")
    print("\nO navegador permanecerá aberto para você verificar o erro.")
    input("Pressione Enter para fechar o navegador...")
    
finally:
    print("\n🔚 Fechando navegador em 10 segundos...")
    time.sleep(10)
    driver.quit()
    print("✅ Navegador fechado.")