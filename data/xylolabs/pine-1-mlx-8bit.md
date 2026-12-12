# Xylolabs/Pine-1-MLX-8bit

## Resumen

Pine-1-MLX-8bit es la versión cuantizada a 8 bits para Apple Silicon (formato MLX) de Pine-1, un modelo multimodal de tipo Mixture-of-Experts desarrollado por Xylolabs. Pine-1 parte de `Qwen/Qwen4-35B-A3B` y se ha ajustado fino para razonamiento, generación de código y uso de herramientas en coreano e inglés. La variante aquí descrita conserva el codificador de visión en BF16 sin pérdida y añade un drafter MTP nativo de 8 bits para decodificación especulativa.

El modelo combina una arquitectura híbrida de Gated DeltaNet y atención dispersa con 256 expertos enrutados (8 activos más 1 compartido por token), lo que da 35B parámetros totales y unos 3B activos por token, además de una tabla de embeddings n-gram de 20B parámetros (PLE). Esta ficha se centra en el checkpoint MLX de 8 bits, pensado para ejecutarse en Macs con memoria unificada de 96 GB o más.

La relevancia de esta variante es doble: por un lado, permite desplegar un modelo multimodal de 35B-A3B en hardware de consumo Apple Silicon; por otro, documenta un proceso de cuantización con Hessiano completo (OBS) que preserva la torre de visión en BF16 y mantiene una divergencia KL baja frente a la referencia BF16 (0,021 en WikiText-2, 93,76 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + atención dispersa) + codificador de visión + MTP nativo |
| Parametros totales | 56.823.261.843 (≈56,8B según safetensors; 35B de cómputo + 20B de embeddings n-gram PLE) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (group_size=64) para pesos del LM, PLE y MTP; BF16/FP32 para tensores sensibles y torre de visión |
| Idiomas soportados | Coreano e inglés (según la model card del modelo base); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model-vision.safetensors` y `model-mtp.safetensors` separados |

## Arquitectura y entrenamiento

Pine-1 es un transformer híbrido de 40 capas organizadas en 10 bloques de la forma `3 × Gated DeltaNet + 1 × Sparse Attention`. La dimensión oculta es 2.048; Gated DeltaNet usa 32 cabezas de valor y 16 de query/key con dimensión 128, mientras que la atención dispersa emplea 16 cabezas Q y 2 KV con dimensión 256. La capa MoE contiene 256 expertos enrutados de dimensión 512, con 8 enrutados y 1 compartido activos por token. El vocabulario es de 248.xxx tokens (dato truncado en la información disponible). Además incorpora un codificador de visión y un drafter MTP (multi-token prediction) nativo para decodificación especulativa.

El modelo base fue ajustado fino desde Qwen4-35B-A3B para razonamiento, código y uso de herramientas en coreano e inglés. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La variante MLX-8bit se generó con cuantización OBS de Hessiano completo en dos pasadas y refit Gauss-Seidel de dos barridos, con clipping L2-MSE óptimo y ALS sobre embeddings y tablas PLE. Los tensores ultra-sensibles (hyper_connection, in_proj_a/b, indexer QSA, router MoE, shared_expert_gate, conv1d y normas) y los 333 tensores de la torre de visión permanecen en BF16/FP32.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código y uso de herramientas (tool calling / function calling) según la model card del modelo base.
- Capacidades multimodales de visión gracias al codificador BF16 incluido.
- Decodificación especulativa mediante drafter MTP nativo (Lightning MTP en oMLX).
- Soporte de agentes y razonamiento multi-paso (declarado en el modelo base).
- Capacidades multilingües limitadas a coreano e inglés según la información disponible.
- Offload de tablas PLE a SSD en oMLX para Macs con memoria unificada limitada.
- Etiquetas think: no mencionadas en la información disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac Studio: el modelo puede generar y revisar código en un entorno MLX sin depender de la nube, aprovechando los 3B parámetros activos para mantener latencia baja.
- Automatización de agentes con tool calling: la arquitectura MoE y el soporte declarado de function calling permiten orquestar pipelines de varias etapas (consulta de APIs, ejecución de comandos) en un portátil o sobremesa Apple.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o formularios en flujos de investigación internos.
- Prototipado de asistentes bilingües coreano-inglés: útil para equipos que trabajan con contenido en ambos idiomas y necesitan inferencia local sin enviar datos a terceros.
- Evaluación de cuantizaciones en investigación: el checkpoint incluye métricas KL y top-1 frente a BF16, lo que facilita estudios de degradación por cuantización en modelos MoE multimodales.
- Despliegue en estaciones de trabajo Apple Silicon para tareas de razonamiento y generación de texto con contexto largo, siempre que la memoria unificada supere los 96 GB.
- Generación especulativa acelerada en oMLX: el drafter MTP de 8 bits permite aumentar el throughput en entornos de producción local.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| WikiText-2 KL (vs BF16) | 0,021141 |
| WikiText-2 top-1 | 93,76 % |
| Chat-Template KL | 0,027666 |
| Held-out prose/code KL | 0,020919 |
| Held-out top-1 | 94,16 % |
| 7-Q check | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,15 GB de checkpoint total (59,35 GB LM + PLE, 893,2 MB visión BF16, 912,9 MB MTP 8 bits). Se recomienda Mac con 96 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada amplia. No se documentan requisitos para GPU NVIDIA en esta variante.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales por el tamaño del checkpoint; sí en Macs de gama alta con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` (≥0.32.3 con soporte Qwen4) para texto; `oMLX` (≥0.8.6rc1) para visión, offload PLE y decodificación especulativa MTP. Requiere `mlx >= 0.32.5`.
- Latencia y throughput: no disponibles. El uso de MTP y del offload PLE a SSD puede afectar al rendimiento según la configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-MLX-8bit | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Pine-1 (BF16) | 35B-A3B (+20B PLE) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés según la model card del modelo base; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- La cuantización a 8 bits introduce una divergencia medible frente a BF16 (KL ≈ 0,021 en WikiText-2), aceptable pero no nula.
- Requiere hardware Apple Silicon con memoria unificada elevada; no es desplegable en GPUs de consumo convencionales.
- El offload PLE a SSD puede degradar la latencia y debe activarse solo cuando el checkpoint supere el 70 % de la memoria unificada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y las condiciones del modelo base Qwen4.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo origen de Pine-1: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Homepage de Xylolabs: https://xylolabs.com/en/
- Organización en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
