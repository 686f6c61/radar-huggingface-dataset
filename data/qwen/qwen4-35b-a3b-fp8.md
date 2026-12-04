# Qwen/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la variante cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, construido sobre una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos. El modelo declara 35B de parámetros en el LM con 3B activados, más 20B de embeddings n-gram y 2B de MTP (multi-token prediction), lo que arroja un total real de 56.823.261.843 parámetros en los safetensors del repositorio.

La propuesta central de esta generación es la eficiencia en secuencias largas: la combinación de atención lineal y dispersa reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. A ello se suma un diseño orientado a tareas agénticas de largo horizonte, con mejoras en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso) y capacidades reforzadas en código para entregables visuales y creativos.

Esta versión FP8 está pensada para despliegue autoalojado en producción: es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, y reduce los requisitos de memoria frente a los pesos en precisión completa. La licencia Apache 2.0 facilita su adopción comercial. El repositorio es reciente (creado en diciembre de 2026) y aún tiene muy poca tracción comunitaria (10 descargas, 1 like), lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256 y dimensión de RoPE de 64, con una estructura de indexador MQA (4 cabezas de query, 1 cabeza de clave compartida, dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, con embedding de tokens de 248.320 (con padding) y salida LM del mismo tamaño. La capa MoE tiene 256 expertos con dimensión intermedia 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos.

La innovación diferencial es la incorporación de embeddings n-gram (10 millones de bigramas y trigramas en la capa 2), que mejoran la calidad del modelo sin coste adicional de cómputo ni de memoria de acelerador. El entrenamiento consta de fases de preentrenamiento y postentrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Sí se menciona un foco explícito en flujos de trabajo de trabajo del conocimiento y en tareas agénticas de larga duración.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo (thinking) claramente separados y más concisos que en generaciones previas.
- Comprensión de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión integrado.
- Generación de código, con refuerzo específico en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos y entrega de resultados a lo largo del tiempo.
- Eficiencia de tokens mejorada: menos rondas de interacción por tarea y razonamiento más breve en cada ronda.
- Contexto ultra largo de 1.048.576 tokens, adecuado para documentos y conversaciones extensas.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio soportados (vLLM, SGLang, TokenSpeed) y de la API oficial de Qwen Cloud.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar contexto, y la atención lineal reduce el coste de caché en sesiones largas.
- Agentes autónomos de larga duración: el modelo está diseñado para tareas de horizonte largo con múltiples pasos; se usaría como motor de razonamiento en pipelines agénticos que requieren planificación sostenida y ejecución de herramientas.
- Generación de código en producción: con soporte de tool calling e integración en vLLM o SGLang, puede incorporarse a pipelines de CI/CD para revisión, generación y corrección de código, con especial ventaja en frontend y entregables creativos.
- Análisis de documentos extensos con visión: al combinar codificador de visión y contexto de un millón de tokens, sirve para procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Asistente de trabajo del conocimiento: resumen y síntesis de corpus profesionales extensos, con razonamiento más conciso que reduce el coste por tarea.
- Desarrollo de videojuegos y modelado 3D asistido: el modelo declara mejoras en el uso de software profesional y herramientas para entregables visuales, lo que lo hace adecuado para generar y revisar código de motores y scripts de herramientas.
- Despliegue autoalojado con requisitos moderados: la variante FP8 y los 3B de parámetros activos lo hacen viable en infraestructura propia con GPUs de gama alta, reduciendo la huella de memoria frente a los pesos completos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56,8B parámetros totales en FP8 (aproximadamente 1 byte por parámetro), los pesos ocupan del orden de 57 GB; a ello hay que sumar la caché KV y el codificador de visión. La arquitectura híbrida reduce la caché frente a un transformer denso equivalente, pero el contexto de un millón de tokens sigue exigiendo memoria adicional significativa.
- GPU recomendadas: para despliegue en FP8 se requieren GPUs con soporte de FP8, como H100, H200 o GPUs de la serie profesional de NVIDIA con esa capacidad; A100 no soporta FP8 de forma nativa y requeriría conversión.
- GPU de consumo: no es probable que quepa en GPUs de consumo de 24 GB en FP8; haría falta cuantización adicional (no disponible en esta variante) o reparto en varias GPUs.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También está disponible vía API gestionada en Qwen Cloud con el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 56,8B totales (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B (base) | 56,8B totales | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; como modelo entrenado con datos web, es previsible que herede sesgos, pero no se documentan.
- Riesgo de alucinación: no cuantificado; el modo de razonamiento (thinking) puede mitigarlo parcialmente, pero no se ofrecen garantías.
- Idiomas soportados: no especificados, lo que impide evaluar su cobertura multilingüe real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros y de la API de Qwen Cloud si se usa el servicio gestionado.
- Madurez del repositorio: creado en diciembre de 2026 con solo 10 descargas y 1 like; no hay evidencia de adopción comunitaria ni de validación independiente.
- Requisitos de memoria: la variante FP8 sigue necesitando del orden de 57 GB solo para pesos, lo que limita el despliegue a GPUs de gama alta o entornos multi-GPU.
- Rendimiento entre frameworks: la propia model card advierte que la eficiencia varía mucho según el framework, por lo que los resultados en producción dependen de la versión y configuración elegidas.
- Datos de entrenamiento no disponibles: no se detalla el número de tokens, la composición del dataset ni el proceso de alineación, lo que dificulta evaluar riesgos de contaminación o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Chat de Qwen: https://chat.qwen.ai/
- Página principal de Qwen: https://qwen.ai/home
- Organización Qwen en Hugging Face: https://huggingface.co/Qwen
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Wikipedia (Qwen): https://fr.wikipedia.org/wiki/Qwen
