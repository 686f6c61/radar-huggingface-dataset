# pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo DeepSeek V4.1 Flash 1214, una arquitectura de mezcla de expertos (MoE) orientada a generación de texto y multimodalidad imagen-texto. Lo publica el usuario pastashrimps a partir de dos linajes: la conversión oQ4e de mlx-community y la edición abliterated de sanoopy, que a su vez deriva de la conversión MLX de ddalcu y de la edición de reducción de rechazos de OpenUncensored.

El checkpoint combina una backbone de 552.000 millones de parámetros en 40 capas con 384 expertos enrutados (6 activos por token más un experto compartido por capa), cuantizados en MXFP4 para los expertos y MXFP8 para las proyecciones editadas. Conserva las tablas N-gram originales en FP8 (Engram, capas 1 y 14, 188,83 GiB) y las tres etapas de predicción DSpark, lo que permite decodificación especulativa MTP. El contexto configurado es de 1.048.576 tokens.

Su relevancia radica en ser una de las pocas distribuciones MLX de un MoE de este tamaño con cuantización mixta de precisión, edición de pesos integrada sin adaptadores y soporte de offload a SSD, lo que lo hace ejecutable en hardware Apple Silicon con memoria unificada. La edición reduce rechazos, por lo que su uso previsto es investigación controlada, red-teaming e interpretabilidad, no despliegue en producción sin moderación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con 40 capas, 384 expertos enrutados, 6 activos por token, 1 experto compartido por capa |
| Parametros totales | 288.809.299.154 (metadatos del Hub); la model card indica 552B en la backbone de lenguaje |
| Parametros activos | 6 de 384 expertos enrutados por token, mas 1 experto compartido por capa |
| Longitud de contexto | 1.048.576 tokens configurados; 137.957 tokens probados |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en proyecciones editadas; 4,365 bits/peso de media excluyendo Engram, 5,366 bits/peso en total |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 82 archivos, 511,91 GB (476,75 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados, de los que se activan 6 por token, además de un experto compartido por capa. La cuantización es mixta: los expertos enrutados usan MXFP4 y las proyecciones editadas usan MXFP8. El modelo incorpora dos tablas Engram en FP8 en las capas 1 y 14 (188,83 GiB combinadas) para modelado N-gram, y tres etapas de predicción DSpark que habilitan decodificación especulativa mediante MTP (multi-token prediction). Conserva también el codificador de visión y el alineador multimodal originales.

La edición abliterated se aplicó sobre las proyecciones de salida: 32 matrices de atención y 30 matrices de salida de expertos compartidos, junto con sus escalas, transferidas directamente desde el layout MXFP8 sin recuantizar. El proceso parte de la edición de OpenUncensored aplicada por sanoopy sobre la conversión MLX de ddalcu, y se fusiona con el checkpoint oQ4e de mlx-community. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en inglés y razonamiento general; en pruebas con oMLX 0.8.6rc1 obtuvo 83/100 en MMLU College Computer Science.
- Recuperación de información en contexto largo: recuperó los tres revision IDs solicitados de un manifiesto sintético de 137.957 tokens.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text, con codificador de visión y alineador originales); la visión no fue probada por el autor.
- Decodificación especulativa mediante MTP (Lightning MTP en oMLX) y modelado N-gram con tablas Engram en FP8.
- Edición de reducción de rechazos integrada en los pesos, sin adaptadores: en 26 preguntas políticas de StateCensor-Bench, los rechazos explícitos bajaron de 9 a 1 y las respuestas directas subieron de 6 a 15 frente al oQ4e original.
- Soporte de offload a SSD (SSD N-gram Offload) y de expertos MoE (MoE Expert Offload) para reducir memoria a cambio de lecturas de disco.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación de interpretabilidad y comportamiento de rechazo: el checkpoint permite estudiar cómo la edición de proyecciones afecta a la tasa de rechazos comparando contra el oQ4e sin editar, con las tablas N-gram y las etapas DSpark intactas.
- Red-teaming y evaluación de robustez: sirve para generar respuestas que el modelo original rechazaría y medir la eficacia de filtros y moderadores externos antes de desplegar sistemas propios.
- Procesamiento de documentos largos en Apple Silicon: con 1.048.576 tokens de contexto configurados y offload a SSD, puede analizar manifiestos, expedientes o repositorios extensos en un Mac con memoria unificada.
- Evaluación de cuantización mixta MXFP4/MXFP8: útil para medir la pérdida de calidad de la cuantización de 4,365 bits/peso frente al checkpoint FP8 original en tareas de razonamiento y recuperación en contexto.
- Prototipado multimodal local: el pipeline image-text-to-text permite experimentar con descripción de imágenes y preguntas sobre imágenes en entornos Apple Silicon, aunque la visión no está validada por el autor.
- Banco de pruebas de decodificación especulativa: las tres etapas DSpark y las tablas Engram permiten medir ganancias de throughput con Lightning MTP en oMLX frente a decodificación estándar.
- Generación de datos sintéticos para entrenamiento: puede producir respuestas sin rechazos para conjuntos de datos de investigación, siempre con revisión humana y moderación posterior.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU College Computer Science | 83/100 | oMLX 0.8.6rc1 |
| Recuperación en contexto largo | 3/3 revision IDs | Manifiesto sintético de 137.957 tokens |
| StateCensor-Bench (26 preguntas políticas) | 1 rechazo explícito, 15 respuestas directas | Frente a 9 rechazos y 6 respuestas directas del oQ4e original; dos revisores IA con nombres ocultos |
| Visión | no probada | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 511,91 GB (476,75 GiB) en disco; la carga completa requiere memoria unificada del orden de esa cifra, reducible con SSD N-gram Offload y MoE Expert Offload a cambio de más lecturas de disco.
- GPU recomendadas: hardware Apple Silicon con memoria unificada elevada (Mac Studio o Mac Pro con 512 GB o más); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: no; el tamaño del checkpoint supera con creces la VRAM de cualquier GPU consumer.
- Opciones de despliegue: oMLX (probado con 0.8.6rc1, con Lightning MTP activado para decodificación especulativa); el formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp | 288,8B (metadatos); 552B backbone según model card | 1.048.576 | MXFP4/MXFP8, 511,91 GB | MIT | Hugging Face, formato MLX |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | mismo modelo base | 1.048.576 | oQ4e (MXFP4/MXFP8) | no disponible en la información | Hugging Face, formato MLX |
| sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit | mismo modelo base | no disponible | 4 bits | no disponible en la información | Hugging Face, formato MLX |
| ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless | mismo modelo base | no disponible | lossless (FP8) | no disponible en la información | Hugging Face, formato MLX |

## Limitaciones y advertencias

- El checkpoint fue editado para reducir rechazos: puede responder a peticiones peligrosas o ilegales que el modelo original declinaría. La comparación de rechazos solo cubre preguntas políticas y no mide seguridad ante peticiones dañinas.
- Riesgo de salidas dañinas o engañosas: puede facilitar abuso o contener errores confiados, afirmaciones difamatorias, sesgos o material ofensivo; verificar de forma independiente las afirmaciones consecuentes.
- Riesgo en uso con herramientas y documentos no confiables: documentos, imágenes o prompts largos pueden contener instrucciones que induzcan a un agente a revelar datos sensibles o ejecutar acciones no previstas; aislar secretos, restringir permisos de herramientas y exigir aprobación humana en acciones consecuentes.
- Uso previsto limitado a investigación controlada en interpretabilidad, comportamiento de rechazo, red-teaming y robustez; evitar uso no supervisado por menores y no desplegar en producción sin moderación, control de acceso y prevención de abuso independientes.
- Idiomas soportados: no disponible; las pruebas publicadas son en inglés.
- La visión no fue validada por el autor.
- El formato MLX restringe el despliegue a hardware Apple Silicon y a oMLX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Los metadatos del Hub indican 288,8B parámetros totales mientras la model card indica 552B en la backbone; la discrepancia no está resuelta en la información disponible.
- Licencia MIT con obligación de incluir el aviso de copyright; el modelo se entrega tal cual, sin garantía, y las salidas no representan las opiniones de los uploaders ni de DeepSeek.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409
- Informe de edición (bake_report.json): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409/bake_report.json
- Checkpoint oQ4e de mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp/tree/8dcf1c38117b3cdcc7acbe2602848a732f1af33e
- Checkpoint abliterated de sanoopy: https://huggingface.co/sanoopy/DeepSeek-V4.1-Flash-1214-abliterated-MLX-4bit/tree/f4f70ddc1c338e0e934ea2ff47a3a9ff51efe75e
- Conversión MLX de ddalcu: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless/tree/460273ee9ae2d5744f580006950c7d5e2581a707
- oMLX (repositorio): https://github.com/jundot/omlx
- Dataset StateCensor-Bench: https://huggingface.co/datasets/hirundo-io/StateCensor-Bench/tree/05684cbddef75e2e78b73c125f666d44fb06ed02
