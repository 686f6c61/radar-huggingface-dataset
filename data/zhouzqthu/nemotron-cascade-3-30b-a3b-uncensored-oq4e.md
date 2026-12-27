# zhouzqthu/Nemotron-Cascade-3-30B-A3B-Uncensored-oQ4e

## Resumen

Nemotron-Cascade-3-30B-A3B-Uncensored-oQ4e es una cuantización de 4 bits en formato MLX (layout oQ) del modelo Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored, publicado por el usuario zhouzqthu el 26 de diciembre de 2026. El linaje parte de NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un modelo híbrido Mamba-2 / atención / mezcla de expertos (MoE) de 30.000 millones de parámetros totales y unos 3.000 millones activos, con 1 millón de tokens de contexto y razonamiento activado por defecto. La variante de Le-Labs elimina los rechazos mediante anulación direccional (abliteration), y esta réplica la comprime para Apple Silicon.

Su relevancia es práctica: reduce 63,2 GB en BF16 a 18,9 GB (17,6 GiB) manteniendo en 8 bits las proyecciones críticas (mixers de Mamba-2, q/k/v/o de atención, expertos compartidos y embeddings/LM head), lo que permite ejecutar un modelo de 31,6B parámetros en equipos con memoria unificada de 24-32 GB mediante el motor oMLX, con API compatible con OpenAI.

El repositorio contiene únicamente la cuantización: no hay fine-tuning adicional y el tokenizador, la plantilla de chat, la configuración de generación y el código de modelado Nemotron-H son idénticos a la versión base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 / atención / mezcla de expertos (Nemotron-H); 23 capas de mixer Mamba-2, atención en las capas 5, 12, 19, 26, 33 y 42, 128 expertos enrutados por capa MoE y expertos compartidos |
| Parámetros totales | 31,6B (base); 30B nominales |
| Parámetros activos | ~3B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | 4-bit afín con grupo de 64; 8 bits en embeddings, LM head, 118 tensores concretos (mixers Mamba-2, q/k/v/o, expertos compartidos); media efectiva de 4,78 bits por peso; imatrix ponderado |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement v1.1 (etiqueta `other`) |
| Formato de pesos | safetensors en layout oQ (MLX); requiere oMLX; la versión base ofrece también GGUF (Q4_K_M, Q8_0) para llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es Nemotron-H, un modelo híbrido que combina bloques de Mamba-2 (SSM de estado fijo) con capas de atención selectiva y capas MoE de 128 expertos enrutados más expertos compartidos. Esta mezcla reduce el coste de atención en contextos muy largos (1M tokens) manteniendo capacidad de recuperación gracias a las seis capas de atención intercaladas.

El entrenamiento original de NVIDIA no se detalla en la información proporcionada (número de tokens, composición del dataset y si hubo RLHF/DPO: no disponible). Sobre el modelo base, Le-Labs aplicó una edición de abliteration que modifica matrices concretas de escritura al flujo residual (proyecciones de salida de mixers y expertos compartidos); la model card del modelo base reporta 1/357 rechazos con el razonamiento desactivado y MMLU-Pro 111 frente a 107. La cuantización usa el cuantizador oQ en oMLX, calibrado con un corpus interno de código y multilingüe de 128 muestras × 512 tokens que cubrió los 5.888 expertos, con estadísticas imatrix por tensor y un pase de refinamiento hessiano que redujo el error un 7,2% sobre 162 tensores. El informe completo (`oq_imatrix_report.json`) se incluye en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 1M tokens.
- Razonamiento (modo thinking activado por defecto; se desactiva por petición con `chat_template_kwargs: {"enable_thinking": false}`).
- Mezcla de expertos con ~3B parámetros activos por token, lo que reduce el coste de inferencia frente a un denso de 30B.
- Razonamiento multi-paso y encadenamiento de pasos intermedios en modo thinking.
- Sin rechazos (abliterated): el modelo base reporta 1/357 rechazos con thinking desactivado.
- Capacidades multilingües: no confirmadas en la información disponible (el corpus de calibración incluye contenido multilingüe, pero no se listan idiomas soportados).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Visión y audio: capacidad no disponible en esta variante (es un modelado de texto).

## Casos de uso

- Razonamiento local en Apple Silicon: ejecutar un modelo de 31,6B (~3B activos) con 1M de contexto en un Mac con 32 GB de memoria unificada mediante oMLX, evitando servicios en la nube para flujos de trabajo privados.
- Análisis de documentación extensa: procesar repositorios completos, expedientes o normativas de cientos de miles de tokens aprovechando la ventana de 1M y el bajo coste por token de la mezcla de expertos.
- Asistencia en programación: generar y revisar código con razonamiento activado por defecto; el corpus de calibración incluye código, y la arquitectura híbrida sostiene prompts largos con ficheros completos.
- Investigación sobre alineación y censura: estudiar el efecto de la abliteration en modelos con razonamiento, comparando esta versión sin rechazos con el base de NVIDIA mediante el mismo prompt y la misma plantilla de chat.
- Evaluación de cuantización: el repositorio publica el informe imatrix (`oq_imatrix_report.json`) y mantiene en 8 bits las matrices editadas por la abliteration, lo que permite auditar el impacto de la cuantización sobre pesos sensibles.
- Despliegue de API local compatible con OpenAI: `omlx serve` expone los pesos como endpoint OpenAI para conectar herramientas existentes (clientes de chat, agentes, scripts) sin modificar código.
- Generación de texto en entornos con memoria limitada: 17,6 GiB permiten ejecutar un modelo de 31,6B donde un BF16 de 58,8 GiB sería inviable.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo/condición | Fuente |
|---|---|---|---|
| Tasa de rechazos | 1/357 | Modelo base abliterado, thinking desactivado | Model card del base |
| MMLU-Pro | 111 | Modelo base abliterado (frente a 107 de referencia) | Model card del base |

Los datos anteriores se midieron sobre los pesos BF16 del modelo base Le-Labs, no sobre esta cuantización. No se han publicado en la información disponible resultados de benchmarks de esta réplica oQ4e (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Tamaño en disco: 18,9 GB (17,6 GiB) para los pesos; comprimir y cargar requiere algo más de memoria temporal, así que se recomienda al menos 24 GB de memoria unificada para inferencia cómoda y 32 GB para contextos muy largos.
- Plataforma: Apple Silicon con macOS 26 o superior, con el motor oMLX (los pesos emplean el layout oQ). No es ejecutable de forma nativa en GPU NVIDIA/AMD con vLLM o llama.cpp tal como se publica; la versión base sí ofrece GGUF (Q4_K_M, Q8_0) para llama.cpp.
- GPU recomendadas: no disponible para el layout oQ (diseñado para GPU integrada de Apple). El repositorio de NVIDIA, con `NemotronHForCausalLM`, es ejecutable en vLLM con GPUs de 80 GB como A100/H100 en BF16, pero de la variante cuantizada no hay datos de VRAM publicados.
- Cabe en equipos de consumo: solo en Apple Silicon con 24-32 GB de memoria unificada; no cabe en GPUs de consumo de 16 GB.
- Opciones de despliegue: `omlx serve` (API compatible con OpenAI); descubrimiento automático en `~/.omlx/models/`; descarga con `hf download`; la versión base admite GGUF en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ4e, 4 bits MLX) | 31,6B totales / ~3B activos | 1M | Sin datos propios; el base reporta MMLU-Pro 111 | OpenMDW 1.1 | Hugging Face, solo oMLX |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored (BF16) | 31,6B / ~3B | 1M | 58,8 GiB; MMLU-Pro 111; 1/357 rechazos | OpenMDW 1.1 | Hugging Face; transformers, vLLM, GGUF |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base sin abliterar) | 30B / ~3B | 1M | No disponible en la información | OpenMDW 1.1 | Hugging Face |
| Otros modelos híbridos Mamba/MoE cuantizados en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización puede alterar ligeramente el comportamiento respecto al base BF16; las cifras de evaluación del base no se han medido sobre estos pesos.
- La anulación de rechazos se concentra en proyecciones de salida de expertos compartidos y mixers, que aquí se mantienen en 8 bits, pero no se han vuelto a medir los rechazos en esta réplica.
- Al haberse eliminado los rechazos, el modelo puede generar contenido sensible, peligroso o inapropiado sin filtrarlo; no hay salvaguardas integradas y el filtrado debe hacerse en la aplicación.
- Riesgo de alucinación estándar en modelos causales: verificar hechos, citas y salidas de código antes de usarlas en producción.
- Idiomas soportados no declarados; el comportamiento fuera de inglés o de los idiomas vistos en el entrenamiento es incierto.
- El modo thinking está activado por defecto: aumenta latencia y consumo de tokens; desactivarlo si no es necesario.
- Licencia OpenMDW 1.1, una versión modificada de la licencia de NVIDIA Nemotron-Labs-Cascade-3-30B-A3B: revisar sus términos antes de uso comercial; la model card la etiqueta como `other`.
- Dependencia del ecosistema oMLX y de macOS 26 o superior: no hay soporte directo para vLLM, llama.cpp ni TGI en este formato.
- Repositorio recién creado (26 de diciembre de 2026) con 0 descargas y 0 likes: no hay validación comunitaria ni resultados independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouzqthu/Nemotron-Cascade-3-30B-A3B-Uncensored-oQ4e
- Modelo base abliterado: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor oMLX: https://github.com/jundot/omlx
- Cuantizador oQ: https://github.com/jundot/omlx
- Informe de calibración imatrix: https://huggingface.co/zhouzqthu/Nemotron-Cascade-3-30B-A3B-Uncensored-oQ4e/blob/main/oq_imatrix_report.json
- Licencia: https://huggingface.co/zhouzqthu/Nemotron-Cascade-3-30B-A3B-Uncensored-oQ4e/blob/main/LICENSE
