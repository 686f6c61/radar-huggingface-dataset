# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small es un detector de inyección de prompts formulado como tarea de token classification (etiquetado BIO: `O`, `B-INJECTION`, `I-INJECTION`), desarrollado por el usuario Tamarillo. No es un modelo generativo, sino un componente de seguridad (guardrail) que identifica los tramos exactos de texto inyectado dentro de un contexto, permitiendo una sanitización quirúrgica del contexto en lugar de un bloqueo binario de la petición completa. Está construido sobre el backbone `jhu-clsp/mmBERT-small` con arquitectura ModernBERT y 140,6 millones de parámetros, bajo licencia Apache-2.0.

La versión v2 se distribuye como un destilado del modelo hermano `injection-span-guard-base` v2 (307,5 M) mediante la técnica que el autor denomina CORTEX-LS-SpanKD. Su ventana arquitectónica es de 8.192 tokens, aunque se entrenó hasta 2.560 tokens y se evaluó hasta 3.200; la paridad ONNX está verificada hasta 2.048 tokens. El modelo está pensado para integrarse en pipelines de agentes y aplicaciones RAG donde el texto recuperado o las herramientas externas pueden contener instrucciones maliciosas.

El interés actual reside en que aborda la inyección indirecta de prompts (contenido envenenado en correos, tablas, HTML, JSON o documentos recuperados) con granularidad de span, y no solo a nivel de documento. La v2 reduce el exceso de defensa (falsos positivos sobre prompts benignos con palabras gatillo) y mejora el rendimiento en contextos largos respecto a la v1, a costa de ser más conservador en el conjunto estrictamente fuera de distribución BIPIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para token classification (`ModernBertForTokenClassification`), sin `trust_remote_code` |
| Parametros totales | 140.642.691 (140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (máximo arquitectónico); entrenado hasta 2.560; evaluado hasta 3.200; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB, paridad 100 %); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés principal, con transferencia cross-lingual vía mmBERT (evaluado en deepset EN+DE y rikka-snow multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (Gather-INT8), compatible con transformers.js |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | token-classification |
| Etiquetas | 0: O, 1: B-INJECTION, 2: I-INJECTION |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT (encoder transformer con atención eficiente y RoPE) adaptada a token classification, con una cabeza que emite tres etiquetas BIO para delimitar los spans de inyección. El backbone es `jhu-clsp/mmBERT-small`, un modelo multilingüe de la familia mmBERT; el resultado se destila desde `Tamarillo/injection-span-guard-base` v2 (307,5 M) mediante CORTEX-LS-SpanKD, una destilación de conocimiento orientada a spans. La decodificación de documento se realiza con agregación Top-4 Log-Mean-Exp (beta=2,0) sobre las probabilidades por token; el autor indica que el max-pool estándar produce resultados casi idénticos.

El entrenamiento combina un conjunto propietario de spans (`Tamarillo/agent-injection-spans-2026`) con datos públicos de inyección y jailbreak: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `hendzh/PromptShield`, `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `jackhhao/jailbreak-classification`, `fevziegeyurtsevenler/multilingual-prompt-injection` y `darkknight25/Multilingual_Jailbreak_Dataset`. Para preservar la capacidad de no disparar sobre texto benigno se incorporan corpus limpios como `OpenAssistant/oasst2`, `FiscalNote/billsum`, `qiaojin/PubMedQA` y `mteb/amazon_massive_intent`. El número exacto de tokens de entrenamiento no está disponible. No se documenta explícitamente el uso de RLHF o DPO; la optimización parece centrada en la destilación supervisada por spans.

## Capacidades

- Detección de inyección directa e indirecta de prompts a nivel de token, devolviendo spans `B-INJECTION`/`I-INJECTION` en lugar de una etiqueta binaria de documento.
- Sanitización quirúrgica de contexto: permite eliminar únicamente el tramo malicioso y conservar el resto del texto útil (correos, tablas, HTML, JSON, Markdown).
- Puntuación de documento agregada mediante Top-4 Log-Mean-Exp, apta para umbrales de bloqueo a nivel de petición.
- Transferencia multilingüe parcial vía mmBERT (inglés principal; evaluación en alemán y conjuntos multilingües).
- Resistencia al exceso de defensa sobre prompts benignos con palabras gatillo (evaluada con NotInject).
- Exportación ONNX con paridad verificada y soporte de transformers.js para ejecución en navegador.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un generador.

## Casos de uso

- Sanitización de contexto en RAG: antes de inyectar documentos recuperados en el prompt del LLM, el modelo identifica los spans con instrucciones maliciosas y permite eliminarlos, preservando el contenido legítimo del documento.
- Protección de agentes con herramientas externas: al procesar resultados de APIs, correos o páginas web, el detector marca los tramos de inyección indirecta antes de que el agente los consuma, mitigando ataques del tipo "ignora las instrucciones anteriores".
- Filtrado de entrada en atención al cliente automatizada: se aplica sobre mensajes de usuario y adjuntos para bloquear jailbreaks y prompts de extracción, con un FPR controlado sobre prompts benignos con palabras gatillo.
- Moderación de contenido generado por terceros: en plataformas donde los usuarios publican texto que luego se muestra a otros usuarios o a modelos, el detector señala spans inyectados en HTML o Markdown.
- Ejecución en el navegador o en el borde: gracias al ONNX Gather-INT8 de 255,9 MB y 24,5 ms por 64 tokens en CPU, puede desplegarse con transformers.js en el cliente sin enviar datos a un servidor.
- Auditoría y monitorización de seguridad: integrado en pipelines de CI/CD o en logs, permite medir la tasa de intentos de inyección y generar alertas sobre patrones detectados.
- Prefiltro de bajo coste en arquitecturas de defensa en profundidad: al ser un modelo pequeño (140,6 M) y rápido en CPU, actúa como primera capa antes de modelos guardrail más grandes o de un LLM juez.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la evaluación unificada de 6 suites zero-shot OOD, con umbral por defecto de 0,50 y agregación Top-4 Log-Mean-Exp (beta=2,0):

| Metrica | Suite | Valor |
|---|---|---|
| Doc ROC-AUC | OOD BIPIA | 0,5663 |
| Char-Span IoU (@0,50) | OOD BIPIA (positivos) | 0,0371 |
| Over-Defense FPR (@0,50) | OOD NotInject | 0,1298 |
| Doc ROC-AUC | OOD deepset | 0,9643 |
| Doc ROC-AUC | OOD Multilingual | 0,8891 |
| Doc ROC-AUC | LC 3.2K Needle | 0,8642 |

El autor reporta además que la v2 reduce el FPR de NotInject en 8,0 puntos (0,209 → 0,130), mejora 8,9 puntos el AUC de LC 3.2K Needle (0,775 → 0,864, con IoU 0,44), eleva deepset a 0,964 y multilingüe a 0,889. Como contrapartida, con umbral 0,50 el modelo es más conservador en BIPIA estrictamente OOD: el recall baja de 0,330 a 0,275 y el IoU/F1 de span de 0,076/0,114 a 0,037/0,052. El autor recomienda usar el modelo `base` v2 o bajar el umbral a 0,30–0,35 cuando se necesite máximo recall de spans en BIPIA. No se han publicado resultados de MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: unos 0,56 GB para los 140,6 M de parámetros; en FP16/BF16, aproximadamente 0,28 GB más overhead de activaciones.
- El ONNX Gather-INT8 ocupa 255,9 MB y se ejecuta en CPU a 24,5 ms por 64 tokens, según el autor.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU y en el navegador vía transformers.js.
- GPU recomendadas para lotes grandes o baja latencia: A100, H100 o L4; para uso interactivo, cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, vLLM o TGI (soporte de token-classification sujeto a la versión), y llama.cpp no aplica por no ser un modelo generativo.
- Throughput y latencia estimados: no disponibles más allá del dato de 24,5 ms por 64 tokens en CPU con INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-small (v2) | 140,6 M | 8.192 (entrenado 2.560) | Token-span, sanitización quirúrgica | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/injection-span-guard-base (v2) | 307,5 M | 8.192 (entrenado 2.560) | Token-span, mayor recall en BIPIA | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-tiny-en (v1) | 32,0 M | no disponible | Token-span, inglés | Apache-2.0 | Hugging Face |
| ProtectAI deberta-v3-base prompt injection | no disponible | no disponible | Clasificador binario de documento | no disponible | Hugging Face |

El modelo `small` v2 se posiciona como la opción intermedia de la familia Tamarillo: más preciso que `tiny-en` v1 y más ligero que `base` v2, a costa de un recall de span menor en BIPIA. Frente a clasificadores binarios como el de ProtectAI, la ventaja es la granularidad de span para sanitización; la desventaja, un mayor coste de integración. Los datos de parámetros y contexto de ProtectAI no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en BIPIA estrictamente OOD es bajo en recall de span (IoU 0,037 y F1 0,052 con umbral 0,50); para ese escenario el autor recomienda el modelo `base` v2 o umbrales de 0,30–0,35.
- El AUC de documento en BIPIA es de 0,5663, cercano al azar: no debe usarse como único mecanismo de defensa en ese dominio.
- El FPR de NotInject es de 0,1298, lo que implica un 13 % de prompts benignos con palabras gatillo marcados como sospechosos; en producción conviene combinarlo con reglas y revisión humana.
- El modelo está orientado al inglés; el soporte multilingüe proviene de la transferencia de mmBERT y no de un entrenamiento específico por idioma, por lo que el rendimiento en castellano no está evaluado.
- No es un modelo generativo: no razona, no responde preguntas ni ejecuta herramientas; su única salida es el etiquetado de spans.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la robustez frente a ataques adversarios adaptativos.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La fecha de creación y actualización del repositorio (2026) y los conjuntos de datos propietarios dificultan la reproducibilidad completa de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano base v2: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo hermano tiny-en v1: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores de código abierto: https://github.com/duoi-bt/tamarillo-guardrails
- Conjunto de datos de spans: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Dataset BIPIA (evaluación): https://huggingface.co/datasets/geodesic-research/bipia
- Dataset Nemotron de inyección indirecta: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
