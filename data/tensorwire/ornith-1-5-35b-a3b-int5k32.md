# tensorwire/Ornith-1.5-35B-A3B-int5k32

## Resumen

Ornith-1.5-35B-A3B-int5k32 es una cuantizacion a 5 bits del modelo multimodal Ornith-1.5-35B-A3B de Ornith AI, realizada por Tensorwire. El modelo original es un modelo de mezcla de expertos (MoE) de la familia Ornith, desarrollada sobre Qwen3.5 y Gemma4, con arquitectura Qwen3.5 y capacidad image-text-to-text. Esta version reduce el repositorio a 25,76 GB mediante un formato denominado int5k32 (5,5 bits por peso), manteniendo las capas lineales, los expertos, el router y la cabeza de salida del modelo de texto en 5 bits, mientras que el embedding, las normas y la torre de vision permanecen en FP16.

El modelo resuelve tareas de conversacion multimodal, generacion de texto y razonamiento con un modelo MoE de gran tamano pero con un numero reducido de parametros activos (A3B), lo que reduce el coste computacional por token. Su relevancia actual radica en que permite desplegar un modelo multimodal de 35B totales en entornos con memoria limitada, aunque con una restriccion importante: los ficheros requieren el motor Tensorwire y no son compatibles con transformers ni vLLM en este layout.

La ficha describe la version cuantizada publicada por Tensorwire, no el modelo original de Ornith AI. Los datos de entrenamiento, benchmarks y limites del modelo original no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura Qwen3.5 (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits/peso), FP16 y FP32 en tensores concretos |
| Idiomas soportados | no disponible |
| Licencia | MIT (con copia de la licencia Apache-2.0 de Qwen/Qwen3.5-35B-A3B) |
| Formato de pesos | safetensors por capas (L00000 a L00039), skeleton.safetensors, vision.safetensors; layout propio de Tensorwire |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con arquitectura Qwen3.5, segun indica la model card. La model card del autor original (no incluida en la informacion disponible) no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la arquitectura MoE y la torre de vision.

La cuantizacion de Tensorwire aplica el formato int5k32 a las capas lineales, los expertos, el router y la cabeza de salida del modelo de texto: cada fila de una matriz de pesos se divide en grupos de 256 pesos y cada grupo en 8 bloques de 32; cada peso es un entero de 5 bits, cada bloque tiene una escala de 6 bits y un minimo de 6 bits, y cada grupo tiene dos factores FP16. El resultado son 5,5 bits por peso, con una estructura de bloques equivalente a Q5_K de llama.cpp pero con orden de bytes propio. El embedding, las normas de atencion y MLP y la torre de vision se mantienen en FP16; cuatro tensores pequenos de cada capa de atencion lineal estan en FP32. Se elimino la capa draft del original (`mtp.*`), aunque `config.json` sigue nombrandola en `mtp_num_hidden_layers`. El repositorio contiene 31.111 tensores int5k32 (23,48 GB), 435 tensores F16 (1,91 GB) y 120 tensores F32 (menos de 0,01 GB).

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text).
- Razonamiento y respuesta a instrucciones, segun el pipeline declarado.
- Procesamiento de imagenes mediante la torre de vision incluida en `vision.safetensors`.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede procesar imagenes adjuntas por el usuario (capturas, fotos de productos) junto con texto en conversaciones multi-turno, gracias a su torre de vision y su naturaleza conversacional. La longitud de contexto no esta disponible, por lo que habria que validarla antes de produccion.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando vision y generacion de texto, integrando el modelo en un pipeline de procesamiento documental.
- Generacion de codigo asistida: el modelo puede usarse como copiloto de programacion si se confirma su rendimiento en tareas de codigo; no hay benchmarks disponibles que lo avalen en esta version.
- Prototipado de agentes multimodales: el modelo puede servir como nucleo de agentes que reciben imagenes y texto y generan respuestas o acciones, siempre que se verifique el soporte de tool calling en el modelo original.
- Clasificacion y resumen de contenido visual: descripcion automatica de imagenes, generacion de alt-text o resumenes de contenido visual en aplicaciones de accesibilidad o gestion de medios.
- Investigacion y evaluacion de cuantizacion: este repositorio es util para investigadores que comparan el comportamiento de un MoE multimodal de 35B en 5,5 bits frente al modelo original en BF16, midiendo degradacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmarks de la tarjeta original pertenecen a los pesos originales en el software del autor, no a esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio pesa 25,76 GB, por lo que la carga completa de pesos en memoria requiere al menos ~26 GB, mas memoria para el contexto y activaciones; no se deben inferir cifras de VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la informacion. Por tamano de pesos, encajan GPUs con 32 GB o mas (A100 40/80 GB, H100, A6000, RTX 5090), pero no hay confirmacion del autor.
- Cabe en consumer GPU: no disponible; con 25,76 GB de pesos, solo GPUs consumer de 32 GB o mas podrian alojarlo completo.
- Opciones de despliegue: exclusivamente el motor Tensorwire. La model card advierte que transformers y vLLM no pueden cargar este layout como modelo; para esos programas hay que usar el repositorio original de ornith-ai/Ornith-1.5-35B-A3B. No es un fichero GGUF para llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Ornith-1.5-35B-A3B-int5k32 | 35B totales / 3B activos (segun nombre) | no disponible | int5k32 (5,5 bits) | MIT | Solo motor Tensorwire |
| ornith-ai/Ornith-1.5-35B-A3B (original) | 35B totales / 3B activos (segun nombre) | no disponible | BF16 | MIT | transformers, vLLM |
| Qwen/Qwen3.5-35B-A3B | 35B totales / 3B activos (segun nombre) | no disponible | BF16 | Apache-2.0 | Ecosistema Qwen |

El modelo original de Ornith AI y esta cuantizacion comparten arquitectura y capacidades; la diferencia principal es el formato de pesos y el motor de ejecucion requerido. La model card identifica Qwen/Qwen3.5-35B-A3B como base arquitectonica y fuente de la licencia Apache-2.0 copiada en el repositorio.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son identicos; las respuestas pueden diferir de las del modelo original.
- Los ficheros requieren el motor Tensorwire; transformers y vLLM no pueden cargar este layout. No es un GGUF para llama.cpp.
- Se eliminaron los ficheros `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json` del autor; el motor Tensorwire lleva esos ajustes de imagen internamente.
- Se excluyo la capa draft (`mtp.*`) del original, aunque `config.json` sigue nombrandola en `mtp_num_hidden_layers`.
- La conversion de BF16 a FP16 en los tensores FP16 hace que los valores muy pequenos pierdan bits.
- La model card del repositorio nombra la licencia MIT pero no contiene fichero de licencia ni titular de copyright; ademas incluye una copia de la licencia Apache-2.0 de Qwen/Qwen3.5-35B-A3B, lo que conviene revisar antes de uso comercial.
- Ornith AI no ha revisado esta cuantizacion; es trabajo de Tensorwire.
- No hay datos de contexto, idiomas, sesgos, riesgo de alucinacion ni benchmarks especificos de esta version; aplican los limites y riesgos del modelo original, no detallados en la informacion disponible.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Ornith-1.5-35B-A3B-int5k32
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/10fbf86fed7ecee4a061f8b499a618f46001cac1/README.md
- Referencia arquitectonica y de licencia: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
