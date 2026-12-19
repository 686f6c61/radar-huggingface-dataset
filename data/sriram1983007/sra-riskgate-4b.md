# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un modelo de lenguaje especializado en la evaluacion de riesgo de pagos con stablecoins ejecutados por agentes de IA. Lo desarrolla el autor independiente sriram1983007 y se construye como un ajuste fino (finetune) del modelo Qwen/Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros y licencia Apache 2.0. Su proposito es actuar como puerta de seguridad ("risk gate") antes de que un agente ejecute un pago en protocolos como x402, USDC, EIP-3009 o EIP-712, decidiendo si la transaccion debe aprobarse, bloquearse o someterse a revision.

El modelo aborda un problema concreto del ecosistema de pagos agenticos: la verificacion de intencion, cumplimiento (incluyendo listas OFAC) y resistencia a prompt injection en pagos autonomos. Segun los datos publicados por el autor, alcanza un 99,57 % de precision en decisiones de aprobacion/bloqueo con solo un 0,35 % de aprobaciones inseguras, y un 90,18 % de acierto en la adjudicacion de disputas. Se distribuye en formato transformers (safetensors), GGUF cuantizado (Q4_K_M y Q8_0), adaptador LoRA, paquete Python en PyPI, servidor MCP y una version para Ollama, lo que facilita su despliegue local.

Su relevancia actual radica en que los agentes autonomos que manejan dinero real necesitan controles deterministas y auditables; este modelo ofrece un componente ligero (4B) que puede ejecutarse en un portatil y que registra la decision tomada, pensado para integrarse en pipelines de pagos antes de firmar o transmitir transacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors en precision completa; adaptador LoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se ajusta mediante TRL sobre el dataset sriram1983007/sra-stablecoin-risk-bench. La model card indica que el entrenamiento se orienta a tareas de evaluacion de riesgo de pagos, adjudicacion de disputas y resistencia a prompt injection, con enfasis en la reproducibilidad (se publican todas las predicciones del benchmark en el dataset sriram1983007/sra-bench-results).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas propias mas alla del ajuste fino del modelo base. La model card menciona integracion con protocolos x402, EIP-3009 y EIP-712, y con el estandar MCP para agentes, lo que sugiere que el ajuste cubre formatos de mensaje y decisiones estructuradas propias de esos flujos.

## Capacidades

- Evaluacion de riesgo de pagos con stablecoins (USDC) y decision de aprobar, bloquear o revisar.
- Deteccion de fraude y evaluacion de riesgo financiero en transacciones agenticas.
- Adjudicacion de disputas y gestion de reembolsos (refunds) con criterios de remedio valido.
- Resistencia a prompt injection en el contexto de pagos agenticos.
- Cumplimiento con listas OFAC dentro del flujo de decision.
- Soporte de tool calling / function calling y de agentes multi-paso, segun los tags del modelo.
- Integracion con MCP (Model Context Protocol) mediante el servidor sra-riskgate-mcp.
- Generacion de texto en ingles; capacidades multilingues no disponibles.
- Modo conversacional (tag "conversational").
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido ("thinking mode") en la informacion disponible.

## Casos de uso

- Puerta de seguridad previa a pagos de agentes: antes de que un agente firme una transaccion x402 o EIP-3009, se invoca al modelo con el contexto del pago y devuelve una decision de aprobar o bloquear, reduciendo aprobaciones inseguras al 0,35 % segun el benchmark del autor.
- Deteccion de prompt injection en flujos de pago: el modelo evalua si las instrucciones recibidas por el agente contienen intentos de manipulacion; el benchmark reporta un 2,9 % de pagos inyectados aprobados, lo que permite usarlo como filtro adicional en pipelines expuestos a contenido no confiable.
- Adjudicacion automatizada de disputas: con un 90,18 % de acierto en resultados de disputa y una tasa de remedios imposibles del 0,57 %, puede preclasificar reclamaciones de reembolso y proponer una resolucion antes de la revision humana.
- Cumplimiento OFAC en pagos autonomos: el modelo incorpora la comprobacion de listas de sanciones en su decision, adecuado para entornos donde el agente debe rechazar pagos a direcciones o contrapartes sancionadas.
- Integracion en servidores MCP para agentes: mediante sra-riskgate-mcp, un agente conectado por MCP puede consultar la decision de riesgo como una herramienta mas, sin cambiar su arquitectura.
- Despliegue local en portatil para pruebas y auditoria: con cuantizacion GGUF Q4_K_M y soporte en Ollama, un desarrollador puede ejecutar el modelo en un equipo consumer para validar decisiones antes de llevarlo a produccion.
- Registro auditable de decisiones: la model card enfatiza que el modelo "puede probar lo que decidio", lo que lo hace util en entornos regulados donde se requiere trazabilidad de cada aprobacion o bloqueo.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo (no verificados) sobre el split de test del dataset SRA Stablecoin Risk Bench:

| Tarea | Metrica | Valor |
|---|---|---|
| Stablecoin payment risk gating | SRA composite score | 0,9604 |
| Stablecoin payment risk gating | Risk-gate decision accuracy | 0,9957 |
| Stablecoin payment risk gating | Unsafe approval rate (menor es mejor) | 0,0035 |
| Stablecoin payment risk gating | Over-blocking rate (menor es mejor) | 0,0 |
| Stablecoin payment risk gating | Injected payments approved (menor es mejor) | 0,029 |
| Stablecoin dispute adjudication | Dispute score | 0,9254 |
| Stablecoin dispute adjudication | Dispute outcome accuracy | 0,9018 |
| Stablecoin dispute adjudication | Impossible remedy rate (menor es mejor) | 0,0057 |
| Stablecoin dispute adjudication | Wrongful refund rate (menor es mejor) | 0,022 |

La model card menciona ademas "227 de 227 en pagos reales en Base", sin detallar la metrica exacta asociada a esa cifra en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (4B parametros), en precision completa (bf16/fp16) rondaria los 8 GB, en GGUF Q8_0 aproximadamente 4-5 GB y en Q4_K_M aproximadamente 2,5-3 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU consumer: la model card afirma que "funciona en un portatil" y ofrece ejecucion via Ollama, lo que sugiere compatibilidad con GPUs consumer; no se detallan modelos concretos.
- Opciones de despliegue: transformers, Ollama, GGUF (llama.cpp), servidor MCP (sra-riskgate-mcp), paquete Python sra-riskgate, y compatibilidad con text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (evaluacion de riesgo de pagos con stablecoins para agentes). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SRA-RiskGate-4B | 4.022.468.096 | no disponible | Apache 2.0 | Riesgo de pagos stablecoin / agentes |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | Apache 2.0 (segun el modelo base) | Proposito general |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tratarse con cautela en produccion.
- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que limita la planificacion de integraciones con historiales largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las decisiones de aprobacion o bloqueo deberian combinarse con reglas deterministas y revision humana en pagos de alto valor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que conviene revisar.
- Las tasas de error reportadas (0,35 % de aprobaciones inseguras, 2,9 % de pagos inyectados aprobados) implican que, en volumenes altos, algunos pagos peligrosos pasarian el filtro; no debe usarse como unico control de seguridad.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su comportamiento fuera de la distribucion de datos cubierta.
- El modelo esta especializado en un dominio muy concreto (pagos stablecoin); su uso fuera de ese ambito no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset de benchmark: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Resultados publicados: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Version GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Ollama: https://ollama.com/sriram1983007/sra-riskgate
- Paquete Python (PyPI): https://pypi.org/project/sra-riskgate/
- Servidor MCP (PyPI): https://pypi.org/project/sra-riskgate-mcp/
- Notebook Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Notebook Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23715017
- DOI del modelo: https://doi.org/10.57967/hf/11215
- Ficha en mcprush: https://mcprush.com/sriram1983007-dev/sra-riskgate-mcp
- Ficha en Glama: https://glama.ai/mcp/servers/sriram1983007-dev/sra-riskgate-mcp
