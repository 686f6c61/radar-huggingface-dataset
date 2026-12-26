# sensenova/SenseNova-Decision-4B-GGUF

## Resumen

SenseNova-Decision-4B-GGUF es la distribucion en formato GGUF de SenseNova-Decision-4B, un modelo multimodal ligero de 4B parametros desarrollado por SenseNova (SenseTime) que unifica prediccion estructurada, grounding espacial y grounding temporal. Acepta texto, imagenes y video, y produce decisiones tipadas en JSON en lugar de texto libre: probabilidades por opcion, probabilidad de verdad de una afirmacion, puntuaciones esperadas, cajas delimitadoras normalizadas o marcas temporales de inicio y fin de evento.

El paquete GGUF incluye en un unico archivo de aproximadamente 9,11 GB el backbone de lenguaje, el codificador de vision y las cabezas de decision, con tensores en BF16, FP16 y FP32. El modelo soporta una ventana de contexto de hasta 256K tokens y esta orientado a tareas de clasificacion, grounding y comprension de video con salida verificable, lo que lo hace adecuado para pipelines de evaluacion automatizada y sistemas de decision.

Es relevante ahora porque se publico el 23 de diciembre de 2026 junto con el modelo base en safetensors y, al dia siguiente, con variantes cuantizadas Q8_0 (4,502 GB) y Q4_K_M (2,763 GB). La model card reporta puntuaciones del Decision Index de 79,02 en Vision Public (primer puesto entre modelos de escala 4B) y 75,80 en Text Public.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone de lenguaje (tag `qwen3_5`), codificador de vision y cabezas de decision |
| Parametros totales | 4.547.151.364 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF sin cuantizar (BF16/FP16/FP32, ~9,11 GB), Q8_0 (4,502 GB), Q4_K_M (2,763 GB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`model.gguf`), proyector de vision separado `mmproj-SenseNova-Decision-4B-F16.gguf` (0,672 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje de la familia Qwen (etiquetado como `qwen3_5` en los tags), un codificador de vision y un conjunto de cabezas de decision especializadas. La entrada es un contexto, una o varias preguntas y respuestas candidatas, opcionalmente acompanadas de imagenes o de un unico video. La salida es un objeto JSON con resultados indexados por identificador de pregunta bajo la clave `answers`, donde cada resultado contiene probabilidades por opcion, probabilidad de que una afirmacion sea verdadera, puntuacion esperada, una caja delimitadora normalizada o tiempos de inicio y fin de evento.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el archivo GGUF contiene tensores en BF16, FP16 y FP32, y que el proyector de vision se distribuye como archivo separado en F16, que debe pasarse al CLI incluso en peticiones solo de texto. El runtime aplica por defecto la ventana de 256K tokens y permite reducirla mediante la variable de entorno `SENSENOVA_DECISION_MAX_CTX`.

## Capacidades

- Prediccion estructurada con decisiones tipadas: probabilidades por opcion, probabilidad de verdad de afirmaciones y puntuacion esperada en JSON.
- Grounding espacial en imagenes: cajas delimitadoras normalizadas.
- Grounding temporal en video: marcas de inicio y fin de evento.
- Comprension de imagen y video, con soporte de text-to-image y video-question-answering segun los tags del repositorio.
- Clasificacion de texto e imagen (`text-classification` como pipeline principal, `image-classification` como tag).
- Modo de vision compartido entre tareas mediante el proyector F16 externo.
- Multilingue en chino e ingles.
- No se indica soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Moderacion y clasificacion de contenido: el modelo recibe texto o imagenes con opciones candidatas y devuelve probabilidades por opcion, lo que permite fijar umbrales de decision sin parsear texto generado.
- Deteccion de phishing en correo: la model card incluye un ejemplo de clasificacion de correo en el que `answers.category.choice` debe ser `"phishing"`; sirve como filtro previo en pasarelas de correo.
- Grounding espacial para inspeccion visual: devuelve cajas delimitadoras normalizadas, util en localizacion de objetos o defectos en imagenes industriales.
- Analisis de video con marcas temporales: el grounding temporal permite recortar clips por inicio y fin de evento, con dependencia de `ffmpeg` y `ffprobe` en el entorno.
- Respuesta a preguntas sobre video: dado un contexto y preguntas candidatas, devuelve probabilidades de respuesta sin generar respuesta libre, adecuado para evaluacion automatizada de sistemas de comprension de video.
- Extraccion de caracteristicas: el tag `feature-extraction` indica uso como extractor en pipelines de recuperacion o agrupamiento multimodal.
- Despliegue local con API HTTP: el repositorio proporciona `run.sh`/`run.cmd` y una guia de API HTTP para servir el modelo en Linux, Windows o macOS.

## Benchmarks y rendimiento

La model card reporta puntuaciones del Decision Index, no benchmarks clasicos como MMLU o HumanEval:

| Metrica | SenseNova-Decision-4B |
|---|---|
| Decision Index, Vision Public | 79,02 (primer puesto entre modelos de escala 4B, segun el autor) |
| Decision Index, Text Public | 75,80 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF sin cuantizar ocupa aproximadamente 9,11 GB mas 0,672 GB del proyector F16; la variante Q8_0 ocupa 4,502 GB y la Q4_K_M 2,763 GB, sin contar la memoria del contexto y las imagenes o el video de entrada.
- Aceleracion soportada: GPU NVIDIA con CUDA en Linux o Windows, y Apple silicon con Metal en macOS.
- Cabe en GPU de consumo: la variante Q4_K_M (2,763 GB + 0,672 GB de proyector) es la opcion mas viable para tarjetas de 8 GB o superiores; Q8_0 y el archivo sin cuantizar requieren mas memoria y la ventana de 256K puede exceder rapidamente la VRAM disponible.
- Opciones de despliegue: runtime C++ propio de SenseNova-Decision (`run.sh`, `run.cmd`) y guia de API HTTP; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el runtime usa por defecto 256K de contexto; si se agota la memoria, hay que acortar la entrada o reducir las dimensiones de imagen. Las tareas de video requieren `ffmpeg` y `ffprobe`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria con los que contrastar parametros, contexto y rendimiento. Spots de referencia citados por el autor en el Decision Index: Vision Public 79,02 (primer lugar entre modelos de escala 4B) y Text Public 75,80.

| Modelo | Parametros | Contexto | Licencia | Decision Index |
|---|---|---|---|---|
| SenseNova-Decision-4B | 4,55B | 256K | Apache-2.0 | 79,02 (vision) / 75,80 (texto) |
| Alternativas de escala 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo genera decisiones tipadas, no texto libre; no es un asistente conversacional general y su uso esta limitado a tareas de clasificacion, grounding y QA estructurada.
- Idiomas soportados: chino e ingles; el rendimiento en castellano no esta documentado.
- La model card no detalla sesgos conocidos ni tasas de error medidas; las probabilidades de salida deben validarse con conjuntos propios antes de usarse como criterio unico de decision.
- El proyector de vision (0,672 GB en F16) debe pasarse al CLI incluso en peticiones solo de texto; omitirlo provoca fallos de carga.
- El runtime arranca con 256K de contexto por defecto, lo que puede agotar la memoria en tarjetas de consumo si no se ajusta `SENSENOVA_DECISION_MAX_CTX`.
- Requiere herramientas del sistema (build tools, `uv`, y `ffmpeg`/`ffprobe` para video) y compila un ejecutable en la primera ejecucion.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus clausulas; no hay restricciones adicionales documentadas.
- El ejemplo de video solo admite un video por peticion segun la descripcion de entradas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- Modelo base en safetensors: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Variante Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Variante Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Proyector de vision F16: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/resolve/main/mmproj-SenseNova-Decision-4B-F16.gguf
- Codigo y runtime: https://github.com/OpenSenseNova/SenseNova-Decision
- Guia de la API HTTP: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/api.md
- Guia de compilacion: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/build.md
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF/blob/main/LICENSE
- Plataforma SenseNova: https://www.sensenova.ai/
- Web en chino de SenseNova: https://www.sensenova.cn/
- Familia SenseNova-U1: https://github.com/OpenSenseNova/SenseNova-U1
- Organizacion en Hugging Face: https://huggingface.co/sensenova
