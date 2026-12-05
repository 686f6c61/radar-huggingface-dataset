# sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4

## Resumen

Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario sandpies. Se trata de una variante de Qwen4 con arquitectura MoE (mezcla de expertos) de 35B de parametros nominales y 3B activos por token, afinada para eliminar el alineamiento de seguridad del modelo original (uncensored). La cuantizacion se ha realizado con NVIDIA ModelOpt 0.48.0 sobre una GPU RTX PRO 6000 Blackwell de 96 GB, calibrando directamente sobre los pesos BF16 sin censura.

El checkpoint conserva intactos los 31 tensores nativos `mtp.*` (multi-token prediction) y mantiene sin cuantizar en BF16 la tabla n-gram PLE de 20B, mientras que solo los expertos enrutados del MoE se cuantizan a NVFP4. El resultado es un artefacto de 67,4 GB pensado para despliegue en vLLM, SGLang, TensorRT-LLM y el conversor Basalt, que permite ejecutar un modelo MoE de gran tamano con requisitos de VRAM reducidos respecto al BF16 original.

Es relevante ahora porque combina tres tendencias: cuantizacion de precision muy baja (4 bits FP) calibrada por dominio, modelos MoE con pocos parametros activos para inferencia eficiente, y variantes sin censura para investigacion sobre alineamiento y robustez. No obstante, el modelo no tiene descargas ni validacion publica en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con multi-token prediction (MTP), hyper-connections y vision tower |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; nombre comercial 35B-A3B) |
| Parametros activos | no disponible (el nombre indica ~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group_size=16) + BF16 (densas, atencion, lm_head, vision tower, MTP, tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo qwen4_moe con 40 capas y 256 expertos por capa en las proyecciones enrutadas, ademas de una tabla n-gram PLE de 20B parametros, hyper-connections, un tower de vision y 31 tensores de multi-token prediction (MTP). La variante OpenUncensored se presenta como un ajuste que elimina el alineamiento de seguridad del Qwen4 original, aunque no se detalla en la informacion disponible el dataset ni el metodo de entrenamiento empleado para dicho desalineamiento.

La cuantizacion se realizo con NVIDIA ModelOpt 0.48.0 (torch 2.15.0+cu132) sobre una RTX PRO 6000 Blackwell de 96 GB, con un conjunto de calibracion de 512 secuencias empaquetadas de 1.024 tokens (524.288 tokens en total), balanceado a cuatro bandas: prosa general (wikitext-103-raw-v1), codigo e instrucciones tecnicas (CodeAlpaca-20k), matematicas y razonamiento chain-of-thought (GSM8K) y chat multi-turno (ultrachat_200k). Solo los expertos enrutados se cuantizan a NVFP4 (23.068 cuantizadores), mientras que la tabla PLE de 20B se mantiene en BF16 para que Basalt la convierta directamente a Q8_0 sin pasar por FP8 intermedio. El checkpoint resultante ocupa 67,4 GB y se distribuye en cuatro shards: el primero (~42 GB) contiene la tabla PLE en BF16 y los tres restantes (~25,3 GB) los expertos NVFP4 junto con las capas densas, el vision tower y los tensores MTP en BF16.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del Qwen4 base.
- Codigo y matematicas: el conjunto de calibracion incluye CodeAlpaca y GSM8K, lo que sugiere capacidad para generacion de codigo y razonamiento aritmetico.
- Vision: el checkpoint conserva el vision tower en BF16, por lo que mantiene capacidades multimodales de imagen.
- Multi-token prediction (MTP): los 31 tensores `mtp.*` se preservan, lo que habilita decodificacion especulativa y aceleracion de inferencia.
- Modo sin censura: el ajuste OpenUncensored elimina las restricciones de seguridad del modelo original, permitiendo respuestas sin rechazo.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Etiquetas think: la model card no menciona modo de razonamiento explicito, por lo que no se confirma.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de seguridad, comparando respuestas con la version alineada para analizar sesgos y riesgos.
- Despliegue de inferencia eficiente en GPU de 96 GB: gracias a la cuantizacion NVFP4 de los expertos, el checkpoint cabe en una RTX PRO 6000 Blackwell y permite servir un MoE de ~57B parametros con un solo acelerador.
- Generacion de codigo en pipelines internos: la calibracion incluye CodeAlpaca, lo que lo hace adecuado para tareas de autocompletado y generacion de codigo en entornos controlados donde la censura no es un requisito.
- Razonamiento matematico asistido: con calibracion en GSM8K, puede emplearse en sistemas de resolucion de problemas paso a paso y verificacion de cadenas de razonamiento.
- Procesamiento de documentos con imagenes: el vision tower en BF16 permite tareas de OCR, descripcion de imagenes y extraccion de informacion de documentos escaneados.
- Aceleracion con decodificacion especulativa: los tensores MTP permiten implementar decodificacion especulativa en vLLM o SGLang para aumentar el throughput en produccion.
- Experimentacion con cuantizacion NVFP4: sirve como referencia para evaluar la perdida de calidad de NVFP4 frente a BF16 en modelos MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 67,4 GB en disco; en inferencia con NVFP4 se requiere aproximadamente 70-80 GB de VRAM considerando el cache KV, aunque no se dispone de cifras oficiales.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), usada para la calibracion; tambien cabria en A100 80 GB o H100 80 GB, aunque no confirmado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en su configuracion completa; requeriria conversion a formatos mas agresivos no disponibles en este repo.
- Opciones de despliegue: vLLM, SGLang, TensorRT-LLM y Basalt tools/convert/convert.py, segun la model card.
- Packs listos para ejecutar: sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4-Basalt (canonico y --dense-q8-0, con DFlash 2 + MTP + Vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4 | ~56,8B totales (MoE) | no disponible | NVFP4 + BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~56,8B totales (MoE) | no disponible | BF16 | no disponible | Hugging Face |
| Qwen4-35B-A3B (original alineado) | ~56,8B totales (MoE) | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento ni de especificaciones completas de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el ajuste OpenUncensored elimina los filtros de seguridad, por lo que puede generar contenido danino, ilegal o sesgado; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Sin validacion publica: 0 descargas y 0 likes en el momento de la ficha, sin benchmarks ni evaluaciones independientes que confirmen la calidad tras la cuantizacion NVFP4.
- Perdida de precision: la cuantizacion NVFP4 de los expertos puede degradar ligeramente la calidad respecto al BF16 original, especialmente en tareas fuera de la distribucion de calibracion (wikitext, CodeAlpaca, GSM8K, ultrachat).
- Idiomas y contexto no documentados: se desconoce la longitud de contexto soportada y la cobertura linguistica real.
- Requisitos de hardware elevados: 67,4 GB de checkpoint y necesidad de GPU profesional de 80-96 GB; no desplegable en GPU de consumo.
- Licencia Apache 2.0 declarada, pero el modelo base no documenta su licencia en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Riesgo de alucinacion: inherente a los LLM y potencialmente agravado por la falta de alineamiento y por la cuantizacion agresiva.
- Dependencia de tooling especifico: el despliegue requiere vLLM, SGLang, TensorRT-LLM o Basalt; no se garantiza compatibilidad con llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Packs Basalt listos para ejecutar: https://huggingface.co/sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4-Basalt
- NVIDIA ModelOpt: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
