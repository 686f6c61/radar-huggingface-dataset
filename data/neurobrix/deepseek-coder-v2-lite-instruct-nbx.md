# Neurobrix/DeepSeek-Coder-V2-Lite-Instruct-nbx

## Resumen
DeepSeek-Coder-V2-Lite-Instruct-nbx es una redistribucion del modelo DeepSeek-Coder-V2-Lite-Instruct de DeepSeek, publicada por Neurobrix con pesos reempaquetados para su libreria de inferencia local basada en kernels Triton. El modelo original es un transformer de mezcla de expertos (MoE) orientado a generacion de codigo y razonamiento tecnico, con 15.700 millones de parametros totales y 2.400 millones activos por token. Esta variante conserva la arquitectura y el entrenamiento del modelo base, pero sustituye el formato de almacenamiento y la capa de ejecucion por el stack neurobrix/nbx.

La relevancia principal es practica: ofrece una via de despliegue local optimizada en GPU de consumo para un modelo MoE de codigo, manteniendo el dialogo instructivo del checkpoint original. La parte instructiva del base incluye ajuste supervisado y preferencia (DPO) y una ventana de contexto declarada de 128.000 tokens.

Esta ficha describe el modelo base y la variante redistribuida; buena parte de los detalles de cuantizacion y de optimizaciones de runtime de la variante nbx no aparecen en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct |
| Parametros totales | 15.700 millones (modelo base) |
| Parametros activos | 2.400 millones (modelo base) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | No disponible en la informacion de la variante; el modelo base se distribuye en BF16/FP8, y existen variantes GGUF/AWQ/Marlin de la comunidad |
| Idiomas soportados | No disponibles en la ficha de la variante |
| Licencia | deepseek-license (campo license: other) |
| Formato de pesos | Pesos reempaquetados para la libreria neurobrix; el base usa safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con capas de atencion multi-cabecera, router de expertos de grano fino y activacion de 2.400 millones de parametros por token sobre un total de 15.700 millones. DeepSeek-Coder-V2-Lite-Instruct se entrena con una mezcla de codigo y texto tecnico en muchos lenguajes de programacion, con ventana nativa de 128.000 tokens y soporte de tool calling en la version instruct.

La variante nbx no modifica el entrenamiento ni la arquitectura; reclasifica el checkpoint para ejecutarse con la libreria neurobrix y kernels Triton, lo que reduce la dependencia de CUDA de alto nivel. No se detalla en la informacion disponible su cuantizacion concreta ni si usa decodificacion especulativa.

## Capacidades
- Generacion de codigo en multiples lenguajes (Python, C++, Java, JavaScript, Go, etc., segun el base).
- Razonamiento tecnico y resolucion de problemas de programacion, incluyendo debugging y explicacion de codigo.
- Razonamiento matematico sobre problemas de competicion (Math) segun evaluaciones del base.
- Soporte de tool calling / function calling y estructuracion de respuestas en la version instruct.
- Capacidad de agentes y razonamiento multi-paso sobre tareas de desarrollo.
- Ventana larga de contexto (128.000 tokens) para repositorios y documentos extensos.
- Capacidades multilingues no especificadas para la variante; el base esta orientado a codigo y texto en inglés, con soporte variable de otros idiomas.

## Casos de uso
- Asistente de programacion en el IDE: completado y reescritura de codigo en tiempo real, aprovechando los 2.400 millones de parametros activos y una ventana de 128.000 tokens para el contexto del proyecto.
- Revision de codigo y deteccion de errores: el modelo puede analizar diffs y ficheros completos dentro de la ventana, resumiendo problemas y proponiendo parches.
- Generacion de tests unitarios: dado un modulo, el modelo produce casos de prueba con tool calling opcional para ejecutarlos en un pipeline.
- Migracion entre lenguajes: traduccion de funciones o proyectos entre lenguajes de programacion manteniendo la semantica.
- Documentacion tecnica automatizada: redaccion de docstrings, README y guias a partir del codigo fuente.
- Chat tecnico para desarrolladores: explicacion de fragmentos de codigo, algoritmos y errores de compilacion con conversaciones multi-turno.
- Inferencia local en portatiles y estaciones de trabajo con GPU de consumo: la variante nbx ejecuta el modelo con kernels Triton, eliminando la necesidad de servidores dedicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para la variante nbx. El modelo base publica resultados en HumanEval, MBPP, GSM8K y LiveCodeBench; consultar la model card de deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct para valores exactos. No se inventan cifras en esta ficha.

## Requisitos de hardware
- VRAM para inferencia: el modelo base en BF16 requiere aproximadamente 31,5 GB (coincide con el tamano del repo); con cuantizacion de 8 bits ~16 GB, y 4 bits ~8-9 GB (estimaciones para el base, no publicadas para la variante).
- GPU recomendadas: series A100/H100 para BF16; RTX 4090, 3090 y similar para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si en cuantizacion 4 bits (RTX 4090/3090 con 24 GB, o 16 GB con cuantizacion agresiva); en BF16 no cabe en 24 GB.
- Despliegue: la variante usa la libreria neurobrix con kernels Triton; el base es compatible con vLLM, TGI, llama.cpp y Ollama en sus variantes cuantizadas (no confirmado para la variante nbx).
- Latencia y throughput: no disponibles; los MoE de 2.400 millones activos suelen ofrecer throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares
| Modelo | Parametros (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite-Instruct (base) | 15,7B / 2,4B | 128k | deepseek-license | Abierto en HF |
| Codestral 22B | 22B densos | 32k | licencia Codestral (no comercial en algunos usos) | Abierto |
| Qwen2.5-Coder 14B | 14B densos | 128k | Apache 2.0 | Abierto |
| Starcoder2-15B | 15B densos | 16k | BigCode OpenRAIL-M | Abierto |

La variante nbx comparte rendimiento con el base; las diferencias frente a la comparativa son principalmente de licencia y de tooling de despliegue.

## Limitaciones y advertencias
- La licencia deepseek-license impone restricciones para uso comercial y redistribucion; revisar los terminos antes de produccion.
- El acceso al repositorio esta restringido (gated): hay que aceptar condiciones en Hugging Face.
- La variante nbx depende de librerias y kernels propios (Triton/neurobrix), lo que puede limitar la portabilidad a entornos con CUDA estandar.
- Sesgos del base: el modelo esta sesgado hacia codigo y texto en ingles; su rendimiento en otros idiomas es variable y no esta documentado para la variante.
- Riesgo de alucinacion en APIs, librerias y funciones, comun en modelos de codigo.
- No hay datos publicados sobre cuantizacion y precision numerica de la variante; validar antes de usar en produccion.
- Los datos de idiomas soportados no aparecen en la ficha de la variante.

## Enlaces
- Hugging Face (variante): https://huggingface.co/Neurobrix/DeepSeek-Coder-V2-Lite-Instruct-nbx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Paper DeepSeek-Coder-V2: https://arxiv.org/abs/2406.11931
- Licencia DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct/blob/main/LICENSE
- Repositorio DeepSeek-Coder-V2: https://github.com/deepseek-ai/DeepSeek-Coder-V2
