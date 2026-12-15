# Subject-Emu-5259/NeuralAI-Nae1

## Resumen

NeuralAI Nae1 (también referido como Nae 1 Flash) es un modelo de lenguaje causal de tipo decoder, con arquitectura estilo Llama y aproximadamente 100,1 millones de parámetros, desarrollado internamente por NeuralAI Inc. y publicado en Hugging Face bajo el identificador `Subject-Emu-5259/NeuralAI-Nae1`. El modelo se entrenó desde cero sobre FineWeb (pretraining v3, paso 100.000) y posteriormente recibió ajuste supervisado (SFT) mediante LoRA de rango 32 sobre atención y MLP, con adaptadores fusionados en un checkpoint estándar. La versión actual en servicio es SFT v19 (paso 4600), publicada el 7 de diciembre de 2026.

El modelo está orientado a generación de texto conversacional, uso de herramientas (`search`, `fetch`, `read_file`) y despliegue local en entornos con recursos muy limitados, gracias a su tamaño reducido y a la disponibilidad de pesos en safetensors (bf16) y GGUF para llama.cpp. Su relevancia radica en ser un modelo pequeño entrenado íntegramente por el autor (sin destilación ni fine-tune de bases ajenas) con un conjunto de evaluaciones internas documentadas en el repositorio (`evals/`), lo que permite auditar su comportamiento real, incluidas sus regresiones conocidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo Llama |
| Parámetros totales | ~100,1 M (100M según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos bf16 y GGUF; no se detallan variantes concretas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, `sft_v19_lora_step4600_bf16/` y raíz del repo), GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Llama con 100,1 millones de parámetros. El pretraining se realizó de extremo a extremo sobre FineWeb (pretrain v3, hasta el paso 100.000), sin destilación ni inicialización desde bases de terceros. Sobre esa base se aplicó un ajuste supervisado con LoRA de rango 32 en las capas de atención y MLP, manteniendo congelados los pesos base; los adaptadores se fusionaron después en un checkpoint estándar. El entrenamiento de LoRA se ejecutó en una GPU Kaggle T4, con LR pico de 1e-4 con decaimiento coseno y 4.600 pasos (pérdida final de SFT: 1,3019).

El conjunto de datos de SFT v19 contiene 18.400 filas: 12.000 filas de replay del mix de v17 (una época), 4.800 filas de rol de sistema (2.400 únicas, dos épocas) y 1.600 filas de parche v19 (800 únicas, dos épocas, 200 por cada categoría: `name_override`, `conditional`, `interest` y `computed_date`). Todas las respuestas verificables están comprobadas automáticamente. La versión v19 es un parche dirigido al seguimiento de instrucciones de sistema (nombre, condicionales, intereses y fechas calculadas) respecto al checkpoint v17-final-merged.

## Capacidades

- Generación de texto conversacional en inglés: saludos, identidad y charla trivial.
- Seguimiento de instrucciones de rol de sistema (nombre, condicionales, intereses, fechas calculadas): puerta de sistema 6/6 en la evaluación interna.
- Uso de herramientas (tool use) con las funciones `search`, `fetch` y `read_file`: 40/40 llamadas correctas en la puerta Golden-40.
- Respuestas fundamentadas en resultados de herramientas: 31/40 en la evaluación Golden-40.
- Razonamiento de varios pasos limitado (evaluación "second thought": 4/6).
- Conciencia situacional básica (evaluación "awareness": 7/8).
- Guardarraíles de seguridad (evaluación "guardrail": 6/6).
- Memoria conversacional acotada (evaluación "memory12": 8/12).
- Herramientas en vivo (evaluación "livetools": 3/6).
- No se documentan capacidades de visión, audio, código avanzado ni matemáticas complejas.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar charla multi-turno y saludos con un coste computacional mínimo, adecuado para ejecutarse en portátiles o dispositivos sin GPU dedicada mediante llama.cpp u Ollama.
- Agente de búsqueda y lectura de documentos: gracias al soporte de tool calling con `search`, `fetch` y `read_file`, puede integrarse en pipelines que consulten fuentes externas y resuman resultados, siempre que se acepte la tasa de respuestas fundamentadas del 77,5 % (31/40).
- Chatbot con personalización por rol de sistema: la puerta de sistema 6/6 permite configurar nombre, condicionales e intereses del asistente en despliegues donde se requiera una identidad controlada.
- Prototipado rápido de aplicaciones de IA generativa: su tamaño de 100 M de parámetros y su licencia Apache 2.0 lo hacen adecuado para pruebas de concepto y entornos de desarrollo sin costes de licencia.
- Evaluación de técnicas de SFT y LoRA: el repositorio incluye informes de evaluación (`evals/`) y recetas reproducibles (LoRA rango 32, LR 1e-4 coseno, 4.600 pasos), útil como referencia educativa o de investigación.
- Despliegue en entornos con restricciones de memoria: los pesos en GGUF permiten inferencia en CPU, y el checkpoint bf16 puede cargarse en GPUs de gama baja para servir la API compatible con OpenAI que ofrece NeuralAI.
- Filtrado y clasificación de texto corto en inglés: puede emplearse como modelo base para tareas de etiquetado o generación de respuestas breves donde no se requiera razonamiento profundo.

## Benchmarks y rendimiento

| Evaluación | Resultado | Umbral / referencia |
|---|---|---|
| Golden-40 tool-use gate | 35,5/40 (88,8 %) | Umbral 36,0 (no superado) |
| Llamadas a herramientas (Golden-40) | 40/40 | — |
| Respuestas fundamentadas (Golden-40) | 31/40 | — |
| Fluency guardrail (PPL, 50 documentos) | 50,68 | Umbral ≤52 (superado); v17: 50,49 |
| System-role gate | 6/6 | — |
| Regression 24 | 7/24 | Umbral ≥2/24 (superado) |
| Live datetime | 3/4 | Falla el cálculo de "mañana" |
| Second thought | 4/6 | — |
| Awareness | 7/8 | — |
| Guardrail | 6/6 | — |
| Memory12 | 8/12 | — |
| Livetools | 3/6 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de evaluaciones internas del autor documentadas en el directorio `evals/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~100 M de parámetros en bf16 los pesos ocupan aproximadamente 200 MB, y en cuantizaciones GGUF de 4 bits rondarían decenas de MB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el entrenamiento de LoRA se realizó en una Kaggle T4, lo que sugiere que la inferencia cabe en GPUs de gama baja.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU consumer moderna (el tamaño del repositorio, 5,7 GB, incluye múltiples artefactos y no refleja el tamaño de un único checkpoint).
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp` y formato GGUF), endpoints compatibles con OpenAI (`endpoints_compatible`), y la API propia de NeuralAI.
- Latencia y throughput: no disponibles para este modelo; la model card menciona 6,77 tokens/s para Nae 3 Lite en CPU, pero no para Nae1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuralAI Nae1 | ~100,1 M | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Entrenado desde cero sobre FineWeb; tool use y rol de sistema |
| Nae 3 Mini (mismo autor) | No disponible (1,67 GB de artefacto) | No disponible | No disponible | Solo local en NeuralAI Workspace | Build más pequeño de la línea Nae 3 |
| Nae 3 Pro (mismo autor) | 4 B | No disponible | No disponible | API en GPU (planes Pro y Scale) | Agente de desarrollo para código |
| Nae 2 Vision (mismo autor) | 4,44 B | No disponible | No disponible | API y Workspace (planes Pro y Scale) | Modelo visión-lenguaje |

No se dispone de datos de benchmarks comparativos con modelos de terceros de tamaño similar (por ejemplo, modelos de ~100 M de parámetros de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no supera su propia puerta de calidad Golden-40: 35,5/40 frente al umbral de 36,0. La recomendación del gate fue NO-SHIP y el autor lo publicó igualmente para corregir el rol de sistema.
- Regresión conocida: el cálculo de "mañana" en fechas en vivo es incorrecto en el modelo bruto; en producción se cubre con una capa determinista de fechas.
- Tasa de respuestas fundamentadas del 77,5 % (31/40) en tool use: riesgo de respuestas no respaldadas por los resultados de las herramientas.
- Evaluación de memoria conversacional limitada (8/12) y de herramientas en vivo baja (3/6).
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 100 M de parámetros entrenado sobre FineWeb sin RLHF documentado.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre FineWeb, cabe esperar los sesgos típicos de corpus web en inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio ocupa 5,7 GB, muy por encima de lo esperable para un checkpoint de 100 M; conviene revisar qué artefactos adicionales contiene antes de descargarlo.
- La model card incluye información comercial (planes, precios y estado de la empresa) que no constituye documentación técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1
- Sitio de la empresa: https://www.neuralaicompany.net
- Servicios y planes: https://www.neuralaicompany.net/services/
- Código: https://github.com/Subject-Emu-5259/NeuralAI
- Servicio de inferencia: https://github.com/Subject-Emu-5259/nae1-inference
