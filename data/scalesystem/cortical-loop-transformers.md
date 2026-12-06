# scalesystem/cortical-loop-transformers

## Resumen

Cortical Loop Transformers es un conjunto de adaptadores recurrentes desarrollado por el usuario scalesystem que se injertan sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer MoE de 35.000 millones de parametros totales. La propuesta consiste en anadir tres "hubs" recurrentes en las capas 11, 23 y 35 (indexacion desde cero) del backbone congelado; cada hub contiene multiples columnas que actualizan a distinta cadencia y intercambian informacion entre si, emulando bucles corticales. El objetivo declarado es mejorar el razonamiento iterativo en tareas como Sudoku 9x9 y los grids de ARC.

El repositorio (2,5 GB) no contiene el modelo completo, sino dos checkpoints independientes de los pesos de los hubs en BF16: uno orientado a tareas agenticas (stage E, 20 columnas por hub, 479.400.267 parametros de hub) y otro orientado a grids ARC (stage H, 32 columnas por hub, 767.036.739 parametros). Ambos se cargan sobre una instancia separada del backbone Qwen4-35B-A3B-FP8, que se distribuye bajo sus propios terminos.

Es relevante ahora porque explora una via poco comun en modelos abiertos: en lugar de escalar profundidad o contexto, anade computo recurrente de bajo rango sobre un backbone congelado. Los resultados publicados son preliminares y de una sola semilla, y el propio autor reconoce que el stage H no resolvio ningun grid completo en las rebanadas ARC evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B-FP8) con tres hubs recurrentes multi-columna injertados en las capas 11, 23 y 35 |
| Parametros totales | No disponible para el conjunto completo; hubs: 479.400.267 (stage E) y 767.036.739 (stage H) |
| Parametros activos | No disponible (el backbone es A3B, pero no se detalla el computo activo resultante tras el injerto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de hubs en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT (codigo y adaptadores); el backbone se distribuye aparte bajo sus propios terminos |
| Formato de pesos | Checkpoints PyTorch `.pt` (BF16); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El diseno parte de un backbone Qwen4-35B-A3B-FP8 congelado y le anade tres hubs recurrentes en las capas 11, 23 y 35. Cada hub agrupa varias columnas de anchura 640, 10 cabezas de atencion y anchura feed-forward de 1.792. Las columnas aplican uno o dos pasos internos siguiendo un patron repetido 1, 1, 2, 2, lo que introduce computo iterativo adicional sin modificar los pesos del backbone. El loader `load_hubs(path)` devuelve el ID del modelo base, los indices de capa objetivo y los tres modulos de hub en CPU, y valida cada peso contra la arquitectura almacenada.

El entrenamiento se realizo por etapas independientes, no acumulativas. El stage E se entreno sobre tareas agenticas con 20 columnas por hub, 16 de ellas congeladas, durante 250 pasos. El stage H se entreno sobre grids ARC con 32 columnas por hub, 28 congeladas, durante 300 pasos. No se documentan en la informacion disponible el volumen de tokens, la composicion del dataset ni si se aplico RLHF o DPO. Los experimentos de Sudoku citados en la model card se entrenaron por separado de los adaptadores Qwen y no guardaron pesos.

## Capacidades

- Generacion de texto y razonamiento iterativo sobre el backbone Qwen4-35B-A3B-FP8, con computo recurrente adicional en los hubs.
- Razonamiento sobre tareas de restricciones: Sudoku 9x9 y grids ARC en las etapas correspondientes.
- Soporte de tareas agenticas en el stage E (entrenado especificamente para ellas).
- Herencia de las capacidades del backbone (codigo, matematicas, multilingue, tool calling) en la medida en que el backbone las ofrezca; no se documentan explicitamente en la informacion disponible.
- Carga modular via `load_hubs` y controlador `MultiHubGraftController` para ejecucion completa.
- No se documentan modos de pensamiento, vision ni audio especificos de los adaptadores.

## Casos de uso

- Investigacion en razonamiento iterativo: usar los hubs como banco de pruebas para medir si el computo recurrente mejora tareas de busqueda con restricciones frente a un transformer de profundidad fija, con el backbone congelado como control.
- Resolucion de Sudoku y puzzles de restricciones: el stage H y los experimentos asociados estan orientados a tableros 9x9; util para evaluar estrategias de refinamiento iterativo en dominios verificables.
- Experimentos con grids ARC: el stage H se entreno sobre este benchmark; sirve para estudiar generalizacion abstracta, aunque los resultados publicados no muestran grids completos resueltos.
- Tareas agenticas de varios pasos: el stage E se entreno sobre tareas agenticas y puede integrarse en pipelines que requieran razonamiento multi-paso sobre el backbone Qwen.
- Reproduccion de articulos: el repositorio incluye `load_hubs.py`, `qwen4_cortical_grow.py`, `train.py` y registros JSON de ejecuciones, lo que permite reproducir las condiciones de entrenamiento y evaluacion.
- Prototipado de arquitecturas hibridas: el patron de columnas con tasas de actualizacion distintas es reutilizable para investigar actualizacion selectiva de estado en modelos congelados.

## Benchmarks y rendimiento

| Tarea | Modelo cortical | Modelo de un solo bucle | Transformer de profundidad fija |
|---|---|---|---|
| Sudoku 9x9, 256 tableros retenidos (coincidencia exacta) | 179 a 16 ticks | 55 a 12 ticks | 49 en una pasada |

Datos de una sola semilla (42) y en la mejor profundidad registrada de cada modelo. Los modelos de Sudoku se entrenaron por separado de los adaptadores Qwen y no se guardaron sus pesos. Para ARC, el stage H no resolvio ningun grid completo en las rebanadas evaluadas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone Qwen4-35B-A3B-FP8 en FP8 requiere del orden de decenas de GB, y los hubs anaden aproximadamente 0,48 GB (stage E) o 0,77 GB (stage H) en BF16.
- GPU recomendadas: no documentadas; por tamano del backbone, se orienta a GPU de datacenter (A100, H100, Blackwell) segun los nombres de los registros de ejecucion.
- Cabe en GPU consumer: no disponible; el backbone de 35B en FP8 excede la VRAM tipica de una RTX 4090 de 24 GB sin tecnicas adicionales.
- Opciones de despliegue: carga via PyTorch 2.4 o superior con `load_hubs.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste adicional depende del numero de ticks y columnas activas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cortical Loop Transformers (este) | Hubs de 0,48-0,77 B sobre backbone 35B-A3B | No disponible | Recurrencia multi-hub sobre backbone congelado | MIT (adaptadores) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35 B totales, A3B activos | No disponible | MoE transformer estandar | Terminos propios del backbone | Hugging Face |
| Modelos de razonamiento recurrentes de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados preliminares: los benchmarks de Sudoku provienen de una unica semilla (42) y de modelos entrenados por separado de los adaptadores publicados.
- El stage H no resolvio ningun grid ARC completo en las rebanadas evaluadas.
- Los checkpoints no son acumulativos: hay que elegir uno de los dos stages; no se pueden apilar.
- El repositorio no incluye el backbone; es necesario descargar Qwen4-35B-A3B-FP8 por separado y aceptar sus terminos.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue de los adaptadores.
- Sin datos de contexto maximo ni de cuantizacion, lo que limita la planificacion de despliegues en produccion.
- La licencia MIT cubre solo codigo y adaptadores; el uso comercial del backbone queda sujeto a su licencia propia.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/scalesystem/cortical-loop-transformers
- Articulo de investigacion: https://ajeetk.com/blog/cortical-loop-transformers/
- Paper: ./paper.pdf (incluido en el repositorio)
- Codigo en GitHub: https://github.com/codejeet/cortical-loop-transformers
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
