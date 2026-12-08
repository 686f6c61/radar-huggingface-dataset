# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un modelo de lenguaje especializado en la evaluacion de riesgo de pagos con stablecoins realizados por agentes de IA. Lo desarrolla sriram1983007 y se construye como un fine-tuning supervisado (con TRL) sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. Su proposito no es la generacion de texto generalista, sino actuar como una "puerta de seguridad" (risk gate) que decide si un pago propuesto por un agente debe aprobarse, bloquearse o derivarse a revision, ademas de resolver disputas y reembolsos asociados a esos pagos.

El modelo esta orientado al ecosistema de pagos agenticos: x402, USDC, EIP-3009, EIP-712 y servidores MCP. Resuelve un problema concreto y creciente: cuando un agente autonomo puede firmar transferencias, es necesario un control intermedio que entienda el significado del pago (destinatario, importe, contexto, cumplimiento OFAC) y que sea resistente a ataques de inyeccion de prompt. El autor publica resultados declarados de 99,57% de precision en decisiones de aprobacion y 0,35% de tasa de aprobaciones inseguras sobre su propio benchmark held-out.

La relevancia actual viene de su tamano contenido (4B), su licencia Apache 2.0 y su disponibilidad en multiples formatos (safetensors, GGUF Q4_K_M y Q8_0, adaptador LoRA), lo que permite ejecutarlo en un portatil o en una GPU de consumo. Se distribuye tambien como paquete PyPI (`sra-riskgate`) y como servidor MCP (`sra-riskgate-mcp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), fine-tuning supervisado con TRL |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16/FP16 original), GGUF Q4_K_M y Q8_0, adaptador LoRA |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, y se especializa mediante un fine-tuning supervisado realizado con TRL sobre el dataset `sriram1983007/sra-stablecoin-risk-bench`. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del corpus, mas alla de que el benchmark cubre tareas de risk gating de pagos y adjudicacion de disputas.

La innovacion tecnica principal no esta en la arquitectura, sino en la especializacion funcional: el modelo produce decisiones estructuradas y auditables sobre pagos (aprobacion, bloqueo, derivacion), con resistencia explicita a inyeccion de prompt, y se empaqueta con integraciones de produccion (SDK Python, servidor MCP, demo en Hugging Face Spaces, Ollama y GGUF). El autor declara que el modelo ha sido evaluado tambien sobre 227 pagos reales en la red Base, con 227 de 227 correctos, aunque ese dato no forma parte del model-index verificado.

## Capacidades

- Evaluacion de riesgo de pagos con stablecoins (USDC): clasifica una transaccion propuesta como aprobable, bloqueable o revisable.
- Deteccion de fraude y riesgo financiero en transferencias agenticas.
- Comprobacion de cumplimiento (menciona OFAC entre sus etiquetas y objetivos).
- Adjudicacion de disputas y gestion de reembolsos (refunds), con decision de resultado y remedio.
- Resistencia a inyeccion de prompt en el contexto de pagos (metrica especifica `injection_approved_rate`).
- Integracion con agentes de IA mediante servidor MCP y SDK Python (`sra-riskgate`).
- Soporte de esquemas de pago x402, EIP-3009 y EIP-712.
- Generacion de texto conversacional en ingles (heredada del modelo base).
- Capacidad de ejecucion local en hardware modesto (Ollama, GGUF, LoRA).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Puerta de seguridad previa a pagos agenticos: antes de que un agente firme una transferencia USDC via x402 o EIP-3009, se invoca el modelo con el contexto del pago y devuelve una decision de aprobacion o bloqueo; encaja por su especializacion y su baja tasa declarada de aprobaciones inseguras (0,35%).
- Atencion al cliente en disputas de pago: el modelo adjudica disputas y propone remedios (reembolso, rechazo, escalado) con una precision declarada del 90,18%, adecuado para flujos de soporte financiero semi-automatizados.
- Cumplimiento y screening OFAC: se usa como capa de verificacion que evalua destinatarios e importes antes de ejecutar pagos, reduciendo el riesgo regulatorio en operaciones con stablecoins.
- Integracion en pipelines de agentes via MCP: al exponerse como servidor MCP (`sra-riskgate-mcp`), cualquier agente compatible puede consultarlo como herramienta antes de actuar, lo que facilita su adopcion en arquitecturas multi-agente.
- Despliegue en el borde o en portatil: gracias a sus 4B parametros y a las versiones GGUF Q4_K_M y Q8_0, puede ejecutarse con Ollama en una maquina de desarrollo para pruebas y prototipos sin GPU dedicada.
- Auditoria y reproducibilidad de decisiones: el modelo esta disenado para "probar lo que decidio", de modo que encaja en entornos donde se requiere trazabilidad de por que se aprobo o bloqueo un pago (fintech, tesoreria, marketplaces).
- Investigacion en seguridad de agentes: sirve como banco de pruebas para estudiar inyeccion de prompt y robustez en pagos, con benchmark y predicciones publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del benchmark `sra-stablecoin-risk-bench` (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| Risk gating de pagos | SRA composite score | 0,9604 |
| Risk gating de pagos | Precision de decision (accuracy) | 0,9957 |
| Risk gating de pagos | Tasa de aprobaciones inseguras (menor es mejor) | 0,0035 |
| Risk gating de pagos | Tasa de sobre-bloqueo (menor es mejor) | 0,0 |
| Risk gating de pagos | Pagos inyectados aprobados (menor es mejor) | 0,029 |
| Adjudicacion de disputas | Dispute score | 0,9254 |
| Adjudicacion de disputas | Precision del resultado (accuracy) | 0,9018 |
| Adjudicacion de disputas | Tasa de remedios imposibles (menor es mejor) | 0,0057 |
| Adjudicacion de disputas | Tasa de reembolsos indebidos (menor es mejor) | 0,022 |

No se han publicado en la informacion disponible comparaciones con modelos de referencia en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en BF16/FP16 para los 4B parametros; en torno a 2,5-3 GB con GGUF Q4_K_M y unos 4,5-5 GB con Q8_0 (estimaciones segun tamano, no confirmadas por el autor).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegue de alta concurrencia; cualquier GPU consumer con 8 GB o mas para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en BF16, y en equipos con menos VRAM usando GGUF Q4_K_M.
- Opciones de despliegue: transformers, Ollama (modelo publicado en el registro), llama.cpp via GGUF, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y servidor MCP propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRA-RiskGate-4B | 4,02B | no disponible | Risk gating de pagos stablecoin, disputas | apache-2.0 | HF, GGUF, LoRA, Ollama, PyPI, MCP |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Proposito general, instrucciones | apache-2.0 | HF |
| Modelos generalistas de 7-8B | 7-8B | variable | Proposito general | variable | HF |

No se dispone en la informacion proporcionada de modelos comparables especificamente entrenados para risk gating de pagos con stablecoins; la comparativa con alternativas de la misma tarea se considera no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela hasta una evaluacion independiente.
- El modelo solo soporta ingles (`en`); no se documenta cobertura multilingue.
- La longitud de contexto no esta documentada, lo que limita la planificacion de conversaciones o contextos de pago extensos.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las decisiones de aprobacion o bloqueo deben tratarse como recomendaciones y no como autoridad final en produccion.
- Es un modelo altamente especializado; su rendimiento fuera del dominio de pagos con stablecoins probablemente sea inferior al del modelo base.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el despliegue en produccion financiera requiere validacion regulatoria y de cumplimiento propia; el modelo menciona OFAC pero no se documenta el proceso de screening.
- La robustez frente a inyeccion de prompt se mide sobre el benchmark del autor (2,9% de pagos inyectados aprobados); no es cero y exige defensas adicionales en el pipeline.
- No se documentan sesgos especificos ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Version GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Dataset de benchmark: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Predicciones publicadas: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Demo en Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23715017
- DOI del modelo: https://doi.org/10.57967/hf/11215
- Paquete PyPI: https://pypi.org/project/sra-riskgate/
- Servidor MCP: https://pypi.org/project/sra-riskgate-mcp/
- Ollama: https://ollama.com/sriram1983007/sra-riskgate
- Notebook de Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Notebook de Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Ficha en mcprush: https://mcprush.com/sriram1983007-dev/sra-riskgate-mcp
- Ficha en Glama: https://glama.ai/mcp/servers/sriram1983007-dev/sra-riskgate-mcp
