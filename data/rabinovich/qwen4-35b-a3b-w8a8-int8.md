# Rabinovich/Qwen4-35B-A3B-W8A8-INT8

## Resumen

Qwen4-35B-A3B-W8A8-INT8 es una cuantizacion INT8 (esquema W8A8, pesos y activaciones de 8 bits) publicada por el usuario Rabinovich sobre un supuesto modelo base Qwen4-35B-A3B. Por la nomenclatura, el modelo de referencia seria un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, desarrollado por el equipo Qwen de Alibaba. La ficha del repositorio, sin embargo, no incluye model card tecnica, pipeline declarado, idiomas ni ningun dato de entrenamiento o evaluacion.

La relevancia de esta publicacion es limitada y debe tratarse con cautela: el repositorio no presenta descargas, likes, documentacion ni resultados de benchmarks, y la model card se reduce a la declaracion de licencia Apache 2.0. No hay evidencia en la informacion disponible de que exista un modelo oficial denominado Qwen4-35B-A3B, por lo que la existencia, procedencia y calidad de los pesos no pueden verificarse.

En la practica, esta ficha solo puede confirmar el identificador del repositorio, el autor, la licencia declarada y el esquema de cuantizacion sugerido por el nombre. Cualquier uso en produccion requeriria auditoria previa de los pesos, validacion de la tokenizer y comprobacion de que el checkpoint carga correctamente en un runtime compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura sugiere transformer MoE) |
| Parametros totales | no disponible (la nomenclatura sugiere ~35B) |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el sufijo W8A8-INT8 sugiere checkpoint cuantizado, formato concreto sin especificar) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador "35B-A3B" sigue la convencion habitual de los modelos MoE de Qwen (parametros totales - parametros activos), lo que apuntaria a un transformer con capas de mezcla de expertos y enrutamiento por token, pero no hay confirmacion documental en el repositorio. El sufijo W8A8-INT8 indica una cuantizacion post-entrenamiento con pesos y activaciones en entero de 8 bits, tipica de pipelines de compresion para inferencia en GPUs con soporte de kernels INT8 (por ejemplo, vLLM o TensorRT-LLM).

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se especifica la herramienta de cuantizacion utilizada, los grupos de cuantizacion ni si se aplico calibracion con un dataset concreto.

## Capacidades

- Generacion de texto: no confirmada por documentacion; inferible solo por la familia de modelos a la que alude el nombre.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de cuantizacion INT8: comparar la calidad de este checkpoint W8A8 frente al modelo base en tareas de generacion, si se dispone del base original para la comparacion.
- Pruebas de carga en runtimes INT8: validar que el checkpoint se carga en vLLM o TensorRT-LLM con kernels de 8 bits y medir latencia y memoria.
- Investigacion sobre degradacion por cuantizacion: analizar la perdida de calidad en tareas de razonamiento y codigo respecto a pesos en BF16.
- Despliegue experimental en entornos con VRAM limitada: el formato INT8 reduce el footprint frente a BF16, lo que permitiria probar modelos de ~35B en GPUs de 48-80 GB, siempre que el checkpoint sea valido.
- Benchmarking interno de infraestructura: usar el modelo como carga de trabajo para medir throughput en servidores con aceleracion INT8.
- Auditoria de seguridad de checkpoints de terceros: inspeccionar pesos, tokenizer y configuracion antes de cualquier uso, dado que el repositorio no ofrece garantias de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~35B parametros en INT8, el peso ronda los 35 GB; anadiendo overhead de activaciones y KV cache, se recomienda un minimo de 48 GB de VRAM para contexto corto.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 6000 Ada 48 GB o configuraciones multi-GPU con 2x RTX 4090 24 GB (sujeto a soporte de paralelismo del runtime).
- Consumer GPU: no cabe en una unica RTX 4090 de 24 GB en INT8; requeriria cuantizacion adicional a 4 bits para intentarlo.
- Opciones de despliegue: vLLM y TensorRT-LLM son los candidatos naturales para W8A8 INT8; llama.cpp y Ollama no soportan de forma nativa este esquema sin reconversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rabinovich/Qwen4-35B-A3B-W8A8-INT8 | no disponible (~35B segun nombre) | no disponible | Apache 2.0 | Repositorio sin descargas ni documentacion |
| Qwen oficial (familia MoE, p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | 32K-128K segun variante | Apache 2.0 | Hugging Face, ampliamente documentado |
| Mixtral 8x7B | ~47B totales / ~13B activos | 32K | Apache 2.0 | Hugging Face, documentado |
| DeepSeek-V2-Lite | ~16B totales / ~2,4B activos | 32K | Licencia propia | Hugging Face, documentado |

La comparativa es orientativa: el checkpoint de Rabinovich no aporta datos verificables de arquitectura ni rendimiento, por lo que la comparacion con modelos oficiales solo puede hacerse por convencion de nomenclatura.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre entrenamiento, datos, alineacion ni evaluacion.
- Procedencia no verificada: no hay evidencia de que exista un modelo oficial Qwen4-35B-A3B; el checkpoint podria ser sintetico, incompleto o no cargar.
- Cero descargas y cero likes: no hay senal de validacion por parte de la comunidad.
- Riesgo de alucinacion: no evaluable sin benchmarks ni pruebas.
- Sesgos: no documentados.
- Idiomas: no declarados; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 declarada, pero al no poder verificar la cadena de procedencia de los pesos, el uso comercial conlleva riesgo legal.
- La cuantizacion INT8 puede degradar tareas sensibles (matematicas, codigo) respecto al modelo base; sin datos de evaluacion no es posible cuantificar la perdida.
- No usar en produccion sin auditoria previa de pesos, tokenizer y configuracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rabinovich/Qwen4-35B-A3B-W8A8-INT8
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos relacionados con este modelo.
