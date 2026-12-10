# prithivMLmods/caption_grounding_2B-GGUF

## Resumen

caption_grounding_2B-GGUF es la versión cuantizada en formato GGUF del modelo Ostris Caption Grounding 2B, publicado por prithivMLmods a partir del checkpoint original de Ostris AI (ostris/caption_grounding_2B). Se trata de un modelo visión-lenguaje especializado en *caption grounding*: dado un par imagen-caption, localiza cada objeto o entidad tangible mencionada en el texto y devuelve cajas delimitadoras normalizadas. No es un modelo conversacional generalista, sino una herramienta de anotación automática de datasets.

El modelo parte de Qwen/Qwen3.5-2B y se ha afinado para operar sin system prompt ni traza de razonamiento. Acepta imágenes redimensionadas hasta 1024×1024 píxeles junto con un caption tokenizado por espacios y con índices desde cero (`0:palabra1 1:palabra2 ...`), y emite líneas numéricas que asocian índices de palabra (inicio y fin inclusivos) con una o varias cajas `[x1, y1, x2, y2]` en escala 0-1000. Ignora descriptores no visuales como estilo, ambiente o iluminación.

Esta versión GGUF incorpora soporte de decodificación especulativa mediante Multi-Token Prediction (MTP) integrado en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. El paquete incluye cuantizaciones desde BF16 (3,9 GB) hasta Q4_0 (1,24 GB), además del fichero de proyección multimodal (mmproj) necesario para las capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3.5-2B (transformer multimodal con proyector de visión), con cabezas MTP para decodificación especulativa |
| Parametros totales | 1.942.653.248 (~1,94 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0, imatrix (matriz de importancia) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors BF16 en el modelo base; incluye mmproj-bf16 para visión |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal de aproximadamente 1,94 mil millones de parámetros. La tarea de *grounding* se aborda como una generación estructurada: la imagen se procesa mediante un proyector multimodal (fichero mmproj en la versión GGUF) y el caption indexado se introduce como texto, de modo que el modelo aprende a mapear índices de palabras a coordenadas de cajas delimitadoras normalizadas en escala 0-1000. El entrenamiento se realizó por fine-tuning del modelo base; la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable en esta versión GGUF es la integración de Multi-Token Prediction (MTP) con decodificación especulativa directamente en los pesos. A diferencia de la decodificación especulativa clásica, que requiere un modelo borrador independiente, las cabezas MTP predicen varios tokens futuros en una sola pasada, acelerando la inferencia local. Las cuantizaciones IQ se generaron usando una matriz de importancia (imatrix) para preservar la calidad con bajo *perplexity*. No se documentan detalles sobre RLHF, DPO u otras fases de alineación.

## Capacidades

- Localización de objetos y entidades mencionadas en un caption sobre una imagen, devolviendo cajas delimitadoras `[x1, y1, x2, y2]` normalizadas en escala 0-1000.
- Generación de cajas múltiples por cada fragmento de texto (una palabra o frase puede corresponder a varias regiones).
- Procesamiento de captions tokenizados por espacios con índices desde cero (`0:palabra1 1:palabra2 ...`).
- Filtrado implícito de descriptores no visuales (estilo, ambiente, iluminación) que no deben recibir caja.
- Operación sin system prompt ni traza de razonamiento (sin etiquetas think), lo que simplifica la integración en pipelines.
- Capacidades de visión mediante el fichero de proyección multimodal mmproj.
- Soporte de decodificación especulativa MTP para acelerar la inferencia local.
- Compatible con `Transformers`, `SGLang`, `llama.cpp`/`llama-cli` y Docker Model Runner.
- Idioma: únicamente inglés.

## Casos de uso

- Anotación automática de datasets de imagen-texto: el modelo genera ficheros `.boxes.txt` junto a los `.txt` de caption dentro de AI Toolkit, con un rendimiento reportado de 3-6 imágenes por segundo y 8,7 GB de VRAM con batch de 16 en una RTX 5090. Es su caso de uso principal y el que motivó su creación.
- Construcción de datasets de detección de objetos a partir de captions existentes: si ya se dispone de descripciones textuales, el modelo deriva las cajas sin necesidad de anotación manual, reduciendo costes de etiquetado.
- Enriquecimiento de datasets para entrenamiento de modelos de difusión o de visión: las cajas permiten asociar regiones concretas a términos del caption, habilitando tareas de *region-aware* training.
- Verificación de coherencia caption-imagen: el modelo puede señalar qué términos del caption no encuentran correspondencia visual, útil para filtrar pares ruidosos en datasets web.
- Preprocesado en pipelines de *retrieval* visual: las cajas generadas permiten indexar regiones de la imagen asociadas a entidades, mejorando búsquedas por objeto.
- Herramientas de accesibilidad: generación de descripciones con localización espacial de objetos para aplicaciones de lectura de imágenes.
- Prototipado local en estaciones de trabajo: con cuantizaciones de 1,24-1,46 GB y soporte llama.cpp, se puede ejecutar en portátiles con GPU modesta para pruebas de concepto de grounding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica operativa: 3-6 imágenes por segundo con 8,7 GB de VRAM, batch de 16 y una RTX 5090, dentro de AI Toolkit.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB con batch de 16 en la configuración reportada (RTX 5090). Con batch pequeño, las cuantizaciones de 1,24-1,46 GB permiten inferencia en GPUs de 4-6 GB, aunque el dato exacto no está publicado.
- GPU recomendadas: RTX 5090 (dato reportado), A100, H100 para despliegues de alto throughput; RTX 4090 y RTX 3090 para uso intensivo en local.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4 (1,24-1,36 GB) y Q5 (1,42-1,51 GB) son aptas para GPUs de consumo con 6-8 GB de VRAM, siempre sumando el fichero mmproj (671 MB en BF16).
- Opciones de despliegue: llama.cpp/llama-cli (formato GGUF nativo), Transformers con el checkpoint Safetensors del modelo base, SGLang, Docker Model Runner y text-generation-inference según los tags.
- Latencia y throughput: 3-6 imágenes por segundo con batch 16 en RTX 5090 según la model card; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| caption_grounding_2B-GGUF | ~1,94 B | no disponible | Caption grounding (cajas desde caption) | Apache 2.0 | GGUF, Safetensors |
| ostris/caption_grounding_2B (base) | ~1,94 B | no disponible | Caption grounding | Apache 2.0 | Safetensors BF16 |
| Qwen/Qwen3.5-2B (modelo origen) | ~2 B | no disponible | Visión-lenguaje general | no disponible en la información | Safetensors |

No se dispone de datos de benchmarks ni de modelos directamente comparables de la misma categoría (grounding a partir de caption) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; los captions en otros idiomas no están cubiertos.
- Es un modelo especializado: no es un asistente conversacional general ni un modelo de razonamiento; su salida está restringida al formato de índices y cajas.
- Requiere que el caption esté tokenizado por espacios y con índices desde cero; captions mal formateados producirán salidas incorrectas.
- Ignora deliberadamente descriptores no visuales (estilo, ambiente, iluminación), por lo que no debe usarse para localizar conceptos abstractos.
- Riesgo de alucinación de cajas: puede asignar coordenadas a términos sin correspondencia visual clara; se recomienda validación en producción.
- La resolución de entrada está limitada a 1024×1024 píxeles de área; objetos muy pequeños o imágenes de alta resolución sin redimensionar pueden degradar la precisión.
- No se documentan sesgos específicos ni evaluación de robustez; al derivar de Qwen3.5-2B puede heredar sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, no detalladas en la información disponible.
- El rendimiento reportado (3-6 imágenes/s) corresponde a una RTX 5090 con batch 16; en hardware inferior el throughput será menor.
- La model card está truncada en la información proporcionada; pueden existir ficheros o detalles adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Modelo origen de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-2B
- Fichero BF16: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.BF16.gguf
- Fichero IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.IQ4_NL.gguf
- Fichero Q4_K_M (recomendado): https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.Q4_K_M.gguf
- Fichero Q6_K (recomendado): https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.Q6_K.gguf
- Matriz de importancia: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.imatrix.gguf
- Proyección multimodal: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.mmproj-bf16.gguf
