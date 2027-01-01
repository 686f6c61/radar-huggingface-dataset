# zhegebuxing/ke-parser-v3-qwen35-0.8b

## Resumen

KE-Parser v3 (Qwen3.5-0.8B) es un modelo de 0.8B parámetros ajustado por el usuario zhegebuxing a partir de `Qwen/Qwen3.5-0.8B` para la extracción estructurada de exámenes y materiales de estudio en chino. Recibe el texto plano generado por un pipeline de layout RapidOCR + XY-Cut++ y devuelve un array JSON estrictamente válido con preguntas, etiquetas de siete tipos, opciones, subpreguntas, respuestas y explicaciones; para documentos que no son exámenes (capítulos de libro, apuntes, guiones de laboratorio, temarios, ficheros README, hojas de respuestas en blanco) devuelve exactamente `[]`.

El modelo se entrenó en tres etapas: SFT de parámetros completos (v2), SFT incremental con aumento de posiciones de respuesta (v2.1, etapa 3a) y 80 pasos de RLVR/GRPO con recompensa verificable por reglas (v3, etapa 3b). Es relevante ahora porque demuestra que un parser de texto de 0.8B, combinado con un front-end OCR que conserva el orden de lectura, supera al enfoque de usar un modelo visión-lenguaje del mismo tamaño para esta tarea, con F1 del 98.4 % y JSON estricto del 97.0 % sobre 100 exámenes OCR reales (808 preguntas), y con un 0.0 % de falsos positivos en 100 negativos duros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 0.8B (según nombre del modelo y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Modelo de texto derivado por fine-tuning de `Qwen/Qwen3.5-0.8B` (Apache-2.0). La model card no detalla la arquitectura interna del backbone ni el número de tokens de entrenamiento; sí documenta el pipeline de tres etapas: SFT de parámetros completos (v2), SFT incremental con aumento de posiciones de respuesta (v2.1, etapa 3a) y RLVR/GRPO de 80 pasos con una recompensa multobjetivo definida por reglas verificables (`reward_v3.py`, etapa 3b). El objetivo de la recompensa incluye validez estricta del JSON, fidelidad estructural y acierto en la respuesta.

La innovación destacable es el diseño del contrato de salida: el modelo no hace OCR ni visión, sino que consume el texto ya ordenado por RapidOCR + XY-Cut++ y emite JSON determinista validado contra un esquema. La etapa 3a añadió modos de posición de respuesta; la generalización al modo no visto `prefix_bracket` pasó del 20.7 % (v2) al 81.9 % (v3) sin solapamiento literal entre los marcadores de aumento y la plantilla `【A】` del conjunto de test. En 100 negativos duros, el modelo mantuvo un 0.0 % de tasa de falsos positivos (la línea base de reglas `rules_v2` daba 15.0 %).

## Capacidades

- Generación de texto y extracción estructurada con salida JSON estricta (array de preguntas).
- Clasificación de preguntas en siete tipos, con opciones, subpreguntas, respuestas y explicaciones.
- Detección de documentos que no son exámenes y respuesta exacta `[]` (rechazo de negativos duros).
- Razonamiento en modo conversacional/text-generation; etiquetas think mencionadas en la documentación del modelo base, no verificadas en esta ficha.
- Manejo de distintas posiciones de respuesta en el texto OCR, incluido el modo `prefix_bracket`.
- Capacidades multilingües limitadas a chino e inglés (el dominio de la tarea es chino).
- No dispone de visión, audio ni tool calling documentados; el pipeline recomendado es OCR externo + parser de texto.

## Casos de uso

- Digitalización masiva de exámenes en chino: pasar el texto de RapidOCR + XY-Cut++ por el modelo para obtener un JSON con preguntas, opciones y respuestas; encaja porque el modelo está entrenado específicamente sobre esa distribución (test_real_ocr, F1 98.4 %).
- Banco de preguntas para plataformas de e-learning: ingesta de PDFs de exámenes de años anteriores y volcado a base de datos con esquema fijo; la tasa de JSON estricto del 97.0 % reduce el trabajo de reparación posterior.
- Corrección automática y generación de explicaciones: el modelo devuelve la respuesta correcta y explicación por pregunta, aprovechable para feedback personalizado en tutores.
- Filtrado de documentos no-examen en pipelines de ingesta: el rechazo con `[]` y 0.0 % de FPR evita contaminar el corpus con capítulos de libro, apuntes o hojas en blanco.
- Preparación de material para el examen 408 (informática) y otras oposiciones: el tag `408` y la etiqueta `education` indican uso previsto en temarios técnicos chinos.
- Despliegue local en portátil u ordenador de oficina: con GGUF Q8_0 (774.24 MB) y 1,583 MB de VRAM pico en una RTX 4060 Laptop de 8 GB, sirve para herramientas de escritorio de escaneo y estudio sin GPU dedicada de datacenter.
- Integración en CI/CD de pipelines documentales: el formato GGUF permite usar llama.cpp u Ollama como paso de validación de esquema antes de publicar contenidos.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado v3 | Contexto |
|---|---|---|
| F1 de extracción estructural (real OCR) | 98.4 % | 100 pruebas reales, 808 preguntas; Recall 97.3 %, Precision 99.6 % |
| Acierto de respuesta (real OCR) | 96.5 % | +3.34 pp sobre v2 (93.2 %) |
| JSON estricto / tolerante (real OCR) | 97.0 % / 98.0 % | 3 fallos estrictos de 100 documentos, 1 reparable |
| Acierto de respuesta en test_unseen | 91.2 % | +18.64 pp sobre v2 (72.6 %), +1.35 pp sobre v2.1 (89.9 %) |
| Modo `prefix_bracket` no visto | 81.9 % | v2 20.7 % → v2.1 77.2 % → v3 81.9 % |
| Rechazo de negativos duros | 0.0 % FPR | 100 negativos; `rules_v2` 15.0 % |
| Despliegue local Q8_0 (RTX 4060 Laptop 8 GB) | VRAM pico 1,583 MB; tg512 230.9 tok/s; pp2048 17,478.3 tok/s | GGUF Q8_0 (774.24 MB) |

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1.6 GB en pico con GGUF Q8_0 (según la model card, 1,583 MB en una RTX 4060 Laptop de 8 GB); Q4_K_M ocupa ~264 MB menos en disco/VRAM.
- GPU recomendadas: RTX 4060 Laptop 8 GB (medida publicada); cualquier GPU con ≥2 GB de VRAM para Q8_0; bf16 requiere ~1.6-2 GB adicionales por pesos y activaciones no detalladas.
- Consumer GPU: sí, cabe en tarjetas de gama media y en portátiles con 8 GB o menos.
- Despliegue: llama.cpp, Ollama, GGUF, Hugging Face `transformers`; vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: con Q8_0 en RTX 4060 Laptop, 230.9 tok/s en generación (tg512) y 17,478.3 tok/s en prefill (pp2048).
- Recomendación del autor: usar Q8_0 GGUF porque el Q4_K_M muestra degradación medible en muestras límite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KE-Parser v3 (Qwen3.5-0.8B) | 0.8B | no disponible | F1 98.4 %, JSON estricto 97.0 % en real OCR | Apache-2.0 | Hugging Face y ModelScope |
| KE-Parser v2.1 (Qwen3.5-0.8B) | 0.8B | no disponible | test_unseen 89.9 % (v3 91.2 %) | Apache-2.0 | no confirmada en la ficha |
| KE-Parser v2 (Qwen3.5-0.8B) | 0.8B | no disponible | test_unseen 72.6 %, `prefix_bracket` 20.7 % | Apache-2.0 | no confirmada en la ficha |
| Línea base de reglas `rules_v2` | no aplica | no aplica | 15.0 % FPR en negativos duros | no disponible | no disponible |

No hay comparativas publicadas frente a modelos de visión-lenguaje de 0.8B con cifras en esta ficha; la model card solo menciona una ablación visión end-to-end frente a la ruta OCR + parser de texto sin tabular resultados aquí.

## Limitaciones y advertencias

- Dominio restringido: el modelo está entrenado para exámenes en chino; su uso fuera de ese dominio (preguntas genéricas, documentos fiscales, textos en inglés) no está evaluado.
- Idiomas: solo zh y en; para contenido en castellano no hay evidencias de rendimiento.
- Riesgo de alucinación: la model card declara 0.0 % de alucinación en `test_real_ocr` y 0.0 % FPR en negativos duros, pero son mediciones sobre 100 documentos; no hay garantía fuera de esa distribución.
- JSON no siempre estricto: 3 de 100 documentos fallan el JSON estricto (1 reparable con parser tolerante); en producción conviene un paso de validación de esquema.
- Dependencia del front-end OCR: el resultado depende de la calidad del texto y del orden de lectura que produzca RapidOCR + XY-Cut++.
- Licencia Apache-2.0: permite uso comercial con atribución; revisar las condiciones de la licencia del modelo base `Qwen/Qwen3.5-0.8B`.
- Cuantización: el Q4_K_M muestra degradación medible en muestras límite frente a Q8_0.
- Tamaño del repo: 3.1 GB, más de lo habitual para 0.8B por los múltiples formatos incluidos.
- No hay datos sobre longitudes de contexto ni comportamiento con documentos muy extensos.

## Enlaces

- Hugging Face: https://huggingface.co/zhegebuxing/ke-parser-v3-qwen35-0.8b
- Mirror en ModelScope: https://www.modelscope.cn/models/yaoxuexia/ke-parser-v3-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
