# prabanta-dev/MiniCPM5-15B-A2.5B-JNS

## Resumen

MiniCPM5-15B-A2.5B-JNS es una conversion de formato del modelo MiniCPM5-15B-A2.5B de OpenBMB: no se ha reentrenado ni podado, sino que se ha reescrito el GGUF cuantizado Q4_K_M original en JNS, el formato de pesos del motor de inferencia Janas-LLM, escrito en C y orientado a equipos convencionales con o sin GPU. El modelo base es un transformer de mezcla de expertos (MoE) de 15.000 millones de parametros totales con 2.500 millones activos por token, segun indican los identificadores del modelo y de su repositorio base.

La relevancia de esta publicacion es de nicho y de caracter experimental: permite ejecutar el modelo en CPU, GPU y NPU dentro del ecosistema Janas (proyecto prabanta-dev/janas), con una verificacion de concordancia de logits frente a llama.cpp realizada el 31 de diciembre de 2026. El repositorio tiene 0 descargas y 0 likes, y el propio autor advierte de que el modelo no es compatible con la version actual de Janas y Brebus (2026-12-28) ni con las anteriores: requiere una compilacion de la rama `develop` hasta la siguiente release.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; no hay informacion sobre datos de entrenamiento, benchmarks de calidad ni mediciones de velocidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); lectores de arquitectura `minicpm5_moe` en Janas-LLM (identificador `minicpm5_moe`) |
| Parametros totales | 15B (segun denominacion del modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2,5B por token; 16 de 160 expertos en cada una de las 27 capas |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (convertido desde el GGUF `MiniCPM5-15B-A2.5B-Q4_K_M.gguf` de OpenBMB) |
| Idiomas soportados | No disponible (se prueba tokenizacion en un texto de nueve sistemas de escritura y emoji, sin declarar lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | JNS (lectura exclusiva por Janas-LLM); archivo `minicpm5-15b-a2.5b-q4km.jns`, 9,12 GB |

## Arquitectura y entrenamiento

La arquitectura es una red transformer de mezcla de expertos con enrutamiento por token: en cada una de las 27 capas el modelo selecciona 16 de 160 expertos. El router utiliza una sigmoide; la model card señala que, cuando dos expertos puntuan de forma casi identica, el bit menos significativo decide cual se elige, y que calcular la sigmoide de tres maneras distintas desplaza la fila mas probable entre 289 y 296 en la primera conversacion de prueba y entre 290 y 292 en la segunda. El archivo JNS agrupa las tres matrices de cada experto, de modo que una sola lectura carga un experto completo.

Sobre el entrenamiento no hay ningun dato en la informacion disponible: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o fases de ajuste por razonamiento. Lo que si documenta la model card es que el modelo dispone de plantilla de chat propia, con razonamiento activable o desactivable, y notacion propia para llamadas a herramientas; ambos rasgos se verificaron en 36 conversaciones de 36 frente al renderizado de Jinja2. Los trabajos realizados sobre este repositorio son exclusivamente de conversion: reescritura de pesos GGUF a JNS con `gguf2jns` y traslado de metadatos, sin reentrenamiento ni poda. El autor verifica la concordancia de logits con llama.cpp (commit `4ce0974e7`) sobre el mismo archivo GGUF: el token mas probable coincide en 289 de 300 posiciones en la primera conversacion y en 291 de 300 en la segunda; por bloques de 64 tokens, en 243 a 250 de 256 posiciones en CPU, GPU y NPU. La perplejidad de llama.cpp para la respuesta de la primera conversacion es 1,62. La tokenizacion coincide con la de llama.cpp en 223 de 223 tokens.

## Capacidades

- Generacion de texto en formato de chat, mediante plantilla de chat propia que el interprete de Janas renderiza igual que Jinja2.
- Modo de razonamiento activable y desactivable.
- Llamada a herramientas (tool calling) en la notacion propia del modelo.
- Soporte de inferencia en CPU, GPU y NPU a traves de Janas-LLM (segun las pruebas del autor en Intel Core Ultra 9 185H, Arc GPU y AI Boost NPU).
- Capacidades multilingues: no documentadas; la prueba de tokenizacion cubre nueve sistemas de escritura, emoji y secuencias de espacios, pero no se lista que idiomas domina.
- Vision, audio, matematicas o generacion de codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en ordenadores sin GPU: el modelo MoE con 2,5B parametros activos y cuantizacion Q4_K_M esta pensado para ejecutarse en CPU en equipos convencionales; las pruebas del autor muestran concordancia de logits procesando bloques de 64 tokens en CPU.
- Despliegue en hardware con NPU: la model card documenta ejecucion de capas completas en FP16 sobre la NPU AI Boost, y combinada con GPU, lo que abre el uso en portatiles Intel Core Ultra para asistentes textuales sin depender de la nube.
- Experimentacion con el motor Janas-LLM: util para desarrolladores que quieran validar la implementacion de arquitectura `minicpm5_moe` en la rama `develop`, comparando logits contra llama.cpp sobre el mismo GGUF.
- Asistentes conversacionales con razonamiento conmutable: el modo de razonamiento puede activarse en tareas que requieran pasos intermedios y desactivo en respuestas rapidas.
- Agentes con llamada a herramientas: el modelo define notacion propia para invocar herramientas, adecuada para prototipos donde el cliente Janas-LLM interprete esas llamadas dentro de su flujo de ejecucion.
- Evaluacion comparativa de formatos de cuantizacion: al derivar de un GGUF Q4_K_M concreto (revision `b88a7997`), sirve como referencia reproducible para medir el impacto del formato JNS frente al original en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta la siguiente verificacion de concordancia de logits frente a llama.cpp:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp, primera conversacion | Segunda conversacion |
|---|---:|---:|
| CPU, token a token | 289 de 300 | 291 de 300 |
| CPU, bloques de 64 | 250 de 256 | 247 de 256 |
| GPU productos, bloques de 64 | 249 de 256 | 248 de 256 |
| GPU, pase completo, bloques de 64 | 248 de 256 | 243 de 256 |
| NPU, capas completas (FP16), bloques de 64 | 248 de 256 | 250 de 256 |
| GPU y NPU juntas, bloques de 64 | 250 de 256 | 249 de 256 |

Estas cifras miden exactitud numerica de la implementacion, no velocidad ni calidad del modelo. La model card indica explicitamente que no se han medido cifras de velocidad para este modelo.

## Requisitos de hardware

- Tamano en disco: 9,12 GB para el archivo JNS cuantizado Q4_K_M (`minicpm5-15b-a2.5b-q4km.jns`).
- VRAM estimada para inferencia: no disponible como medicion; por el tamano del archivo y la arquitectura MoE con 2,5B activos, la carga completa de pesos ronda los 9-10 GB en Q4_K_M.
- GPU recomendadas: no disponibles; la model card no declara requisitos minimos de GPU. Las pruebas se hicieron sobre la GPU integrada Intel Arc de un Core Ultra 9 185H.
- Capacidad de ejecutarse en consumer GPU: feasible por tamano en tarjetas con 10-12 GB o mas de VRAM segun el archivo Q4_K_M, aunque este dato no viene confirmado en la model card.
- Opciones de despliegue: exclusivamente Janas-LLM (motor en C de prabanta-dev/janas) desde la version posterior a 0.2 que soporta `minicpm5_moe`; requiere rama `develop` hasta la siguiente release. No se mencionan vLLM, llama.cpp en modo nativo para este archivo JNS, TGI, Ollama ni otras herramientas, aunque llama.cpp se usa como referencia de verificacion.
- Latencia y throughput: no disponibles. El autor declara que no se han medido cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prabanta-dev/MiniCPM5-15B-A2.5B-JNS | 15B totales, 2,5B activos (MoE) | No disponible | JNS | Apache-2.0 | Hugging Face, 0 descargas; solo Janas-LLM |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2,5B activos (MoE) | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base oficial) |
| openbmb/MiniCPM5-15B-A2.5B-GGUF | 15B totales, 2,5B activos (MoE) | No disponible | GGUF (incluye Q4_K_M) | Apache-2.0 | Hugging Face; compatible con llama.cpp y motores GGUF |

La comparativa con otros modelos de la misma categoria queda limitada a las tres variantes anteriores, que son el propio origen y el formato original de este archivo; no se dispone de datos de benchmarks ni de contexto que permitan comparar con alternativas MoE de otros desarrolladores.

## Limitaciones y advertencias

- Incompatibilidad de version: el modelo no funciona con la release actual de Janas y Brebus (2026-12-28) ni con anteriores; exige compilar la rama `develop` o esperar a la siguiente release.
- Exclusividad de formato: los archivos JNS solo los lee Janas-LLM. Para usarlo en vLLM, llama.cpp, Ollama u otros motores hay que usar el GGUF original de OpenBMB.
- Sensibilidad del router: diferencias en la implementacion de la sigmoide (un bit en la comparacion) desplazan el token mas probable entre 289 y 296 y entre 290 y 292 en las conversaciones de prueba; esto implica que implementaciones no identicas pueden divergir.
- Ausencia de mediciones de rendimiento: no hay datos publicados de latencia, throughput ni calidad en tareas estandar.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados; el modelo base no publica, en esta ficha, analisis de sesgos.
- Idiomas soportados: no declarados mas alla de la prueba de tokenizacion con nueve sistemas de escritura.
- Licencia: Apache-2.0, tanto para estos pesos como para el original, con atribucion obligatoria a OpenBMB y aviso de obra modificada; la licencia del motor Janas (GPL-3.0-or-later) no se aplica a los archivos de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prabanta-dev/MiniCPM5-15B-A2.5B-JNS
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF de origen: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Repositorio del motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
