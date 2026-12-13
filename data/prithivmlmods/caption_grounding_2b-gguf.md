# prithivMLmods/caption_grounding_2B-GGUF

## Resumen

`caption_grounding_2B-GGUF` es la versión cuantizada en formato GGUF del modelo Ostris Caption Grounding 2B, desarrollado por Ostris AI y publicado originalmente el 9 de diciembre de 2026. Se trata de un modelo visión-lenguaje de aproximadamente 1.940 millones de parámetros, afinado a partir de Qwen/Qwen3.5-2B, cuyo propósito específico es el *grounding* de objetos: dado un par imagen-caption, localiza cada entidad tangible mencionada en el caption devolviendo cajas delimitadoras normalizadas en escala 0-1000. No es un modelo generativo de texto generalista, sino una herramienta de anotación automática de datasets.

El modelo opera sin system prompt ni traza de razonamiento: recibe una imagen redimensionada hasta 1024×1024 píxeles junto con un caption tokenizado por espacios con índices cero (`0:palabra1 1:palabra2 ...`) y emite líneas numéricas que mapean índices de inicio y fin de palabra a una o más cajas `[x1, y1, x2, y2]`. Ignora descriptores no visuales como estilo, estado de ánimo o iluminación. Su caso de uso principal es la generación de archivos sidecar `.boxes.txt` dentro de AI Toolkit, a un ritmo de 3-6 imágenes por segundo con 8,7 GB de VRAM en una RTX 5090 con batch de 16.

Esta ficha cubre la variante GGUF publicada por prithivMLmods, que incluye cuantizaciones desde BF16 (3,9 GB) hasta IQ4_XS (1,33 GB), además del proyector multimodal y un archivo de matriz de importancia (imatrix). La licencia Apache 2.0 y el tamaño reducido lo hacen adecuado para inferencia local en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (fine-tune de Qwen/Qwen3.5-2B) con proyector multimodal; soporte de Multi-Token Prediction (MTP) para decodificación especulativa |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0; proyector mmproj en bf16; archivo imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors bfloat16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer visión-lenguaje derivado de Qwen/Qwen3.5-2B mediante fine-tuning supervisado sobre tareas de *caption grounding*. La arquitectura combina un codificador visual con el decoder de lenguaje de Qwen3.5, conectados por un proyector multimodal (publicado como archivo `mmproj-bf16.gguf` de 671 MB). La entrada visual se redimensiona hasta un área máxima de 1024×1024 píxeles. El modelo no emplea system prompt ni genera trazas de razonamiento: su salida es estrictamente numérica (índices de palabra y coordenadas de cajas).

La variante GGUF incorpora Multi-Token Prediction (MTP), una extensión del formato que integra cabeceras de predicción múltiple de tokens directamente en los pesos. Esto permite decodificación especulativa sin necesidad de un modelo *draft* separado, acelerando la inferencia local. Las cuantizaciones de tipo IQ se generaron usando una matriz de importancia (imatrix) incluida en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Localización de objetos (*grounding*) a partir de un caption: devuelve cajas delimitadoras normalizadas 0-1000 para cada entidad mencionada.
- Detección de múltiples instancias: una misma palabra puede mapearse a varias cajas.
- Filtrado de descriptores no visuales: ignora estilo, estado de ánimo, iluminación y otras cualidades abstractas.
- Procesamiento de imagen hasta 1024×1024 píxeles de área.
- Entrada de caption tokenizado por espacios con índices cero.
- Salida numérica estructurada (índices de inicio/fin de palabra + coordenadas).
- Soporte de decodificación especulativa vía MTP en los archivos GGUF.
- Compatible con `llama.cpp`, `llama-cli`, `Transformers`, `SGLang` y Docker Model Runner.
- Capacidades multilingües: limitadas al inglés.
- No soporta tool calling ni razonamiento multi-paso de agentes; no es un modelo conversacional generalista.

## Casos de uso

- Anotación automática de datasets de imagen: generar archivos `.boxes.txt` sidecar junto a los `.txt` de captions en pipelines de AI Toolkit, a 3-6 imágenes/s con 8,7 GB de VRAM en RTX 5090 con batch 16.
- Construcción de datasets de detección de objetos: a partir de captions existentes, derivar cajas delimitadoras para entrenar detectores sin anotación manual.
- Preprocesado para fine-tuning de modelos de difusión: asociar regiones de la imagen a términos del caption para entrenamiento con control espacial.
- Auditoría de captions: verificar qué entidades de un caption son realmente localizables en la imagen y detectar descripciones alucinadas.
- Etiquetado de regiones para tareas de edición de imagen: obtener máscaras o cajas que delimiten el objeto referenciado por una palabra del caption.
- Procesamiento por lotes en local: al caber en GPUs de consumo con cuantización IQ4_XS (1,33 GB), permite anotar grandes volúmenes sin coste de API.
- Integración en pipelines de curación de datos multimodales: filtrar pares imagen-texto donde el grounding falla, como señal de baja calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son operativos: 3-6 imágenes por segundo con 8,7 GB de VRAM, batch de 16, en una RTX 5090, generando archivos `.boxes.txt`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB con batch 16 en RTX 5090 según el autor; para batch 1 y cuantización IQ4_XS (1,33 GB) se estima un uso notablemente inferior, aunque no se proporciona cifra exacta.
- GPU recomendadas: RTX 5090 (dato medido por el autor); cualquier GPU con al menos ~10 GB de VRAM para reproducir el throughput indicado.
- Cabe en GPU de consumo: sí, con cuantizaciones de 4 bits (1,24-1,36 GB) en GPUs con 6-8 GB de VRAM o más.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), `Transformers`, `SGLang`, Docker Model Runner.
- Latencia y throughput: 3-6 imágenes/s con batch 16 en RTX 5090 (dato del autor); sin datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| caption_grounding_2B-GGUF | ~1,94 B | no disponible | Caption grounding / detección | Apache 2.0 | GGUF |
| ostris/caption_grounding_2B (base) | ~1,94 B | no disponible | Caption grounding / detección | Apache 2.0 | safetensors bf16 |
| Qwen/Qwen3.5-2B (modelo origen) | ~2 B | no disponible | Lenguaje general / VLM | no disponible | safetensors |

No se dispone de información sobre otros modelos de grounding comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; captions en otros idiomas no están contemplados.
- No es un modelo conversacional: no acepta instrucciones en lenguaje natural ni genera texto libre.
- Requiere el formato exacto de caption tokenizado con índices cero; entradas mal formateadas producirán salidas incorrectas.
- Ignora deliberadamente descriptores no visuales (estilo, mood, iluminación), lo que puede ser una limitación si se necesitan ese tipo de anotaciones.
- Riesgo de alucinación de cajas para entidades no presentes o ambiguas en la imagen.
- Resolución de entrada limitada a 1024×1024 píxeles de área; objetos pequeños podrían no localizarse con precisión.
- No se han publicado benchmarks de precisión (mIoU, recall de cajas), por lo que la calidad del grounding no está cuantificada públicamente.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-2B del que deriva.
- El repositorio ocupa 22,2 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivo BF16: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.BF16.gguf
- Archivo IQ4_NL: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.IQ4_XS.gguf
- Archivo Q4_K_M: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.Q8_0.gguf
- Archivo imatrix: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.imatrix.gguf
- Proyector multimodal: https://huggingface.co/prithivMLmods/caption_grounding_2B-GGUF/blob/main/ostris-caption-grounding-2B.mmproj-bf16.gguf
