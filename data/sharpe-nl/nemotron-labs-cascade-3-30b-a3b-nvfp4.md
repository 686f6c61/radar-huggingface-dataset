# sharpe-nl/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 es una cuantizacion comunitaria en formato NVFP4 del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario sharpe-nl. Se trata de un modelo de generacion de texto con arquitectura MoE (Mixture of Experts) de la familia Nemotron, tal y como indican sus etiquetas y la nomenclatura 30B-A3B (aproximadamente 30.000 millones de parametros totales con unos 3.000 millones activos por token, segun la convencion de nombres).

La cuantizacion se ha realizado con NVIDIA ModelOpt 0.46.0 mediante post-training quantization, con la receta `nvfp4_experts_only` (cuantizacion NVFP4 aplicada solo a los expertos), calibrada con 128 muestras de WikiText-2 sobre una NVIDIA DGX Spark GB10. El resultado es un checkpoint de 20,9 GB en safetensors orientado a hardware Blackwell y DGX Spark.

Su relevancia practica es la reduccion de huella de memoria frente al modelo base en BF16, lo que facilita el despliegue en GPUs de consumo o estaciones compactas compatibles con NVFP4. Al ser una cuantizacion no oficial, los benchmarks de calidad estan pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Nemotron, `nemotron_h`) |
| Parametros totales | 30B (segun nomenclatura 30B-A3B) |
| Parametros activos | 3B (segun nomenclatura 30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (receta `nvfp4_experts_only`), 8-bit segun etiquetas |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de tipo Mixture of Experts con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token. La etiqueta `nemotron_h` hace referencia a la implementacion de arquitectura Nemotron H, que requiere `custom_code` para cargar el modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version NVFP4 es una cuantizacion post-entrenamiento realizada con NVIDIA ModelOpt 0.46.0. La receta `nvfp4_experts_only` cuantiza unicamente las capas de expertos del MoE, manteniendo el resto de pesos en su precision original. La calibracion se hizo con 128 muestras de WikiText-2 sobre hardware NVIDIA DGX Spark GB10. No se han publicado metricas de degradacion de calidad tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en estaciones compactas con GPU Blackwell (DGX Spark GB10): el formato NVFP4 y los 20,9 GB del checkpoint permiten cargar el modelo en equipos de memoria unificada reducida, donde la version BF16 no cabria.
- Inferencia de bajo coste en produccion: al activar solo unos 3.000 millones de parametros por token, el coste computacional por token es menor que el de un modelo denso de 30B, adecuado para servicios de generacion de texto con muchos usuarios concurrentes.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional, por lo que puede usarse como base para chatbots y asistentes internos en fase de evaluacion.
- Evaluacion de cuantizacion NVFP4: util como referencia para equipos que quieran medir la perdida de calidad de NVFP4 frente a BF16 en un MoE de 30B antes de adoptar esta tecnica en sus propios modelos.
- Generacion de texto en pipelines de procesamiento por lotes: la reduccion de memoria permite mayor paralelismo por GPU en tareas offline (resumen, clasificacion, redaccion) donde la latencia no es critica.
- Investigacion sobre recetas de cuantizacion de expertos: la receta `nvfp4_experts_only` calibrada con WikiText-2 sirve como punto de partida reproducible para comparar estrategias de cuantizacion en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks de calidad estan pendientes.

## Requisitos de hardware

- Tamano del repositorio: 20,9 GB en safetensors (NVFP4, receta solo expertos).
- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint de 20,9 GB requiere al menos esa cantidad de memoria mas overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA DGX Spark GB10 (hardware usado para la cuantizacion) y GPUs Blackwell compatibles con NVFP4.
- Compatibilidad con GPU de consumo: no disponible; NVFP4 requiere soporte de hardware Blackwell, por lo que no es ejecutable en GPUs anteriores sin conversion adicional.
- Opciones de despliegue: no disponible; la arquitectura `nemotron_h` con `custom_code` exige cargar codigo personalizado, por lo que no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 (este) | 30B totales / 3B activos | no disponible | NVFP4, safetensors | openmdw-1.1 | Hugging Face (comunidad) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | BF16, safetensors | openmdw-1.1 | Hugging Face (oficial) |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base oficial en BF16: misma arquitectura y licencia, pero la version NVFP4 ocupa 20,9 GB frente al mayor peso de BF16 y esta restringida a hardware Blackwell. No se dispone de datos de benchmarks que permitan comparar calidad con el modelo base ni con otros MoE de tamano similar.

## Limitaciones y advertencias

- Cuantizacion no oficial: es una publicacion comunitaria, sin respaldo de NVIDIA.
- Calidad no verificada: los benchmarks de calidad estan pendientes; se desconoce la degradacion respecto al modelo BF16.
- Restriccion de hardware: NVFP4 requiere GPUs Blackwell (o hardware equivalente), lo que limita su portabilidad.
- Codigo personalizado: la arquitectura `nemotron_h` con `custom_code` puede complicar la integracion en frameworks de inferencia estandar.
- Idioma y contexto: no hay informacion sobre idiomas soportados ni longitud de contexto.
- Sesgos y alucinacion: no disponible; al no haber evaluaciones publicadas no se pueden caracterizar.
- Licencia: openmdw-1.1; deben revisarse los terminos concretos antes de uso comercial.
- Recuento de parametros sin verificar: el tamano 30B-A3B se infiere de la nomenclatura, no de una verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sharpe-nl/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4
- Modelo base oficial: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- NVIDIA ModelOpt (framework de cuantizacion): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
