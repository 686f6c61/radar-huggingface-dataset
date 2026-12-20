# vanch007/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer 1.5 30B Uncensored oQ4e es un checkpoint cuantizado en formato MLX del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva de Muse-Glimmer 1.5 30B de Meta. El autor de esta cuantizacion es vanch007, y el resultado es un modelo multimodal de tipo image-text-to-text, con torre de vision retenida y un proceso de cuantizacion mixta de 4 bits (oMLX oQ4e) disenado para ejecucion local en hardware Apple Silicon.

El modelo resuelve el problema de desplegar un modelo de 30B con capacidad de vision y modo de razonamiento en equipos con memoria unificada limitada: los pesos ocupan 20,56 GB repartidos en 5 shards safetensors, lo que permite cargarlo en un Mac con 128 GB de memoria unificada. Es relevante ahora porque combina tres tendencias activas: cuantizacion de precision mixta con calibracion, decodificacion especulativa mediante un drafter independiente (DFlash-2) y modelos con control explicito del esfuerzo de razonamiento.

La ficha se centra en el artefacto cuantizado publicado, no en el modelo original de Meta, cuyos datos de arquitectura y entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con torre de vision; detalles de backbone no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oMLX oQ4e, precision mixta de 4 bits, grupo por defecto de 64, calibracion con `oqe_code_multilingual` (128 muestras, 512 tokens por muestra), BF16 como dtype de punto flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,56 GB), libreria MLX |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es un ajuste del Muse-Glimmer 1.5 30B de Meta. La informacion disponible no describe la arquitectura interna del backbone (tipo de transformer, atencion, capas) ni el proceso de entrenamiento del modelo original: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: se aplico el cuantizador oMLX oQ en su variante mejorada de 4 bits con precision mixta, usando un tamano de grupo de 64, calibracion con el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens) y BF16 como dtype de referencia. La torre de vision se conserva intacta, lo que mantiene la capacidad multimodal. El repositorio incluye `config.json` y `oq_imatrix_report.json` con la precision por modulo y los resultados de calibracion. Como innovacion operativa, el modelo admite decodificacion especulativa con un drafter DFlash-2 independiente (tamano de bloque 8, verificacion adaptativa).

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias a la torre de vision retenida.
- Modo de razonamiento controlable mediante el parametro `reasoning_effort`, con valores `low`, `medium`, `high` y `xhigh`, y presupuesto de pensamiento configurable (el benchmark uso un thinking budget de 96).
- Generacion de codigo y artefactos estructurados: el benchmark local consistio en generar escenas de voxel art verificadas en navegador, lo que implica salida de codigo ejecutable.
- Decodificacion acelerada con drafter externo DFlash-2 (block size 8, verificacion adaptativa).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo de razonamiento y la generacion de codigo verificable son compatibles con flujos agente.

## Casos de uso

- Generacion de codigo para escenas 3D y voxel art: el modelo produce codigo de escena verificable en navegador; el benchmark local demuestra 16/16 escenas correctas con 86.978 tokens de salida en primera generacion, lo que lo hace adecuado para pipelines de generacion procedural con validacion automatica.
- Asistente multimodal local en macOS: al ejecutarse con oMLX sobre Apple Silicon, permite consultas sobre imagenes y texto sin salir del equipo, util para prototipado de producto con requisitos de privacidad.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional por consulta, adecuado para tareas donde se necesita equilibrar latencia y profundidad (clasificacion rapida con `low`, analisis complejo con `high` o `xhigh`).
- Servicio de inferencia local con decodificacion especulativa: combinado con el drafter DFlash-2, alcanza velocidades de decodificacion de 35 a 43,6 tokens por segundo en un M3 Max, suficiente para aplicaciones interactivas de un solo usuario.
- Generacion creativa sin filtros de contenido: al tratarse de una variante "uncensored", encaja en proyectos de escritura creativa o generacion de contenido donde los filtros por defecto resultan restrictivos, siempre que se asuma la responsabilidad de moderacion aguas abajo.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye informes de calibracion y configuracion por modulo, lo que lo convierte en una referencia practica para comparar tecnicas de cuantizacion de 4 bits en modelos multimodales de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es un benchmark local propio del autor:

| Metrica | Resultado |
|---|---:|
| Escenas superadas (Voxel Art Benchmark, fixed-engine) | 16/16 |
| Voxeles renderizados | 84.188 |
| Tokens de salida en primera generacion | 86.978 |
| Velocidad mediana de decodificacion | 41,29 tok/s |
| Rango de velocidad de decodificacion | 34,98–43,61 tok/s |
| Errores de navegador | 0 |

Condiciones: Apple M3 Max con 128 GB de memoria unificada, DFlash-2 activo, una peticion a la vez, temperatura 0,6, top-p 0,95, top-k 20, reasoning effort `low`, thinking budget 96, max output 10.000 tokens. El autor advierte que estas mediciones dependen de la carga de trabajo, el hardware, la longitud de contexto y el muestreo.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 20,56 GB en 4 bits; con overhead de contexto KV y torre de vision, se recomienda al menos 32 GB de memoria unificada, aunque el autor solo documento pruebas con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (M3 Max de 128 GB fue el hardware de prueba). No hay datos de ejecucion en GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: oMLX (version 0.8.7 probada), con `omlx serve --model-dir ./models --port 8000`. Al ser formato MLX, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: mediana de 41,29 tok/s en decodificacion con DFlash-2 activo en M3 Max; rango 34,98–43,61 tok/s.
- Decodificacion especulativa: requiere el drafter independiente kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit (block size 8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Uncensored oQ4e (este) | 30B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Meta Muse-Glimmer 1.5 30B | 30B | no disponible | no disponible | Apache 2.0 (segun el autor) | Hugging Face (meta-models) |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Las tres variantes comparten base y licencia; la diferencia principal es el formato de cuantizacion y el ajuste "uncensored" de la variante intermedia.

## Limitaciones y advertencias

- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado; no debe usarse para inferir el tamano exacto de pesos ni la VRAM.
- Es una cuantizacion de 4 bits: cabe esperar degradacion de precision frente al modelo en BF16, aunque no se publican metricas comparativas.
- La variante "uncensored" implica que el modelo puede generar contenido que los modelos alineados rechazan; en produccion requiere moderacion y politicas de uso propias.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o tasas de alucinacion.
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingue amplia.
- Formato MLX: solo ejecutable en hardware Apple Silicon con oMLX; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- La decodificacion especulativa depende de un drafter externo distribuido por separado; sin el, el rendimiento sera inferior.
- El benchmark local mide una tarea creativa concreta (voxel art) y no es representativo de tareas de razonamiento o codigo general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni validacion independiente.
- La licencia Apache 2.0 se hereda del modelo fuente segun el autor; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/vanch007/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Modelo base (fine-tune uncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 para decodificacion especulativa: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit
- oMLX (runtime): https://github.com/jundot/omlx
- Voxel Art Benchmark: https://github.com/ivanfioravanti/voxel-art-benchmark
