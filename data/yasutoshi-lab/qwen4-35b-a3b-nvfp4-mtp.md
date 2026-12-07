# yasutoshi-lab/Qwen4-35B-A3B-NVFP4-MTP

## Resumen

Qwen4-35B-A3B-NVFP4-MTP es una cuantización en NVFP4 del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario yasutoshi-lab mediante NVIDIA Model-Optimizer. El modelo base, creado por el equipo Qwen de Alibaba, es un transformer híbrido de atención lineal y atención dispersa con arquitectura MoE (Mixture of Experts) que activa 3B de sus 35B parámetros principales, e incorpora además 20B de embeddings n-gram y 2B en una capa de predicción multi-token (MTP). Está diseñado para inferencia eficiente en despliegues locales y autoalojados, con una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de esta versión concreta reside en su cuantización selectiva: solo los pesos e inputs de los expertos enrutados (40 capas × 256 expertos, con proyecciones gate, up y down) se convierten a NVFP4, mientras que la atención, la atención lineal, los expertos compartidos, las hiperconexiones, los embeddings n-gram, el codificador visual, el lm_head y las capas MTP permanecen en BF16. Esto reduce el repositorio a 67,4 GB y permite servir el modelo en vLLM con decodificación especulativa usando las capas MTP como borrador, manteniendo la calidad del modelo original en los componentes sensibles.

El modelo soporta entrada image-text-to-text (visión y lenguaje), tool calling, razonamiento multi-paso y modo thinking, y se distribuye bajo licencia Apache 2.0. Su orientación principal son aplicaciones agénticas de largo horizonte, generación de código y tareas que requieren contexto masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con vision encoder: capas alternas Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE en cada capa |
| Parametros totales | 56.823.261.843 (dato de safetensors); el modelo base declara 35B principales + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 en pesos e inputs de expertos enrutados; resto en BF16; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño híbrido de 40 capas con un patrón de disposición oculta de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y los embeddings n-gram alcanzan 10.000.000 de bigramas y trigramas en la capa 2.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de experto de 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella de 256. La capa MTP es única y se entrenó con múltiples pasos, lo que permite usarla como modelo borrador en decodificación especulativa. El modelo pasó por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicó RLHF o DPO.

La cuantización NVFP4 se realizó con NVIDIA Model-Optimizer (commit d63def4) sobre la revisión c06f0c1 del modelo base, con calibración sobre 256 muestras de cnn_dailymail y 256 de Magpie-Pro-MT-300K-v0.1, con longitud de secuencia 1024 y calibración máxima. El alcance de la cuantización replica el de la versión oficial FP8 del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (niveles de esfuerzo separados).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision encoder.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento general.
- Tool calling y function calling para integración con APIs y entornos.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Ventana de contexto nativa de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificación especulativa mediante capas MTP como borrador en vLLM.
- Soporte multilingüe: no disponible en detalle.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens, manteniendo coherencia en diálogos largos y consultando documentación interna mediante tool calling.
- Generación de código en producción: con soporte de tool calling y contexto masivo, puede integrarse en pipelines de CI/CD para revisar repositorios completos, proponer parches y ejecutar pruebas a través de herramientas externas.
- Agentes autónomos de largo horizonte: su entrenamiento orientado a tareas sostenidas y su contexto nativo permiten ejecutar flujos de trabajo de varias horas con múltiples pasos, como investigación y síntesis de fuentes dispersas.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de un millón de tokens, puede procesar informes con tablas, gráficos y texto en una sola pasada sin fragmentación.
- Desarrollo frontend y creativo: la model card destaca mejoras en código para entregables visuales, lo que lo hace adecuado para generar interfaces, prototipos y escenas 3D asistidas por herramientas.
- Asistente de conocimiento profesional: para despachos legales, consultoría o investigación, puede mantener el contexto de expedientes completos y responder con citas verificables mediante recuperación aumentada.
- Despliegue local autoalojado: la cuantización NVFP4 y la decodificación especulativa con MTP reducen el coste de inferencia, lo que permite servir el modelo en infraestructura propia con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base incluye una imagen de resultados, pero los valores numéricos no están accesibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 67,4 GB en NVFP4, por lo que se necesita al menos esa cantidad más el espacio para KV cache y activaciones; con contexto largo el requisito crece de forma significativa.
- GPU recomendadas: NVIDIA H100 (80 GB) o H200 (141 GB) para contexto completo; A100 de 80 GB puede ser insuficiente para contextos muy largos con el modelo completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en esta cuantización; requiere múltiples GPU o variantes más agresivas.
- Opciones de despliegue: vLLM (main o nightly posterior al 2026-12-04, con `Qwen4MoeForConditionalGeneration`), SGLang y TokenSpeed según la model card del modelo base; llama.cpp y Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP (2 tokens especulativos) está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MTP | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-35B-A3B (base) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-35B-A3B-FP8 | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (sin MTP) | 35B + 20B n-gram | 1.048.576 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir degradación de calidad frente al modelo base en BF16, especialmente en tareas sensibles a la precisión numérica; no se publican evaluaciones comparativas.
- El modelo requiere versiones muy recientes de vLLM (posteriores al 2026-12-04) y `--trust-remote-code`, lo que implica ejecutar código no auditado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Los idiomas soportados no están detallados, lo que dificulta evaluar su cobertura multilingüe.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base y de los datasets de calibración.
- El contexto de un millón de tokens exige hardware de gama alta y puede degradar el rendimiento si no se gestiona el KV cache.
- La licencia Apache 2.0 no exime de responsabilidad sobre sesgos o usos indebidos; no se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión NVFP4 sin MTP: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Dataset de calibración cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibración Magpie-Pro-MT-300K-v0.1: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-MT-300K-v0.1
