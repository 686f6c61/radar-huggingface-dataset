# pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP

## Resumen

INTELLECT-4-284B-A13B-MLX-oQ4e-MTP es una cuantizacion en 4 bits (esquema oQ4e) del modelo INTELLECT-4 de Prime Intellect, publicada por el usuario pastashrimps y empaquetada para MLX/oMLX, el stack de inferencia de Apple Silicon. Sobre los pesos cuantizados se ha anadido una cabeza de prediccion destilada (MTP, multi-token prediction) que actua como decodificacion especulativa: propone los siguientes tokens y el modelo principal los verifica, lo que acelera la generacion en hardware Apple.

El modelo base es un transformer MoE de tipo DeepSeek V4 con 284B parametros totales y 13B activos por token, ventana de contexto nativa de 1.048.576 tokens y, segun el autor, una ventana de contexto nativa indicada en la configuracion de 32.768 tokens frente a 1.048.576 en su model card; el repositorio ocupa 166.7 GB en disco (166.75 GB segun la model card). Es relevante ahora porque permite ejecutar un MoE de gran escala en un Mac de 256 GB unificados mediante cuantizacion agresiva y decodificacion especulativa, algo hasta hace poco reservado a clusters con GPUs de datacenter.

La ficha advierte de que esta es una conversion comunitaria orientada a Apple Silicon: no es el checkpoint oficial y su despliegue requiere un fork concreto de oMLX con un parche de parser de salida, ya que INTELLECT-4 comparte arquitectura con DeepSeek V4 pero usa marcadores de chat y de tool calling propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 284B (declarado en la model card; recuento sin verificar por la plataforma) |
| Parametros activos | 13B por token |
| Longitud de contexto | 1.048.576 tokens nativos (1M); la configuracion JSON declara `deepseek_v4` |
| Tipos de cuantizacion | oQ4e (4 bits, formato propio de oMLX) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | MIT |
| Formato de pesos | Safetensors en 29 shards, tokenizer y `chat_template.jinja` incluidos en el mismo directorio |
| Tamanio en disco | 166.7 GB (repositorio) |
| Libreria de inferencia | MLX / oMLX (requiere oMLX 0.8.9 con PR #6832 o build equivalente) |
| Modelo base | PrimeIntellect/INTELLECT-4-BF16 |
| Cabeza MTP | Distilled prediction head de MrKingLollipop (adaptada a oQ4e) |
| Pipeline | text-generation (texto unicamente) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4 en su variante MoE: 284B parametros totales con 13B activos por token, lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano. La conversion a oQ4e reduce los pesos BF16 originales a 4 bits con el esquema de cuantizacion de oMLX, y sobre esa base se anade una cabeza MTP (multi-token prediction) que propone varios tokens candidatos que el modelo principal valida. En la practica esto funciona como decodificacion especulativa: la model card reporta que, en una prueba de generacion de 128 tokens con prompt de 32K, la cabeza propuso 87 tokens y el modelo acepto los 87 (aproximadamente 68% de la respuesta), completando la generacion en 24 ciclos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si hubo etapas de RLHF o DPO, ya que la model card disponible corresponde a la conversion comunitaria y no al modelo original. Tampoco se documentan innovaciones adicionales del base salvo el uso de arquitectura DeepSeek V4 y la ventana nativa de 1M tokens. La unica innovacion propia de esta publicacion es el empaquetado conjunto de pesos oQ4e, tokenizer, plantilla de chat y cabeza MTP en un unico directorio para oMLX.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat gestionado por `chat_template.jinja`.
- Razonamiento de multiples pasos con etiquetas think segun la model card (el modelo puede gastar tokens de razonamiento antes de la respuesta visible).
- Tool calling / function calling, con marcadores propios distintos a los de DeepSeek V4, que requieren el parser de salida `intellect4` en el servidor.
- Uso en agentes: la model card menciona la necesidad de que el cliente suministre y ejecute las herramientas solicitadas por el modelo.
- Decodificacion especulativa mediante la cabeza MTP incluida ("Lightning MTP"), seleccionable en oMLX.
- Contexto nativo de 1M tokens compartido entre prompt, historial y respuesta (la model card declara el maximo; las pruebas practicas documentadas llegan a 65.536 tokens).
- Sin capacidades de vision ni audio: el modelo es text only.

## Casos de uso

- Analisis de documentacion extensa en local: con hasta 1M tokens de ventana nativa y 65K ya probados por el autor, el modelo puede cargar contratos, informes o papers completos en un Mac de 256 GB sin dividir el texto en trozos y sin depender de la nube.
- Asistentes de programacion sobre repositorios grandes: la ventana de contexto permite incluir varios ficheros a la vez; el soporte de tool calling permite al agente leer ficheros, ejecutar comandos y editar codigo, y la cabeza MTP acelera la generacion cuando el modelo reescribe fragmentos ya presentes en el historial (el autor observo hasta 72 tokens/s por esta razon).
- Automatizacion de flujos de agentes en entornos con requisitos de privacidad: al ejecutarse en Apple Silicon con MLX y licencia MIT, puede desplegarse en un Mac de escritorio o servidor M5 Ultra sin enviar datos a terceros.
- Generacion asistida en tareas de escritura tecnica y traduccion inversionada: el modelo trabaja solo en ingles, pero puede usarse como motor de redaccion o revision con prompts de sistema que fijen estilo y formato.
- Prototipado de pipelines de tool calling: la plantilla y el parser `intellect4` permiten validar integraciones con clientes como oMLX antes de trasladar el flujo a un despliegue en GPU con el modelo BF16.
- Experimentacion en investigacion sobre decodificacion especulativa: la model card documenta como activar y desactivar la cabeza MTP y como medir su impacto, lo que permite reproducir comparativas de velocidad con el mismo prompt y muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente mediciones de velocidad de oMLX Bench en un M5 Ultra de 256 GB, 128 tokens generados y 0 tokens de prompt en cache:

| Tokens de prompt | Prefill (tokens/s) | Generacion (tokens/s) | Primer token |
|---:|---:|---:|---:|
| 1.024 | 1.254,3 | 46,2 | 0,82 s |
| 4.096 | 1.609,7 | 49,6 | 2,54 s |
| 8.192 | 1.653,2 | 51,2 | 4,96 s |
| 16.384 | 1.607,5 | 52,3 | 10,19 s |
| 32.768 | 1.505,7 | 72,0 | 21,76 s |
| 65.536 | 1.301,8 | 46,3 | 50,34 s |

El pico de 72 tokens/s en 32K se debe a la reutilizacion de texto repetido por la cabeza MTP (87 tokens propuestos, 87 aceptados, 68% de la respuesta, 24 ciclos de generacion), no al tamano del prompt. El rango planificable que recomienda el autor es de 46 a 52 tokens/s. No hay comparativa de calidad frente a BF16.

## Requisitos de hardware

- Memoria unificada: aproximadamente 155,6 GiB para el modelo cargado y 163,05 GiB estimados antes de cargar, segun oMLX en un M5 Ultra de 256 GB. Se recomienda 256 GB para dejar margen a macOS, cache de prompt y buffers de trabajo.
- GPU recomendadas: Apple Silicon de gran memoria unificada (M5 Ultra con 256 GB documentado por el autor); con GPUs de datacenter se usaria el checkpoint BF16 original (no disponible en este repo).
- Cabe en GPU de consumo: no en el sentido habitual; el modelo no cabe en tarjetas de 24/48 GB. Cabria en configuraciones multi-GPU de datacenter, pero esta conversion esta orientada a MLX.
- Opciones de despliegue: oMLX 0.8.9 con el parche PR #6832 (o build equivalente que reconozca el formato de chat INTELLECT-4). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: prefill de 1.250 a 1.650 tokens/s segun la tabla anterior; generacion de 46 a 52 tokens/s con picos de 72 en casos de texto repetido; primer token entre 0,82 s (prompt de 1K) y 50,34 s (prompt de 65K).
- Configuracion inicial recomendada por el autor: Lightning MTP activada, profundidad adaptativa maxima de 3 tokens (profundidad fija desactivada), contexto nativo de 1.048.576, temperatura 1,0, top-p 0,95, Trust Remote Code desactivado, DFlash y TurboQuant KV desactivados si estan habilitados.
- Descarga: los 166,7 GB completos deben estar presentes, incluidos los 29 shards, `chat_template.jinja`, el tokenizer y los ficheros de configuracion e indice.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP | 284B totales, 13B activos | 1M nativo (max. probado 65K) | MIT | Este repositorio, 166,7 GB, MLX/oMLX |
| PrimeIntellect/INTELLECT-4-BF16 | 284B totales, 13B activos | 1M nativo | MIT (segun este repo) | Checkpoint BF16 de referencia del que parte esta conversion |
| MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP | 284B totales, 13B activos | no disponible | no disponible | Version oQ2.5e con MTP del que se toma la cabeza predictiva |

No se dispone de datos de rendimiento comparativos entre estas tres variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria, no el checkpoint oficial; el autor la construyo para su propio Mac de 256 GB y no garantiza validacion fuera de ese entorno.
- Requiere un fork o build parcheado de oMLX (PR #6832). Con oMLX 0.8.9 sin parche los pesos cargan pero el formato de chat puede interpretarse mal, apareciendo etiquetas crudas como `<｜user｜>` o `<｜content｜>` en la respuesta.
- La plantilla de chat y los marcadores de tool calling son propios de INTELLECT-4 y no los de DeepSeek V4; no hay que modificar `deepseek_v4` en `config.json`.
- Solo ingles: no hay soporte declarado de espanol u otros idiomas.
- Modelo exclusivamente de texto, sin vision ni audio.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de calidad frente al BF16 original.
- Ventana de 1M tokens declarada pero solo probada hasta 65.536 tokens; el autor no ha medido memoria, velocidad ni calidad a 1M. Incrementar el contexto exige vigilar la presion de memoria.
- La decodificacion especulativa se desactiva al hacer batch de dos o mas peticiones en la build utilizada por el autor.
- La cabeza MTP acelera especialmente la generacion cuando el texto repite contenido ya visto; fuera de ese caso el rendimiento vuelve al rango de 46-52 tokens/s.
- Si la respuesta aparece en blanco, el presupuesto de tokens puede haberse consumido en razonamiento; se recomienda ampliar el limite de salida o reducir el esfuerzo de razonamiento.
- Licencia MIT para el empaquetado, pero las condiciones de las cabezas MTP y de los pesos originales deben verificarse en sus repositorios de origen antes de uso comercial.
- Despliegue no trivial: 166,7 GB de descarga, 256 GB de memoria unificada recomendada y necesidad de ejecutar y verificar el parser de salida y la activacion de Lightning MTP en los logs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP
- Modelo base BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Revision concreta del modelo base usada por el autor: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16/tree/58313449747bdb16817b8d736a780a82533f065b
- Repositorio de la cabeza MTP y plantilla de chat: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP
- Revision concreta de la cabeza MTP: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP/tree/04efd5e6115adc6f5fc3b0b8b02704fd6ca9ccb5
- PR de oMLX para el formato INTELLECT-4: https://github.com/jundot/omlx/pull/6832
- Guia de descarga y configuracion: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/OMLX_SETUP.md
- Sumas de verificacion SHA256: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/SHA256SUMS
