# Pitaya1219/Spark-X2.6-4B-vision-mmproj

## Resumen

Spark-X2.6-4B-vision-mmproj es un proyector visual (mmproj) en formato GGUF publicado por Pitaya1219 para dotar de capacidad multimodal al modelo de lenguaje Spark-X2.6-4B de XHToken, que originalmente es solo texto. No se trata de un modelo completo, sino de un adaptador que se carga junto al modelo base en llama.cpp para permitir la lectura de imágenes, con especial enfasis en la transcripcion de texto en japones e ingles (senales, pantallas, documentos, recibos). El proyecto es no oficial y no esta afiliado ni respaldado por XHToken ni por Google.

Tecnicamente, el proyector reutiliza la torre visual de Gemma 4 (google/gemma-4-26B-A4B-it, licencia Apache-2.0), de 27 capas con tamano oculto 1152 y pooling 3x3, y la conecta a Spark mediante una proyeccion de 1152 a 2560 dimensiones. Durante el entrenamiento se mantuvieron congelados los pesos de Spark y se ajustaron el proyector y los pesos lineales de las ultimas 10 capas de la torre visual, dejando intactas las 17 primeras capas, las normalizaciones y los embeddings. El resultado es un artefacto de aproximadamente 3,6 GB en el repositorio, con 572.499.504 parametros declarados en safetensors.

La relevancia actual del proyecto reside en que demuestra como anadir vision a un LLM pequeno mediante un modulo separado y cuantizable, sin tocar los pesos del modelo de lenguaje. Aun asi, el propio autor lo describe como una version temprana: lee razonablemente texto corto en senales y recibos, pero falla con texto denso o largo y puede entrar en bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector visual (mmproj) sobre torre visual de Gemma 4 + LLM Spark-X2.6-4B congelado |
| Parametros totales | 572.499.504 (safetensors declarados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (los tres ficheros mmproj publicados) |
| Idiomas soportados | Japones e ingles (foco declarado del OCR); no disponible para el resto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mmproj), compatible con llama.cpp; safetensors como referencia de parametros |

## Arquitectura y entrenamiento

El componente visual es la torre de Gemma 4 de 27 capas con hidden size 1152 y pooling 3x3, tomada del GGUF base de bartowski. La conexion con Spark se realiza mediante `mm.input_projection.weight`, una proyeccion lineal de 1152 a 2560 dimensiones aplicada tras una RMSNorm sin pesos. El entrenamiento congela Spark por completo y ajusta unicamente el proyector y los pesos lineales (q, k, v, o, gate, up, down) de las ultimas 10 capas de la torre; las 17 primeras capas, las normas y los embeddings permanecen originales.

La version v3 se entreno en dos rondas de 700 pasos con 8 muestras, learning rate de 5e-5 para el proyector y 1e-5 para la torre, autocast bf16 con pesos maestros en fp32. La primera ronda anadio documentos largos (tablas, logs, recibos termicos, formularios densos) a los datos de v2; la segunda incorporo texto en fotografias: paginas renderizadas con perspectiva, fondo generado, sombra, brillo, desenfoque, ruido y compresion JPEG, 1.500 paginas cortas pegadas sobre fotografias, preguntas del tipo "esta escrito X?" con respuesta "no escrito" cuando falta, y un replay de datos anteriores. Las paginas se entrenaron tambien a 560 y 1.120 tokens de imagen, no solo a su tamano nativo. Los datos estan en el dataset Pitaya1219/spark-vision-ocr-ja-en y las fotografias de fondo son COCO 2017 con licencias CC BY o sin restricciones conocidas; los textos fueron generados por Mistral Large 4 en noviembre de 2026. Se incluyen los scripts `train3.py`, `make_warped.py`, `make_scene.py` y `build_round3.py`.

## Capacidades

- Lectura y transcripcion de texto en imagenes en japones e ingles: senales de estacion, carteles de calle y comercio, menus, avisos, recibos y formularios.
- Descripcion general de fotografias, con respuestas no vacias en las cuatro modalidades de thinking probadas.
- Respuesta a preguntas de verificacion del tipo "esta escrito X?" con deteccion de ausencia ("no escrito").
- Procesamiento de paginas renderizadas limpias (v2) y de texto fotografiado con perspectiva, sombra y ruido (v3).
- Compatibilidad con el pipeline multimodal de llama.cpp mediante `--mmproj` y soporte `gemma4v`.
- No se documentan capacidades de tool calling, agentes o audio especificas del proyector; dependen del modelo de lenguaje Spark subyacente.

## Casos de uso

- Digitalizacion de recibos y tickets: el proyector transcribe lineas cortas de recibos termicos y formularios, adecuado para pipelines de contabilidad que necesiten extraer importes y conceptos de fotografias moviles.
- Lectura de senales y carteles en entornos urbanos: util para aplicaciones de traduccion o accesibilidad que fotografien senales de estacion o carteles de comercio en japones e ingles.
- Procesamiento de formularios y documentos escaneados: con paginas renderizadas limpias (v2) o fotografiadas (v3), permite extraer texto de formularios densos aunque con limitaciones en tablas largas.
- Verificacion de presencia de texto: el modo de preguntas "esta escrito X?" sirve para validacion documental automatizada, por ejemplo comprobar si un aviso contiene una clausula concreta.
- Descripcion de imagenes para catalogacion: genera descripciones de fotografias sin respuestas vacias, util para etiquetado preliminar de archivos fotograficos.
- Despliegue local en llama.cpp: al ser un GGUF F16 que se carga junto al modelo Q4_K_M, permite montar un OCR multimodal en hardware de consumo sin servicios en la nube.
- Prototipado de asistentes visuales en japones: combinado con el Spark base, sirve para experimentar con asistentes que lean pantallas o documentos en ese idioma.

## Benchmarks y rendimiento

Resultados informales del autor con llama.cpp b12034, Spark Q4_K_M, `--image-max-tokens 1120`, temperatura 0.3 y top-k 40, sobre 32 imagenes reales de Wikimedia Commons (senales, menus, recibos, formularios, carteles, panel de vuelos, parada de autobus). Las transcripciones de referencia fueron generadas por un asistente de IA sin verificacion humana, por lo que pueden contener errores. La similitud es el ratio difflib sin espacios y la linea recall es la proporcion de lineas de referencia presentes en la salida (coincidencia del 80%).

| Metrica | v2 | v3 con repeat penalty 1.05 | v3 con DRY |
|---|---|---|---|
| Similitud, prompt en japones | 0.085 | 0.416 | 0.481 |
| Similitud, prompt en ingles | 0.140 | 0.464 | 0.476 |
| Line recall, japones | 0.133 | 0.374 | 0.391 |
| Line recall, ingles | 0.156 | 0.372 | 0.380 |

Por tipo de imagen (similitud, v2 -> v3 con DRY): senales de estacion 0.17 -> 0.52, senales de calle y comercio 0.11 -> 0.49, recibos y formularios 0.09 -> 0.45, menus y avisos 0.08 -> 0.25, carteles y paneles 0.02 -> 0.17. De 64 respuestas: respuestas vacias 10 -> 0, descripciones cortas en lugar de transcripcion 10 -> 2, respuestas en bucle 14 -> 13. En una prueba sintetica de compuertas (imagenes de color plano y bicolor, 20 ensayos cada una) se obtuvieron 39/40 aciertos. En descripcion de fotos no hubo respuestas vacias en cuatro modos de thinking (8 fotos cada uno); se observo una repeticion descontrolada sin DRY (1 de 32) y ninguna en tres intentos mas con DRY.

## Requisitos de hardware

- El proyector es un F16 de aproximadamente 3,6 GB de repositorio; la VRAM total depende del modelo Spark Q4_K_M que se cargue en paralelo.
- Requiere llama.cpp con soporte `gemma4v` (probado con b12034).
- La imagen completa debe caber en un solo ubatch: `--ubatch-size` debe ser igual o superior a `--image-max-tokens` (1.120 en la configuracion recomendada), lo que exige GPUs con memoria suficiente para lotes grandes.
- No se especifican GPU concretas ni cifras de latencia o throughput en la informacion disponible.
- Opciones de despliegue: llama-server con `--mmproj`, `--image-min-tokens 256 --image-max-tokens 1120 --batch-size 2048 --ubatch-size 2048 --jinja --temp 0.4 --top-k 40 --top-p 0.95`.
- No se recomienda activar el sampler DRY en servidores que tambien gestionen texto o tool calls: con `--dry-multiplier 0.8 --dry-base 1.75 --dry-allowed-length 4` el modelo de texto corrompia cadenas que debia copiar (una URL, un nombre de fichero) y algunas respuestas se descontrolaban.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-vision-mmproj (v3) | 572.499.504 (proyector) | no disponible | OCR ja/en + descripcion, sobre Spark-X2.6-4B | Apache-2.0 | GGUF en Hugging Face |
| Gemma 4 (google/gemma-4-26B-A4B-it) | no disponible | no disponible | Modelo multimodal completo del que se toma la torre visual | Apache-2.0 | Pesos oficiales |
| Spark-X2.6-4B (XHToken) | no disponible | no disponible | LLM base solo texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros proyectores o modelos de OCR multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- Version temprana segun el autor: lee bien texto corto en senales y recibos, pero mal texto denso o largo (menus, posters, tablas extensas).
- Tendencia a repetir una linea en bucle: 13 de 64 respuestas con bucle incluso con DRY.
- El sampler DRY mejora la lectura pero degrada el modelo de texto en tareas de copia literal y tool calling; no debe activarse en servidores mixtos.
- El repeat penalty no detiene los bucles y empeora la lectura respecto a DRY.
- Temperatura baja recomendada (0.3-0.4); a temperatura 1.0 la lectura empeora claramente.
- Las transcripciones de referencia de los benchmarks fueron generadas por IA sin verificacion humana, por lo que las metricas pueden estar sesgadas.
- Foco limitado a japones e ingles; no hay datos sobre otros idiomas.
- Proyecto no oficial, sin afiliacion con XHToken ni Google; el nombre solo indica compatibilidad.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Spark-X2.6-4B, no disponible en la informacion.
- Riesgo de alucinacion y de descripciones cortas en lugar de transcripciones completas (2 de 64 respuestas en v3).
- No se documentan sesgos especificos; los datos de fondo son COCO 2017 con licencias CC BY o sin restricciones conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pitaya1219/Spark-X2.6-4B-vision-mmproj
- Modelo base Spark-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF base de Gemma 4: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Pitaya1219/spark-vision-ocr-ja-en
