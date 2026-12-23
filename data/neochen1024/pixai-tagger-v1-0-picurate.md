# NeoChen1024/pixai-tagger-v1.0-picurate

## Resumen

`NeoChen1024/pixai-tagger-v1.0-picurate` es una compilación cuantizada en W8A8 INT8 del tagger de imágenes anime de PixAI Labs (`pixai-labs/pixai-tagger-v1.0`), empaquetada específicamente para el motor de inferencia nativo en CPU x86-64 `picurate-cpu`. No es un modelo generativo de lenguaje, sino un clasificador multietiqueta de imágenes orientado al etiquetado de estilo Danbooru: recibe una imagen y devuelve un conjunto de etiquetas (tags) con sus probabilidades.

El modelo base emplea una arquitectura ViTDet (Vision Transformer con detección de características) y cuenta con aproximadamente 491,8 millones de parámetros. Esta variante aplica una cuantización `w8a8_smooth_clip_gptq_fold` que combina SmoothQuant, plegado de normalizaciones previas, recorte de pesos y GPTQ sobre pesos INT8 por fila, con activaciones dinámicas asimétricas por token en uint8/int8. El resultado es un paquete de 604,8 MiB que mantiene una fidelidad prácticamente idéntica al modelo FP32 de referencia.

Su relevancia radica en que permite ejecutar un tagger de calidad de producción sin GPU y sin PyTorch, mediante un daemon HTTP o socket Unix y la CLI `picurate tag`, con un F1 de etiquetas de 0,9951 frente al FP32 en un conjunto de validación disjunto. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViTDet (Vision Transformer con deteccion de caracteristicas), adaptado a clasificacion multietiqueta |
| Parametros totales | 491.782.048 (~491,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | W8A8 INT8: pesos INT8 simetricos por fila, activaciones uint8/int8 dinamicas asimetricas por token (SmoothQuant + GPTQ + weight clipping + pre-norm folding); rama `fp32` como referencia |
| Idiomas soportados | No disponible (etiquetas Danbooru, predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 604,1 MiB) + `config.json` (739,1 KiB) |
| Tamano del repositorio | 2,6 GB (repo completo); rama `main` empaquetada: 604,8 MiB |
| Pipeline | image-classification |
| Libreria / motor | picurate-cpu (inferencia nativa x86-64, sin PyTorch) |
| Aceleracion CPU | AVX2, AVX-512, VNNI |
| Modelo base | pixai-labs/pixai-tagger-v1.0 (revision `9fe10addf9326e292da8a85a98ea74cd91b41771`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ViTDet, un Vision Transformer con mejoras de deteccion de características, reutilizado aquí como tagger multietiqueta sobre el vocabulario de etiquetas de Danbooru. El modelo base fue entrenado por PixAI Labs; esta compilación no reentrena el modelo, sino que cuantiza los pesos del upstream para inferencia en CPU.

La cuantizacion aplica el esquema `w8a8_smooth_clip_gptq_fold`: pesos INT8 simétricos por fila, activaciones uint8/int8 dinámicas asimétricas por token, 64 grupos con plegado de normalizaciones previas y 31 grupos de suavizado explícitos (SmoothQuant), más GPTQ con recorte de pesos. El proceso mejoró 306.542 de 315.392 filas (97,2 %). La calibración se realizó con semilla 42 sobre 128 imágenes de calibración y 32 de validación de una colección local. La verificación frente al FP32 empaquetado muestra una similitud coseno media de 0,999990 (mínima 0,999979) en 32 muestras de logits, y una paridad de etiquetas Danbooru en holdout disjunto con F1 de 0,9951, precisión 0,9961, recall 0,9941, 1518 verdaderos positivos, 6 falsos positivos y 9 falsos negativos.

## Capacidades

- Etiquetado multietiqueta de imágenes de estilo anime con vocabulario Danbooru.
- Clasificación de imágenes (pipeline `image-classification`) con salida de probabilidades por etiqueta.
- Inferencia nativa en CPU x86-64 sin dependencia de PyTorch, mediante `picurate-cpu`.
- Aprovechamiento de extensiones SIMD: AVX2, AVX-512 y VNNI.
- Servidor de inferencia HTTP y socket Unix (`picurate-cpu serve`).
- Ejecución offline: el motor lee directorios de modelo desde disco local.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión generalista, audio ni modo de pensamiento.

## Casos de uso

- Etiquetado masivo de datasets de ilustración anime: procesar directorios completos con `picurate tag run ./images --native-model-dir ...` para construir metadatos de búsqueda y entrenamiento sin GPU.
- Clasificación en servidores sin acelerador: desplegar el daemon HTTP en máquinas con CPU AVX2/AVX-512 y atender peticiones de etiquetado desde otros servicios.
- Moderación y filtrado de contenido: usar las probabilidades por etiqueta para detectar categorías sensibles en pipelines de subida de imágenes.
- Indexación y búsqueda semántica de galerías: generar etiquetas por imagen para habilitar búsqueda por tags en catálogos grandes.
- Automatización de metadatos en herramientas de gestión de arte: enriquecer bibliotecas locales con etiquetas consistentes y reproducibles.
- Validación de pipelines de cuantización: usar la rama `fp32` como referencia y comparar logits y etiquetas con la rama `main` para auditar el impacto de INT8.
- Servicio interno de bajo coste: ejecutar `picurate-cpu serve` en un contenedor CPU y consumir el endpoint HTTP o el socket Unix desde aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador de imágenes y no un modelo de lenguaje. Los únicos datos de rendimiento disponibles son los de paridad de cuantización frente al FP32:

| Metrica | Valor |
|---|---|
| Similitud coseno media (holdout_logits, 32 muestras) | 0,999990 |
| Similitud coseno minima | 0,999979 |
| Tag F1 en holdout disjunto | 0,9951 |
| Precision | 0,9961 |
| Recall | 0,9941 |
| TP / FP / FN | 1518 / 6 / 9 |
| Diferencia media absoluta de probabilidad | 0,000020 |
| Diferencia maxima absoluta de probabilidad | 0,056371 |
| Filas mejoradas por GPTQ + clipping | 306.542 / 315.392 (97,2 %) |

## Requisitos de hardware

- Inferencia en CPU x86-64 con AVX2, AVX-512 y VNNI; no requiere GPU.
- Huella en disco de la rama `main`: 604,8 MiB (`model.safetensors` 604,1 MiB + `config.json` 739,1 KiB); el repositorio completo ocupa 2,6 GB.
- VRAM estimada: no aplica (ejecución en CPU).
- GPU recomendadas: no aplica; el motor `picurate-cpu` es nativo de CPU.
- Opciones de despliegue: `picurate-cpu` desde `picurate-toolkit` (binarios precompilados o compilación desde fuente), con modo servidor (`picurate-cpu serve --host 127.0.0.1 --port 8787`) y CLI (`picurate tag run`).
- Descarga del modelo: `hf download NeoChen1024/pixai-tagger-v1.0-picurate --local-dir ./models/pixai-tagger-v1.0-picurate`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoChen1024/pixai-tagger-v1.0-picurate (este) | ~491,8 M (INT8 W8A8) | No aplica (vision) | F1 de etiquetas 0,9951 frente a FP32 | apache-2.0 | Hugging Face, motor picurate-cpu |
| pixai-labs/pixai-tagger-v1.0 (base) | ~491,8 M (FP32) | No aplica (vision) | Referencia FP32 | apache-2.0 | Hugging Face |
| Otros taggers Danbooru (p. ej. WD14) | No disponible en la informacion proporcionada | No aplica | No disponible | No disponible | No disponible |

La comparativa con alternativas de terceros no puede completarse con datos verificados en la informacion proporcionada; se indica "no disponible" para evitar cifras no contrastadas.

## Limitaciones y advertencias

- Modelo especializado en etiquetado Danbooru de imágenes anime; su dominio fuera de ese estilo no está documentado.
- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones.
- La cuantización introduce una diferencia máxima absoluta de probabilidad de 0,056371 en alguna etiqueta, aunque la media es de 0,000020; para casos sensibles conviene usar la rama `fp32`.
- La calibración se hizo con 128 imágenes y 32 de validación de una colección local; el comportamiento en distribuciones muy distintas no está verificado.
- Depende del motor `picurate-cpu` y de CPU x86-64 con AVX2/AVX-512/VNNI; no hay soporte documentado para ARM ni GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el modelo base pertenece a PixAI Labs.
- Riesgo de sesgos heredados del vocabulario Danbooru y de los datos de entrenamiento del modelo base; no se documentan análisis de sesgo.
- No se documentan idiomas soportados ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/NeoChen1024/pixai-tagger-v1.0-picurate
- Modelo base: https://huggingface.co/pixai-labs/pixai-tagger-v1.0
- Repositorio del motor: https://github.com/NeoChen1024/picurate-toolkit
- Releases del motor: https://github.com/NeoChen1024/picurate-toolkit/releases
