# parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX

## Resumen

Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX es un checkpoint experimental de MLX publicado por el usuario parkingsoman que contiene un núcleo de razonamiento de 5,90B de parámetros activos derivado del modelo MoE Qwen/Qwen4-35B-A3B (a través de la variante cuantizada mlx-community/Qwen4-35B-A3B-oQ3e-mtp). El autor lo presenta como un prototipo temprano de investigación, distribuido para que otros evalúen y construyan sobre la técnica de extracción. El modelo puede ejecutarse de forma autónoma sin descargar el padre de 35B ni clonar repositorios auxiliares.

La pieza clave es el método de extracción: poda geométrica con zero-SGD (sin entrenamiento por descenso de gradiente) combinada con recuperación aditiva mediante Hessian OBS, que produce un MoE disperso empaquetado en 4 bits con 3,96B de parámetros en 40 capas, más un backbone de lenguaje intacto de 1,94B parámetros. El resultado conserva buena parte del comportamiento de razonamiento multi-paso y uso de herramientas, pero el propio autor advierte de que el modelo entra en bucles con frecuencia en prompts desconocidos o cadenas largas de razonamiento.

Su relevancia actual es doble: por un lado, demuestra que es posible destilar un MoE de 35B a un núcleo de 5,9B sin SGD; por otro, ofrece un despliegue práctico en Apple Silicon con solo ~9,9 GB de RAM residente gracias a que la tabla PLE de n-gramas de 12,8 GB permanece mapeada en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (qwen4_moe) con backbone transformer de 40 capas y tabla PLE de n-gramas; inferencia nativa MLX |
| Parametros totales | 5,90B activos de lenguaje según el autor (3,96B en MoE empaquetado + 1,94B en backbone); el recuento de parámetros no está verificado |
| Parametros activos | 5,90B (núcleo de razonamiento; el padre era MoE 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits empaquetado (MoE en buckets dispersos) y tabla PLE de n-gramas en 4 bits; etiquetas adicionales indican 3-bit en el linaje del modelo base |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (los pesos siguen la licencia de Qwen/Qwen4-35B-A3B; `core_moe.py` y `run.py` son MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte del backbone de lenguaje de Qwen4 con 40 capas, conservado intacto (1,94B parámetros, ~2,58 GB) tras eliminar la torre de visión y el módulo MTP. Sobre ese backbone se ha extraído un MoE disperso y empaquetado en 4 bits con 3,96B parámetros repartidos en las 40 capas, denominado PackedBucketed1Shot en el código del autor: tensores MoE de ancho irregular agrupados en buckets.

La técnica de extracción es zero-SGD geometric pruning con recuperación aditiva Hessian OBS: no hay descenso de gradiente, sino poda geométrica seguida de correcciones aditivas calculadas con el Hessian. Adicionalmente, el bundle incluye la tabla PLE (Positional Language Embedding) de n-gramas de Qwen4, cuantizada a 4 bits y con 12,80 GB, almacenada en tres ficheros safetensors y gestionada mediante `ple-store.json`; gracias a `mlx-vlm` esta tabla se mantiene mapeada en SSD (0 GB de RAM) y solo ocupa ~9,9 GB de RAM residente.

Los datos de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles: al ser un proceso de poda sin SGD, no se reporta un corpus de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso (cadenas de pensamiento con etiquetas think).
- Resolución de problemas aritméticos simples paso a paso, según los ejemplos del README.
- Uso de herramientas (tool use) en tareas de lógica multi-paso, con tasa de acierto marginal reportada por el autor.
- Recuperación de errores en contexto (3/3 en el conjunto de error recovery X1-X6).
- Instrucciones mediante system prompt y modo interactivo de chat en consola.
- Solo inglés; no se reportan capacidades de visión ni audio (la torre de visión ha sido eliminada explícitamente).
- No pretende responder trivia de memoria (0/6 en trivia leaks según el autor).

## Casos de uso

- Investigación en destilación de MoE sin SGD: el bundle permite reproducir y auditar el método zero-SGD + Hessian OBS sobre un modelo concreto, comparando el núcleo extraído frente al padre de 35B.
- Evaluación y benchmarking en Apple Silicon: el usuario puede lanzar sus propias evals locales con el `run.py` incluido, ya que el checkpoint se carga sin necesidad del padre de 35B ni de dependencias externas.
- Desarrollo de prototipos de razonamiento aritmético en portátil: con ~9,9 GB de RAM residente y 52-60 tok/s en M5 Max, es viable probar prompts de cálculo paso a paso y encadenados en un Mac de 16 GB.
- Integración en pipelines de agentes de investigación: el modelo maneja uso de herramientas y razonamiento multi-paso, por lo que sirve para experiencias controladas de agentes donde los errores de bucle se toleren o se filtren en la capa superior.
- Educación y demostración del impacto de la poda: al ser un prototipo explícitamente experimental, es útil para ilustrar en docencia o artículos cómo un MoE de 35B puede compactarse a 5,9B activos y qué costes (looping, pérdida de cobertura) introduce.
- Experimentación con cuantización y particionado PLE: el diseño separa backbone, MoE empaquetado y tabla PLE, lo que permite estudiar por separado la memoria residente frente a la almacenada en disco en equipos con SSD rápido.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del autor sobre su suite propia:

| Prueba | Resultado (según autor) |
|---|---|
| V1-V12 (checkpoint fuente R2_FullH_a05) | 9/12 |
| V1-V12 en eval independiente B=12 | 11/12 |
| Holdout cruzado X1-X6 (no visto) | 3/6 |
| Error recovery (3/3) | 3/3 |
| 3-Axis Microscope | 11/18 |
| Trivia leaks | 0/6 |
| Carga en frío (bundle 4-bit, HF_HUB_OFFLINE=1) | ~1,1-1,9 s |
| RSS pico | 9,57 GiB |
| Velocidad greedy decode (M5 Max) | 52-60 tok/s |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~9,9 GB residentes en Apple Silicon; pico medido de 9,57 GiB durante la inferencia standalone con `run.py`.
- Almacenamiento: ~22,7 GB de descarga total, de los cuales 12,8 GB corresponden a la tabla PLE mmap'ada en SSD.
- Si cabe en GPU consumer: no aplica en el sentido habitual; el target es Apple Silicon, donde cabe en Macs de 16 GB de RAM (por ejemplo M5 Max, con 52-60 tok/s greedy).
- No se ha validado sobre GPU NVIDIA (CUDA) ni se reporta despliegue con vLLM, llama.cpp, Ollama o TGI; los loaders estándar de `mlx_lm` y `mlx_vlm` no reconocen los tensores MoE empaquetados en buckets, por lo que debe usarse el `run.py`/`core_moe.py` incluidos.
- Latencia: carga en frío de ~1,1-1,9 s en las pruebas del autor; throughput de 52-60 tok/s en greedy decoding sobre M5 Max.

## Comparativa con modelos similares

| Aspecto | Este checkpoint (5,9B, zero-SGD) | Qwen/Qwen4-35B-A3B (padre) | mlx-community/Qwen4-35B-A3B-oQ3e-mtp (base directa) |
|---|---|---|---|
| Parámetros activos | 5,90B según autor | 35B-A3B (según nombre) | 35B-A3B (según nombre) |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Formato/quantización | 4 bits empaquetado + PLE 4-bit | no disponible | oQ3e (3-bit según tag) |
| Licencia | Apache 2.0 | Apache 2.0 (indicada por el autor) | Apache 2.0 (indicado por el autor) |
| Estado | Prototipo temprano de investigación | Modelo publicado | Modelo cuantizado comunitario |
| Rendimiento | Solo evals propias del autor (ver tabla anterior) | no disponible | no disponible |
| Requisitos | ~9,9 GB RAM en Apple Silicon, SSD rápido | no disponible | no disponible |

No se dispone de comparativas con otros modelos fuera del linaje Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- Prototipo temprano y explícitamente "buggy" según el autor: se esperan fallos en prompts desconocidos.
- Bucles de repetición en cadenas largas de razonamiento (etiquetas think), recuperación de errores multi-turno y preguntas de trivia memorizada; en esas preguntas divaga en lugar de responder "no sé".
- Evaluaciones muy limitadas y de suite propia (12+6 casos principales), no comparables a benchmarks estándar.
- Solo inglés; capacidades multilingües no reportadas.
- No es un modelo listo para producción sin filtros externos de repetición y validación adicional.
- Los loaders estándar de MLX no lo cargan correctamente por el layout MoE empaquetado; es obligatorio usar `run.py`/`core_moe.py`.
- Licencia Apache 2.0 en pesos (heredada de Qwen4) y MIT en los scripts de extracción; verificar condiciones de uso comercial del modelo base en el repositorio de Qwen.
- El recuento de parámetros del autor no está verificado; el tamaño del repo (22,7 GB) no debe interpretarse como inferencia directa de tamaño de pesos.
- El modelo sigue dependiendo de la tabla PLE de 12,8 GB en SSD: requiere unidad rápida y espacio libre; no es un despliegue puramente en RAM.

## Enlaces

- Hugging Face: https://huggingface.co/parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX
- Repositorio de investigación y código de extracción: https://github.com/ParkingSoman/Cale_Experimentation
- Modelo base en MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
