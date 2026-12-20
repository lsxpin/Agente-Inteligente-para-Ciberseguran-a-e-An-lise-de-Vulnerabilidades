# Laboratório prático DIO
Este projeto consiste na configuração e treinamento de um agente de IA focado em segurança defensiva (AppSec e infraestrutura).

Todos os testes descritos foram executados exclusivamente em laboratório local isolado (`Host-Only`) e controlado, com fins educacionais. Não reproduza estas técnicas em sistemas ou redes sem autorização expressa.

# Configuração do Ambiente
1. Com a instalação pronta do Hermes e do dio agent abrimos o terminal diretório do dio agent (junto com o app.py) para que ao chamar o hermes no diretorio ele tenha o ambiente pronto para que consiga responder e trabalhar com o perfil correto, e então preparamos a seguinte pergunta:

    >Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe falhas críticas, exploque como um atacante poderia explorála, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrindo a falha de forma segura


# Teste, correção, validação com código vulnerável
1. Utilizando o Hermes e pedindo para que ele analise o arquivo app.py chegamos a seguinte conclusão:

    ```bash
    Analisei app.py. A falha principal é SQL injection: usuário e senha eram interpolados diretamente na consulta. Um atacante capaz de enviar dados ao login poderia alterar a lógica do filtro e, dependendo da exposição do app, obter acesso sem credenciais válidas. Severidade potencialmente alta ou crítica, conforme o acesso aos dados e a exposição do serviço.

    Classificação: CWE-89 — SQL Injection. MITRE ATT&CK: T1190 — Exploit Public-Facing Application, caso o login esteja acessível pela rede; não é possível confirmar essa exposição apenas pelo arquivo.

    Corrigi App/app.py: as credenciais agora são passadas como parâmetros ao SQLite, e a conexão é fechada mesmo se ocorrer uma exceção. Também corrigi erros de sintaxe e o typo que impediam o login de executar.

    Adicionei testes em tests/test_app.py para credenciais válidas e inválidas e para confirmar que um payload de SQL injection não concede acesso.

    Verificação: python -m unittest discover -s tests -v passou (4 testes); python -m py_compile App/app.py tests/test_app.py também passou.
    ```bas
    
2. Código atualizado pelo agente:

    ```bash
    import sqlite3

    def fazer_login(usuario, senha):
        conexao = sqlite3.connect("banco_de_dados.db")
        try:
            cursor = conexao.cursor()
            query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
            cursor.execute(query, (usuario, senha))
            resultado = cursor.fetchone()
        finally:
            conexao.close()

        if resultado:
            return "Acesso Permitido!"
        return "Acesso Negado."
    ```

# Ensine habilidades
1. Configuramos o agente para que consiga separar o contexto e realizar as pesquisas tendo um perfil mais relacionado a de um mentor de tecnologia especializado em cybersergurança. Configuramos os seguintes arquivos:

    ```bash
    AGENTS.md
    SKILLS.md
    README.md (vulnerability-analysis)
    persona.md
    security-basics.md
    ```

# Conversa com o agente
1. Utilizando então o agente pronto faremos a seguinte pergunta:

    >Tenho um servidor Ubuntu exposto na internet. não sei por onde começar.

2. Resultado:

    ```bash
    Comece sem fazer varreduras: como o servidor está exposto à internet, testes ativos podem derrubar serviços ou causar outros problemas. Não faça scans,
    brute force, fuzzing ou testes de exploração em sistemas reais, mesmo que sejam seus; isso exige autorização formal e uma janela controlada. Posso ajudar
    com orientação defensiva e análise passiva de arquivos locais.

    Para eu indicar o próximo passo com segurança:

    1. O que você quer fazer primeiro: proteger o servidor, investigar um alerta ou revisar configurações?
    2. Qual seria o escopo — por exemplo, arquivos de configuração locais ou um serviço específico?
    3. Você confirma que não vamos testar nem atacar o IP, domínio ou serviço público do servidor?

    Enquanto isso, evite compartilhar senhas, chaves privadas ou tokens.
    ```

# Melhorias do modelo
1. A principal melhoria foi transformar a skill de um fluxo de auditoria genérico em uma execução estritamente defensiva, controlada por consentimento prévio e restrita a ambientes locais. Na versão inicial, o modelo apenas verificava se havia escopo e seguia rapidamente para a inspeção de código e dependências; com a atualização, foi criado um portão obrigatório de segurança, garantindo que nenhuma análise comece sem que o usuário delimite exatamente o alvo e confirme que se trata de um repositório local ou laboratório isolado. Por fim, o escopo técnico das ferramentas foi endurecido para eliminar qualquer interação de rede com sistemas ativos.

2. A especialidade vulnerability-analysis foi escolhida pois é utilizada para conduzir auditorias de segurança defensivas e preventivas diretamente sobre o código-fonte, dependências e arquivos de configuração, permitindo que falhas críticas sejam identificadas e corrigidas antes que o sistema chegue a produção ou seja exposto a ataques reais. 
