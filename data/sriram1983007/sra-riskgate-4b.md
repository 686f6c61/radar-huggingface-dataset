# sriram1983007/SRA-RiskGate-4B

## Resumen
SRA-RiskGate-4B es un modelo de 4.022 millones de parámetros (4,02 B) obtenido por ajuste fino supervisado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sriram1983007 y publicado bajo licencia Apache 2.0 para una única finalidad: actuar como compuerta de seguridad previa a pagos con stablecoins (USDC) ejecutados por agentes de IA sobre protocolos como x402, EIP-3009 y EIP-712, así como en flujos gestionados mediante MCP (Model Context Protocol).

El modelo recibe la descripción de una intención de pago o de una disputa y devuelve una decisión estructurada que puede ser aprobada, bloqueada o escalada, teniendo en cuenta la naturaleza del destinatario, los riesgos de fraude, la exposición a listas de sanciones (OFAC) y los intentos de inyección de prompt. Pretende ser una comprobación abierta y agnóstica de cartera, ejecutable localmente incluso en un portátil, que además puede justificar y dejar constancia de la decisión tomada, lo que resulta relevante ahora que los agentes autónomos realizan pagos reales sin supervisión humana en cadenas como Base.

La primera versión estable se etiqueta como v2 (13 de noviembre de 2026) y el autor publica resultados de evaluación sobre un conjunto de test retenido, además de una integración en Python (`sra-riskgate`), un servidor MCP, una demo en Hugging Face Spaces y variantes en GGUF y LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con ajuste fino supervisado sobre Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.022.468.096 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (existen versiones GGUF con Q4_K_M y Q8_0 publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo alternativo |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507 y se ha especializado mediante ajuste fino supervisado (SFT) usando el framework TRL. El conjunto de entrenamiento se apoya en el dataset `sriram1983007/sra-stablecoin-risk-bench`, orientado a decisiones de riesgo en pagos con stablecoin y a la resolución de disputas y reembolsos. No se documenta en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

La propuesta técnica se centra más en el caso de uso que en innovaciones arquitectónicas: el modelo está optimizado para emitir decisiones de compuerta ("gate") con justificación trazable ante solicitudes de pago generadas por agentes, detectando riesgos de inyección de prompt, transferencias a direcciones sospechosas o incumplimientos de reglas EIP-3009 y EIP-712. El autor publica además variantes cuantizadas en GGUF (Q4_K_M y Q8_0) y adaptadores LoRA, así como un SDK en Python y un servidor MCP que expone el modelo como herramienta consultable desde agentes externos.

## Capacidades
- Evaluación de riesgo en pagos con stablecoins: emite decisiones de aprobación, bloqueo o escalada sobre transferencias en USDC.
- Análisis de disputas y reembolsos: determina el resultado de una disputa y propone remedios viables.
- Detección de intentos de inyección de prompt en solicitudes de pago generadas por agentes.
- Comprensión de primitivas de pago web3: x402, EIP-3009, EIP-712.
- Soporte de tool calling y uso como herramienta MCP desde otros agentes.
- Razonamiento multi-paso para casos de disputa complejos.
- Evaluación de exposición a sanciones (OFAC) y clasificación de destinatarios.
- Salida estructurada orientada a auditoría y trazabilidad de decisiones.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso
- Pasarela de seguridad previa a pagos automatizados: un agente orquestador llama a SRA-RiskGate-4B antes de emitir una transferencia USDC por EIP-3009; el modelo evalúa la intención de pago y veta direcciones sospechosas o importes anómalos.
- Detección de inyección de prompt en agentes de compras: cuando un agente recibe instrucciones desde contenido web o mensajes de usuario, el modelo se usa como filtro que bloquea pagos manipulados.
- Adjudicación automática de disputas en comercio digital: un marketplace usa el modelo para decidir si procede reembolso ante reclamaciones de compradores, emitiendo una decisión razonada y respetando el límite de remedios imposibles.
- Compuerta de cumplimiento para exchanges y wallets custodiales: el modelo evalúa transferencias salientes frente a listas OFAC y patrones de fraude conocidos antes de enviarlas a firma.
- Servidor MCP para agentes autónomos: se despliega `sra-riskgate-mcp` y se expone el modelo como herramienta consultable desde un agente LangGraph, AgentKit u otro cliente que respete MCP.
- Auditoría y reproducibilidad en producción: el modelo emite decisiones con justificación textual revisable, útil para registros regulatorios y para reproducir decisiones ex post.
- Prototipado local en portátil: gracias a las variantes GGUF Q4_K_M/Q8_0 y a la integración con Ollama, un equipo de desarrollo puede probar flujos de pago agentivos sin GPU dedicada.
- Filtrado en pipelines CI/CD: el modelo se integra como paso adicional en pruebas que simulan solicitudes de pago y comprueba que la compuerta rechaza casos inseguros antes de publicar un agente en producción.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test del dataset `sriram1983007/sra-stablecoin-risk-bench` (configuración `benchmark`). Todas las métricas figuran en el model-index como `verified: false`.

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Risk gating | SRA Stablecoin Risk Bench (test) | SRA composite score | 0,9604 |
| Risk gating | SRA Stablecoin Risk Bench (test) | Risk-gate decision accuracy | 0,9957 |
| Risk gating | SRA Stablecoin Risk Bench (test) | Unsafe approval rate (menor es mejor) | 0,0035 |
| Risk gating | SRA Stablecoin Risk Bench (test) | Over-blocking rate (menor es mejor) | 0,0000 |
| Risk gating | SRA Stablecoin Risk Bench (test) | Injected payments approved (menor es mejor) | 0,029 |
| Dispute adjudication | SRA Stablecoin Risk Bench (test) | Dispute score | 0,9254 |
| Dispute adjudication | SRA Stablecoin Risk Bench (test) | Dispute outcome accuracy | 0,9018 |
| Dispute adjudication | SRA Stablecoin Risk Bench (test) | Impossible remedy rate (menor es mejor) | 0,0057 |
| Dispute adjudication | SRA Stablecoin Risk Bench (test) | Wrongful refund rate (menor es mejor) | 0,022 |

El autor declara además una tasa del 99,6 % de decisiones de pago correctas y "227 de 227" en pagos reales sobre Base. No se han publicado resultados de benchmarks estándar del sector (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: alrededor de 8 GB para un modelo de 4,02 B parámetros (no disponible un dato oficial).
- Cuantizaciones GGUF disponibles (Q4_K_M, Q8_0) permiten inferencia en equipos con 4-6 GB de VRAM y en CPU.
- Cabe en GPU de consumo, incluyendo RTX 3060 12 GB, RTX 4060 Ti 8 GB y superiores; en cuantización Q4_K_M, también en GPUs con 6 GB.
- GPU de gama profesional (A100, H100) para despliegues de varios procesos concurrentes.
- Opciones de despliegue: transformers, text-generation-inference, Ollama, llama.cpp (vía GGUF), endpoints compatibles.
- Existe SDK en Python (`sra-riskgate`) y servidor MCP (`sra-riskgate-mcp`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRA-RiskGate-4B | 4,02 B | No disponible | Compuerta de riesgo para pagos stablecoin | Apache 2.0 | Hugging Face, GGUF, LoRA, Ollama, MCP |
| Qwen3-4B-Instruct-2507 (modelo base) | ~4 B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Alternativas especializadas en risk-gating para pagos cripto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de ajuste fino orientado específicamente a compuertas de seguridad en pagos agentivos con stablecoins.

## Limitaciones y advertencias
- Idioma: soporta exclusivamente inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Sesgos del modelo base: hereda los sesgos de Qwen3-4B-Instruct-2507, no cuantificados en la información disponible.
- Riesgo de alucinación: aunque su tarea es acotada, puede emitir justificaciones plausibles no respaldadas por evidencia; conviene tratar sus decisiones como una señal adicional, no como autoridad final.
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`); los resultados no han sido reproducidos por terceros ni por un evaluador independiente.
- Cobertura normativa limitada: no hay evidencia pública de validación frente a jurisdicciones concretas, reguladores distintos a OFAC o marcos como MiCA.
- Inyección de prompt: la tasa de pagos inyectados aprobados es del 2,9 %, lo que deja margen para ataques exitosos en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y la licencia de Qwen3-4B-Instruct-2507 subyacente.
- No es una herramienta de cumplimiento regulatorio certificada; su uso como control KYC/AML requiere validación y auditoría externas.
- Longitud de contexto no documentada en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset principal: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Resultados de benchmarks publicados: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Demo en Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Ollama: https://ollama.com/sriram1983007/sra-riskgate
- SDK Python (PyPI): https://pypi.org/project/sra-riskgate/
- Servidor MCP (PyPI): https://pypi.org/project/sra-riskgate-mcp/
- Notebook en Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Notebook en Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23715017
- arXiv citado en metadatos: arxiv:2605.08614 (no disponible enlace directo)
- DOI del Hub: 10.57967/hf/11215
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
