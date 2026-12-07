# zackfairsldrfrst/ckpt-k2

## Resumen

ckpt-k2 es un checkpoint de pesos en formato safetensors publicado por el usuario zackfairsldrfrst en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata, por tanto, de una variante o ajuste fino de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE, por sus siglas en ingles), segun se deduce del sufijo "A3B" del nombre del modelo base, que en la convencion de Qwen indica parametros activos por token. El repositorio tiene un tamano de 60,2 GB y contiene 56.823.261.843 parametros segun los metadatos de los tensores safetensors.

La relevancia de esta ficha es limitada: el modelo no cuenta con descargas ni likes, no tiene model card publicada con detalles de entrenamiento, y el acceso esta restringido mediante gating en Hugging Face. No se dispone de informacion sobre el proceso de entrenamiento, la composicion del dataset, los idiomas soportados ni resultados de evaluacion. La ficha se completara con los datos verificables del repositorio y del modelo base cuando estos sean deducibles, indicando explicitamente "no disponible" en el resto de campos.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado con el tag fp8, lo que sugiere que los pesos estan cuantizados a 8 bits en coma flotante, coherente con el sufijo FP8 del modelo base. Al ser un checkpoint de un tercero sobre un modelo de Qwen, debe tratarse con cautela en produccion hasta que se valide su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen4-35B-A3B (no confirmado en model card) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (etiqueta del repo); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de model card ni de documentacion tecnica en el repositorio que describa la arquitectura, el proceso de entrenamiento o los datos utilizados. Por el nombre del modelo base (Qwen4-35B-A3B-FP8) se infiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y alrededor de 3.000 millones activos por token, aunque el recuento real de tensores del checkpoint asciende a 56.823.261.843 parametros, cifra que no coincide con la denominacion "35B" del modelo base y que podria deberse a la inclusion de capas adicionales, embeddings o tensores auxiliares en el checkpoint.

Se desconoce si el checkpoint incorpora ajuste fino supervisado, RLHF, DPO u otra etapa de alineamiento posterior al modelo base, asi como el numero de tokens de entrenamiento, la composicion del dataset o innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base Qwen4, sin verificar en este checkpoint.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Cualquier capacidad concreta de este checkpoint debe validarse empiricamente antes de su uso, dado que no existe documentacion publicada.

## Casos de uso

- Evaluacion comparativa de checkpoints: el modelo puede emplearse en experimentos internos para comparar el efecto de un ajuste o cuantizacion sobre el modelo base Qwen4-35B-A3B-FP8, midiendo diferencias en perplejidad y calidad de generacion.
- Investigacion sobre cuantizacion fp8: al estar etiquetado como fp8, sirve para estudiar el impacto de la cuantizacion a 8 bits en un modelo MoE de gran tamano, comparando sus salidas con las del modelo en precision completa.
- Pruebas de integracion en pipelines de inferencia: util para validar el despliegue de un checkpoint safetensors de 60 GB en infraestructuras con vLLM o TGI antes de adoptar el modelo base oficial.
- Generacion de texto en entornos controlados: si el checkpoint conserva las capacidades del modelo base, podria usarse para tareas de redaccion y resumen en un entorno de pruebas con supervision humana.
- Base para ajuste fino adicional: el checkpoint puede servir como punto de partida para experimentos de fine-tuning en dominios concretos, siempre que se acepten las condiciones de acceso en Hugging Face.
- Docencia y formacion: util para ilustrar el flujo de publicacion y versionado de checkpoints derivados de modelos Qwen en Hugging Face, incluido el mecanismo de gating.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp8: aproximadamente 57 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 80 GB.
- VRAM estimada en otras precisiones: no disponible, ya que el repo solo declara fp8.
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples GPU de 40-48 GB en tensor parallel.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 de 24 GB no puede alojar los pesos en fp8 sin offloading a CPU o sharding.
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se generan cuantizaciones GGUF a partir del checkpoint), entre otras; no hay configuracion de referencia publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ckpt-k2 (este) | 56.823.261.843 | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~35B (segun denominacion) | no disponible | Apache 2.0 (segun repo base, sin confirmar) | Publico en Hugging Face |
| Otros checkpoints derivados de Qwen4 | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre entrenamiento, datos, sesgos o evaluacion, lo que impide garantizar un comportamiento seguro.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a cualquier evaluacion.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado para este checkpoint.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Discrepancia de parametros: el recuento de tensores (56,8B) no coincide con la denominacion "35B" del modelo base, lo que sugiere posibles diferencias estructurales o metadatos inconsistentes que conviene verificar.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero al ser un checkpoint de terceros sobre un modelo Qwen conviene revisar los terminos del modelo base y del autor.
- Sin descargas ni validacion de la comunidad: cero descargas y cero likes implican ausencia de evidencia empirica sobre su calidad o estabilidad en produccion.
- No recomendado para produccion sin evaluacion previa exhaustiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zackfairsldrfrst/ckpt-k2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
