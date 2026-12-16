# qwerteleven11/Ergo-1.1T-DFD-37B-Unstitched

## Resumen

Ergo-1.1T-DFD-37B-Unstitched es un experimento de investigación abierto publicado por el usuario qwerteleven11 que documenta el intento de comprimir el modelo MoE Amazon-FMR/Ergo (~1,1 billones de parámetros totales, 626 GB en MXFP4) en un modelo denso de aproximadamente 36,8B parámetros mediante destilación funcional capa por capa sin datos de entrenamiento (data-free distillation). El repositorio no contiene un modelo funcional listo para producción, sino el resultado parcial de un proceso de compresión: la primera etapa (colapsar las 63 capas MoE de 256 expertos en MLPs densos usando ruido gaussiano calibrado) alcanzó una similitud coseno de 0,91–0,97 por capa, pero la segunda etapa (stitching end-to-end con QLoRA) se estancó en una pérdida de ~7,3 con texto roto o repetitivo.

El interés del proyecto radica en que, si se resolviera el cuello de botella del stitching, cualquier persona con una GPU de 24–32 GB podría comprimir MoEs abiertos de más de 1T parámetros en modelos densos de ~35–47B ejecutables localmente, sin clústeres empresariales ni corpus de entrenamiento. El autor publica todo el código, hallazgos y registros de fallos y solicita colaboración comunitaria para resolver el problema de convergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Amazon Ergo) comprimida a densa; 63 capas MoE con 256 expertos enrutados y experto compartido; bloque estudiante denso 8192 → 24576 → 8192 |
| Parametros totales | ~36,8B (modelo denso objetivo); modelo base ~1,1T |
| Parametros activos | Top-8 de 256 expertos enrutados en el modelo base (no aplica al denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (modelo base), 4-bit (~21–25 GB), QLoRA para stitching |
| Idiomas soportados | inglés (según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El proyecto parte de Amazon-FMR/Ergo, un MoE de tipo DeepSeekMoE con 63 capas, 256 expertos enrutados por capa y un experto compartido siempre activo. La estrategia de compresión combina cuatro técnicas: preservar intacto el experto compartido; sustituir el enrutamiento Top-8 por un consenso suave sobre los 256 expertos ponderado al 50% por norma L2 de activación y 50% por logits del router; sondear cada capa normalizada de forma independiente con ruido gaussiano isotrópico (data-free probing, inspirado en ZSKD/DeepInversion); y finalmente aplicar QLoRA para el stitching end-to-end sobre el backbone oficial `ErgoForCausalLM`.

La etapa 1 se completó en una única RTX 5090 a ~90 segundos por capa, con similitud coseno de 0,9187 en la capa 1 y 0,947–0,972 desde la capa 2. La etapa 2 (stitching) alcanzó una pérdida de entropía cruzada de ~7,3 partiendo de 353,4 sin calibrar, pero se estancó ahí. El autor identifica dos causas principales: el desajuste de distribución entre ruido gaussiano y activaciones reales anisotrópicas (con `up_proj` y `out_norm` congelados por límites de VRAM), y el desajuste de ganancia frente al experto compartido (`moe_routed_scaling_factor` = √8 ≈ 2,8284), que puede ahogar la señal del experto compartido.

## Capacidades

- El modelo no es funcional en su estado actual: el stitching produce texto roto o repetitivo, por lo que no se le pueden atribuir capacidades de generación fiables.
- Capacidad teórica objetivo: generación de texto en inglés (etiqueta de idioma de la model card).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no disponibles.

## Casos de uso

- Investigación sobre compresión de MoE: el repositorio sirve como base reproducible para estudiar destilación funcional data-free y stitching con QLoRA sobre modelos de más de 1T parámetros.
- Reproducción de la etapa 1: cualquier investigador con una GPU consumer puede reproducir el colapso capa por capa de los 256 expertos a MLPs densos y verificar las similitudes coseno reportadas.
- Desarrollo de métodos de alineación post-destilación: los registros de fallos y las cuatro hipótesis del autor constituyen un punto de partida para probar técnicas de corrección de distribución (adaptadores en `up_proj`, ajuste de `out_norm`, recalibración de ganancia).
- Benchmark de técnicas de destilación sin datos: permite comparar ZSKD/DeepInversion frente a alternativas con datos reales en un caso extremo de compresión 30:1.
- Estudio de cuantización MXFP4 y QLoRA a gran escala: el proyecto documenta el uso combinado de MXFP4 en el modelo base y QLoRA en el stitching.
- Educación y divulgación: como caso práctico de ingeniería de modelos abiertos con transparencia total en resultados negativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las métricas internas del proceso de destilación:

| Metrica | Valor |
|---|---|
| Similitud coseno etapa 1, capa 1 | 0,9187 |
| Similitud coseno etapa 1, capas 2–63 | 0,947–0,972 |
| Perdida inicial tras stitching | 353,4 |
| Perdida tras stitching QLoRA | ~7,2–7,4 (estancada) |
| Reduccion de huella | 626 GB → ~21–25 GB en 4-bit |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo denso objetivo: ~21–25 GB en 4-bit; el modelo base requiere >600 GB en MXFP4.
- GPU recomendadas: RTX 5090 (32 GB) para el proceso de destilación; el denso objetivo cabría en cualquier GPU de 24–32 GB.
- Cabe en GPU consumer: sí, el denso objetivo en 4-bit cabe en GPUs de 24–32 GB (RTX 4090, RTX 5090).
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El stitching se ejecutó con QLoRA bajo un límite estricto de 32 GB de VRAM.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la información proporcionada. El proyecto se enmarca en la línea de compresión MoE-a-denso (DeepSeekMoE, Every Expert Matters, MoE-to-Dense de Krafton AI, ZSKD/DeepInversion, QLoRA), pero no se ofrecen resultados de modelos alternativos en el mismo tamaño o tarea.

## Limitaciones y advertencias

- El modelo no es funcional: el stitching produce texto roto o repetitivo con pérdida estancada en ~7,3.
- No se han publicado benchmarks; no hay evidencia de calidad de generación.
- El autor reconoce falta de recursos de hardware (32 GB VRAM) y de experiencia en alineación post-destilación a gran escala.
- Riesgo de alucinación no evaluado por ausencia de modelo funcional.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo inglés declarado.
- Licencia MIT: permite uso comercial, pero el estado del modelo lo hace inviable en producción.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los datos de la model card son afirmaciones del autor no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qwerteleven11/Ergo-1.1T-DFD-37B-Unstitched
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Referencia DeepSeekMoE (arXiv:2401.06066): https://arxiv.org/abs/2401.06066
- Referencia Every Expert Matters (arXiv:2502.12947): https://arxiv.org/abs/2502.12947
