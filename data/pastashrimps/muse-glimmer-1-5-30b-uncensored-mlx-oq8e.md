# pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e es una conversion cuantizada del checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario pastashrimps para ejecucion en Apple Silicon mediante la libreria MLX. Se trata de una edicion de 8 bits (preset oQ8e de oMLX 0.8.7) que reduce el peso de los siete ficheros a 33,44 GB frente a los 59,55 GB del original en BF16, un ahorro del 44 %. El modelo base es un modelo multimodal de 30.000 millones de parametros derivado de la familia Muse Glimmer 1.5 de Meta, con soporte de texto e imagenes fijas.

El pipeline declarado es image-text-to-text y la arquitectura es de tipo transformer multimodal con vision integrada, aunque la model card no detalla la configuracion interna. La relevancia de esta publicacion radica en que permite ejecutar un modelo de 30B con vision en equipos Apple Silicon con memoria unificada limitada, manteniendo los 809 tensores de vision en BF16 byte a byte identicos al original. La variante Uncensored aplica modificaciones sobre los pesos del modelo de Meta para reducir rechazos, y la conversion no anade entrenamiento adicional.

La licencia declarada es Apache 2.0, acompanada de una politica de uso propia (Muse Glimmer Usage Policy) que restringe el modelo a uso por adultos. No se han publicado datos de benchmarks ni de rendimiento medido en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, cuantizacion afin por grupos de tamano 64 en 418 matrices del modelo de lenguaje; vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con Muse Glimmer Usage Policy adicional (uso por adultos) |
| Formato de pesos | safetensors (7 ficheros de pesos, libreria MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original: solo indica que es un modelo multimodal de Meta con soporte de texto e imagenes fijas, que el pipeline es image-text-to-text y que el chat template acepta niveles de esfuerzo de razonamiento `low`, `medium`, `high` y `xhigh`, con `xhigh` como valor por defecto. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

El proceso de esta publicacion consta de dos pasos documentados. Primero se convirtio el checkpoint OpenUncensored a MLX BF16 sin alterar los valores de los pesos, reconstruyendo los 12 shards originales y verificando los hashes SHA-256. Despues se aplico el preset oQ8e de oMLX 0.8.7, que usa datos de calibracion para guiar el redondeo: 128 muestras de 512 tokens del conjunto `oqe_code_multilingual`, cuantizacion afin de 8 bits con grupo de 64 sobre 418 matrices del modelo de lenguaje. Los 809 tensores de vision permanecen identicos al BF16. Segun el autor, esta es la primera etapa con perdida de la conversion. Las modificaciones para reducir rechazos ya estaban presentes en los pesos del checkpoint OpenUncensored y esta conversion no anade entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes fijas: identificacion de dos fotos por separado y comparacion de ambas en un mismo prompt (verificado por el autor).
- Razonamiento configurable mediante niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`) en el chat template.
- Soporte de tool calling: el autor verifico una solicitud de llamada a herramienta para una ciudad y la generacion en streaming de una respuesta usando un resultado simulado.
- Respuesta en streaming.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de video: no habilitada de forma nativa en oMLX 0.8.7 para este modelo.
- Comportamiento "uncensored": el checkpoint base reduce rechazos respecto al modelo original de Meta.

## Casos de uso

- Asistente multimodal local en Mac: ejecucion de conversaciones con imagenes en equipos Apple Silicon con memoria unificada suficiente para 33,47 GB de descarga mas cache de atencion, usando oMLX como motor.
- Analisis y comparacion de imagenes: el modelo puede recibir dos fotografias en un mismo prompt y compararlas, lo que sirve para revision de productos, control de calidad visual o tareas de descripcion comparativa.
- Agentes con herramientas en local: el soporte de tool calling verificado permite integrar el modelo en flujos que consultan APIs o ejecutan funciones, con revisión humana de las acciones generadas antes de ejecutarlas.
- Prototipado de aplicaciones de razonamiento multimodal: los niveles de esfuerzo configurables permiten ajustar el coste computacional entre respuestas rapidas (`low`) y razonamiento extendido (`xhigh`) sin cambiar de modelo.
- Investigacion sobre cuantizacion en MLX: el repositorio documenta el proceso oQ8e, los hashes SHA-256 y la verificacion de 2.272 tensores, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantizacion de 8 bits en modelos de 30B.
- Generacion de codigo y texto sin filtros de rechazo: en entornos de investigacion donde se necesita evaluar el comportamiento de un modelo con rechazos reducidos, siempre con supervision humana y revision de salidas.
- Despliegue offline en portatiles o estaciones Mac: al no requerir GPU CUDA, permite inferencia local sin conexion para tareas de texto e imagen en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta seis comprobaciones funcionales breves en oMLX 0.8.7 sobre Apple silicon (pregunta de texto, identificacion de dos fotos, comparacion de ambas, solicitud de tool call y streaming con resultado de herramienta simulado). La paridad de respuestas, el throughput y el rendimiento a contexto completo quedan explicitamente sin medir.

## Requisitos de hardware

- VRAM/memoria unificada: el peso de los ficheros es de 33,44 GB y la descarga completa de 33,47 GB. El autor recomienda reservar memoria unificada adicional para macOS, el motor de inferencia, las imagenes y la cache de atencion; no se da una cifra concreta de memoria total recomendada.
- GPU: disenado para Apple Silicon mediante MLX y oMLX 0.8.7. No se menciona soporte para GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a equipos Mac con memoria unificada, no a GPUs de consumo con VRAM dedicada.
- Opciones de despliegue: oMLX 0.8.7 (motor verificado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no medidos segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Tamano de pesos | Formato | Licencia |
|---|---|---|---|---|---|
| Este build (oQ8e) | 30B | oQ8e 8 bits + vision BF16 | 33,44 GB | MLX safetensors | Apache 2.0 + politica de uso |
| OpenUncensored BF16 | 30B | BF16 | 59,55 GB | safetensors | Apache 2.0 (segun el autor) |
| pastashrimps MLX BF16 | 30B | BF16 | no disponible | MLX safetensors | Apache 2.0 (segun el autor) |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias; la unica comparacion documentada es el ahorro de tamano del 44 % frente al BF16.

## Limitaciones y advertencias

- La cuantizacion oQ8e es la primera etapa con perdida de la conversion y puede alterar las salidas del modelo; para pesos exactos debe usarse la version BF16.
- El checkpoint base reduce rechazos, lo que puede aumentar la generacion de contenido inseguro o inexacto. El autor recomienda revisar las acciones generadas antes de ejecutarlas.
- El modelo esta destinado a adultos segun la Muse Glimmer Usage Policy incluida en el repositorio.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto.
- El redimensionado de imagenes, el manejo de transparencia y la aritmetica de atencion pueden variar entre runtimes.
- La entrada de video no esta habilitada en oMLX 0.8.7.
- La paridad de respuestas frente al BF16, el throughput y el rendimiento a contexto completo no se han medido.
- El recuento de parametros de 30B procede del nombre del checkpoint y no esta verificado.
- No se ha publicado informacion sobre requisitos exactos de memoria total ni sobre latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Version MLX BF16: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16
- Verificacion de conversion (SHA-256): https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/3c25c9f1da08d7cf08222ed1184e81c938746326/verification/conversion.json
- Fichero SHA256SUMS: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e/blob/main/LICENSE
- Politica de uso: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e/blob/main/USAGE_POLICY.md
- oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
