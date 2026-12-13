# OMyFish/LittleHeart

## Resumen

LittleHeart es un modelo de lenguaje de aproximadamente 0,2 B de parametros desarrollado por el usuario OMyFish, orientado a reproducir el registro y el "caracter" de la internet china en lugar de maximizar el rendimiento en tareas genericas. El autor lo entrena sobre un corpus compuesto por datasets publicos de foros y redes sociales chinas: COIG-CQIA, posts de Baidu Tieba, respuestas de Zhihu, notas de Xiaohongshu y comentarios de Bilibili, entre otros. El objetivo declarado es obtener un modelo con una personalidad marcada y un estilo conversacional mas cercano al habla coloquial de esas comunidades.

El modelo se presenta como un proyecto educativo: la construccion sigue el enfoque del libro *Build a Large Language Model (From Scratch)* de Sebastian Raschka, y el autor documenta el proceso de montaje en una publicacion de Bilibili. No hay informacion publicada sobre arquitectura exacta, numero de tokens de entrenamiento, tokenizador ni resultados de evaluacion.

Por su tamano (0,2 B) y su licencia MIT, LittleHeart es relevante como banco de pruebas de bajo coste para estudiar el efecto del corpus en el estilo de un modelo pequeno, no como alternativa a modelos de proposito general. El repo ocupa 0,8 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica inspiracion en *Build a Large Language Model (From Scratch)*, sin detallar la variante) |
| Parametros totales | aproximadamente 0,2 B (dato del autor) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es integramente en chino) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,8 GB; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura mas alla de la referencia al libro de Raschka, que en su version de referencia implementa un transformer decoder-only con atencion causal, normalizacion y capas feed-forward convencionales. No se confirma si LittleHeart sigue exactamente ese diseno, ni se indican numero de capas, dimension oculta, cabezas de atencion ni tamano de vocabulario. Tampoco se documenta el tokenizador empleado, un dato critico en modelos entrenados sobre texto chino coloquial con abundante jerga de foro.

El entrenamiento se realizo sobre una mezcla de datasets publicos de Hugging Face con predominio de contenido conversacional chino: COIG-CQIA (instrucciones curadas), Baidu Tieba (dos conjuntos de posts), ruozhiba-raw (preguntas y respuestas de tono humoristico), Tieba-SomeInterestin, notas de Xiaohongshu, comentarios de Bilibili (dos conjuntos) y respuestas de alta votacion de Zhihu. No se indica el numero total de tokens, la mezcla de proporciones, si hubo fases de preentrenamiento y ajuste supervisado, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas de inferencia.

## Capacidades

- Generacion de texto en chino con registro coloquial, orientada a reproducir el estilo de foros y redes sociales chinas.
- Conversacion de tono informal: el corpus de Tieba, Bilibili y ruozhiba favorece respuestas con jerga y humor propios de esas comunidades.
- Respuesta a instrucciones en formato pregunta-respuesta, presumiblemente por la inclusion de COIG-CQIA, aunque no se detalla el formato de prompt.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano de 0,2 B limita severamente estas capacidades.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en chino.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion educativa: reproducir el pipeline de entrenamiento descrito por Raschka sobre un corpus chino real y comparar el efecto de distintas mezclas de datos en el estilo de salida de un modelo de 0,2 B.
- Generacion de dialogos sinteticos con registro de foro: producir respuestas con jerga de Tieba o Bilibili para aumentar datasets de conversacion informal china, revisando siempre la calidad antes de reutilizarlas.
- Prototipado de chatbots de comunidad: desplegar un asistente de tono desenfadado en un foro o servidor de Discord chino, con la ventaja de que 0,2 B permite ejecucion en CPU o GPU de gama baja.
- Investigacion sobre sesgos de corpus: analizar como un corpus de redes sociales chinas moldea el tono, los topicos y los sesgos de un modelo pequeno, en comparacion con modelos entrenados en corpus curados.
- Generacion de textos estilo Xiaohongshu: producir borradores de notas con el registro caracteristico de esa plataforma para tareas de aumento de datos o estudios de estilo.
- Pruebas de despliegue de bajo coste: validar pipelines de inferencia (llama.cpp, servidores ligeros) con un checkpoint de 0,8 GB antes de escalar a modelos mayores.
- Docencia y divulgacion: usar el modelo como ejemplo practico en talleres sobre entrenamiento de LLM desde cero, dado que el autor publica el proceso completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,2 B de parametros, en fp16 el peso ocupa aproximadamente 0,4 GB; en int8, unos 0,2 GB; en int4, alrededor de 0,1 GB. La VRAM total dependera del contexto y del runtime, pero en la practica cabria en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: no se confirma el formato de pesos, por lo que no se puede asegurar compatibilidad con llama.cpp, Ollama, vLLM o TGI. Si los pesos estan en safetensors, seria desplegable con transformers y, tras conversion, con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en hardware consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LittleHeart (OMyFish) | ~0,2 B | no disponible | MIT | Hugging Face, repo de 0,8 GB |
| SmolLM2-135M (Hugging Face) | 0,135 B | 8.192 tokens (segun model card publica) | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Qwen2.5-0.5B (Alibaba) | 0,49 B | 32.768 tokens (segun model card publica) | Apache 2.0 | Hugging Face, ecosistema amplio |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens (segun model card publica) | Apache 2.0 | Hugging Face |

La comparacion se limita a tamano, contexto y licencia: no existen datos de rendimiento publicados de LittleHeart que permitan contrastar benchmarks con estos modelos. Los datos de contexto de los modelos alternativos provienen de sus model cards publicas y no de la informacion proporcionada para LittleHeart.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni evaluacion de calidad, ni pruebas de seguridad publicadas.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el tamano (0,2 B) y por un corpus dominado por texto informal de foros, con poca representacion de texto enciclopedico o tecnico.
- Sesgos de corpus: los datasets de Tieba, Bilibili, Zhihu y Xiaohongshu arrastran jerga, opiniones y posibles contenidos toxicos o estereotipados de esas comunidades; no se documenta ningun filtrado ni mitigacion.
- Limitacion idiomatica: el entrenamiento es exclusivamente en chino; no hay evidencia de competencia en castellano ni en otras lenguas.
- Contexto y tokenizador no documentados: imposible planificar aplicaciones que dependan de ventanas largas o de un vocabulario concreto.
- Formato de pesos no confirmado: la integracion en runtimes de produccion requiere verificacion previa del repo.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el contenido generado puede reproducir material de los corpus de origen con las implicaciones legales que ello conlleva.
- Proyecto sin traccion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento demostrado; no recomendable como dependencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OMyFish/LittleHeart
- Publicacion del autor sobre el proceso de construccion: https://www.bilibili.com/opus/1272318962683609113
