import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

class TestLogin(unittest.TestCase):
    def setUp(self):
        # Inicializar o WebDriver (certifique-se de ter o ChromeDriver instalado)
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)
        # URL da página de login (substitua pela URL real)
        self.login_url = "https://www.saucedemo.com/"  # Substitua pela URL da sua página de login
        # Locators (substitua pelos IDs ou seletores reais da página)
        self.email_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, "[data-test='error']")  # Elemento para mensagens de erro
        self.abrir_menu = (By.ID, "react-burger-menu-btn")
    def tearDown(self):
        time.sleep(4)
        self.driver.quit()

    def test_login_bem_sucedido(self):
        """Caso de Teste 1: Login Bem-Sucedido"""
        self.driver.get(self.login_url)
        self.driver.find_element(*self.email_field).send_keys("standard_user")  # Email válido
        self.driver.find_element(*self.password_field).send_keys("secret_sauce")  # Senha válida
        self.driver.find_element(*self.login_button).click()
        # Verificar se redirecionou para a página principal (substitua pelo seletor real)
        try:
            WebDriverWait(self.driver, 10).until(EC.url_contains("inventory"))  # Exemplo
            self.assertIn("inventory", self.driver.current_url)
        except TimeoutException:
            self.fail("Login não redirecionou para a página principal")

    def test_login_email_invalido(self):
        """Caso de Teste 2: Login com Email Inválido"""
        self.driver.get(self.login_url)
        self.driver.find_element(*self.email_field).send_keys("emailinvalido@teste")
        self.driver.find_element(*self.password_field).send_keys("secret_sauce")
        self.driver.find_element(*self.login_button).click()
        # Verificar mensagem de erro
        error = self.driver.find_element(*self.error_message).text
        self.assertIn("do not match", error.lower())

    def test_login_senha_incorreta(self):
        """Caso de Teste 3: Login com Senha Incorreta"""
        self.driver.get(self.login_url)
        self.driver.find_element(*self.email_field).send_keys("standard_user")
        self.driver.find_element(*self.password_field).send_keys("senhaerrada")
        self.driver.find_element(*self.login_button).click()
        # Verificar mensagem de erro
        error = self.driver.find_element(*self.error_message).text
        self.assertIn("do not match", error.lower())

    def test_login_campos_vazios(self):
        """Caso de Teste 4: Login com Campos Vazios"""
        self.driver.get(self.login_url)
        self.driver.find_element(*self.login_button).click()
        # Verificar mensagens de erro para campos vazios
        error = self.driver.find_element(*self.error_message).text
        self.assertIn("username is required", error.lower())  # Exemplo


if __name__ == "__main__":
    unittest.main()
