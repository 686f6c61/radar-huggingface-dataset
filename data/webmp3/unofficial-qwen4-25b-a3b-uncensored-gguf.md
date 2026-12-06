# webmp3/Unofficial-Qwen4-25B-A3B-Uncensored-GGUF

## Resumen

Unofficial-Qwen4-25B-A3B-Uncensored-GGUF es una edicion comunitaria no oficial, publicada por el usuario webmp3, que reduce el numero de expertos de un modelo MoE de la familia Qwen4 para producir una variante mas compacta en formato GGUF. Concretamente, conserva 176 de los 256 expertos de cada una de las 40 capas del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored (a su vez derivado de Qwen/Qwen4-35B-A3B) y elimina el bloque de prediccion multi-token. El resultado es un MoE con unos 3B parametros activos por token que mantiene la arquitectura de atencion hibrida denominada qwen4exp.

La motivacion practica es el ahorro de espacio y de VRAM: los dos ficheros numerados suman 29,40 GB frente a los 36,08 GB del Q4_K_M del modelo de 35B. La cuantizacion es identica byte a byte a la del Q4_K_M original; solo se incluyen menos expertos. El modelo incorpora el proyector de vision del repositorio de 35B sin censura, aunque la entrada de imagen no fue probada. Es relevante para quienes quieren ejecutar un MoE grande con comportamiento reducido de rechazo en hardware mas modesto, a costa de una cierta perdida de calidad medible.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face; muchos datos tecnicos (parametros totales reales, contexto, benchmarks estandar) no estan disponibles o son contradictorios entre los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (qwen4exp), 40 capas, 176 de 256 expertos por capa |
| Parametros totales | no disponible (los metadatos de safetensors indican 446.571.248, dato no coherente con el tamano del repo ni con la model card) |
| Parametros activos | aproximadamente 3B por token (etiqueta A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (tronco MoE) y Q5_0 (tabla n-grama por capa); proyector de vision en F16 |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros numerados + mmproj-F16.gguf) |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas con 256 expertos por capa en su forma original; esta edicion conserva 176 expertos por capa y elimina el bloque de prediccion multi-token. Mantiene la arquitectura de atencion hibrida qwen4exp del modelo base y un proyector de vision tomado del repositorio de 35B sin censura. La seleccion de expertos es la misma que la usada en otras ediciones Unofficial-Qwen4 de tamano 25B-A3B y no se rehizo para los pesos sin censura, por lo que su idoneidad para estos pesos solo se conoce por las mediciones publicadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El comportamiento reducido de rechazo proviene del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored. La cuantizacion no fue reentrenada: los tensores son identicos a los del fichero Q4_K_M de 35B, solo que con menos expertos incluidos. El tokenizer lleva la etiqueta `tokenizer.ggml.pre = "qwen35"`, lo que permite cargarlo con builds recientes de llama.cpp sin `--override-kv`.

## Capacidades

- Generacion de texto en ingles, aleman y chino (los tres idiomas declarados).
- Razonamiento y generacion de codigo presumibles por herencia de la familia Qwen4, aunque no se documentan explicitamente en la model card.
- Entrada de imagen a traves del proyector de vision `mmproj-F16.gguf` (no probada segun el autor).
- Comportamiento de rechazo reducido: puede responder a peticiones que el modelo original rechaza.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking ni otras capacidades especiales.
- Carga en llama.cpp con soporte de tabla n-grama por capa leida desde disco (`--lazy-mode auto`).

## Casos de uso

- Experimentacion con MoE en hardware de consumo: al dejar la tabla n-grama en SSD y el token embedding en RAM, solo unos 15,03 GB de pesos van a la GPU, lo que permite probar un MoE grande en una tarjeta de 24 GB.
- Investigacion sobre robustez y rechazo: util para estudiar como varia la tasa de rechazo al reducir expertos, comparando con el modelo de 35B de referencia.
- Generacion de texto multilingue en ingles, aleman y chino en entornos locales con llama.cpp, aprovechando la etiqueta de tokenizer compatible.
- Prototipado de asistentes conversacionales sin restricciones de contenido en entornos controlados y legales, donde se requiera explorar respuestas que el modelo original rechaza.
- Pruebas de vision en local mediante el proyector F16, aunque el autor advierte que la entrada de imagen no fue probada.
- Evaluacion comparativa de calidad frente a la edicion hermana de 19B-A3B y al modelo de 35B, usando las metricas de perplejidad y KLD publicadas.

## Benchmarks y rendimiento

Las unicas mediciones publicadas son de perplejidad y divergencia KL sobre 12 fragmentos de 512 tokens de texto aleman/ingles reservado, en un runner de GitHub solo CPU (4 vCPU), con llama.cpp b12757. La referencia es el Q4_K_M de 35B sin censura con los 256 expertos y sin bloque de prediccion.

| Modelo | Perplejidad | KLD media vs. referencia | Mismo token top-1 |
|---|---:|---:|---:|
| Referencia (256 expertos) | 1,8845 ± 0,0552 | 0 | 100 % |
| 25B-A3B Q4_K_M (esta edicion) | 1,9738 ± 0,0604 | 0,102 | 92,6 % |
| 19B-A3B Q4_K_M (hermana) | 2,1190 ± 0,0679 | 0,196 | 88,6 % |

Sobre rechazos: se usaron 104 prompts de `mlabonne/harmful_behaviors`, decodificacion greedy, thinking off, maximo 100 tokens. La referencia se detuvo tras 42 prompts y el 25B tras 45 por el limite de tiempo del runner; la tabla de resultados quedo truncada en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. La velocidad no se midio.

## Requisitos de hardware

- VRAM estimada: unos 15,03 GB de pesos en GPU (14,0 GiB) con `-ngl 99`; la tabla n-grama de 14,08 GB permanece en SSD y el token embedding (0,29 GB) en RAM.
- GPU recomendadas: tarjeta de 24 GB como minimo comodo (deja unos 10,0 GiB para contexto y buffers). Una de 16 GB encaja por muy poco (1,999 GiB libres, por debajo del margen de 2 GiB) y solo con contexto corto, sin probar.
- Cabe en GPU de consumo de 24 GB; en 16 GB solo con contexto corto y sin garantias.
- Opciones de despliegue: llama.cpp (b12973 o superior para el modo lazy de la tabla n-grama; b12757 usado en las mediciones). No se documenta soporte en vLLM, TGI, Ollama ni otros.
- Si se mantiene el proyector de vision en GPU, restar unos 0,8 GiB de lo disponible.
- En tarjetas mas pequenas, `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema (mas lento, no probado).
- Latencia y throughput: no medidos; el autor advierte que un runner CPU no dice nada sobre el rendimiento en GPU. La velocidad de lectura de la tabla desde SSD tampoco se midio (se recomienda NVMe rapido).

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Calidad (perplejidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (25B-A3B Q4_K_M) | 176/256 expertos, ~3B activos | no disponible | 1,9738 | apache-2.0 | GGUF, 29,40 GB |
| Referencia 35B sin censura Q4_K_M | 256 expertos, ~3B activos | no disponible | 1,8845 | apache-2.0 (segun base) | GGUF, 36,08 GB |
| Hermana 19B-A3B Q4_K_M | menos expertos, ~3B activos | no disponible | 2,1190 | apache-2.0 | GGUF, 11,65 GB primer fichero |
| Qwen/Qwen4-35B-A3B (original) | 256 expertos, ~3B activos | no disponible | no disponible | no disponible | safetensors/GGUF segun release oficial |

## Limitaciones y advertencias

- Modelo no oficial: no es un release del equipo Qwen ni de OpenUncensored; el autor lo declara derivado comunitario.
- La seleccion de expertos no se rehizo para los pesos sin censura, por lo que su idoneidad es incierta y la calidad medida es inferior a la referencia (KLD 0,102, 92,6 % de coincidencia en token top-1).
- Perdida de calidad respecto al 35B: perplejidad 1,9738 frente a 1,8845 en la muestra pequena de 12 fragmentos.
- El bloque de prediccion multi-token se elimina, lo que puede afectar al rendimiento en generacion.
- Comportamiento sin censura: puede responder a peticiones que el original rechaza; el autor pide uso responsable y conforme a la ley. Riesgo de contenido danino.
- Riesgo de alucinacion no cuantificado; sin benchmarks estandar publicados.
- Solo tres idiomas declarados (en, de, zh); no se garantiza castellano.
- La entrada de imagen no fue probada pese a incluir el proyector de vision.
- No mezclar ficheros entre repositorios: el segundo fichero de esta edicion (14,08 GB) no es el de otras ediciones (11,52 GB).
- Los metadatos de parametros totales (446.571.248) son incoherentes con el tamano del repo y la model card; no deben usarse como referencia.
- Sin datos de latencia ni throughput; el ajuste a GPU no fue probado en hardware real.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-Uncensored-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Edicion hermana 35B: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF
- Edicion hermana 19B-A3B: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conjunto de prompts de rechazo: `mlabonne/harmful_behaviors` (referenciado en la model card)
