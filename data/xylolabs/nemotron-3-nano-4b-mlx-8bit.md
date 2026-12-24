# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs el 7 de diciembre de 2026. El modelo original lo desarrolla NVIDIA, y esta variante tiene como objetivo permitir la ejecucion local en Apple Silicon (macOS) mediante el framework MLX, algo que el checkpoint BF16 original no ofrece de forma nativa.

La cuantizacion utiliza una combinacion de OBS y GPTQ para las matrices de pesos, dentro de la arquitectura Nemotron H (identificador `nemotron_h` en los tags y ficheros `modeling_nemotron_h.py` y `configuration_nemotron_h.py`). El repo pesa 4,2 GB, lo que encaja con un modelo de aproximadamente 4.000 millones de parametros en 8 bits mas ligeros metadatos, aunque el recuento de parametros no esta verificado en la informacion disponible.

Su relevancia actual es doble: por un lado, ofrece un modelo de razonamiento y generacion de texto de 4B cuantizado a 8 bits con una perdida de fidelidad muy baja respecto al BF16 (KL de 0,000684 en WikiText-2); por otro, democratiza su uso en equipos Apple con MLX, una alternativa cada vez mas popular a llama.cpp para cuantizaciones de 4 u 8 bits en chip unificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (identificador `nemotron_h`; transformer segun los ficheros de modelado) |
| Parametros totales | 4B nominales (recuento sin verificar; no disponible el detalle exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX); existen variantes 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License (pesos) + Apache-2.0 para `configuration_nemotron_h.py` y `modeling_nemotron_h.py` |
| Formato de pesos | safetensors en formato MLX (cuantizado, `custom_code`); BF16 de referencia en `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (revision `dfaf35de`), no un entrenamiento independiente. La arquitectura declarada es Nemotron H, que NVIDIA implementa mediante los ficheros personalizados `modeling_nemotron_h.py` y `configuration_nemotron_h.py` (licencia Apache-2.0) y codigo sujeto a `trust_remote_code`. El peso de los parametros 4B en BF16 se reduce a 8 bits con un procedimiento que el autor describe como OBS/GPTQ (quantization-aware calibration tipo OBS combinado con GPTQ), lo que evita reentrenar los pesos y mantiene la fidelidad respecto a la referencia.

La informacion disponible no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se especifican innovaciones como atencion lineal, decodificacion especulativa o un modo thinking explicitado en la model card: el tag `custom_code` y la presencia de `modeling_nemotron_h.py` sugieren que la arquitectura puede incluir mecanismos propios no estandar, pero no hay descripcion tecnica en la informacion suministrada. La cuantizacion en si no introduce cambios de comportamiento: el objetivo declarado es replicar el BF16 con perdida minima, y los datos de KL/top-1 frente a la referencia (ver seccion de benchmarks) lo corroboran.

## Capacidades

- Generacion de texto en modo instruccional y conversacional (`conversational` en los tags, pipeline `text-generation`).
- Razonamiento multi-paso y respuesta en chat: la metrica de "Chat KL" sugiere que el modelo esta ajustado para uso conversacional y mantiene fidelidad en ese regimen respecto al BF16.
- Generacion de codigo y matemáticas: capacidad probable por herencia del modelo base, pero no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no se listan idiomas en la model card ni en los tags; no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible. La model card no menciona ningun modo de razonamiento explicito ni modalidades adicionales al texto.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la razon principal por la que existe este checkpoint. Cualquier desarrollador con un Mac de 16 GB o mas de memoria unificada puede ejecutar el modelo directamente con `mlx_lm.generate` sin depender de CUDA ni de la conversion manual del BF16. El KL de 0,000684 indicado por el autor indica que el resultado es practicamente indistinguible del BF16 original.
- Chat y asistentes conversacionales en escritorio: el modelo esta etiquetado como `conversational` y el autor reporta un Chat KL de 0,000598, lo que lo hace adecuado para integrarlo en asistentes de escritorio sin perder calidad respecto al BF16. El tamaño de 4,22 GB permite mantener la sesion abierta en memoria en macs de gama media-alta.
- Prototipado rapido de pipelines de generacion de texto: el uso con `mlx_lm` es una unica llamada de linea de comandos y la carga del modelo cabe en memoria unificada, lo que reduce el ciclo iterativo frente a modelos mas grandes.
- Evaluacion comparativa de cuantizaciones: el autor publica el mismo modelo en 4, 6 y 8 bits con metricas KL y top-1 frente al BF16; este checkpoint sirve como referencia de alta fidelidad para estudiar el compromiso tamaño/calidad en MLX.
- Desarrollo en entornos sin GPU NVIDIA: equipos macOS, servidores Apple Mac Studio o portatiles Apple Silicon en los que no se puede desplegar el BF16 completo en memoria por falta de VRAM dedicada pero si en memoria unificada.
- Sustitucion de modelos 7B/8B en tareas de texto general: el modelo tiene el mismo rango de parametros que modelos tipo Llama 3 8B, con la ventaja de pesos de 4,22 GB, util para aplicaciones de resumen, redaccion asistida o clasificacion de texto en local.
- Enseñanza e investigacion sobre cuantizacion de modelos: la model card documenta el proceso OBS/GPTQ y publica curvas de KL frente a tamaño de fichero, lo que lo convierte en un material didactico para entender el compromiso entre compresion y calidad.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 del modelo, no benchmarks de tareas (tipo MMLU, HumanEval o GSM8K). La tabla siguiente recoge los valores disponibles en la model card:

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta ficha) | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |

Lectura rapida: la variante de 8 bits reduce el tamaño a un 4,22 GB manteniendo un top-1 de entre el 98,5% y el 99,0% respecto al BF16, con un KL medio inferior a 0,001 en los tres conjuntos evaluados. La variante de 6 bits baja a 3,23 GB perdiendo ~0,9 puntos de top-1 respecto al 8-bit, y la de 4 bits (2,24 GB) cae en torno a los 93% de top-1 con un KL un orden de magnitud mayor. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: 4,22 GB solo para pesos en 8 bits; sumando KV cache, activaciones y overhead de `mlx_lm`, se recomienda un minimo de 8 GB de memoria unificada en Mac, con 16 GB o mas para uso comodo con contextos largos.
- GPU compatibles: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) bajo MLX. En GPUs NVIDIA/AMD el checkpoint no es directamente usable; habria que recurrir al BF16 original o a una conversion a otro formato.
- Cabe en consumer GPU?: en el sentido habitual, no aplica: los pesos estan en formato MLX y no se cargan en CUDA. En terminos de tamaño absoluto, 4,22 GB caben en cualquier GPU con al menos 8 GB de VRAM si se dispone de una conversion equivalente a GGUF o safetensors BF16/FP16 (fuera del alcance de este repo).
- Opciones de despliegue: `mlx-lm` (repositorio `ml-explore/mlx-lm`) con el comando `mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-8bit --prompt "..."`. Guia de ejecucion adicional en `modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-8bit/`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La latencia dependera del chip Apple concreto y de la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | 4B | no disponible | safetensors MLX, 8-bit | top-1 ~98,5-99,0% frente a BF16; KL ~0,0006-0,0007 | NVIDIA Nemotron Open Model License | Hugging Face, 237 descargas |
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | 4B | no disponible | safetensors MLX, 6-bit | top-1 ~97,6-98,3%; KL ~0,0018 | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | 4B | no disponible | safetensors MLX, 4-bit | top-1 ~92,6-93,3%; KL ~0,019-0,020 | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 trabajo de referencia | linea base (KL = 0 por definicion) | NVIDIA Nemotron Open Model License | Hugging Face |

No se han identificado en la informacion disponible modelos alternativos de otros fabricantes en formato MLX de 8 bits con los que comparar de forma directa. Las tres variantes del propio autor (6-bit y 4-bit) son las alternativas inmediatas en mismo framework y misma tarea, y muestran el compromiso clasico tamaño/calidad: reducir de 8 a 4 bits ahorra un 47% de tamano a costa de ~6 puntos de top-1.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion en la model card sobre sesgos del modelo base; al heredar los pesos del BF16, cualquier sesgo de genero, cultura, idioma o dominio del modelo de NVIDIA se mantiene. No disponible el analisis detallado.
- Riesgo de alucinacion: como cualquier modelo de 4B orientado a texto y chat, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual y matematicas. La model card no reporta tasas de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la informacion disponible, y la lista de idiomas tampoco. No se puede asumir buen rendimiento en castellano u otros idiomas sin evaluacion adicional.
- Restricciones de licencia: los pesos se publican bajo NVIDIA Nemotron Open Model License (no es una licencia permisiva estandar como Apache-2.0 o MIT); conviene revisar el texto completo antes de usar en produccion o en productos comerciales. Los ficheros de codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` si son Apache-2.0.
- Requiere codigo personalizado: los tags incluyen `custom_code` y el modelo depende de ficheros de modelado no estandar; hay que ejecutar con `trust_remote_code` activado o cargar explicitamente esos ficheros, con el riesgo de seguridad que ello implica en entornos no controlados.
- Dependencia exclusiva de MLX: el checkpoint solo puede cargarse con `mlx-lm` en Apple Silicon. No es directamente compatible con ecosistemas CUDA, ni con llama.cpp, vLLM u Ollama, lo que limita su portabilidad a otros entornos.
- Rendimiento no evaluado en tareas: no se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks de tareas; las metricas disponibles miden fidelidad al BF16, no calidad absoluta del modelo.
- Advertencia de recuento de parametros: la ficha de Hugging Face indica que el recuento de parametros no esta verificado, de modo que el tamano de 4B debe tomarse como nominal. La VRAM estimada se ha derivado del tamaño real del repo (4,2 GB), no del recuento de parametros.
- Advertencia de regla de razonamiento: si el modelo base utiliza etiquetas think en su prompt o respuesta, conviene revisar la model card original de NVIDIA; la informacion disponible no confirma ni desmiente su uso.
- Uso en produccion: la variante 8-bit pierde alrededor del 1-1,5% de top-1 frente al BF16, lo que puede notarse en tareas sensibles a precision (por ejemplo, generacion de codigo o calculo). Para evaluaciones formales se recomienda validar contra el BF16.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Benchmarks detallados: BENCHMARKS.md dentro del repo del modelo
