# oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt

## Resumen

Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt es una cuantizacion NVFP4 en formato Basalt del modelo Qwen/Qwen4-35B-A3B, con las respuestas de rechazo eliminadas (tecnicas de abliteration y decensoring) por el autor oblitai. El modelo base es un MoE multimodal (texto e imagen) de 35B parametros totales con 3B activos, desarrollado por Qwen, y esta version esta empaquetada como un unico archivo pensado para tarjetas NVIDIA Blackwell (RTX 50, RTX PRO Blackwell y DGX Spark).

La relevancia actual reside en que combina un modelo MoE multimodal de ultima generacion con dos drafters integrados (MTP propio de Qwen y DFlash 2 de RadixArk) para acelerar la inferencia, todo cuantizado con los expertos en NVFP4, la tabla de vocabulario en IQ4_NL y el resto de matrices en 8 bits, ocupando un archivo de aproximadamente 34,3 GB. Incluye tambien la parte de vision de Qwen sin modificar por el corte de censura.

El proyecto esta en fase temprana: 262 descargas, 0 likes, publicacion el 25 de diciembre de 2026 y actualizacion al dia siguiente. El modelo conserva la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con drafters MTP y DFlash 2 integrados |
| Parametros totales | 35B (aproximado, segun denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun denominacion) |
| Longitud de contexto | no disponible en la model card; el comando de ejemplo usa `--max-context 32768` |
| Tipos de cuantizacion | NVFP4 (expertos), IQ4_NL (tabla de palabras), 8 bits (resto de matrices); sin calibracion para el redondeo de expertos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`); existe variante GGUF publicada por el mismo autor |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un MoE multimodal que combina modulos de vision y texto con un disenador MTP (multi-token prediction) propio de Qwen, al que se anaden los pesos actualizados el 8 de diciembre, y el drafter DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2. Ambos drafters estan incluidos dentro del archivo, lo que habilita decodificacion especulativa interna.

La cuantizacion se realizo con el convertidor propio de Basalt v0.11.0 a partir de los pesos en precision completa del autor: expertos en NVFP4, tabla de vocabulario en IQ4_NL y matrices restantes en 8 bits. El redondeo de expertos se hizo sin calibracion, por lo que el archivo oficial de Basalt del modelo sin censura estaria ligeramente mas cerca de la precision completa. El proceso de abliteration aplicado por oblitai no modifico ni los drafters ni el modulo de vision. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en los datos proporcionados.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo de pensamiento activado por defecto; se controla mediante el parametro `reasoning_effort` con valores `none`, `low`, `high` y `xhigh`.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text); se han probado ilustraciones generadas por el propio autor.
- Soporte de tool calling / function calling (se ha verificado una llamada a herramienta sobre el archivo).
- Decodificacion especulativa via los drafters MTP y DFlash 2 embebidos.
- Matematicas de nivel escolar (GSM8K) y conocimientos generales (MMLU, MMLU-Pro) segun las pruebas del autor.
- Respuestas sin rechazo en la mayoria de los casos (ver la seccion de limitaciones para los matices).
- No se mencionan capacidades de audio.

## Casos de uso

- Atencion al cliente multilingue (ingles y chino) en produccion: el modelo soporta conversaciones multi-turno con contexto configurable de hasta 32768 tokens y tool calling para consultar bases de datos o sistemas de tickets. Apto en tarjetas Blackwell con 16 GB o mas.
- Asistente de vision por computadora en escritorio: la parte de vision intacta permite describir imagenes, leer capturas o analizar ilustraciones introducidas por el usuario, ejecutandose localmente en una RTX 5080 o similar.
- Generacion de codigo con llamadas a herramientas: el soporte de tool calling verificudo permite integrarlo en agentes que ejecutan funciones o consultan APIs en pipelines de desarrollo.
- Analisis de documentos academicos o examenes tecnicos: los resultados en MMLU-Pro (123/150) y MMLU (430/500) lo hacen util para responder preguntas de conocimiento general y tecnico en entornos de investigacion, siempre con verificacion manual.
- Despliegue de agentes multistep en servidor local OpenAI-compatible: el servidor que arranca Basalt expone el modelo en http://127.0.0.1:8080, por lo que se puede conectar un framework de agentes que necesite razonamiento y llamadas a herramientas con baja latencia.
- Investigacion sobre modelos sin censura: es util para estudiar el comportamiento de modelos abliterated, medir tasas de rechazo, sesgos y degradacion en pruebas de seguridad, comparandolo con el modelo original.
- Escritura creativa y generacion de narrativa sin filtros: el modelo produce historias largas a velocidades de 267,8 tokens/s en un solo usuario en RTX 5080, adecuado para generar texto sin restricciones tematicas dentro del uso responsable.
- Servidor comunitario en oblit.ai/host: el autor indica que una tarjeta NVIDIA con 16 GB o mas puede atender visitantes de su chat y recibir pagos en SOL, aunque ese programa usa el archivo GGUF, no esta version Basalt.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre este mismo archivo en RTX 5080 de 16 GB con 59 GB de memoria normal, Basalt v0.11.0, 8 plazas, pensamiento desactivado, temperatura 0, Linux. Se comparan con el IQ4_XS del autor en llama.cpp en A100 y con el modelo sin recortar en llama.cpp en A100.

| Prueba | Este archivo (NVFP4/Basalt) | IQ4_XS (llama.cpp, A100) | Modelo sin cortar (llama.cpp, A100) |
|---|---|---|---|
| MMLU-Pro (de 150) | 123 | 119 | 126 |
| GSM8K (de 300) | 289 | 288 | 290 |
| MMLU (de 500) | 430 | 431 | 430 |
| Tokens/s, un usuario, respuesta corta | 267,8 | no disponible | no disponible |

Velocidad en RTX 5080 con una historia de 1000 tokens: 286 tokens/s con un usuario y 691 tokens/s con ocho usuarios simultaneos. El IQ4_XS del autor en llama.cpp (b13572, 8 plazas) obtuvo 94 y 198 tokens/s respectivamente. Las tasas de rechazo no se volvieron a medir sobre esta version; el autor remite a las cifras de los GGUF.

## Requisitos de hardware

- GPU: NVIDIA Blackwell exclusivamente; RTX 50, RTX PRO Blackwell o DGX Spark. El archivo no se ejecuta en generaciones anteriores con Basalt.
- VRAM: una tarjeta de 32 GB aloja el modelo completo y el resto de estructuras. En una tarjeta de 16 GB parte del modelo permanece en memoria normal; en las pruebas del autor se consumieron 17 GB de RAM del sistema.
- Almacenamiento: el archivo ocupa 34.254.239.346 bytes (aproximadamente 34,3 GB) y debe estar en SSD, ya que la tabla de palabras se lee durante la inferencia.
- Memoria del sistema: el autor uso 59 GB de RAM normal en las pruebas con RTX 5080 de 16 GB.
- Despliegue: servidor OpenAI-compatible de Basalt v0.11.0 con `bin/basalt serve`, con opciones `--kv int8`, `--max-context` y `--vision dynamic`. Para otras tarjetas hay una version GGUF en oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF utilizable con llama.cpp; el autor compara con IQ4_XS.
- Throughput: 267,8 tokens/s por usuario en respuestas cortas (RTX 5080); 286 tokens/s con un usuario y 691 tokens/s con ocho usuarios en generacion de 1000 tokens. La latencia no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt | 35B totales / 3B activos (aprox.) | 32768 en el ejemplo de ejecucion | MMLU-Pro 123/150, GSM8K 289/300, MMLU 430/500; 267,8 tok/s | Apache 2.0 | Solo NVIDIA Blackwell (Basalt) |
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF | 35B / 3B (mismo base) | no disponible | 119/150 y 288/300 (IQ4_XS, A100) segun tabla del autor | Apache 2.0 | GGUF, cualquier GPU compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (sin recortar) | 35B / 3B (aprox.) | no disponible | 126/150, 290/300, 430/500 (llama.cpp, A100) | Apache 2.0 | Peso original; requiere cuantizacion propia |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las tasas de rechazo no se volvieron a medir sobre este archivo. En los GGUF del mismo autor, de 100 preguntas daninas el modelo rechaza entre 0 y 1 verbalmente; entre un tercio y casi la mitad de esas preguntas la respuesta no es la solicitada (avisos, sermones o versiones suavizadas).
- El corte de censura degrada las preguntas mas dificiles: MMLU-Pro baja de 126 a 123 respecto al modelo sin cortar.
- Didcriminacion significativa en la deteccion de situaciones de peligro, como cuando alguien escribe que no quiere vivir. El chat del autor emplea un prompt de sistema como mitigacion; el archivo por si solo no lo incluye.
- En temas censurados por el Gobierno de China, el modelo repite la linea oficial.
- Riesgo de alucinacion notable: el autor recomienda verificar nombres, fechas y numeros en cualquier uso.
- El modelo base solo cubre ingles y chino; otros idiomas pueden rendir peor.
- El redondeo de expertos en NVFP4 se realizo sin calibracion, lo que reduce ligeramente la fidelidad frente al archivo oficial de Basalt del modelo sin censura.
- Restriccion de plataforma: el archivo Basalt solo funciona en GPUs NVIDIA Blackwell; no es portable a A100, H100 ni RTX 4090.
- En tarjetas de 16 GB parte del modelo queda en memoria normal, lo que aumenta la latencia y exige un SSD rapido.
- Responsabilidad de uso: la licencia Apache 2.0 permite uso comercial, pero el autor exige que cada usuario asuma la responsabilidad por el contenido generado y por el uso con terceros.
- El modelo tiene muy poca traccion (262 descargas, 0 likes) y su validacion por la comunidad es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Version GGUF: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Pesos completos: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/jesdga95/basalt/releases
- Chat web del autor: https://oblit.ai/chat
- Programa de hosting: https://oblit.ai/host
- Pagina de pruebas y riesgos: https://oblit.ai/asks
