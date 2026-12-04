# tvall43/Qwen4-35B-A3B-heretic-2

## Resumen

Qwen4-35B-A3B-heretic-2 es una versión "decensored" (abliterada) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tvall43 mediante la herramienta Heretic v2.2.0.dev0. El objetivo del modelo es eliminar el comportamiento de rechazo (refusals) del modelo base preservando al máximo sus capacidades originales, algo que el autor cuantifica con una reducción de rechazos de 80/100 a 5/100 sobre un conjunto de evaluación, con una divergencia KL de 0,0356 respecto al original.

El modelo base Qwen4-35B-A3B es un transformer causal multimodal (texto e imagen) con arquitectura híbrida de atención lineal y atención dispersa, y un esquema Mixture of Experts de 256 expertos (8 enrutados + 1 compartido activados). Declara 35B de parámetros activos de 3B, más 20B de embeddings n-gram y 2B de MTP; el recuento real en safetensors asciende a 55.964.637.040 parámetros. Su contexto nativo es de 1.048.576 tokens.

La relevancia de esta ficha reside en dos frentes: por un lado, la arquitectura Qwen4 con ventana de un millón de tokens y capacidades agénticas de largo horizonte; por otro, la intervención de abliteración por rango arbitrario (ARA) que modifica el comportamiento de seguridad del modelo. Es una licencia Apache 2.0, lo que permite uso comercial, pero la eliminación de salvaguardas tiene implicaciones importantes para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y encoder de visión |
| Parametros totales | 55.964.637.040 (según safetensors); 35B LM + 20B embeddings n-gram + 2B MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (repo en safetensors; compatible con vLLM, SGLang, TokenSpeed) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4: 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión 128; la Qwen Sparse Attention usa 16 cabezas de query y 2 de KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 compartida) con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas/trigramas en la capa 2. Incluye gated residual con 4 ramas y rango de cuello de botella 256, además de una capa MTP entrenada con múltiples pasos.

Sobre el entrenamiento del modelo base no se detalla el volumen de tokens ni la composición del dataset en la información disponible; la model card indica pre-training y post-training. La intervención específica de esta versión es una ablación por rango arbitrario (ARA) aplicada entre las capas 18 y 33, con pesos de preservación de buen comportamiento de 0,4805, de dirección de mal comportamiento de 0,0001, de sobrecorrección relativa de 0,8131 y 11 vecinos. El proceso es reproducible y los artefactos se documentan en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión.
- Codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos según la model card del base.
- Capacidades agénticas de largo horizonte: tareas sostenidas con múltiples pasos e interacción con herramientas.
- Tool calling / function calling integrado en el ecosistema Qwen4.
- Modo de razonamiento con niveles de esfuerzo (thinking) y etiquetas think en las respuestas.
- Decodificación especulativa mediante capa MTP (multi-token prediction).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Comportamiento de rechazo reducido drásticamente (5/100 frente a 80/100 del original).

## Casos de uso

- Agentes de largo horizonte: el contexto de un millón de tokens y las capacidades agénticas permiten mantener estado de tareas prolongadas (investigación, automatización de flujos de trabajo) sin truncar el historial.
- Análisis de documentos extensos y multimodal: ingestión de contratos, informes o bases de código junto con imágenes en una sola ventana, útil para auditoría y extracción de información.
- Generación de código en producción: soporte de tool calling y compatibilidad con vLLM/SGLang para integrarse en pipelines de CI/CD y asistentes de desarrollo.
- Investigación sobre seguridad y alineación: al ser una versión abliterada reproducible, sirve para estudiar el efecto de la ablación sobre el comportamiento y las capacidades del modelo.
- Desarrollo frontend y creativo: generación de interfaces, modelado 3D y prototipado de videojuegos con herramientas profesionales, según las capacidades declaradas del base.
- Asistencia conversacional sin restricciones de rechazo: escenarios de escritura creativa o roleplay donde el modelo original rechazaría peticiones, con la advertencia de los riesgos asociados.
- Despliegue autoalojado eficiente: con solo 3B de parámetros activos, es viable en infraestructura propia para inferencia de alto rendimiento con contexto largo.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos (refusals) | 5/100 | 80/100 |
| Divergencia KL | 0,0356 | 0 (por definición) |

La model card del base referencia resultados de Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1, pero los valores numéricos no están disponibles en la información proporcionada (se presentan como imagen). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 111,9 GB en safetensors (probablemente BF16 con los embeddings n-gram); en cuantización de 4 bits cabría en torno a 30-35 GB, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: para BF16 completo se requiere un nodo multi-GPU (varias A100/H100 de 80 GB); con cuantización, una sola A100 80 GB o H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; con cuantización agresiva podría ser ajustado, pero no hay datos confirmados.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed según la model card; también Qwen Cloud como servicio gestionado (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-2 | 55,96B totales / 3B activos | 1.048.576 | Apache 2.0 | Versión abliterada; 5/100 rechazos |
| Qwen4-35B-A3B (base) | 35B LM / 3B activos | 1.048.576 | Apache 2.0 | Modelo original con salvaguardas; 80/100 rechazos |
| Qwen4-Max | No disponible | No disponible | No disponible | Modelo insignia ultra-disperso de la serie Qwen4 |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina salvaguardas: el modelo puede generar contenido dañino, sesgado o inapropiado que el original rechazaría. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la intervención.
- La divergencia KL de 0,0356 indica que la distribución de salida se ha alterado respecto al original; pueden aparecer degradaciones sutiles en tareas específicas no evaluadas.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin salvaguardas conlleva responsabilidad legal y reputacional; conviene revisar las políticas de la plataforma de despliegue.
- El modelo base Qwen4-35B-A3B es reciente y los detalles de entrenamiento (tokens, composición del dataset) no están disponibles.
- Los embeddings n-gram de 10 millones de entradas y el tamaño del repo (111,9 GB) complican el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tvall43/Qwen4-35B-A3B-heretic-2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis: https://artificialanalysis.ai/
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
