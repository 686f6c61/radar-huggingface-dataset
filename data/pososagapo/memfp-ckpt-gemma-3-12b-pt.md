# PososAgapo/memfp-ckpt-gemma-3-12b-pt

## Resumen

`PososAgapo/memfp-ckpt-gemma-3-12b-pt` es una coleccion de checkpoints de investigacion derivados de `google/gemma-3-12b-pt` mediante continued pretraining de corta duracion (unos cientos de pasos por ejecucion). Lo publica el usuario PososAgapo en Hugging Face y no constituye un modelo utilizable en produccion: el propio autor lo etiqueta como `research-checkpoint` y advierte explicitamente de que "no esta pensado como modelos usables". Cada carpeta del repositorio corresponde a una ejecucion y un paso concreto del entrenamiento, con pesos unicamente (sin tokenizer, sin configuracion de generacion ni pipeline asociado).

El interes tecnico reside en que permite reproducir y auditar experimentos de continued pretraining sobre un modelo base de 12 mil millones de parametros de la familia Gemma 3 de Google. Sirve como material de estudio para investigadores que quieran comparar el efecto de distintos pasos de entrenamiento sobre los pesos, o para validar metodologias de ajuste antes de escalar a ejecuciones completas. No es una release de un modelo afinado con instrucciones ni un asistente conversacional.

El repositorio ocupa 25,6 GB en formato safetensors, coherente con los pesos de un modelo denso de 12B en precision bf16/fp16. No se dispone de informacion sobre la composicion del dataset de continued pretraining, la longitud de contexto efectiva tras el ajuste ni los idiomas cubiertos. La licencia es la Gemma Terms of Use, con las restricciones de la Gemma Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-12b-pt; no se detalla en la model card) |
| Parametros totales | 12 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la del modelo base Gemma 3 12B PT no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (weights only, un subdirectorio por ejecucion y paso) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-3-12b-pt`, un transformer decoder-only denso de 12B parametros publicado por Google como modelo preentrenado (sufijo `-pt`, sin ajuste de instrucciones). La model card de este repositorio no aporta detalles adicionales sobre atencion, capas ni tokenizer; cualquier dato arquitectonico debe consultarse en la ficha oficial del modelo base.

El entrenamiento realizado por el autor consiste en continued pretraining de corta duracion: unas pocas centenas de pasos por ejecucion, con un subdirectorio por cada combinacion de ejecucion y paso. No se documenta el numero de tokens procesados, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. El objetivo declarado es puramente experimental y de investigacion.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Gemma 3 12B PT.
- Razonamiento y conocimiento general en la medida en que lo conserve el checkpoint tras el continued pretraining (no evaluado).
- Capacidades multilingues: no documentadas para estos checkpoints.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Uso como material de investigacion para comparar estados intermedios de entrenamiento.

## Casos de uso

- Investigacion sobre continued pretraining: cargar distintos subdirectorios con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")` para estudiar como evolucionan los pesos y las representaciones a lo largo de los pasos de entrenamiento.
- Auditoria de metodologia de ajuste: comparar checkpoints intermedios para validar tecnicas de entrenamiento antes de lanzar ejecuciones a mayor escala.
- Reproducibilidad experimental: usar los pesos publicados como referencia para replicar los resultados de las ejecuciones cortas del autor.
- Analisis de degradacion o deriva: medir si el continued pretraining de pocos cientos de pasos altera capacidades del modelo base mediante evaluaciones propias.
- Docencia y formacion: ejemplificar en cursos de IA el ciclo de vida de un checkpoint y la diferencia entre modelo base, checkpoint intermedio y modelo final.
- Base para experimentos de merging o interpolacion de pesos: utilizar los distintos pasos como puntos de partida para estudiar tecnicas de combinacion de modelos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines automatizados, dado que el autor descarta explicitamente su uso como modelo funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 25,6 GB en safetensors; en bf16/fp16 se necesitan aproximadamente 24 GB solo para los pesos, mas memoria para el contexto y el runtime (del orden de 28-32 GB en total para secuencias moderadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con al menos 40 GB de VRAM para fp16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) no cabe en fp16 sin tecnicas de offload o cuantizacion; seria necesario cuantizar a 8 bits o 4 bits (no se publican versiones GGUF/AWQ/GPTQ de estos checkpoints).
- Opciones de despliegue: vLLM, TGI o transformers con `AutoModelForCausalLM.from_pretrained` indicando el subfolder correspondiente. No hay pipeline declarado ni tokenizer propio en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-gemma-3-12b-pt | 12B (denso) | no disponible | Gemma Terms of Use | Hugging Face (checkpoints de investigacion) | Continued pretraining corto, weights only, no usable como modelo final |
| google/gemma-3-12b-pt | 12B (denso) | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (modelo base oficial) | Modelo preentrenado de referencia del que derivan estos checkpoints |
| google/gemma-3-12b-it | 12B (denso) | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (modelo ajustado a instrucciones) | Version lista para uso conversacional, frente al caracter experimental de este repo |

## Limitaciones y advertencias

- El autor indica explicitamente que estos pesos "no estan pensados como modelos usables"; son checkpoints intermedios de experimentos de investigacion.
- Solo se publican pesos: no hay tokenizer, configuracion de generacion ni pipeline, lo que complica la carga directa sin recurrir al modelo base.
- No hay informacion sobre el dataset de continued pretraining, por lo que se desconocen sesgos introducidos y posibles filtraciones de datos.
- Riesgo de alucinacion no evaluado para estos checkpoints; al ser continued pretraining sin ajuste de instrucciones, no estan alineados para uso conversacional.
- Idiomas y longitud de contexto efectiva tras el ajuste no documentados.
- Uso comercial sujeto a la Gemma Terms of Use y a la Gemma Prohibited Use Policy de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de calidad.
- No se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ) que faciliten su despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-gemma-3-12b-pt
- Modelo base: https://huggingface.co/google/gemma-3-12b-pt
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
