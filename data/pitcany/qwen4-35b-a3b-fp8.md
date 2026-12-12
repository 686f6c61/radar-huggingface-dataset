# pitcany/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE). El modelo base cuenta con 35.000 millones de parámetros totales de los que solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales de predicción multi-token (MTP).

La relevancia de esta ficha radica en su ventana de contexto nativa de 1.048.576 tokens, posible gracias a la arquitectura híbrida de atención que reduce drásticamente la huella de caché en secuencias largas. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales que requieren mantener el estado durante muchas interacciones.

Esta variante FP8, publicada por el usuario pitcany, mantiene la licencia Apache 2.0 del modelo original y está pensada para despliegue en producción con motores de inferencia como vLLM, SGLang o TokenSpeed. El repositorio ocupa 60,2 GB y los pesos en safetensors suman 56.823.261.843 parámetros reales, lo que refleja la inclusión de los componentes de embeddings n-gram y MTP además del tronco principal de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE |
| Parametros totales | 35B en el tronco + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 parámetros reales en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario (padded) es de 248.320 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido por token. Incorpora además un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos para decodificación especulativa. Los embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento); la model card no detalla el volumen de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana de 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso sostenidas, orientadas a entregas de tareas de larga duración.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Soporte de decodificación especulativa mediante la capa MTP.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed) y con la API oficial de Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener el estado de una tarea profesional durante cientos de miles de tokens gracias a su contexto de 1M, lo que lo hace adecuado para flujos de trabajo que requieren múltiples rondas de interacción y entrega sostenida.
- Desarrollo frontend y creativo: la combinación de codificador de visión y generación de código permite interpretar maquetas o capturas y producir código de interfaz, con soporte declarado para herramientas profesionales de desarrollo.
- Modelado 3D y desarrollo de videojuegos: el modelo está entrenado para escenarios de creación visual y creativa con software profesional, lo que permite generar y razonar sobre activos y lógica de juego.
- Análisis de documentos extensos con imagen: al aceptar entrada image-text-to-text y contexto de 1M, puede procesar informes, manuales o expedientes completos con figuras y tablas en una sola pasada.
- Automatización de flujos de trabajo de conocimiento: su orientación a "knowledge work" y su eficiencia de tokens reducen el número de interacciones necesarias para completar tareas de oficina, investigación o análisis.
- Despliegue en producción con FP8: la cuantización FP8 y la compatibilidad con vLLM y SGLang permiten servir el modelo con menor huella de memoria y mayor throughput que la versión en precisión completa, adecuado para entornos autohospedados.
- Procesamiento de secuencias muy largas con caché reducida: la atención lineal de Gated DeltaNet disminuye el coste de caché frente a atención completa, lo que abarata el servicio de conversaciones o documentos de cientos de miles de tokens.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no se proporcionan los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 suman 56,8 GB, por lo que se necesita al menos ~60 GB de VRAM solo para pesos, más memoria para caché KV y activaciones.
- GPU recomendadas: H100 80 GB, A100 80 GB o GPUs con 80 GB o más para servir el modelo completo en FP8 en una sola tarjeta.
- Cabe en consumer GPU: no de forma completa en tarjetas de 24 GB (RTX 4090) ni 48 GB; requeriría cuantizaciones adicionales más agresivas no incluidas en este repositorio.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed y transformers; la model card recomienda motores dedicados para producción y alto throughput.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (esta ficha) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card no cuantifica tasas de alucinación.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1M de tokens, pero el rendimiento más allá de esa ventana no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B.
- Caveat de producción: esta variante FP8 puede presentar degradación de calidad frente al modelo en precisión completa; no se han publicado métricas de dicha degradación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día, por lo que no cuenta con validación de la comunidad.
- La model card cita benchmarks en formato imagen sin valores numéricos, lo que impide verificar el rendimiento de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
