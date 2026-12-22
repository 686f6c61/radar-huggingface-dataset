# Subject-Emu-5259/NeuralAI-Nae1

## Resumen

NeuralAI Nae1 es un modelo de lenguaje causal de tipo Llama, con 100,1 millones de parámetros, entrenado desde cero por NeuralAI (laboratorio independiente) sobre FineWeb y publicado con pesos abiertos bajo licencia Apache 2.0. La versión actual en el repositorio corresponde al checkpoint SFT v19 (paso 4600), un ajuste por LoRA de rango 32 sobre atención y MLP, con los pesos base congelados y los adaptadores fusionados en un checkpoint estándar.

El modelo está orientado a conversación y uso de herramientas (`search`, `fetch`, `read_file`) en entornos locales, con soporte para llama.cpp y GGUF además de safetensors. Su relevancia radica en ser un modelo pequeño entrenado íntegramente in-house (sin destilación ni fine-tune de bases ajenas) y en publicar métricas de evaluación verificables en el repositorio, incluidas las que no superan el umbral interno de calidad.

La model card documenta explícitamente que el checkpoint v19 no alcanzó el umbral de la puerta Golden-40 (35,5/40 frente a 36,0) y que se publicó igualmente para corregir el comportamiento de rol de sistema, lo que conviene tener en cuenta antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (causal LM) |
| Parámetros totales | 100,1 M |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (soporte llama.cpp); pesos en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder causal de arquitectura estilo Llama con 100,1 M de parámetros, preentrenado de extremo a extremo sobre FineWeb (pretrain v3, paso 100.000) sin destilación ni fine-tune de bases de terceros. Sobre esa base se aplicó un ajuste supervisado (SFT) mediante LoRA de rango 32 en atención y MLP con los pesos base congelados, fusionando después los adaptadores en un checkpoint estándar. El entrenamiento se realizó en una GPU Kaggle T4 con LR pico de 1e-4 (coseno) durante 4.600 pasos, con una pérdida final de SFT de 1,3019.

El conjunto de datos de SFT v19 consta de 18.400 filas: 12.000 filas de replay del mix v17 (una época), 4.800 filas de rol de sistema (2.400 únicas, dos épocas) y 1.600 filas de parche v19 (800 únicas, dos épocas, repartidas en 200 por cada categoría: `name_override`, `conditional`, `interest` y `computed_date`). Todas las respuestas verificables están comprobadas automáticamente. La model card no menciona RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés (saludos, identidad, small talk).
- Seguimiento de instrucciones de rol de sistema: nombre, condicionales, intereses y fechas calculadas.
- Uso de herramientas (tool calling) con las funciones `search`, `fetch` y `read_file`.
- Razonamiento de varios pasos limitado, con métricas propias de "second thought" (4/6) y "awareness" (7/8).
- Memoria conversacional evaluada en un conjunto de 12 casos (8/12).
- Integración con llama.cpp mediante pesos GGUF para inferencia local.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés con seguimiento de rol de sistema, adecuado para aplicaciones de escritorio o entornos sin conexión gracias a sus pesos GGUF y su tamaño de 100 M de parámetros.
- Agente de búsqueda y lectura de documentos: las herramientas `search`, `fetch` y `read_file` permiten construir flujos de recuperación de información en los que el modelo decide qué recurso consultar y resume el resultado.
- Automatización de tareas con fechas calculadas: el parche `computed_date` y la capa determinista de fechas que NeuralAI aplica en producción permiten usar el modelo en asistentes que manejan calendarios o recordatorios, siempre que la fecha se resuelva en la capa externa.
- Prototipado de pipelines de tool calling: con 40/40 llamadas correctas en la puerta Golden-40, el modelo sirve para validar esquemas de funciones y flujos de agente antes de escalar a modelos mayores.
- Inferencia en hardware muy limitado: al tratarse de un modelo de 100 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja con llama.cpp, útil para demos, educación o pruebas de integración continua.
- Evaluación de técnicas de SFT y LoRA: el repositorio incluye informes de evaluación en `evals/`, lo que lo convierte en un caso de estudio reproducible para investigar ajuste fino de modelos pequeños con verificación automática de respuestas.

## Benchmarks y rendimiento

| Métrica | Resultado | Umbral / referencia |
|---|---|---|
| Golden-40 tool-use gate | 35,5/40 (88,8 %) | Umbral 36,0 — no superado |
| Llamadas a herramienta correctas | 40/40 | — |
| Respuestas fundamentadas | 31/40 | — |
| Fluency guardrail (PPL, 50 documentos) | 50,68 | Umbral ≤ 52 (v17: 50,49) |
| Conversation: system-role gate | 6/6 | — |
| Conversation: regression | 7/24 | — |
| Conversation: live datetime | 3/4 | — |
| Second thought | 4/6 | — |
| Awareness | 7/8 | — |
| Guardrail | 6/6 | — |
| Memory12 | 8/12 | — |
| Livetools | 3/6 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información disponible. La model card menciona un HumanEval de 15/20 en el subconjunto first-20 para Nae 3 Pro, no para Nae1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 100,1 M de parámetros en bf16 el peso ronda los 200 MB, y en cuantizaciones GGUF de 4 bits sería considerablemente menor.
- GPU recomendadas: el entrenamiento se realizó en una Kaggle T4; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño (100 M de parámetros); no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (pesos GGUF), carga directa de safetensors, y servicio de inferencia propio en https://github.com/Subject-Emu-5259/nae1-inference. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles para Nae1. La model card cita 6,77 tokens/segundo para Nae 3 Lite en hosting CPU, que es otro modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a otros modelos de 100 M de parámetros en la información proporcionada. La model card incluye una comparativa interna de la lineup de NeuralAI, no frente a terceros:

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nae 1 Flash (Nae1) | Causal LM de texto | 100,1 M | Apache 2.0 | Pesos abiertos en Hugging Face; API y Workspace |
| Nae 2 Vision | Vision-language | 4,44 B | No disponible | API y Workspace (planes Pro y Scale) |
| Nae 3 Pro | Agente de desarrollo | 4 B | No disponible | API en GPU (planes Pro y Scale) |
| Nae 3 Lite | Agente de desarrollo ligero | No disponible | No disponible | Cloud en CPU, plan Free (50 turnos/día) |
| Nae 3 Mini | Build más pequeño de Nae 3 | No disponible (1,67 GB) | No disponible | Solo local en Workspace |

## Limitaciones y advertencias

- El checkpoint v19 no supera la puerta Golden-40 (35,5/40 frente a 36,0); la recomendación interna fue NO-SHIP y se publicó igualmente para corregir el rol de sistema.
- Regresión conocida: el modelo calcula mal la fecha de "mañana" en la prueba de fecha en vivo; en producción se cubre con una capa determinista de fechas.
- La métrica de regresión conversacional es baja (7/24), lo que indica fragilidad en conversaciones fuera del conjunto de entrenamiento.
- Riesgo de alucinación: solo 31 de 40 respuestas de la puerta Golden-40 están fundamentadas, pese a que las llamadas a herramienta son correctas en 40/40.
- Idioma: únicamente inglés; no hay soporte multilingüe documentado.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte asociados al modelo.
- Es un modelo de 100 M de parámetros con capacidad de razonamiento limitada; las métricas de "second thought" (4/6) y "livetools" (3/6) sugieren que no es adecuado para tareas complejas de varios pasos sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1
- Sitio oficial de NeuralAI: https://www.neuralaicompany.net
- Comparativa de modelos: https://www.neuralaicompany.net/compare/
- Servicios y planes: https://www.neuralaicompany.net/services/
- Código: https://github.com/Subject-Emu-5259/NeuralAI
- Servicio de inferencia: https://github.com/Subject-Emu-5259/nae1-inference
