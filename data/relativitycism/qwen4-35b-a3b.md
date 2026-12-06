# relativitycism/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo la serie Qwen4 de Alibaba Qwen. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activados por token, al que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en una cabeza MTP (multi-token prediction). El repositorio de Hugging Face, alojado por el usuario relativitycism, declara 56.823.261.843 parámetros reales en los safetensors, lo que incluye esos componentes adicionales.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora 256 expertos con 8 enrutados más 1 compartido activos por token, y una disposición de capas de 10 bloques de la forma 3×(Gated DeltaNet → MoE) → 1×(Qwen Sparse Attention → MoE).

El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens en tareas multi-turno. Es relevante ahora porque traslada a la comunidad abierta las técnicas del modelo insignia Qwen4-Max, con licencia Apache 2.0 y compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, codificador de visión y MTP |
| Parámetros totales | 56.823.261.843 (según safetensors); 35B de LM + 20B de embeddings n-gram + 2B de MTP |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una disposición de 40 capas organizada en 10 bloques, cada uno con tres subcapas de Gated DeltaNet seguidas de una de Qwen Sparse Attention, todas intercaladas con capas MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario tiene 248.320 entradas (con padding).

El MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. La capa de embeddings n-gram almacena 10 millones de bigramas y trigramas en la capa 2, lo que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. Incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos para decodificación especulativa. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana de 1M de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento profesional (Work360 es un benchmark propio de flujos industriales).
- Capacidades agénticas multi-paso, evaluadas en Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA.
- Modo de pensamiento con niveles de esfuerzo diferenciados y thinking más conciso por nivel.
- Decodificación especulativa mediante la cabeza MTP.
- Compatibilidad con tool calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API de Qwen Cloud.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de larga duración: la ventana de 1M tokens y el diseño híbrido de atención permiten mantener el estado de tareas de varias horas sin truncar el contexto, adecuado para flujos de trabajo profesionales multi-paso.
- Asistencia en desarrollo frontend: el modelo puede generar componentes y maquetación a partir de capturas o especificaciones visuales gracias al codificador de visión y a su entrenamiento específico en entregables creativos.
- Automatización de terminal y CI/CD: con soporte agéntico evaluado en Terminal Bench, puede encadenar comandos, interpretar salidas y corregir errores en pipelines.
- Análisis de documentos extensos con imágenes: informes, planos o capturas combinados con texto largo, aprovechando el contexto nativo de 1M tokens y la entrada multimodal.
- Modelado 3D y prototipado de videojuegos: generación de scripts y lógica de juego con herramientas profesionales, según el enfoque declarado en la model card.
- Atención al cliente multi-turno: la eficiencia de tokens y el menor número de rondas de interacción reducen el coste por conversación en despliegues de alto volumen.
- Procesamiento por lotes de código en producción: despliegue con vLLM o SGLang para servir peticiones concurrentes con cuantización y decodificación especulativa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors; en precisión completa (BF16) se necesitan aproximadamente 114 GB solo para pesos, más caché KV y activaciones.
- Con cuantización a 8 bits, los pesos rondarían los 57 GB; a 4 bits, unos 28-30 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB; para 4 bits, una RTX 4090 de 24 GB podría ser insuficiente por el overhead de contexto largo, siendo más realista una RTX 6000 Ada o A6000 de 48 GB.
- El contexto de 1M tokens eleva mucho la memoria de caché KV, aunque el diseño híbrido con atención lineal y dispersa reduce esa huella frente a un transformer denso equivalente.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card; también API gestionada en Qwen Cloud.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de terceros de forma cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de tasas de error.
- Idiomas soportados no declarados; el rendimiento fuera de inglés y chino podría ser inferior.
- El contexto de 1M tokens es nativo, pero la calidad en el extremo de la ventana no está cuantificada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de la API de Qwen Cloud si se usa el servicio gestionado.
- El repositorio pertenece a un usuario de la comunidad (relativitycism), no a la organización oficial de Qwen; verificar la procedencia de los pesos antes de usarlos en producción.
- El tamaño de 113,7 GB y la ventana de 1M tokens exigen infraestructura considerable; el despliegue en hardware de consumo es limitado.
- No se detallan los datos de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/relativitycism/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
