Mini OBD2 Scanner

Projeto educacional desenvolvido em Python para estudar comunicação automotiva utilizando o protocolo OBD2 e o adaptador ELM327.

Objetivo

Desenvolver um scanner automotivo capaz de simular e posteriormente realizar comunicação com a central eletrônica de um veículo através de um adaptador ELM327.

Tecnologias
Python
Pytest
Protocolo OBD2
ELM327
Bluetooth (integração futura)
Estrutura do projeto

```
mini-obd2-scanner/
├── src/
│   ├── interpreter/
│   ├── simulator/
│   ├── vehicle/
│   └── main.py
├── tests/
├── README.md
├── app.py



pip install streamlit
```

Funcionalidades atuais
Simulação de um motor virtual.
Simulação de comandos AT do ELM327.
Interpretação de respostas OBD2.
Leitura simulada de RPM.
Leitura simulada de velocidade.
Leitura simulada de temperatura.
Leitura simulada de carga do motor.
Próximos objetivos
Melhorar o simulador.
Ampliar a interpretação dos parâmetros OBD2.
Implementar comunicação real com ELM327.
Testar a comunicação em um Chevrolet Celta.
Desenvolver uma interface para visualização dos dados.
Status

Projeto em desenvolvimento e com finalidade educacional.
