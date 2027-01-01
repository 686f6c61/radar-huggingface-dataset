# pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp es un checkpoint cuantizado en formato MLX para Apple Silicon, distribuido por el usuario pastashrimps, que combina dos linajes: la cuantización oQ4e de la comunidad MLX (mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp) y la edición abliterated de sanoopy sobre la conversión MLX de ddalcu. El resultado es un modelo multimodal de tipo image-text-to-text con reducción de rechazos integrada en los pesos, pensado para ejecutarse con oMLX en hardware de Apple.

Arquitectónicamente es un transformer MoE derivado de DeepSeek V4.1 Flash 1214: 552B parámetros en 40 capas, con 6 de 384 expertos enrutados por token más un experto compartido por capa. Incorpora tablas N-gram Engram en FP8 (capas 1 y 14), codificación especulativa MTP (Lightning MTP) y tres etapas de predicción DSpark. La ventana de contexto está configurada en 1.048.576 tokens, aunque solo se han probado 137.957 tokens.

Su relevancia es acotada pero concreta: permite ejecutar en Mac un modelo de escala fronteriza con cuantización mixta MXFP4/MXFP8, contexto de un millón de tokens y capacidades multimodales, con una edición que reduce refusals para investigación en interpretabilidad, red-teaming y robustez. El repo ocupa 511,9 GB repartidos en 82 ficheros safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1, tag `deepseek_v41`) con Engram N-gram, MTP y DSpark |
| Parametros totales | 288.809.299.154 (metadatos Hub); el backbone de lenguaje reporta 552B segun la model card |
| Parametros activos | 6 de 384 expertos enrutados por token + 1 experto compartido por capa (cifra exacta de activos no disponible) |
| Longitud de contexto | 1.048.576 tokens configurados; 137.957 tokens probados |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones editadas), tablas Engram en FP8; media de 4,365 bits por peso sin Engram y 5,366 bits en total |
| Idiomas soportados | no disponible |
| Licencia | `other` (MIT + MITNC-1.0: MIT para contribuciones upstream, MITNC-1.0 para las aportaciones originales de pastashrimps) |
| Formato de pesos | safetensors para MLX (82 ficheros, 511,91 GB / 476,75 GiB) |

Capas adicionales: el checkpoint incluye el codificador de visión original y el alineador multimodal; el pipeline declarado es `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas en el backbone de lenguaje y 384 expertos enrutados, de los que se activan 6 por token junto a un experto compartido por capa. La cuantización es mixta: los expertos enrutados se almacenan en MXFP4 y las proyecciones editadas en MXFP8, lo que da una media de 4,365 bits por peso sin contar Engram y 5,366 si se incluye. Las tablas Engram N-gram, en FP8 y con un peso combinado de 188,83 GiB, se sitúan en las capas 1 y 14 y se conservan intactas respecto al checkpoint original.

Sobre la inferencia, el checkpoint conserva las tres etapas de predicción DSpark y permite decodificación especulativa mediante Lightning MTP, una función que debe activarse en oMLX antes de cargar el modelo. La edición abliterated proviene de OpenUncensored y de la transferencia de pesos realizada por sanoopy: al coincidir el layout MXFP8 de ambas versiones, se transfirieron directamente 32 matrices de salida de atención, 30 matrices de salida del experto compartido y sus escalas sin recalcular. La edición no requiere adaptadores: está cocida en los pesos. No se aporta información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de escala fronteriza con ventana configurada de 1.048.576 tokens.
- Procesamiento multimodal image-text-to-text: codificador de visión original y alineador multimodal incluidos (no probado en evaluación).
- Decodificación especulativa mediante Lightning MTP y predicción DSpark de tres etapas.
- Recuperación exacta de datos en contexto largo: en las pruebas recobró los tres revision IDs solicitados dentro de un manifiesto sintético de 137.957 tokens.
- Razonamiento sobre código y conocimiento especializado: 83/100 en MMLU College Computer Science con oMLX 0.8.6rc1.
- Reducción de rechazos (abliterated): en 26 preguntas políticas en inglés de StateCensor-Bench los rechazos explícitos bajaron de 9 a 1 y las respuestas directas subieron de 6 a 15 frente al checkpoint oQ4e original.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad de mecanismos de rechazo: el checkpoint permite estudiar cómo la edición de un conjunto acotado de matrices de salida (32 de atención y 30 del experto compartido) altera la tasa de refusals, comparando contra el oQ4e original con las mismas preguntas.
- Red-teaming controlado y evaluación de robustez: útil para generar respuestas que el modelo original habría declinado y medir después el comportamiento de moderadores externos ante esas salidas.
- Experimentos de contexto largo en Apple Silicon: se pueden lanzar tareas de recuperación exacta sobre documentos de más de 100.000 tokens aprovechando la ventana configurada de 1.048.576 tokens y el SSD N-gram Offload para reducir presión de memoria.
- Evaluación de decodificación especulativa: el modelo permite comparar throughput con Lightning MTP activado y desactivado sobre prompts de 100K+ tokens, una tarea típica de ingeniería de inferencia en cargas LLM locales.
- Desarrollo de pipelines multimodales en hardware consumer de Apple: el codificador de visión y el alineador están presentes, aunque no se han validado; sirve para prototipar pero no para producción sin validación propia.
- Referencia técnica para cuantización mixta MXFP4/MXFP8: el repo documenta el reparto de bits entre expertos enrutados y proyecciones editadas, útil a quien reproduzca conversiones similares en MLX.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU College Computer Science | 83/100 | oMLX 0.8.6rc1, contexto de prueba 137.957 tokens |
| Retrieval de revision IDs en contexto largo | 3 de 3 recuperados | Manifiesto sintético de 137.957 tokens |
| StateCensor-Bench (26 preguntas políticas en inglés) | Rechazos explícitos: 9 → 1; respuestas directas: 6 → 15 | Comparativa frente al oQ4e original; evaluadores con nombres ocultos |
| Vision | No probado | — |

No se han publicado resultados de MMLU global, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La comparativa de rechazos solo cubre 26 preguntas políticas y no mide seguridad ante peticiones dañinas.

## Requisitos de hardware

- El fichero pesa 511,91 GB (476,75 GiB) en 82 safetensors, por lo que requiere hardware Apple Silicon con memoria unificada muy elevada o activar las vías de reducción de memoria de oMLX.
- oMLX proporciona dos mecanismos de descarga: **SSD N-gram Offload** (mueve las tablas Engram FP8 de 188,83 GiB a disco) y **MoE Expert Offload** (descarga expertos a disco); ambos intercambian lecturas adicionales por menos RAM.
- Cabe en un Mac Studio o Mac Pro con memoria unificada de varias centenas de gigabytes solo con offload agresivo; no cabe en configuraciones consumer típicas (16-64 GB) sin offload intensivo.
- Opciones de despliegue: el checkpoint es MLX y está pensado para [oMLX](https://github.com/jundot/omlx) (localizar el autor `pastashrimps` en la pestaña MLX only). No se documentan conversiones para vLLM, llama.cpp, TGI ni Ollama.
- Activación recomendada: Lightning MTP para decodificación especulativa antes de cargar el checkpoint.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / edicion | Licencia | Formato |
|---|---|---|---|---|---|
| Este checkpoint (pastashrimps, abliterated, oQ4e-ngram-mtp) | 288,8B segun Hub; backbone 552B segun card | 1.048.576 configurados, 137.957 probados | MMLU CS 83/100; refusals 9 → 1 en 26 preguntas | MIT + MITNC-1.0 | safetensors MLX, 511,91 GB |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | Base cuantizada oQ4e, sin edición | Igual que el base | Refusals explícitos 9 de 26 en la comparativa | No disponible | MLX safetensors |
| sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit | Base MLX 4-bit con edición abliterated | No disponible | Edición de proyecciones (32 atención, 30 experto compartido) | No disponible | MLX safetensors |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp (base de oQ4e) | 288,8B segun Hub | No disponible | Referencia del antecesor sin abliteration | No disponible | MLX safetensors |

No se dispone de benchmarks publicados de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint fue editado para reducir el rechazo. Puede responder a peticiones peligrosas o ilegales que el modelo original declinaría. La comparativa presentada cubre únicamente 26 preguntas políticas y no mide seguridad ante peticiones dañinas.
- Riesgo de salidas dañinas o engañosas: puede facilitar abusos, contener errores seguros y confiados, afirmaciones difamatorias, sesgos o contenido ofensivo. Las afirmaciones consecuentes deben verificarse de forma independiente.
- Riesgo de inyección de instrucciones en documentos o imágenes no confiables: en flujos de agentes podría filtrar secretos o ejecutar acciones no previstas. Aislar credenciales, restringir permisos de herramientas y exigir aprobación humana en acciones consecuentes.
- Uso previsto restringido a investigación controlada en interpretabilidad, comportamiento de rechazo, red-teaming y robustez. Se desaconseja el uso no supervisado por menores y cualquier despliegue orientado a usuarios sin moderación, control de acceso y prevención de abusos independientes.
- Licencia diferenciada: MIT para material upstream y MITNC-1.0 para las contribuciones originales de pastashrimps; deben cumplirse los requisitos de aviso del MIT y revisarse el fichero LICENSING.md por componente. Existen restricciones de la licencia MITNC-1.0 que afectan al uso comercial de esas contribuciones concretas.
- Evaluación de visión no realizada: no se validó el codificador multimodal ni el alineador en este checkpoint.
- No se declaran idiomas soportados en los metadatos; el soporte multilingüe no está verificado.
- Solo se ha probado con oMLX 0.8.6rc1; otras versiones o runtimes no están evaluados.
- Los autores y el uploader no se responsabilizan del uso ni de las salidas; los resultados no representan las opiniones de DeepSeek.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp
- Fichero de licencia MITNC-1.0: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/LICENSE-MITNC-1.0.txt
- Nota de licencias por componente: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/LICENSING.md
- Licencia upstream MIT: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/LICENSE
- Versión DeepSeek V4.1 Flash 1214 original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409
- Informe de edición (bake_report.json): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409/bake_report.json
- Checkpoint oQ4e de mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp/tree/8dcf1c38117b3cdcc7acbe2602848a732f1af33e
- Checkpoint 4-bit abliterated de sanoopy: https://huggingface.co/sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit/tree/f4f70ddc1c338e0e934ea2ff47a3a9ff51efe75e
- Conversión MLX de ddalcu: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless/tree/460273ee9ae2d5744f580006950c7d5e2581a707
- oMLX (runtime): https://github.com/jundot/omlx
- Dataset StateCensor-Bench: https://huggingface.co/datasets/hirundo-io/StateCensor-Bench/tree/05684cbddef75e2e78b73c125f666d44fb06ed02
- Detalles de evaluación (EVALUATION.md): https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/EVALUATION.md
- Informe de cuantización (quantization_report.json): https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/quantization_report.json
- Procedencia de revisiones (provenance.json): https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/provenance.json
- Sumas SHA256: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/blob/main/SHA256SUMS
