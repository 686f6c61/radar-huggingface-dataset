# NeuralNotwerk/d3-mini-Glint-d1q

## Resumen

d3-mini-Glint-d1q es una compilación cuantizada en enteros de 8 bits del modelo vllm-sr/d3-mini, preparada por NeuralNotwerk para su uso exclusivo dentro de Glint Decision Server (gds), un servidor ligero de código abierto escrito en Rust que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado dado. El modelo no es un generador de texto conversacional: es un modelo de decisión que devuelve respuestas estructuradas ante preguntas cerradas, y esta versión está re-encodificada al formato propietario `d1q` con pesos de 8 bits y activaciones de 8 bits (w8a8).

El repositorio incluye el fichero principal de 6,1 GB con 208 proyecciones lineales cuantizadas (atención, gated delta nets y feed-forward de 32 capas) y, como fichero separado, la torre de visión del modelo original en bfloat16 sin cuantizar (667 MB), necesaria solo para peticiones con imagen o vídeo. La cuantización se resolvió mediante GPTQ contra estadísticas de activación de 160 peticiones reales (486 preguntas, 329.989 tokens), con revisiones publicadas de fidelidad frente al modelo original en float32.

Su relevancia práctica radica en la portabilidad: los kernels enteros funcionan sobre hardware de matrices enteras de Intel, AMD y NVIDIA, o simplemente sobre CPU, con rendimientos que van de 60 tokens/s en un EPYC 7532 con 16 hilos a 8.751 tokens/s en una RTX 4090 con CUDA. La licencia Apache-2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base con capas de atención, gated delta nets y feed-forward en 32 capas; torre de visión con proyector para imagen y vídeo en fichero separado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | w8a8 (pesos y activaciones en enteros de 8 bits) en formato d1q; torre de visión en bfloat16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`d3-mini-w8a8.d1q.safetensors`, `d3-mini.vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base d3-mini (revisión `vllm-sr/d3-mini@df99bf4ca4418bc6908ee68e9b7479af1f3b8800`) combina capas de atención, gated delta nets y proyecciones feed-forward a lo largo de 32 capas. La torre de visión y su proyector se conservan del original en bfloat16 sin cuantizar. Las proyecciones de atención, gated delta nets y feed-forward de las 32 capas se re-encodificaron a enteros de 8 bits; embedding, matriz de códigos de respuesta, normas, convolución de las gated delta nets, puertas de decaimiento y escritura, productos de atención y la totalidad de la parte de visión permanecen en coma flotante. En total son 208 proyecciones lineales enteras.

Cada código entero se resolvió mediante GPTQ contra estadísticas de activación extraídas de 160 peticiones reales de decisión (486 preguntas, 329.989 tokens), sin redondeo directo de pesos. El modelo original se ejecutaba bajo transformers 5.17.0. Los vectores de referencia y las peticiones de calibración y evaluación no se han publicado (son privados).

## Capacidades

- Preguntas tipadas de decisión: `noul` (respuesta afirmativa/negativa con umbral en 0,5), `choice` (hasta 255 opciones) y `score` (puntuación de 2 a 10 niveles).
- Entrada multimodal: texto, imágenes y vídeo proporcionado como fotogramas, con la torre de visión activada opcionalmente mediante `--vision`.
- Respuestas estructuradas optimizadas para decisión, no para generación libre de texto.
- Ejecución sobre backends `cpu`, `sycl`, `hip`, `cuda` y `vulkan` mediante kernels propios.
- Servicio HTTP con endpoint `POST /v1/systemone`.
- Simulación entera exacta disponible para verificación (208 de 208 productos verificados respecto a la simulación en Python en una petición de referencia).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Moderación y filtrado de contenido: usar preguntas `noul` sobre un estado (texto del usuario, metadatos de sesión) para obtener una decisión afirmativa o negativa a más de 5.400 tokens/s en CUDA, lo que permite aplicar política a cada mensaje en tiempo real sin coste de tok/en sincronía generativa.
- Clasificación multicategoría en pipelines de datos: con `choice` de hasta 255 opciones se etiqueta un documento o registro según un catálogo cerrado; la fidelidad medida en held-out real (desviación media 0,0054 en CPU, 1,1 % de decisiones cambiadas) hace viable el despliegue con la tolerancia calibrada para builds d1 en float32.
- Puntuación de riesgo o calidad: `score` con 2 a 10 niveles permite asignar una gradación numérica a un estado (por ejemplo, prioridad de incidencia o calidad de una ficha) mediante una única inferencia de 60 tokens/s en CPU, sin necesidad de GPU.
- Análisis de imágenes en inspección o triaje: con el fichero de visión cargado se envían fotografías y se obtienen decisiones; 23 peticiones de prueba con imágenes arrojaron 1,9 % de decisiones cambiadas en CPU (117 respuestas) y entre 0 y 2 de 117 en tarjetas.
- Procesamiento de vídeo por fotogramas: la API acepta vídeo como secuencia de fotogramas; 3 peticiones de prueba (9 respuestas) no cambiaron ninguna decisión, lo que encaja en casos como detección de eventos simples en clips cortos.
- Despliegue en entornos sin GPU: un servidor CPU de 16 hilos en un EPYC 7532 sirve 60 tokens/s, suficiente para aplicaciones de enrutamiento o clasificación por lotes donde no se dispone de acelerador.
- Almacenamiento y transferencia reducidos: los pesos enteros de 6,1 GB sustituyen al original en float (no se indica el tamaño del original) y la torre de visión se carga solo si hay peticiones con imagen, ahorrando 667 MB de memoria activa en instalaciones solo de texto.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al original en float32 sobre 180 respuestas held-out (145 `noul`, 35 `choice`; 219.654 tokens) y sobre peticiones inventadas para `score`, `choice` con 11-23 opciones, imagen y vídeo.

| Ejecución | Respuestas | Diferencia media | Percentil 99 | Máxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, peticiones held-out | 180 | 0,0054 | 0,035 | 0,037 | 2 (1,1 %) |
| Arc Pro B70, SYCL, las mismas | 180 | 0,0060 | 0,032 | 0,077 | 0 (0,0 %) |
| Arc Pro B70, Vulkan, las mismas | 180 | 0,0055 | 0,037 | 0,067 | 1 (0,6 %) |
| Radeon R9700, HIP, las mismas | 180 | 0,0048 | 0,032 | 0,032 | 2 (1,1 %) |
| Radeon R9700, Vulkan, las mismas | 180 | 0,0044 | 0,035 | 0,040 | 0 (0,0 %) |
| RTX 4090, CUDA, las mismas | 180 | 0,0055 | 0,034 | 0,035 | 3 (1,7 %) |
| RTX 4090, Vulkan, las mismas | 180 | 0,0050 | 0,035 | 0,063 | 1 (0,6 %) |
| Simulación entera exacta, muestra | 131 | 0,0056 | 0,033 | 0,049 | 0 (0,0 %) |
| CPU, `score`, 40 peticiones inventadas | 120 | 0,0086 | 0,031 | 0,032 | 1 (0,8 %) |
| CPU, `choice` 11-23 opciones, 30 peticiones | 60 | 0,0095 | 0,042 | 0,042 | 1 (1,7 %) |
| CPU, 23 peticiones con imágenes | 117 | 0,0049 | 0,028 | 0,036 | 1 (0,9 %) |
| CPU, 3 peticiones con vídeo | 9 | 0,0037 | 0,016 | 0,016 | 0 (0,0 %) |
| Tarjetas (6 ejecuciones), `score`, 40 peticiones | 120 | 0,0070-0,0092 | 0,027-0,044 | 0,028-0,051 | 0-6 |
| Tarjetas (6 ejecuciones), `choice` 11-23 opciones | 60 | 0,0073-0,0100 | 0,032-0,060 | 0,032-0,060 | 0-2 |
| Tarjetas (6 ejecuciones), imágenes | 117 | 0,0042-0,0051 | 0,021-0,030 | 0,022-0,050 | 0-2 |
| Tarjetas (6 ejecuciones), vídeo | 9 | 0,0023-0,0035 | 0,009-0,015 | 0,009-0,015 | 0-0 |

Dos ejecuciones correctas del fichero (CPU y simulación) difieren en media 0,0062 (máximo 0,044, 131 respuestas) por diferencias de último bit en coma flotante que alteran los códigos de activación. En peticiones held-out reales la ejecución en CPU entra dentro de los límites que el autor aplica a builds d1 en float32 (media 0,01; 1,5 % de decisiones cambiadas) y todas las tarjetas dentro de los de float16 (media 0,012; 2 %). Las 40 peticiones inventadas de `score` cambiaron más de lo permitido en algunas tarjetas: hasta 6 de 120 niveles (5,0 %) en CUDA, por encima del 2 %.

El autor no ha medido la calidad de las respuestas del modelo original, solo la distancia del fichero cuantizado respecto a dichas respuestas.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: el fichero de pesos enteros ocupa 6,1 GB y la torre de visión 667 MB adicionales si se usan imágenes o vídeo; no se especifica VRAM mínima ni la del modelo original en coma flotante.
- GPU probadas: con backends propios `sycl` (Intel Arc Pro B70), `hip` (Radeon R9700), `cuda` (RTX 4090) y `vulkan` (las tres tarjetas).
- CPU: ejecución nativa en CPU; 60 tokens/s en 16 hilos de un AMD EPYC 7532 con carga concurrente.
- Rendimiento medido a una petición simultánea, en tokens/s: Arc Pro B70 SYCL 5.397; Arc Pro B70 Vulkan 2.856; Radeon R9700 HIP 7.178; Radeon R9700 Vulkan 2.805; RTX 4090 CUDA 8.751; RTX 4090 Vulkan 3.170.
- Latencia no publicada; solo se ofrecen tasas de tokens por segundo.
- Despliegue: exclusivamente dentro de Glint Decision Server (`gds`), compilado con `cargo build --release` y `make -C kernels/cpu`; los backends de dispositivo (`sycl`, `hip`, `cuda`, `vulkan`) se compilan desde `kernels/<nombre>/`. No es compatible con vLLM, llama.cpp, Ollama ni TGI. API: `POST /v1/systemone`.

## Comparativa con modelos similares

No se dispone de datos sobre el tamaño en parámetros, el contexto ni los benchmarks de tareas del modelo base, por lo que la única comparación factible se establece con el original del que deriva.

| Modelo | Cuantización | Licencia | Ejecución admitida | Fidelidad frente a float32 | Velocidad publicada |
|---|---|---|---|---|---|
| d3-mini-Glint-d1q (este) | w8a8 (d1q); visión en bfloat16 | Apache-2.0 | Glint Decision Server (CPU, SYCL, HIP, CUDA, Vulkan) | Media 0,0044-0,0060; 0-1,7 % de decisiones cambiadas en held-out | 60 tok/s en CPU; hasta 8.751 tok/s en RTX 4090 CUDA |
| vllm-sr/d3-mini | no disponible (ejecutado en float32 y float16 como referencia) | Apache-2.0 | Se ejecutó con transformers 5.17.0 | Referencia | no disponible |

No se han identificado en la información disponible modelos de decisión comparables con cuantización entera y servidor propio.

## Limitaciones y advertencias

- Solo funciona dentro de Glint Decision Server; no es cargable por transformers, vLLM ni otras herramientas estándar.
- El modelo devuelve decisiones, no texto; su uso fuera de `noul`, `choice` (hasta 255 opciones) y `score` (2 a 10 niveles) no está soportado.
- La calibración se realizó solo con peticiones de texto; las pruebas con imágenes y vídeo son de verificación trasera sobre imágenes sintéticas y una fotografía, y no se ha medido la calidad del modelo original, solo su distancia respecto al cuantizado.
- Las peticiones fuera del tráfico de referencia del autor no se han probado; la generalización a dominios ajenos no está validada.
- El fichero de referencia, las peticiones de calibración y evaluación son privados, por lo que no es posible reproducir las mediciones publicadas.
- Las peticiones `score` inventadas en CUDA exceden el límite de fidelidad declarado (hasta 5,0 % de niveles cambiados frente al 2 % admitido).
- Sin `--vision` el servidor rechaza cualquier petición con imágenes; si se usa el fichero completo se requieren 6,8 GB de almacenamiento.
- El proyecto no indica lengua de entrenamiento ni idiomas soportados; la mayor parte de las pruebas se hizo sobre tráfico propio no especificado.
- Sesgos conocidos, comportamiento de alucinación y límites de longitud de entrada no documentados; en tareas de decisión el riesgo relevante es la clasificación errónea, cuantificado en las tablas anteriores.
- Licencia Apache-2.0 con `LICENSE` y `NOTICE` heredados del original; sin restricciones adicionales para uso comercial indicadas en la información disponible.
- El autor no documenta latencia en cola ni comportamiento con peticiones concurrentes, solo tasas de tokens/s a una petición por vez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralNotwerk/d3-mini-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Fichero `RECIPE.md` y carpeta `release/` dentro del repositorio de Hugging Face (no se dispone de URL directa en la información).
