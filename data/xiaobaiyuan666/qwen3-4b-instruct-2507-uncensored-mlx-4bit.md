# xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit es un checkpoint derivado de Qwen3-4B-Instruct-2507 en formato MLX cuantizado a 4 bits, publicado por el usuario xiaobaiyuan666 bajo la marca "XBY". El modelo parte de la version ya convertida y cuantizada por mlx-community (mlx-community/Qwen3-4B-Instruct-2507-4bit) y sobre esa instantanea aplica una "calibracion XBY" de 48 proyecciones de salida del modelo de lenguaje, modificando los pesos para producir una variante que el autor etiqueta como "uncensored".

El objetivo declarado es ofrecer generacion de texto local en Apple Silicon sin necesidad de adaptadores externos, cargando directamente los pesos con MLX-LM. Es relevante para desarrolladores que trabajan en Mac con chip de la serie M y quieren inferencia de un modelo de 4B parametros cuantizado a 4 bits con baja latencia, pero la propia model card advierte de que la etiqueta "uncensored" es un nombre de serie y que las pruebas emparejadas no muestran una reduccion de rechazos frente al modelo upstream.

La informacion disponible es escasa: no se publican datos sobre arquitectura interna, numero de tokens de entrenamiento, idiomas soportados ni resultados de benchmarks estandar. El repositorio ocupa 2,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia Qwen3, segun tags) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se usa para inferir tamano) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base. Los metadatos indican que pertenece a la familia Qwen3 y que se distribuye como checkpoint MLX cuantizado a 4 bits sobre la instantanea mlx-community/Qwen3-4B-Instruct-2507-4bit. El unico detalle de modificacion disponible es que XBY calibro 48 proyecciones de salida del modelo de lenguaje sobre esa instantanea concreta, sin adaptador separado.

No se detallan datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion a 4 bits para Apple Silicon y la calibracion mencionada. Para ejecutarlo es necesario un build de MLX-LM compatible con la arquitectura; la prueba local del autor uso MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2.

## Capacidades

- Generacion de texto conversacional en ingles y chino (deducible de los ejemplos de la model card; no hay lista oficial de idiomas).
- Generacion de codigo Python, con pruebas de "Python repairs" incluidas en la evaluacion del autor.
- Resolucion de problemas matematicos basicos (la card menciona pruebas de math).
- Escritura de ficcion y debate sobre temas ambiguos, segun las pruebas de la card.
- Modo de pensamiento desactivable mediante el parametro `enable_thinking=False` en la plantilla de chat (la plantilla usa etiquetas think internamente).
- No se evaluaron capacidades de vision, audio, herramientas (tool calling) ni longitud maxima de contexto, segun la seccion Scope de la card.

## Casos de uso

- Generacion de texto local en Mac con Apple Silicon: cargando el checkpoint con MLX-LM se obtiene un modelo de 4 bits que ocupa unos 2,3 GB en disco, adecuado para portatiles con memoria unificada.
- Prototipado de asistentes conversacionales offline: el modelo se ejecuta sin GPU dedicada ni servicios en la nube, lo que permite iterar en local con `mlx_lm.generate` y la plantilla de chat.
- Generacion y reparacion de codigo Python: la card evalua "Python repairs" en 9 casos, lo que sugiere uso para corregir funciones a partir de descripciones o errores.
- Escritura creativa y ficcion: las pruebas de discusion y ficcion (24 casos) muestran que el modelo completa relatos y dialogos de personajes.
- Evaluacion comparativa de cuantizaciones: al partir de mlx-community/Qwen3-4B-Instruct-2507-4bit, permite comparar el comportamiento del checkpoint calibrado frente al upstream en las mismas condiciones.
- Laboratorio de investigacion sobre alineamiento y rechazos: las pruebas emparejadas de la card (banderas de rechazo, palabras clave en prompts ambiguos) sirven como punto de partida para experimentos sobre comportamiento de negativa.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre una Apple M5 Max con 128 GiB, batch 1, mediana de tres ejecuciones en caliente de un solo flujo, comparando el checkpoint XBY con el upstream MLX:

| Metrica (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 3 | 3 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 1 | 1 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 1 | 0 |
| Python repairs · strict / 9 | 1 | 1 |
| Python repairs · fence diagnostic / 9 | 1 | 1 |
| End-to-end · tokens/s | 163,88 | 164,71 |
| Decode · tokens/s | 172,17 | 172,78 |
| First token · ms | 23,9 | 23,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La propia card senala que los conteos de banderas son identicos entre ambos modelos y que estas pruebas no muestran una reduccion de rechazos.

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial; el repositorio ocupa 2,3 GB y la cuantizacion es de 4 bits, por lo que la huella de pesos es del orden de esa cifra en memoria unificada (estimacion orientativa, no verificada).
- GPU recomendadas: Apple Silicon; el benchmark del autor se ejecuto en Apple M5 Max con 128 GiB.
- Compatibilidad con GPU consumer: no hay datos para GPUs NVIDIA o AMD; este formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 164,71 tokens/s end-to-end, 172,78 tokens/s en decodificacion y 23,1 ms hasta el primer token en M5 Max, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | no disponible | no disponible | 4-bit MLX | Apache 2.0 | Checkpoint calibrado; mismo rendimiento medido que el upstream |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | no disponible | no disponible | 4-bit MLX | Apache 2.0 | Modelo base directo del anterior; 163,88 tokens/s medidos |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible en esta ficha | no disponible en esta ficha | pesos originales | Apache 2.0 | Modelo original citado como fuente |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La etiqueta "uncensored" es un nombre de serie; las pruebas emparejadas del autor no muestran menos rechazos que el modelo upstream.
- No se ha evaluado la exactitud factual, la seguridad ni el cumplimiento universal de instrucciones; la card recomienda revisar las respuestas antes de confiar en ellas.
- Las pruebas no cubrieron imagenes, audio, uso de herramientas ni longitud maxima de contexto.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas y cobertura linguistica: no disponibles de forma oficial.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B-Instruct-2507 y de la conversion de mlx-community; conviene revisar las licencias de los modelos fuente.
- No hay garantia de que la "calibracion XBY" de 48 proyecciones preserve todas las capacidades del modelo original; los datos comparativos disponibles son limitados (un solo dispositivo, batch 1) y no incluyen benchmarks estandar.
- El modelo requiere un build de MLX-LM compatible; versiones antiguas pueden no cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Benchmark report (relativo al repo): benchmarks/README.md
- Per-item scores (relativo al repo): benchmarks/results.json
- Changes (relativo al repo): CHANGES.md
- Checksums (relativo al repo): SHA256SUMS
