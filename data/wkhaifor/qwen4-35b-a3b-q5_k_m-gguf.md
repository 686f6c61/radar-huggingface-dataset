# wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Q5_K_M-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario wkhaifor en Hugging Face. El modelo original es un transformer de tipo mezcla de expertos (MoE) con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto. Esta version aplica cuantizacion Q5_K_M al cuerpo principal y Q8_0 a la tabla de embeddings n-gram (PLE) independiente, reduciendo el peso conjunto de 111,09 GB en BF16 a 46,79 GB (un 57,88 % menos).

La peculiaridad de esta publicacion es que el modelo se distribuye en dos ficheros GGUF que deben cargarse de forma conjunta mediante `llama.cpp`: el cuerpo MoE (`-m`) y la tabla PLE externa (`--ple`), que anade unos 20.000 millones de parametros adicionales almacenados en Q8_0. Es relevante ahora porque permite ejecutar un modelo MoE de 35B en hardware de un solo nodo con mucha menos memoria que la version BF16, aunque sigue siendo un despliegue exigente. La licencia declarada es Apache 2.0. No se dispone de informacion sobre la longitud de contexto oficial del modelo base en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embeddings n-gram externos (PLE) |
| Parametros totales | 20.480.458.752 (según metadatos del Hub para el cuerpo); la model card indica 35B en el cuerpo y ~20B adicionales en la tabla PLE |
| Parametros activos | ~3B (según el sufijo A3B; no confirmado en los datos disponibles) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa 16.384 tokens) |
| Tipos de cuantizacion | Q5_K_M (cuerpo), Q8_0 (tabla PLE), BF16 y F32 en algunos tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: cuerpo + PLE) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales, con unos 3.000 millones activos por token. Ademas, integra en la capa 2 una tabla de embeddings n-gram (binaria y ternaria) denominada PLE, con unos 20.000 millones de parametros adicionales que se consultan durante la inferencia. Esta tabla se almacena por separado en esta cuantizacion y debe cargarse con el parametro `--ple` de `llama.cpp`.

Esta version no incluye el proyector de vision ni el modulo de prediccion multi-token (MTP) del modelo original; solo cubre entrada y generacion de texto. La cuantizacion se realizo con `llama-quantize` e `llama-imatrix`: se genero una matriz de importancia con 256 bloques de 2.048 tokens (524.288 tokens en total) procedentes de un corpus de calibracion con mezcla de chino (29,90 %), peticiones de herramientas (25,03 %), codigo (19,98 %), ingles general (14,98 %) y matematicas (10,10 %). El cuerpo principal se cuantizo a Q5_K_M; la tabla PLE se convirtio de forma independiente a Q8_0. Se forzo el tensor de convolucion del PLE (`blk.1.ple_conv1d.weight`) a BF16 y se verifico byte a byte. El cuerpo contiene 881 tensores: 455 Q5_K, 81 Q6_K, 21 BF16 y 324 F32.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento configurable (`enable_thinking`, `reasoning_effort`).
- Resolucion de problemas matematicos y tareas de conocimiento general (segun los benchmarks aportados).
- Prompt de chat compatible con la interfaz OpenAI (`/v1/chat/completions`) mediante plantilla Jinja (`--jinja`).
- Soporte de tool calling: no evaluado en esta version, aunque el modelo original y la calibracion lo consideran.
- Capacidades multilingues: no disponibles en los datos; la calibracion incluye chino e ingles.
- Capacidad de agentes y razonamiento multi-paso: no disponible en esta informacion.
- Vision: no incluida en este paquete (sin proyector visual).
- Prediccion multi-token (MTP): no incluida en este paquete.
- Ejecucion local con `llama.cpp` (build b13435 o compatible).

## Casos de uso

- Chat local en una estacion de trabajo con GPU de alta capacidad: con los dos GGUF cargados mediante `llama-server` y un contexto de 16.384 tokens, se puede servir un endpoint compatible con OpenAI para aplicaciones de texto.
- Prototipado de asistentes de razonamiento: el modo de pensamiento ajustable permite comparar respuestas con razonamiento activado o desactivado para evaluar calidad frente a coste.
- Asistencia en analisis de documentos largos: la ventana de 16.384 tokens en la configuracion recomendada permite procesar informes extensos en una sola pasada.
- Generacion de codigo en local: el modelo soporta instrucciones tecnicas y la calibracion incluye codigo, por lo que puede usarse en asistentes de programacion fuera de la nube.
- Investigacion sobre cuantizacion MoE: la publicacion de las recetas, las matrices de importancia y los resultados de eval son un caso practico para estudiar el impacto de la calibracion en tokens.
- Evaluacion de rendimiento en hardware Blackwell: el modelo se ha validado en una RTX PRO 6000 de 96 GB, por lo que sirve como carga de referencia para medir throughput en GPU de gran memoria.
- Despliegue con privacidad de datos: al ejecutarse en local con `--host 127.0.0.1`, evita enviar prompts a servicios externos.

## Benchmarks y rendimiento

Resultados de evaluacion aportados por el autor (EvalScope 1.16.0, 2026-12-19, 552 preguntas por variante, temperatura 0, sin razonamiento):

| Benchmark | Preguntas | R (BF16) | B (Q5 sin calibrar) | A (esta version) | Ganancia A vs B |
|---|---:|---:|---:|---:|---:|
| MMLU | 228 | 86,85 % | 85,96 % | 88,59 % | +6 preguntas |
| CMMLU | 268 | 90,30 % | 90,67 % | 90,67 % | 0 preguntas |
| GSM8K | 56 | 94,64 % | 94,64 % | 96,43 % | +1 pregunta |

En el conjunto de 552 preguntas, la version A acerto 499 frente a 492 de la B. Los datos son de una muestra pequena (4 preguntas por materia en MMLU y 56 en GSM8K) y no permiten inferir una mejora global.

## Requisitos de hardware

- VRAM estimada: los dos ficheros suman 46,79 GB en disco (unos 43,58 GiB); a ello hay que anadir KV cache y buffers de computo segun el numero de capas descargadas a GPU y la longitud de contexto.
- Validado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con `-ngl 99`, 1 concurrente y contexto de 16.384.
- No cabe en GPUs de consumo de 24 GB ni 32 GB sin reducir contexto o descargar capas a CPU; no se han probado configuraciones parciales.
- Despliegue con `llama.cpp` (build b13435 o compatible): `llama-server` con los flags `-m`, `--ple`, `-ngl`, `-c`, `-ub 256`, `--jinja`, `--fit off` y `--cache-ram 0`.
- Latencia y throughput: no medidos en la informacion disponible.
- Requiere descargar ambos GGUF y comprobar `SHA256SUMS` antes de lanzar el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | ~35B cuerpo + ~20B PLE | no disponible | Apache 2.0 | binario original | Referencia sin cuantizar; 111,09 GB |
| Qwen4-35B-A3B (esta version Q5_K_M + PLE Q8_0) | ~35B cuerpo + ~20B PLE | no disponible | Apache 2.0 | GGUF (2 ficheros) | 46,79 GB, ~57,88 % menos que BF16 |
| Otros modelos MoE de 30-40B (por ejemplo Mixtral 8x7B) | ~47B | 32K | Apache 2.0 | GGUF | no evaluado con estos datos |

No se dispone de mas comparativas con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo distribuido aqui es una cuantizacion comunitaria, no oficial; los resultados pueden diferir del modelo base.
- Los benchmarks se basan en muestras pequenas (228, 268 y 56 preguntas) y no se ha evaluado la calidad en contexto largo, tool calling ni concurrencia.
- El contexto maximo efectivo no esta documentado; la configuracion recomendada usa 16.384 tokens.
- Se requiere una version reciente de `llama.cpp` con soporte de `--ple`; builds antiguos fallaran al cargar.
- El paquete omite vision y MTP, por lo que no sirve para tareas multimodales ni para prediccion multi-token.
- Riesgo de alucinacion: no evaluado en esta version; los modelos MoE de este tamano pueden presentarlo en tareas abiertas.
- Sesgos: no se han publicado analisis de sesgos.
- Licencia Apache 2.0 permite uso comercial y modificaciones, siempre manteniendo avisos y el fichero de licencia; no se han documentado restricciones adicionales.
- El fichero PLE ocupa 21,76 GB por si solo; es imprescindible cargarlo, no es opcional.
- Los datos de parametros son discrepantes: el Hub informa 20.480.458.752 para el cuerpo y la model card indica 35B en el cuerpo mas ~20B en PLE.

## Enlaces

- [Qwen4-35B-A3B-Q5_K_M-GGUF (Hugging Face)](https://huggingface.co/wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF)
- [Qwen/Qwen4-35B-A3B (modelo base en ModelScope)](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B)
- [llama.cpp (build de referencia)](https://github.com/ggml-org/llama.cpp/tree/0c93da0d76cbbb62489684e048407cfeff73bd31)
- [eaddario/imatrix-calibration (corpus de calibracion)](https://huggingface.co/datasets/eaddario/imatrix-calibration)
- SHA256SUMS, recipe.json y public-scores.json: disponibles en el repositorio de Hugging Face.
