# steampunque/gemma-4-26B-A4B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-26B-A4B-it-MP-GGUF` es una cuantizacion en GGUF de precision mixta del modelo `google/gemma-4-26B-A4B-it`, un modelo MoE (mixture of experts) multimodal y con capacidades de razonamiento publicado por Google. El autor del repositorio, steampunque, aplica una cuantizacion por capas con niveles K en lugar de IQ, con el objetivo de mantener el rendimiento del modelo original reduciendo el tamano de los pesos, y ofrece varias variantes (Q4_E_H, Q4_P_H, Q6_K_H) con distintos compromisos de tamano y calidad.

El modelo base combina una arquitectura MoE con capas recurrentes/SSM (el mapeo de nombres de tensores incluye `ssm`, `attn_q`, `ffn_gate_up_exps`, entre otros), cuenta con capacidades de vision y emplea RL para entrenar sus capacidades de razonamiento. El repositorio incluye tambien el proyector multimodal (`mmproj`) y referencias a asistentes MTP para decodificacion especulativa, lo que reduce la latencia de generacion en entornos de inferencia local.

La relevancia de esta cuantizacion radica en que permite ejecutar un modelo de 26B de parametros totales (con un numero menor de parametros activos en cada paso por su naturaleza MoE) en tarjetas consumer de 24 GB de VRAM, manteniendo tamaños de contexto amplios gracias a las variantes de menor tamano como Q6_K_H o Q4_P_H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas SSM/recurrentes y atencion; multimodal (vision) |
| Parametros totales | 26B (segun nombre del modelo); "A4B" indica ~4B activos |
| Parametros activos | ~4B (interpretado del sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_E_H, Q4_P_H, Q6_K_H, Q4_K_M, Q6_K (variantes GGUF), MTP assistant Q4_E_H |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un modelo MoE con componentes de vision, disenado para procesar imagenes y texto y generar respuestas textuales. El mapeo de tensores presente en la cuantizacion confirma la existencia de capas de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_o`), capas SSM (`ssm`), y bloques feed-forward compuestos (`ffn_gate_up_exps`, `ffn_down_exps`, `ffn_gate`, `ffn_up`, `ffn_down`), lo cual indica una arquitectura hibrida entre atencion y mecanismos recurrentes/state space, con expertos en las capas FFN. La dimension de los expertos (`expert_feed_forward_length: 768`) y del FFN denso (`feed_forward_length: 2304`) se deduce de los flags de cuantizacion proporcionados por el autor.

El autor indica que el modelo base usa RL para razonamiento. La cuantizacion aqui presentada aplica una asignacion de niveles K por capa (Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, F16) sin usar cuantizaciones IQ, con el objetivo de evitar ralentizaciones en CPU o GPUs antiguas. No se detallan en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo DPO o RLHF especifico, salvo la mencion al uso de RL para el razonamiento.

## Capacidades

- Generacion de texto y razonamiento: el modelo puede producir cadenas de razonamiento usando un bloque de "think" si se activa mediante el token especial `<|think|>` en el prompt de sistema.
- Vision: admite entradas multimodales (imagen y texto) usando el proyector multimodal (`mmproj`) incluido en el repositorio.
- Codigo: el autor indica buen rendimiento en generacion de codigo en sus pruebas con la variante Q6_K_H.
- Tool calling / funcion calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; la model card no detalla idiomas concretos.
- Capacidad de razonamiento activable mediante el token especial `<|think|>` en el prompt de sistema.
- Decodificacion especulativa: existe un asistente MTP para el modelo (Q4_E_H) que comparte contexto con el modelo principal sin sobrecarga de KV cache, con ~0.3B de parametros.

## Casos de uso

- Inferencia local en tarjetas de 24 GB: las variantes Q6_K_H o Q4_P_H, de aproximadamente 17.5 GB, caben en una RTX 3090/4090 con offload completo y permiten contextos amplios, adecuadas para desarrolladores que quieran ejecutar el modelo sin GPU de datacenter.
- Asistente multimodal en escritorio: combinando los pesos GGUF con el `mmproj`, se puede construir un asistente que responda preguntas sobre capturas de pantalla o imagenes en aplicaciones de escritorio, aprovechando la capacidad de vision.
- Generacion de codigo asistida: la cuantizacion Q6_K_H, segun el autor, obtiene buenos resultados en generacion de codigo, lo que permite integrarla en editores o terminales para autocompletado y generacion de scripts.
- Razonamiento con cadena de pensamiento: usando `<|think|>` en el prompt de sistema se obtiene un bloque de razonamiento, util para depuracion logica, resolucion de problemas matematicos o analisis de datos.
- Prototipado de agentes con decodificacion especulativa: usando el asistente MTP disponible en el repositorio se reduce la latencia, algo relevante para aplicaciones interactivas y pipelines con muchas llamadas.
- Evaluacion de cuantizaciones: para investigadores interesados en el efecto de la precision mixta por capas en modelos MoE hibridos, el repositorio ofrece datos comparativos (tamano y PPL) entre variantes Q4 y Q6.
- Clasificacion y descripcion de imagenes: el modelo puede generar descripciones textuales de imagenes o extraer informacion de documentos escaneados, utilizando el proyector multimodal.

## Benchmarks y rendimiento

El autor proporciona una comparativa de perplexity (PPL) entre variantes de cuantizacion, aunque advierte que es una "modified PPL" (detalles en la discusion del repositorio):

| Variante | Tamano (e9) | PPL modificada | Comentario |
|---|---:|---:|---|
| Q4_K_M | 16.8 | 15.1 | PPL modificada |
| Q4_E_H | 16.1 | 14.5 | PPL modificada, 0.7B menor que Q4_K_M |
| Q4_P_H | 16.7 | 14.5 | PPL modificada, tamano similar a Q4_K_M, todos los tensores K |
| Q6_K | 22.6 | 13.7 | PPL modificada |
| Q6_K_H | 17.5 | 14.2 | PPL modificada, 5 GB menor que Q6_K |

El autor senala ademas que la variante Q6_K_H "supero toda la bateria de prompts de evaluacion" con el bloque think desactivado (excepto una pregunta trampa que requirio think activado) y que Q4_P_H mejora a Q4_E_H en algunos prompts. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las variantes Q4_E_H (~16.1e9) y Q4_P_H (~16.7e9) ocupan en torno a 16-17 GB de pesos; Q6_K_H (~17.5e9) alrededor de 17-18 GB; Q4_K_M (~16.8e9) en torno a 17 GB; Q6_K (~22.6e9) por encima de 22 GB solo para pesos.
- GPU recomendadas: RTX 3090/4090 de 24 GB pueden alojar con holgura Q6_K_H, Q4_P_H o Q4_E_H, dejando espacio para KV cache y contexto amplio (el autor indica que Q6_K_H fue disenado para offload completo en 24 GB). Para Q6_K (~22.6e9) se recomienda una GPU de 32 GB o superior (A6000, A100 40 GB, H100) o bien multiples GPU.
- Cabe en consumer GPU: si, en modelos de 24 GB como RTX 3090, RTX 4090; tambien podria ejecutarse en GPUs de 32 GB del mercado consumer/workstation si la cuantizacion es menor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), llama-cpp-python, y servidores compatibles GGUF. El repositorio etiqueta el modelo como `endpoints_compatible`. Para vLLM o TGI no se ha indicado soporte especifico en la informacion disponible.
- Latencia y throughput: no disponibles; el autor menciona que el asistente MTP habilita especulacion para reducir latencia, pero no aporta cifras de throughput o tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it (original) | 26B totales, ~4B activos | no disponible | referencial (base del quant) | Apache 2.0 | HF google/gemma-4-26B-A4B-it |
| steampunque/gemma-4-26B-A4B-it-MP-GGUF | 26B totales, ~4B activos | no disponible | PPL modificada 13.7-15.1 segun variante | Apache 2.0 | HF steampunque |
| Otras cuantizaciones GGUF del mismo modelo base | similares | no disponible | no disponible | Apache 2.0 | no disponible |

No se proporcionan datos comparativos frente a otros modelos MoE de tamano similar (por ejemplo, alternativas de otros autores o familias). La comparativa mas directa disponible es la PPL entre variantes de cuantizacion ofrecida por el propio autor.

## Limitaciones y advertencias

- La "modified PPL" que reporta el autor no es una metrica estandar; los valores no son directamente comparables con PPL publicadas por otros autores o con evaluaciones de benchmarks habituales.
- Las variantes Q4 usan cuantizaciones que degradan gradualmente la calidad respecto a Q6; el autor indica que Q4_E_H y Q4_P_H superan evaluaciones de razonamiento, pero la PPL es peor que Q6_K_H en 0.5-0.8 puntos.
- La model card no especifica idiomas soportados ni el rendimiento multilingue del modelo; el uso en idiomas distintos del ingles no esta documentado en la informacion proporcionada.
- El modelo razona solo si se inserta el token especial `<|think|>` en el prompt de sistema como primer token; de lo contrario solo emite las etiquetas think vacias al inicio de la generacion, lo cual puede confundir a los usuarios.
- Riesgo de alucinacion: no se documenta en la model card; en modelos generativos de este tamano es habitual y conviene validar salidas en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base de Google (la model card del original no se incluye en la informacion proporcionada), que puede incluir politicas de uso adicionales.
- El repositorio pesa 83.7 GB en total, lo que puede complicar el almacenamiento y la descarga si se requieren todas las variantes; conviene descargar solo la variante necesaria.
- La cuantizacion Q4_P_H requiere padding de tensores FFN y flags adicionales de `--override-kv`, lo que incrementa la complejidad de despliegue frente a GGUF estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/steampunque/gemma-4-26B-A4B-it-MP-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
