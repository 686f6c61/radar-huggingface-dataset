# Tamarillo/prompt-compressor-small

## Resumen

Tamarillo/prompt-compressor-small (v2) es un modelo de clasificación de tokens de 140,6 millones de parámetros diseñado para compresión extractiva de prompts y contexto. Lo desarrolla Tamarillo sobre el backbone multilingüe jhu-clsp/mmBERT-small, y su función es decidir, token a token, qué fragmentos de un contexto deben conservarse (etiqueta KEEP) y cuáles descartarse (etiqueta DROP) antes de enviar el prompt a un LLM lector. Resuelve el problema del coste y la latencia en pipelines RAG y de agentes, donde el contexto recuperado suele ser mucho más largo de lo necesario.

La versión v2 se entrenó sobre un corpus comercialmente limpio de 2.873 documentos verificados (3,4 veces mayor que la v1), con ponderación de pérdida sensible a números, unidades y negaciones (factor 1,6×). Con una tasa de retención del 50 % (compresión 2×), el modelo alcanza una media de 0,6608 en el conjunto de cuatro benchmarks públicos evaluados con el lector congelado microsoft/Phi-4-mini-instruct, frente a 0,5371 de llmlingua-2-XLM-R-Large, un modelo cuatro veces mayor. Se distribuye con licencia Apache-2.0 y exportaciones ONNX (FP32, FP16 y Gather-INT8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (clasificacion de tokens: 0 = DROP, 1 = KEEP) |
| Parametros totales | 140.642.306 (140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens maximos de arquitectura; entrenado hasta 3.584 tokens; medido en ONNX/CPU hasta 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX); cuantizaciones GGUF no disponibles |
| Idiomas soportados | Multilingue: backbone mmBERT-small con 1.833 idiomas; entrenado en mas de 20 idiomas; evaluado en en, de, es, zh, ar e hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificación de tokens, construido sobre jhu-clsp/mmBERT-small. Cada token del contexto recibe una etiqueta binaria (DROP o KEEP) y el resultado es una versión extractiva y comprimida del prompt original, sin reescritura generativa. El backbone aporta embeddings posicionales de hasta 8.192 tokens, aunque el entrenamiento se limitó a 3.584 tokens y las mediciones de latencia en CPU/ONNX se realizaron hasta 2.048 tokens.

El entrenamiento utilizó el dataset Tamarillo/prompt-compression-corpus-2026 v2: 2.873 documentos de entrenamiento verificados por EOS y 345 de validación, generados con extracciones de Qwen/Qwen2.5-7B-Instruct (Apache-2.0) sobre 631 problemas de microsoft/orca-math-word-problems-200k (MIT, filtrados por retención numérica ≥85 %), 614 pasajes de PubMedQA (MIT), 423 de CNN/DailyMail, 299 de oasst2 y 277 pasajes multilingües de Aya, sin solapamiento SHA256 con los conjuntos de evaluación. La innovación principal es la ponderación de pérdida 1,6× sobre tokens con dígitos, símbolos monetarios o matemáticos, negaciones y comparativos cuantitativos (twice, half, more, less, per, each, remaining), de modo que operandos y restricciones sobrevivan a compresiones agresivas. No se reporta RLHF ni DPO.

## Capacidades

- Compresión extractiva de prompts y contexto con control de tasa de retención (por ejemplo, rate=0.50 para 2× o rate=0.65 para 1,54×).
- Clasificación binaria token a token (DROP/KEEP) mediante pipeline de token-classification de transformers.
- Preservación reforzada de números, unidades, operadores matemáticos, negaciones y comparativos cuantitativos.
- Multilingüe: entrenado en más de 20 idiomas y evaluado en inglés, alemán, español, chino, árabe e hindi sobre XQuAD.
- Integración en pipelines RAG y de observabilidad de agentes, incluido el formato JSON de llamadas de herramientas de agentes (evaluado con n=100 casos Agent JSON).
- Exportaciones ONNX (FP32, FP16, Gather-INT8) para inferencia en CPU y en navegador vía transformers.js.
- No es un modelo generativo: no produce texto, razonamiento ni código; solo selecciona tokens existentes.

## Casos de uso

- Compresión de contexto en RAG: antes de enviar los documentos recuperados al LLM generador, el modelo elimina pasajes irrelevantes y reduce el prompt a la mitad, bajando coste de tokens y latencia sin reescribir el contenido.
- Observabilidad de agentes: en trazas largas de agentes con llamadas a herramientas en JSON, el modelo filtra el historial y conserva las claves y valores relevantes, reduciendo el contexto que se reinyecta en cada paso.
- Razonamiento matemático con envoltorio: en problemas de tipo GSM8K envueltos con texto repetitivo, la ponderación numérica conserva operandos y restricciones; el modelo obtiene 0,74 en GSM8K (wrapped) a rate=0.50 con el lector Phi-4-mini-instruct.
- Atención al cliente multilingüe: con contexto de hasta 2.048 tokens medidos en CPU, puede comprimir conversaciones e historiales en inglés, español, alemán, chino, árabe o hindi antes de pasarlos a un modelo de respuesta.
- Procesamiento en navegador o edge: las exportaciones ONNX y la compatibilidad con transformers.js permiten ejecutar la compresión en cliente sin GPU, útil para demos y aplicaciones web con privacidad de datos.
- Reducción de costes en pipelines de CI/CD de evaluación de LLM: al comprimir prompts de prueba de forma determinista y reproducible, se abaratan las ejecuciones de benchmarks con lectores pequeños como Phi-4-mini-instruct.
- Filtrado de documentación técnica y artículos científicos: entrenado con PubMedQA y CNN/DailyMail, puede recortar abstracts y noticias largas conservando cifras y unidades antes de resumirlos con otro modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con el lector congelado microsoft/Phi-4-mini-instruct (decodificación greedy), n=490 casos públicos más n=100 de Agent JSON:

| Metrica | Valor |
|---|---|
| Media 3-Public-EN con GSM8K (wrapped) @ rate=0.50 | 0,7090 |
| Media 4-Public-Suite con GSM8K (wrapped) @ rate=0.50 | 0,6608 |
| Media 5-Suite con GSM8K (wrapped) y Agent JSON @ rate=0.50 | 0,7287 |
| Media 4-Public-Suite con GSM8K (wrapped) @ rate=0.65 | 0,6922 |

Comparaciones declaradas en la model card:

| Sistema | Parametros | 4-Public Mean @ 0.50 | 4-Public Mean @ 0.65 |
|---|---|---|---|
| Tamarillo/prompt-compressor-small v2 | 141 M | 0,6608 | 0,6922 |
| Tamarillo/prompt-compressor-small v1 | 141 M | 0,5301 | 0,6458 |
| llmlingua-2-XLM-R-Large | ~560 M (4× mayor) | 0,5371 | no disponible |

Desglose por suite a rate=0.50: HotpotQA 0,5926; SQuAD-v2 0,7943; GSM8K (wrapped) 0,7400 (frente a 0,3500 de LLMLingua-2); XQuAD 0,5164 (frente a 0,4219). A rate=0.65: XQuAD 0,5836 y GSM8K (wrapped) 0,7500. Latencia declarada: 202,8 ms frente a 279,8 ms de llmlingua-2-mBERT (178 M) en CPU de 4 hilos en FP32 a 512 tokens (1,38× más rápido).

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en FP32 (140,6 M de parámetros), unos 0,3 GB en FP16 y menos de 0,2 GB en INT8; el tamaño del repositorio es de 3,4 GB por incluir múltiples exportaciones.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) ejecuta la inferencia con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer y en CPU: latencia medida de 202,8 ms a 512 tokens en CPU de 4 hilos en FP32; en ONNX/CPU se midió hasta 2.048 tokens.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime (FP32, FP16, Gather-INT8), transformers.js en navegador y el paquete auxiliar duoi-bt/tamarillo-guardrails (TamarilloPromptCompressor, instalable desde GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Throughput y latencia: solo se reporta la latencia de 202,8 ms a 512 tokens en CPU de 4 hilos; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (4-Public Mean @ 0.50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-small v2 | 141 M | 8.192 (entrenado hasta 3.584) | 0,6608 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| llmlingua-2-XLM-R-Large | ~560 M | no disponible | 0,5371 | no disponible en la informacion | no disponible en la informacion |
| llmlingua-2-mBERT | 178 M | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| Tamarillo/prompt-compressor-tiny-en | 32 M | no disponible | 3-Public-EN 0,7021 (no comparable directamente) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo extractivo: no puede reformular, resumir ni generar texto nuevo; solo elimina tokens del contexto original.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (verified: false) en el model-index.
- La evaluación se hizo con un único lector congelado (Phi-4-mini-instruct) y decodificación greedy; el rendimiento con otros lectores o con muestreo puede diferir.
- El entrenamiento llega a 3.584 tokens y las mediciones de latencia a 2.048; no hay evidencia publicada de calidad por encima de esos límites aunque la arquitectura admita 8.192.
- En HotpotQA (0,5926) y SQuAD-v2 (0,7943) el modelo queda cerca de la paridad con LLMLingua-2, sin ventaja clara; la mejora se concentra en GSM8K envuelto y XQuAD.
- Riesgo de eliminar información relevante en contextos con restricciones no numéricas o matices semánticos que la ponderación de pérdida no cubre; conviene validar la tasa de retención en el dominio propio.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento combina fuentes con licencias MIT y Apache-2.0; la model card afirma que es comercialmente limpio, extremo no verificado de forma independiente.
- No se han publicado análisis de sesgos por idioma ni evaluaciones de robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-small
- Backbone base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Paquete auxiliar (GitHub): https://github.com/duoi-bt/tamarillo-guardrails
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo hermano: Tamarillo/prompt-compressor-tiny-en (referenciado en la model card; URL no proporcionada en la informacion disponible)
