# OpensourceWTF/Inkling-2-Small-exl3

## Resumen

Inkling-2-Small-exl3 es un conjunto de cuantizaciones EXL3 del modelo base thinkingmachines/Inkling-2-Small, publicadas por el usuario OpensourceWTF. El modelo original lo desarrolla Thinking Machines y es un transformer de tipo mezcla de expertos (MoE) con 48 capas y 384 expertos enrutados por capa, según se deduce de la información de asignación de bits de la model card. Las cuantizaciones se han generado con exllamav3 y están pensadas para su uso con esa misma librería, no con otros runners habituales.

La relevancia de esta publicación es doble. Por un lado, reduce el peso del checkpoint original (393,5 GB en el checkpoint de referencia) hasta 82,5 GB en la variante de 1.02 bpw, lo que permite aproximarse a un despliegue en hardware más modesto. Por otro, el autor ha tenido que escribir el soporte de arquitectura `inkling2` para exllamav3, ya que la versión estándar no puede cargar estos pesos. Ese parche se distribuye junto con los cuantizados, pero solo cubre conversión, medición y generación greedy simple.

El repositorio tiene un tamaño total de 589,2 GB porque incluye todas las ramas de cuantización. Cada rama es un conjunto independiente de shards EXL3. La licencia de los pesos es Apache-2.0 y la del formato EXL3 y exllamav3 es MIT. No hay información sobre idiomas soportados ni sobre resultados de benchmarks de generación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 48 capas, 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con 1.02, 1.75, 1.99 y 2.99 bpw (ramas independientes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT (formato EXL3 y exllamav3) |
| Formato de pesos | EXL3 (shards propios de exllamav3); vision tower y MTP head en bf16 sin cuantizar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas y 384 expertos enrutados por capa. La model card del cuantizado no detalla el número total de parámetros ni los parámetros activos, pero sí revela la estructura de asignación de bits por capa y por experto, lo que confirma la organización en 48 capas con 384 expertos enrutados. El checkpoint de referencia usa expertos en NVFP4/MXFP8 y el trunk en bf16, con un tamaño de 393,5 GB.

Las cuantizaciones se han generado con el pipeline de autocalibración de exllamav3. Se muestreó una traza de calibración desde el modelo original servido en OpenRouter (proveedor Together), con 374 respuestas y 697.822 tokens de respuesta empaquetados en 250 filas de hasta 2048 tokens. Después se midió la sensibilidad de los expertos de cada capa con `sc_measure.py --streaming --shaped` y se optimizó la asignación de K por capa con `sc_optimize.py -mink 1 -maxk 4`. El trunk y la cabeza reciben K igual al K máximo de los expertos más dos. La conversión usa `convert.py` con `-mae 0.01`, que asigna a cada experto su propia Hessiana y redujo el error de capa entre un 27% y un 34% en una prueba sobre las primeras capas.

No se cuantizan el embedding de tokens, el router, los attention sinks, las convoluciones cortas, las normas ni las queries de atención residual. La torre de visión y la cabeza MTP se copian sin cambios en bf16 (4,1 GB) en cada rama. La atención implementada en el parche es una versión simple del sesgo logit relativo y los sinks, sin soporte de paged cache ni de Generator.

## Capacidades

- Generación de texto: el modelo base es de tipo text-generation, y las cuantizaciones conservan esa capacidad, aunque el parche de exllamav3 solo garantiza generación greedy simple.
- Razonamiento y matemáticas: no hay datos específicos en la información disponible sobre el rendimiento del modelo base en estas tareas.
- Código: no hay datos específicos en la información disponible.
- Visión: la torre de visión se conserva en bf16 en cada rama, pero la model card indica que los cuantizados son solo de texto y no detalla el uso de la torre de visión en el parche.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no hay información explícita en la model card, aunque el nombre del modelo base sugiere una variante con capacidades de razonamiento; no se confirma.
- Cabeza MTP (multi-token prediction): se conserva en bf16 en cada rama, pero el parche no implementa decodificación especulativa con ella.

## Casos de uso

- Evaluación de cuantizaciones EXL3: el caso más directo es medir la degradación de perplejidad y la concordancia top-1 de cada rama frente al checkpoint original, usando `eval/model_diff.py` y `eval/ppl.py` de exllamav3. La rama de 1.02 bpw es la única que cabe entera en una GPU de 96 GB y permite obtener perplejidad completa en un solo dispositivo.
- Investigación sobre asignación de bits en MoE: las recetas `recipe.yaml` por tensor y los mapas de K por capa permiten estudiar cómo se distribuye el presupuesto de bits entre expertos enrutados, trunk y cabeza, y comparar estrategias por capa frente a por experto (rama 1.75 bpw).
- Despliegue en hardware limitado con streaming de capas: el autor probó a transmitir las capas o a mantener el trunk en GPU paginando los expertos enrutados bajo demanda, lo que sirve como referencia para montar inferencia de modelos MoE grandes con memoria insuficiente.
- Generación greedy en pipelines de prueba: el parche permite conversión, medición y generación greedy simple, suficiente para pruebas de humo y validación de prompts antes de pasar a un despliegue completo.
- Estudio de calibración con trazas externas: la traza de calibración (374 respuestas, 697.822 tokens) y el uso de `-mae 0.01` con Hessiana por experto son un caso práctico para reproducir y comparar metodologías de calibración en modelos MoE.
- Base para portar la arquitectura `inkling2` a otros runners: el patch series y el git bundle incluidos en `exllamav3-inkling2/` sirven como punto de partida para implementar la arquitectura en otros servidores o para añadir paged cache y Generator a exllamav3.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de divergencia respecto al checkpoint original, medidas con `eval/model_diff.py` sobre wikitext-2 test (100 filas de 2048 tokens). No hay resultados de MMLU, HumanEval, GSM8K ni similares, porque las evaluaciones de generación requieren el Generator y la paged cache de exllamav3, que el parche `inkling2` no implementa.

| Rama | Perplejidad B | Concordancia top-1 | KL (A,B) | KL (B,A) | Perplejidad B con `-gp` | Top-1 con `-gp` | KL (A,B) con `-gp` |
|---|---:|---:|---:|---:|---:|---:|---:|
| source (modelo A) | 4,06381460 | — | — | — | 8,85000714 | — | — |
| 2.99bpw | 4,75948204 | 0,8672 | 0,25917166 | 0,16717809 | 10,98381872 | 0,8367 | 0,26225683 |
| 1.99bpw | 5,60385430 | 0,7978 | 0,54950179 | 0,33236999 | 13,01754256 | 0,7750 | 0,48791120 |
| 1.75bpw | 4,53966664 | 0,8685 | 0,15623883 | 0,12469767 | 10,09789441 | 0,8442 | 0,20987597 |
| 1.02bpw | 10,75714223 | 0,6312 | 1,79623947 | 0,99631458 | 19,89612224 | 0,6355 | 1,46618018 |

La rama de 1.75 bpw obtiene mejor perplejidad y mejor concordancia top-1 que la de 1.99 bpw, a pesar de tener menos bits por peso, lo que refleja la asignación por experto en lugar de por capa. La rama de 1.02 bpw degrada claramente la perplejidad (10,76 frente a 4,06 del original).

## Requisitos de hardware

- VRAM estimada: el checkpoint de referencia ocupa 393,5 GB; las ramas EXL3 ocupan 228,4 GB (2.99 bpw), 154,3 GB (1.99 bpw), 136,4 GB (1.75 bpw) y 82,5 GB (1.02 bpw), incluyendo 4,1 GB de torre de visión y cabeza MTP en bf16.
- GPU recomendadas: el autor probó con una GPU de 96 GB. Solo la rama de 1.02 bpw cabe entera en ese dispositivo para `eval/ppl.py`; las demás y el checkpoint original fallan con "Insufficient VRAM in split for model and cache". Para el resto de ramas se necesita streaming de capas o paginación de expertos.
- GPU de consumo: no hay datos sobre si alguna rama cabe en GPU de consumo. La rama de 82,5 GB no cabe en tarjetas de 24 GB ni de 48 GB sin técnicas de offload o paginación.
- Opciones de despliegue: exllamav3 con el parche `inkling2` incluido en el repositorio, aplicado sobre el commit `db26d5d80ee0058da4e615696b2e329dc82dc364` de la rama `dev`. No funciona en TabbyAPI ni en otros servidores de exllamav3 porque el parche no tiene paged cache ni Generator. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El parche ejecuta los expertos enrutados por la ruta densa de exllamav3 por experto, lo que no es representativo de un despliegue optimizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-exl3 (este) | no disponible (MoE, 48 capas, 384 expertos/capa) | no disponible | EXL3 | Apache-2.0 / MIT | Hugging Face, requiere parche |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | NVFP4/MXFP8 + bf16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El parche `inkling2` no forma parte de exllamav3 upstream y no tiene soporte de paged cache ni de Generator, por lo que no funciona en TabbyAPI ni en otros servidores de exllamav3.
- Solo se garantiza conversión, medición y generación greedy simple; no se han ejecutado las evaluaciones de generación (`humaneval.py`, `mmlu.py`, `ifbench.py`, `bbeh_mini.py`, `longctx.py`).
- La rama de 1.02 bpw presenta una degradación notable de perplejidad (10,76 frente a 4,06 del original) y una concordancia top-1 de 0,63, lo que la hace poco fiable para producción.
- La rama de 1.75 bpw supera en métricas a la de 1.99 bpw, lo que indica que la asignación por capa de esta última no es óptima; conviene revisar la receta antes de elegirla.
- Los cuantizados son solo de texto; la torre de visión se copia sin cambios pero no se detalla su uso en el parche.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni comportamiento multilingüe.
- El modelo completo no cabe en una GPU de 96 GB; el despliegue requiere streaming de capas o paginación de expertos, con la complejidad y la latencia que ello implica.
- Aunque la licencia de los pesos es Apache-2.0, el uso comercial requiere verificar las condiciones del modelo base y del formato EXL3 (MIT).
- El repositorio ocupa 589,2 GB en total; descargar todas las ramas no es necesario y conviene limitarse a la rama de interés.

## Enlaces

- Repositorio del cuantizado: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Rama 2.99bpw: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3/tree/2.99bpw
- Rama 1.99bpw: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3/tree/1.99bpw
- Rama 1.75bpw: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3/tree/1.75bpw
- Rama 1.02bpw: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3/tree/1.02bpw
- Parche de arquitectura `inkling2`: https://huggingface.co/OpensourceWTF/Inkling-2-Small-exl3/tree/main/exllamav3-inkling2
- Repositorio de exllamav3: https://github.com/turboderp-org/exllamav3
