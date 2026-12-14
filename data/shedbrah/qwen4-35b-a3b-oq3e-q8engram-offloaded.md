# ShedBrah/Qwen4-35B-A3B-oQ3e-Q8Engram-Offloaded

## Resumen

Qwen4-35B-A3B-oQ3e-Q8Engram-Offloaded es un checkpoint experimental de Qwen4-35B-A3B para Apple Silicon, publicado por el usuario ShedBrah (comunidad, no oficial) y orientado a inferencia local en Macs con memoria unificada limitada. Combina un backbone oQ3e de precisión mixta (procedente de mlx-community/Qwen4-35B-A3B-oQ3e-mtp) con un Engram de 8 bits almacenado de forma independiente y expertos enrutados descargados dinámicamente a SSD mediante una caché configurable. El resultado es un repack que reduce el pico de memoria de MLX a costa de throughput.

El modelo base es un transformer MoE de Qwen con 35B de parámetros totales y 3B activos (etiqueta A3B), 40 capas MoE con 256 expertos por capa y una tabla de embeddings Engram de 160.003.584 filas de anchura 128 (unos 23,04 GB respaldados por SSD). La innovación del repack no está en la arquitectura, sino en el empaquetado: el Engram se sirve como almacenamiento mapeado en memoria y los expertos se cargan bajo demanda con un presupuesto de caché, sin necesidad de runtime personalizado ni parches sobre MLX-VLM.

Es relevante ahora porque demuestra una vía práctica para ejecutar un MoE de 35B en hardware de consumo Apple con un pico de memoria de MLX de 10-13 GB, a cambio de una caída notable de velocidad (de ~40-50 t/s en configuración residente a 12,6-29,3 t/s con caché de expertos de 6-10 GB). Se trata de un artefacto de comunidad sin benchmarks oficiales del modelo base y con validación limitada a un único hardware (M4 Max, 128 GB) y una única carga de trabajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Engram de 8 bits y offload de expertos a SSD; pesos en MLX |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado por el autor del repack) |
| Parámetros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ3e (precisión mixta ~3 bits) en el backbone; Engram afín de 8 bits, group size 32; KV cache Q8 opcional en benchmarks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repack con manifiestos externos para el Engram; sin GGUF |
| Capas MoE | 40, con 256 expertos por capa |
| Tabla Engram | 160.003.584 filas × 128 de anchura (~23,04 GB en SSD) |
| Cabeza MTP | Excluida del repack |
| Tamaño del repo | 40,6 GB |
| Librería | mlx (MLX-VLM 0.8.4) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de Qwen: 40 capas MoE, 256 expertos por capa y 3B de parámetros activos sobre 35B totales. El repack mantiene el backbone oQ3e de precisión mixta sin cuantización adicional durante el ensamblado, sustituye el Engram por una versión afín de 8 bits con group size 32 almacenada de forma externa, y descarta los metadatos heredados de escalas FP8 y los pesos del predictor MTP. Los expertos enrutados se sirven desde SSD con una caché de memoria configurable.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo original empleó RLHF, DPO u otras técnicas de alineación; esos datos corresponden a la model card de Qwen y no se incluyen en la información proporcionada. La innovación técnica del repack es el esquema de offload: almacenamiento mapeado en memoria nativo de MLX-VLM, manifiestos externos del Engram y una caché de expertos con presupuesto ajustable, todo ello sin runtime propio ni parches.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (niveles off, low, high y xhigh) y parámetro preserve_thinking.
- Generación de código y SQL: el benchmark del autor usa un esquema de base de datos sintético de 4.551 tokens y una instrucción de generación SQL.
- Soporte de tool calling y function calling mediante la plantilla de chat nativa del tokenizer de Qwen4 (parámetro tools).
- Flujos agénticos y razonamiento multi-paso, con recomendación del autor de usar reasoning_effort="high" y preserve_thinking=True.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades multimodales: la librería es mlx-vlm y el repack incluye la etiqueta mlx-vlm, pero la inferencia multimodal no ha sido validada por el autor.
- Contexto largo: soportado por la arquitectura base, pero no validado en este repack.

## Casos de uso

- Inferencia local en Macs con memoria limitada: el objetivo de diseño es desplegar un MoE de 35B en Apple Silicon de 24 GB usando caché de expertos de 6 GB; el autor lo describe como objetivo, no como compatibilidad verificada.
- Generación de SQL y esquemas de bases de datos: el benchmark del autor emplea precisamente esta carga; útil para asistentes de consulta sobre esquemas, con validación obligatoria del dialecto generado.
- Asistentes de código en local: el modelo base soporta tool calling y razonamiento multi-paso, adecuado para autocompletado y refactorización en entornos sin conexión.
- Prototipado de agentes con tool use: la plantilla de chat nativa acepta definiciones de herramientas y niveles de esfuerzo de razonamiento, lo que permite experimentar con agentes multi-paso en local.
- Experimentación con técnicas de offload: útil como banco de pruebas para investigar cachés de expertos, cuantización mixta y almacenamiento mapeado en memoria sobre MLX.
- Reproducción de benchmarks de memoria: el checkpoint incluye inference.py y configuraciones de caché documentadas, lo que facilita reproducir las mediciones de pico de memoria y throughput en hardware Apple.
- Educación e investigación sobre MoE: permite estudiar el comportamiento de enrutamiento de expertos y el efecto de la caché en la latencia sin necesidad de clústeres GPU.

## Benchmarks y rendimiento

El autor publica mediciones propias en Apple M4 Max con 128 GB de memoria unificada, MLX-VLM 0.8.4, decodificación greedy, sobre una carga sintética de esquema de base de datos y generación SQL de 4.551 tokens. Son ejecuciones individuales, no promediadas.

| Configuración | Prefill (t/s) | Generación (t/s) | Pico MLX (GB) | Pico RSS (GB) |
|---|---:|---:|---:|---:|
| Backbone residente, inferencia por defecto | 818,24 | 40,65 | 19,900 | no disponible |
| Backbone residente, prefill optimizado | 1065,60 | 49,04 | 18,399 | no disponible |
| Backbone residente, KV cache Q8 | 1131,82 | 50,27 | 18,396 | 18,577 |
| Caché de expertos 6 GB | 359,37 | 12,60 | 10,000 | 10,580 |
| Caché de expertos 10 GB | 399,05 | 29,26 | 13,221 | 14,123 |

La configuración con caché de 10 GB registró cero desalojos de expertos en esta carga concreta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con memoria unificada; el autor ha probado texto en un M4 Max de 128 GB. El despliegue en 24 GB es un objetivo de diseño no verificado.
- Pico de memoria de MLX medido: 10,00 GB con caché de expertos de 6 GB; 13,22 GB con caché de 10 GB; 18,40-19,90 GB en configuración residente.
- Almacenamiento: el repo ocupa 40,6 GB y el Engram requiere ~23,04 GB respaldados por SSD; se necesita espacio libre suficiente y un SSD con buen rendimiento de lectura.
- GPU: no aplica CUDA; no es compatible con A100, H100 ni RTX 4090. No cabe en GPU de consumo NVIDIA por el formato MLX.
- Despliegue: exclusivamente MLX-VLM 0.8.4 o superior con Python 3.12; no soporta MLX-LM estándar ni Transformers.
- Configuración recomendada: caché de expertos de 10 GB (6 GB bajo presión de memoria), prefill step size de 256 tokens, buffer cache de MLX de 256 MiB, KV cache sin cuantizar y una sola petición concurrente.
- Throughput y latencia: ver tabla de benchmarks; la generación cae de ~40-50 t/s en residente a 12,6-29,3 t/s con offload.
- Requiere trust_remote_code=True para el tokenizer de Qwen4; revisar los ficheros Python incluidos antes de ejecutar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShedBrah/Qwen4-35B-A3B-oQ3e-Q8Engram-Offloaded | 35B totales / 3B activos (no verificado) | no disponible | MLX, Apple Silicon, offload a SSD | Apache 2.0 | Hugging Face, 0 descargas |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp (backbone origen) | 35B / 3B | no disponible | MLX cuantizado oQ3e | Apache 2.0 (según upstream) | Hugging Face, comunidad MLX |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp (origen del Engram) | 35B / 3B | no disponible | MLX cuantizado oQ8e | Apache 2.0 (según upstream) | Hugging Face, comunidad MLX |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | safetensors / Transformers | Apache 2.0 | Hugging Face, oficial |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada; los únicos números publicados son los del benchmark del autor sobre M4 Max.

## Limitaciones y advertencias

- Conversión experimental de comunidad: no es un modelo oficial de Qwen ni de mlx-community.
- Validación limitada: solo se ha probado inferencia de texto en un M4 Max; no se han validado contexto largo, multimodal, tool calling, cargas multi-petición sostenidas ni equivalencia numérica exhaustiva.
- El despliegue en Apple Silicon de 24 GB es un objetivo de diseño, no una compatibilidad verificada.
- El benchmark SQL del autor produjo un error de dialecto compartido con la línea base residente; el código generado debe validarse antes de ejecutarse.
- Los presupuestos de caché de expertos no son límites duros de memoria del proceso; el consumo real puede excederlos.
- No es compatible con MLX-LM estándar ni con Transformers; requiere MLX-VLM y trust_remote_code=True, lo que implica ejecutar código remoto.
- La cabeza MTP está excluida, por lo que se pierden las capacidades de predicción especulativa del modelo original.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; aplican los del modelo base Qwen4, no evaluados en este repack.
- Idiomas soportados no especificados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución del upstream (Qwen, mlx-community y contribuyentes de MLX-VLM y MLX).

## Enlaces

- Repositorio del modelo: https://huggingface.co/ShedBrah/Qwen4-35B-A3B-oQ3e-Q8Engram-Offloaded
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp (revisión 95e250a45e26d247056b33964ccea908bc3ac1cf)
- Origen del Engram: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp (revisión a6ecad024f2202ba0f0969d5f98d2e4498494619)
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Apple MLX: https://github.com/ml-explore/mlx
