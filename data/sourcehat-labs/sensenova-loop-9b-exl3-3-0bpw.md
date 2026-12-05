# SourceHat-Labs/SenseNova-Loop-9B-EXL3-3.0bpw

## Resumen

SenseNova-Loop-9B-EXL3-3.0bpw es una cuantizacion EXL3 a 3.0 bits por peso del modelo multimodal SenseNova-Loop-9B de SenseTime, publicada por SourceHat-Labs. El modelo base es un transformer multimodal de tipo image-text-to-text orientado a conversacion, con atencion sobre una ventana de contexto nativa de 524.288 tokens. Esta version cuantizada reduce el peso en disco del repositorio a 6,4 GB, lo que la hace viable en GPUs de consumo con 16 GiB de VRAM en modo target-only.

La relevancia de esta publicacion radica en la ingenieria de cuantizacion: mantiene la cabeza de salida en BF16, la codificacion posicional nativa de 524.288 tokens y 144 tensores recurrentes y de router en FP32, mientras aplica 8 bits a los embeddings de entrada, las capas lineales de vision y los lineales del draft especulativo nativo. El autor documenta la asignacion exacta de precisiones en ficheros CSV y un config de cuantizacion incluidos en el repositorio.

El modelo esta pensado para despliegue con ExLlamaV3 (libreria `exllamav3`) y se distribuye con pesos en safetensors y codigo personalizado. La licencia es Apache 2.0, heredada del modelo base. El autor advierte que la paridad especulativa exacta y un despliegue fisico en 16 GiB son comprobaciones aun no completadas, y recomienda el modo target-only como configuracion verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia SenseNova-Loop), con capas recurrentes y router; decodificacion especulativa nativa |
| Parametros totales | 3.697.758.848 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (codificacion posicional nativa); cache Q8 de 262.144 tokens usada en las pruebas |
| Tipos de cuantizacion | EXL3 3.0 bpw; cabeza de salida BF16; 144 tensores recurrentes y de router FP32; embeddings de entrada, lineales de vision y lineales del draft en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3, `exllamav3`), con `custom_code` |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura transformer multimodal con componentes recurrentes y de router, segun se deduce de la presencia de 144 tensores recurrentes y de router preservados en FP32 en esta cuantizacion. Incorpora un modulo de vision con capas lineales cuantizadas a 8 bits y un mecanismo de decodificacion especulativa nativo cuyos pesos draft se incluyen en el repositorio, tambien a 8 bits. La codificacion posicional nativa alcanza 524.288 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card de esta cuantizacion no detalla esos aspectos y se limita a describir las decisiones de precision y el proceso de verificacion: dos cargas independientes en GPU, fixtures de texto y vision, y cuatro streams target-only con una cache Q8 compartida de 262.144 tokens. Los picos medidos en modo target-only fueron de 14,71 y 15,30 GiB en las dos formas de prueba.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto muy extensa (hasta 524.288 tokens en codificacion nativa).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), adecuado para tareas de vision-lenguaje.
- Decodificacion especulativa nativa incluida en los pesos, aunque el autor recomienda el modo target-only como configuracion verificada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: la ventana de 524.288 tokens permite procesar informes, manuales o expedientes completos con figuras y tablas sin truncar el contexto.
- Asistencia conversacional de largo alcance: el modelo puede mantener conversaciones multi-turno con historial muy extenso, util en soporte tecnico o tutoria donde el contexto acumulado es relevante.
- Procesamiento de imagenes en pipelines de accesibilidad: descripcion de capturas, diagramas o graficos dentro de un flujo de texto, aprovechando el modulo de vision cuantizado a 8 bits.
- Despliegue en estaciones de trabajo con GPU de 16 GiB: el peso de 6,4 GB y los picos medidos de 14,71-15,30 GiB en target-only permiten ejecutar el modelo en hardware de consumo de gama alta con ExLlamaV3.
- Prototipado de aplicaciones multimodales en local: la licencia Apache 2.0 y el formato safetensors facilitan la integracion en entornos de investigacion sin restricciones comerciales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `PRECISION-ALLOCATION.csv`, `TENSOR-INVENTORY.csv` y `quantization_config.json`, utiles para estudiar el impacto de mezclar precisiones en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son mediciones de memoria: picos de 14,71 y 15,30 GiB en modo target-only con cache Q8 de 262.144 tokens, en dos formas de prueba distintas.

## Requisitos de hardware

- VRAM estimada: 14,71-15,30 GiB en modo target-only con cache Q8 de 262.144 tokens (medido por el autor); el peso en disco es de 6,4 GB.
- GPU recomendadas: no especificadas por el autor; por el perfil de memoria, encaja en GPUs con 16 GiB o mas.
- Cabe en GPU de consumo: si, en modelos de 16 GiB como RTX 4080/4090 o equivalentes, segun las mediciones del autor; un despliegue fisico en 16 GiB se describe como comprobacion pendiente.
- Opciones de despliegue: ExLlamaV3 (libreria `exllamav3`), con guia de servicio en `runtime/SERVING.md` y perfil de referencia en `runtime/REFERENCE-PROFILE.json`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la guia de servicio menciona ajustes seleccionados y throughput para esta cuantizacion, pero no se incluyen cifras en el material disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-EXL3-3.0bpw | 3.697.758.848 (repo cuantizado) | 524.288 tokens | EXL3 3.0 bpw | Apache 2.0 | Hugging Face, 159 descargas |
| SenseNova-Loop-9B (base) | no disponible | 524.288 tokens | BF16 original | Apache 2.0 | Hugging Face (sensenova/SenseNova-Loop-9B) |
| Alternativas de 9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La paridad especulativa exacta con el modelo original no esta verificada; el autor recomienda usar el modo target-only.
- El despliegue fisico en 16 GiB se describe como comprobacion no completada, pese a que los picos medidos quedan por debajo de ese umbral.
- La cuantizacion a 3.0 bpw puede introducir degradacion en tareas sensibles a la precision; no se han publicado evaluaciones de calidad frente al modelo BF16.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue.
- Requiere ExLlamaV3 y codigo personalizado (`custom_code`), lo que limita la portabilidad a otros runtimes como llama.cpp, Ollama o vLLM.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El modelo base es de SenseTime; conviene revisar las politicas de uso aceptable del autor original antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SourceHat-Labs/SenseNova-Loop-9B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Fuente de servicio (incluida en el repo): runtime/exllamav3-sensenova-source.tar.gz
- Perfil de referencia (incluido en el repo): runtime/REFERENCE-PROFILE.json
- Guia de servicio (incluida en el repo): runtime/SERVING.md
- Asignacion de precisiones (incluida en el repo): PRECISION-ALLOCATION.csv
- Inventario de tensores (incluido en el repo): TENSOR-INVENTORY.csv
