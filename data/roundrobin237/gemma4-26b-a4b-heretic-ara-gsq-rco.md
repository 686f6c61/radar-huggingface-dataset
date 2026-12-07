# RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO es una cuantizacion GGUF de precision mixta del modelo Google Gemma 4 26B A4B IT, publicada por el usuario RoundRobin237 en Hugging Face. Se trata de una variante de la familia Gemma 4 con arquitectura Mixture-of-Experts (MoE) que activa aproximadamente 4 mil millones de parametros por token sobre un total de 25.233.142.046 parametros almacenados. El modelo base es `google/gemma-4-26B-A4B-it`, distribuido bajo licencia Apache 2.0.

La particularidad de esta publicacion es doble. Por un lado, se ha aplicado una modificacion Heretic ARA (rank-16) sobre las proyecciones de salida de atencion y las proyecciones down del MLP compartido en las capas 14 a 29, con el objetivo declarado de reducir las tasas de rechazo del modelo. Por otro, la cuantizacion emplea una adaptacion local de GSQ (Gumbel-Softmax Quantization) combinada con una asignacion inspirada en RCO para distribuir el presupuesto de bits entre tensores segun su sensibilidad.

Se ofrecen dos builds: IQ2_S (2,75 bits por peso en promedio, 8,69 GB) e IQ3_S (3,44 BPW, 10,87 GB). Ambos estan pensados para ejecutarse en motores con soporte de Gemma 4 GGUF, como llama.cpp u Ollama, y el autor los describe explicitamente como candidatos de validacion, no como builds listos para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Gemma 4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (designacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 BPW), IQ3_S (3,44 BPW); mezcla de IQ2_XXS, IQ2_XS, IQ2_S, Q2_0, Q3_K, IQ3_S, Q4_0, IQ4_NL, Q5_0, Q6_K, Q8_0, BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Gemma 4 con 25.233 millones de parametros totales y aproximadamente 4 mil millones activos por token (de ahi el sufijo A4B). La publicacion no detalla la composicion del dataset de entrenamiento original ni el numero de tokens, datos que corresponden a la model card de Google y que no se incluyen en la informacion disponible.

Sobre el checkpoint BF16 oficial se aplico una ejecucion Heretic ARA de rango 16 que modifico 32 tensores de pesos: las proyecciones de salida de atencion y las proyecciones down del MLP compartido en las capas 14 a 29 (indexacion base cero). El objetivo era reducir rechazos manteniendo respuestas normales; el autor indica que las mediciones de tasa de rechazo para estas dos cuantizaciones finales no estan disponibles. Posteriormente se aplico una adaptacion local de GSQ con busqueda Gumbel-Softmax para optimizar los bloques de expertos en baja precision, seguida de una asignacion inspirada en RCO que elige formatos GGUF bajo un presupuesto fijo de bytes usando el error de calibracion para priorizar proyecciones mas sensibles. Ambas builds conservan los embeddings de tokens en Q8_0, ocho proyecciones down compartidas sensibles en BF16 y 392 tensores en F32 (normalizacion y auxiliares).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct `gemma-4-26B-A4B-it`.
- Razonamiento de multiples pasos: el autor valido cuatro turnos consecutivos de razonamiento maximo sobre temas tecnicos (ESCs de drones, CAN automotriz y codigo asociado).
- Generacion de codigo, aunque con errores recurrentes de API y compilacion en las pruebas del autor.
- Soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction): ambas builds aceptaron tokens draft bajo MTP4 usando el draft Q8_0 del repositorio ggml-org.
- Capacidad de vision cuando se combina con el proyector BF16 separado del repositorio ggml-org (probado con exito en una prueba de humo con PNG).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-step: parcialmente evidenciadas por las pruebas de razonamiento maximo, pero sin evaluacion formal.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue en hardware de gama consumer: con 8,69 GB (IQ2_S) o 10,87 GB (IQ3_S), el modelo cabe en GPUs con 12-16 GB de VRAM, lo que permite ejecutar un MoE de 25B parametros en equipos de escritorio con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales con contexto tecnico: los cuatro turnos de razonamiento maximo validados sobre ESCs y CAN automotriz sugieren utilidad para consultas de ingenieria multi-turno, aunque el codigo generado requiere revision.
- Experimentacion con tecnicas de cuantizacion: la publicacion documenta en detalle la asignacion de precision por tensor (archivo `tensor-precision.csv`), lo que la convierte en referencia para estudiar GSQ y RCO aplicados a MoE.
- Investigacion sobre reduccion de rechazos: la modificacion Heretic ARA permite comparar el comportamiento del modelo base frente a la variante modificada, siempre que se midan las tasas de rechazo por cuenta propia.
- Generacion de codigo asistida con revision obligatoria: el modelo produce codigo para APIs de CAN y ESCs, pero el autor advierte de errores de compilacion y de API, por lo que debe integrarse en pipelines con tests automatizados y revision humana.
- Pruebas de vision en local: combinado con el proyector BF16 del repositorio ggml-org, permite tareas basicas de descripcion de imagenes en entornos sin GPU de datacenter.
- Evaluacion de decodificacion especulativa: la aceptacion de tokens draft bajo MTP4 lo hace util para medir aceleraciones en motores con soporte de Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta validaciones cualitativas: cuatro turnos consecutivos de razonamiento maximo en ocho configuraciones por build, sin texto roto ni repeticiones desbocadas, y una prueba de humo de vision con identificacion correcta de color en PNG. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,7 GB para IQ2_S y 10,9 GB para IQ3_S, mas overhead de contexto KV cache y del proyector de vision si se usa.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y RTX 3090 (24 GB) para IQ3_S con contexto amplio; GPUs de 12 GB como RTX 4070 o RTX 3060 de 12 GB para IQ2_S con contexto reducido.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM segun la variante.
- Opciones de despliegue: llama.cpp, Ollama y cualquier motor con soporte de Gemma 4 GGUF; el autor exige explicitamente un engine compatible con Gemma 4.
- Decodificacion especulativa: soportada con el draft Q8_0 MTP del repositorio ggml-org, lo que puede mejorar el throughput.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO (esta ficha) | 25,2B totales, ~4B activos | no disponible | GGUF IQ2_S / IQ3_S | Apache 2.0 | Modificado con Heretic ARA, GSQ y RCO |
| google/gemma-4-26B-A4B-it | 25,2B totales, ~4B activos | no disponible | BF16 original | Apache 2.0 | Modelo base oficial sin modificaciones |
| ggml-org/gemma-4-26B-A4B-it-GGUF | 25,2B totales, ~4B activos | no disponible | GGUF estandar | Apache 2.0 | Builds de referencia del ecosistema ggml, incluye proyector de vision y draft MTP |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros MoE de tamano y licencia equivalentes con los que contrastar rendimiento.

## Limitaciones y advertencias

- El autor describe ambas builds como candidatos de validacion, no como modelos listos para produccion.
- El codigo generado presenta errores recurrentes de API y compilacion en librerias CAN, y algunos ejemplos de ESC tambien fallan; es obligatorio compilar y revisar antes de usar.
- Las tasas de rechazo tras la modificacion Heretic ARA no se han medido para estas cuantizaciones finales, por lo que el efecto real de la intervencion es desconocido.
- La cuantizacion IQ2_S usa formatos muy agresivos (IQ2_XXS en 26 de 30 tensores gate/up de expertos y Q2_0 en 26 de 30 proyecciones down), lo que puede degradar la calidad respecto al BF16 original.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero las modificaciones Heretic ARA y la cuantizacion son responsabilidad del autor de la publicacion; conviene revisar los terminos del repositorio antes de un despliegue comercial.
- El uso de vision requiere descargar por separado el proyector BF16 del repositorio ggml-org, lo que anade complejidad operativa.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GGUF de referencia: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Heretic (herramienta de reduccion de rechazos): https://github.com/p-e-w/heretic
- GSQ (Gumbel-Softmax Quantization): https://github.com/IST-DASLab/GSQ
- RCO: https://github.com/IST-DASLab/RCO
- Layout de precision por tensor: `tensor-precision.csv` en el repositorio del modelo
- Checksums SHA-256: `SHA256SUMS` en el repositorio del modelo
