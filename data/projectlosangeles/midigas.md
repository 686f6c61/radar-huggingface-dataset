# projectlosangeles/midigas

## Resumen

MIDI GAS es una familia de modelos preentrenados para la clasificación e identificación de genero musical, artista y cancion a partir de archivos MIDI. Lo desarrolla Project Los Angeles (Tegridy Code) y se distribuye bajo licencia Apache 2.0. El repositorio incluye al menos dos clasificadores de genero entrenados sobre el dataset asigalov61/MIDI-GAS: un modelo de 23 generos primarios y un modelo de 193 generos matizados, ambos con 25,78 millones de parametros y una longitud de secuencia de 2.000 tokens.

El problema que resuelve es el etiquetado automatico de genero musical en formato simbolico (MIDI), un area menos cubierta que la clasificacion sobre audio. Al trabajar sobre eventos MIDI en lugar de forma de onda, el modelo evita la perdida de informacion de la senal y permite clasificar composiciones o interpretaciones sin necesidad de renderizarlas a audio. Es relevante para pipelines de gestion de bibliotecas musicales, etiquetado de datasets y analisis musicologico.

La arquitectura declarada por el autor incorpora PoPE y PPNorm, segun la model card, sobre un transformer de secuencia. El modelo se publica como pesos preentrenados orientados a inferencia de clasificacion, no como modelo generativo de texto, pese a que la model card se aloja en Hugging Face con el tag de idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con PoPE/PPNorm (segun model card) |
| Parametros totales | 25,78 M por modelo clasificador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.000 tokens de secuencia MIDI |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; la tarea es musical, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,3 GB) |

## Arquitectura y entrenamiento

La model card describe dos clasificadores con 25,78 millones de parametros y longitud de secuencia de 2.000 tokens, construidos sobre un transformer que incorpora PoPE y PPNorm. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el esquema exacto de tokenizacion MIDI empleado.

El entrenamiento se realizo sobre el dataset asigalov61/MIDI-GAS, con metrica declarada de accuracy. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. La model card menciona que existen modelos para identificacion de genero, artista y cancion, pero solo documenta con detalle los dos clasificadores de genero.

## Capacidades

- Clasificacion de genero MIDI en 23 categorias primarias (alternative, blues, classical, electronic, hip-hop, jazz, metal, pop, rock, soundtrack, world, entre otras).
- Clasificacion de genero MIDI en 193 categorias matizadas (subgeneros como black metal, bossa nova, deep house, drum and bass, trip hop, etc.).
- Identificacion de artista y cancion segun la descripcion general del proyecto (sin detalle de metricas en la informacion disponible).
- Procesamiento de secuencias MIDI de hasta 2.000 tokens.
- Salida de etiqueta unica por secuencia (clasificacion multiclase).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de audio o vision.

## Casos de uso

- Etiquetado automatico de bibliotecas MIDI: clasificar grandes colecciones de archivos MIDI por genero primario o matizado para organizar catalogos y facilitar busquedas.
- Curacion de datasets musicales: asignar etiquetas de genero a corpus MIDI antes de entrenar modelos generativos de musica, reduciendo el trabajo manual de anotacion.
- Sistemas de recomendacion musical: usar la etiqueta de genero como caracteristica en un motor de recomendacion sobre catalogos simbolicos.
- Analisis musicologico y estadistico: estudiar la distribucion de generos en un corpus historico o por artista a partir de sus archivos MIDI.
- Filtrado y moderacion de contenido: detectar y separar contenido por genero en plataformas que almacenan partituras o secuencias MIDI.
- Enriquecimiento de metadatos en herramientas DAW: integrar el clasificador como plugin o servicio que sugiera genero al importar un archivo MIDI.
- Investigacion en MIR (Music Information Retrieval): emplear los modelos como baseline para tareas de clasificacion simbolica y comparar con enfoques sobre audio.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo de 23 generos primarios:

| Metrica | Valor |
|---|---|
| Validation loss | 0,1368 |
| Validation accuracy | 0,9648 |
| Validation precision | 0,9720 |
| Validation recall | 0,9680 |
| Validation F1 | 0,9676 |

No se han publicado resultados de benchmarks para el modelo de 193 generos matizados ni para los modelos de artista y cancion en la informacion disponible. Tampoco se ofrecen comparaciones con otros clasificadores MIDI.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de 25,78 M de parametros; en la practica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: inferencia directa con PyTorch; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no a clasificadores MIDI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros clasificadores de genero MIDI ni con modelos de MIR sobre audio.

## Limitaciones y advertencias

- La model card no detalla sesgos del dataset de entrenamiento; al derivarse de asigalov61/MIDI-GAS, la representacion de generos dependera de la composicion de ese corpus.
- Riesgo de confusion entre generos proximos (por ejemplo, subgeneros de metal o de musica electronica) y de etiquetas "unknown" en el modelo de 193 clases.
- La clasificacion se limita a secuencias de hasta 2.000 tokens MIDI; piezas mas largas requeriran truncamiento o segmentacion.
- El rendimiento reportado (accuracy 0,9648) corresponde al conjunto de validacion del autor y no garantiza generalizacion a otros corpus MIDI.
- La etiqueta de idioma "en" no implica capacidades linguisticas; el modelo opera sobre eventos MIDI.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del dataset de entrenamiento (asigalov61/MIDI-GAS) antes de explotacion comercial.
- No se documentan formatos de pesos ni scripts de inferencia en la informacion disponible; sera necesario revisar el repositorio para confirmar compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/midigas
- Dataset de entrenamiento: https://huggingface.co/datasets/asigalov61/MIDI-GAS
- Ejemplos de salida: https://huggingface.co/datasets/projectlosangeles/lakh-clean-midi-genres
