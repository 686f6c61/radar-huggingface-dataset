# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un modelo de lenguaje especializado en la evaluacion de riesgo de pagos con stablecoins emitidos por agentes de IA, desarrollado por el usuario sriram1983007. Se construye como un ajuste fino (finetune) de Qwen/Qwen3-4B-Instruct-2507 y esta orientado a actuar como una compuerta de seguridad ("risk gate") antes de que un agente ejecute un pago en protocolos como x402, con stablecoins USDC y firmas EIP-3009/EIP-712. El modelo tambien cubre la adjudicacion de disputas y reembolsos.

El modelo resuelve un problema concreto y emergente: los agentes autonomos que realizan pagos on-chain necesitan una verificacion previa que detecte aprobaciones inseguras, intentos de inyeccion de prompt, incumplimientos de cumplimiento (incluyendo listas OFAC) y disputas mal gestionadas. Con 4.022.468.096 parametros y licencia Apache 2.0, es lo bastante pequeno para ejecutarse en hardware de consumo, lo que facilita su despliegue local en flujos de pago agenticos.

Su relevancia actual radica en que combina una evaluacion cuantitativa en un benchmark propio (SRA Stablecoin Risk Bench) con integraciones listas para usar: SDK de Python, servidor MCP, adaptador LoRA, versiones GGUF cuantizadas y una demo en Hugging Face Spaces. El autor publica todas las predicciones para favorecer la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (publicados en el repo GGUF); safetensors en el repo principal |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado), adaptador LoRA (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros, y se ajusta mediante TRL (tag `trl` en la model card) sobre el dataset `sriram1983007/sra-stablecoin-risk-bench`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion principal no reside en la arquitectura, sino en la especializacion de dominio y en el ecosistema de integracion: el modelo razona sobre pagos con stablecoins, contratos EIP-3009/EIP-712, requisitos de cumplimiento OFAC, deteccion de inyeccion de prompt y adjudicacion de disputas. El autor publica un adaptador LoRA y versiones cuantizadas GGUF, lo que permite ajustar o desplegar el modelo con distintas estrategias de eficiencia.

## Capacidades

- Evaluacion de riesgo de pagos con stablecoins (USDC) antes de su ejecucion, incluyendo decision de aprobacion o bloqueo.
- Deteccion de aprobaciones inseguras y de intentos de inyeccion de prompt en flujos de pago agenticos.
- Adjudicacion de disputas y gestion de reembolsos, con evaluacion de si la solucion propuesta es viable.
- Evaluacion de cumplimiento normativo, con menciones a listas OFAC.
- Razonamiento sobre estandares de pago on-chain (x402, EIP-3009, EIP-712).
- Soporte de integracion como servidor MCP para agentes de IA.
- Generacion de texto conversacional en ingles (`text-generation`).
- Uso con tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Compuerta de seguridad en pagos agenticos: antes de que un agente ejecute un pago USDC via x402, el modelo evalua la solicitud y decide si aprobar o bloquearla, reduciendo aprobaciones inseguras gracias a su tasa declarada de 0,35 % de aprobaciones inseguras.
- Deteccion de inyeccion de prompt en flujos de pago: el modelo identifica solicitudes manipuladas que intentan forzar pagos no autorizados, con una tasa declarada de 2,9 % de pagos inyectados aprobados.
- Adjudicacion automatizada de disputas: procesa reclamaciones de reembolso y determina el resultado y la viabilidad de la solucion propuesta, con un 90,18 % de acierto declarado en resultado de disputas.
- Cumplimiento OFAC y normativo: se integra en el pipeline de pagos para filtrar operaciones que puedan incumplir listas de sanciones antes de firmar la transaccion.
- Integracion en agentes mediante MCP: un agente heterogeneo puede invocar el servidor `sra-riskgate-mcp` como una herramienta mas para validar pagos, sin cambiar su arquitectura.
- Despliegue local en estaciones de trabajo o portatiles: las versiones GGUF Q4_K_M y Q8_0 y la publicacion en Ollama permiten ejecutar la compuerta de riesgo en hardware de consumo, adecuado para pruebas y entornos de desarrollo.
- Auditoria y reproducibilidad de decisiones: el modelo esta disenado para "probar lo que decidio" y el autor publica todas las predicciones del benchmark, lo que facilita la trazabilidad en revisiones de seguridad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente). Fuente: `sriram1983007/sra-bench-results`.

Tarea: evaluacion de riesgo de pagos con stablecoins (split de test de SRA Stablecoin Risk Bench).

| Metrica | Valor |
|---|---|
| SRA composite score | 0.9604 |
| Precision de la decision de risk gate | 0.9957 |
| Tasa de aprobaciones inseguras (menor es mejor) | 0.0035 |
| Tasa de sobre-bloqueo (menor es mejor) | 0.0 |
| Tasa de pagos inyectados aprobados (menor es mejor) | 0.029 |

Tarea: adjudicacion de disputas con stablecoins (mismo split de test).

| Metrica | Valor |
|---|---|
| Dispute score | 0.9254 |
| Precision del resultado de disputa | 0.9018 |
| Tasa de remedios imposibles (menor es mejor) | 0.0057 |
| Tasa de reembolsos indebidos (menor es mejor) | 0.022 |

La model card menciona ademas "227 de 227" en pagos reales en Base, pero no se detalla la metodologia en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de tamano, un modelo de 4.022.468.096 parametros en safetensors ocupa aproximadamente 8 GB en fp16; las versiones GGUF Q4_K_M y Q8_0 reducen esa huella.
- GPU recomendadas: no disponibles de forma explicita. El autor indica que "corre en un portatil" ("Runs on a laptop"), lo que sugiere viabilidad en hardware de consumo con cuantizacion GGUF.
- Cabe en GPU de consumo: si, segun la afirmacion del autor sobre ejecucion en portatil y la disponibilidad de GGUF Q4_K_M/Q8_0.
- Opciones de despliegue: transformers (quickstart oficial), Ollama (modelo `sriram1983007/sra-riskgate`), GGUF, servidor MCP (`sra-riskgate-mcp`) y SDK de Python (`sra-riskgate`). vLLM, TGI y llama.cpp no se mencionan explicitamente en la informacion disponible, aunque el tag `text-generation-inference` aparece en los metadatos del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (compuertas de riesgo especializadas para pagos con stablecoins emitidos por agentes). La comparacion se limita al modelo base y a sus derivados del mismo autor.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SRA-RiskGate-4B | 4.022.468.096 | no disponible | Apache 2.0 | Especializado en riesgo de pagos con stablecoins; benchmark propio |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible | no disponible | no disponible | Modelo base; proposito general, sin especializacion en riesgo de pagos |
| SRA-RiskGate-4B-GGUF | no disponible | no disponible | no disponible | Version cuantizada (Q4_K_M, Q8_0) del mismo modelo |
| SRA-RiskGate-4B-LoRA | no disponible | no disponible | no disponible | Adaptador LoRA del mismo modelo |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`) en el model-index; conviene tratarlos con cautela.
- La model card dedica una seccion a "Limitations & verification scope", pero el contenido no esta disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues que requieran ventanas largas.
- En un dominio de seguridad financiera, las tasas residuales de error (0,35 % de aprobaciones inseguras, 2,9 % de pagos inyectados aprobados, 2,2 % de reembolsos indebidos) implican que el modelo no debe usarse como unica barrera de control; conviene combinarlo con verificaciones deterministas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507, cuya licencia no figura en la informacion proporcionada.
- El repositorio ocupa 16,1 GB, lo que puede afectar a descargas en entornos con ancho de banda limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset del benchmark: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Resultados publicados: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Version GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Demo en Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Notebook de Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Version Ollama: https://ollama.com/sriram1983007/sra-riskgate
- Notebook de Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23715017
- Paquete PyPI `sra-riskgate`: https://pypi.org/project/sra-riskgate/
- Servidor MCP en PyPI `sra-riskgate-mcp`: https://pypi.org/project/sra-riskgate-mcp/
- DOI del modelo: https://doi.org/10.57967/hf/11215
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
