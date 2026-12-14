# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs bajo el formato propietario `.strata` v1.2. El modelo base es un transformer híbrido de atención lineal y atención dispersa (sparse attention), con arquitectura Mixture-of-Experts (MoE) de 35 mil millones de parámetros totales y 3 mil millones activos por token, diseñado para inferencia eficiente en despliegues locales y autoalojados. La cuantización Strata ofrece tres niveles de precisión (Compact, Balanced y Ultra) más componentes auxiliares: una torre de visión sin pérdida en BF16, un drafter MTP para decodificación especulativa y tablas PLE (per-layer n-gram embeddings) en dos precisiones.

El interés de esta ficha reside en que permite ejecutar un modelo multimodal de 35B con ventana de contexto nativa de 1.000.000 de tokens en hardware de consumo, algo impensable con los pesos en BF16. La versión Balanced ocupa 22,63 GB y está pensada para GPUs de 24 GB de VRAM, mientras que Compact baja a 11,49 GB para equipos de 12-16 GB. El modelo base emplea atención híbrida que reduce drásticamente la huella de caché KV en secuencias largas, lo que combinado con la cuantización hace viable el procesamiento de documentos extensos en una sola máquina.

La licencia Apache 2.0 facilita el uso comercial, y el ecosistema de herramientas (`strata-q4-lite`) permite servir el modelo con decodificación especulativa y visión activada. No obstante, el formato `.strata` no es compatible con vLLM, llama.cpp ni Ollama, lo que limita la portabilidad frente a cuantizaciones GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal + atención dispersa, MoE |
| Parametros totales | 35B (20.480.395.008 pesos en metadatos del Hub) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del base) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (<4,5 bpw), Balanced (S8_K/S6_K trunk + S3..S6_K experts), Ultra (S8_K trunk + S4..S8_K experts); PLE en IQ4_NL y Q8_0; visión en BF16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (propietario), sidecars `.gguf` para PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, optimizada para secuencias largas. Esta combinación reduce la huella de caché KV y acelera la inferencia en contextos extensos, permitiendo una ventana nativa de 1.000.000 de tokens. La arquitectura MoE activa aproximadamente 3B parámetros por token sobre un total de 35B, lo que equilibra calidad y coste computacional. El modelo base incorpora además n-gram embeddings (PLE, per-layer n-gram embeddings) que mejoran la calidad del modelo sin incrementar proporcionalmente el coste de inferencia. La model card del base menciona que ha sido post-entrenado, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización Strata introduce varias innovaciones técnicas. El trunk (capas lineales densas, embeddings y LM head) se cuantiza con transformadas FWHT-128 y cuantización OBS en S8_K o S6_K según el nivel. Los expertos enrutados se almacenan en slabs alineados de 16 KiB con escalas SmoothQuant FP16 por experto y asignación asimétrica de codecs `(gate_up, down)` mediante MCKP global. Las normas, el router y las convoluciones 1D permanecen en BF16/FP32. El drafter MTP (Multi-Token Prediction) usa trunk BF16/FP32 con expertos S4_K, y la torre de visión se conserva íntegra en BF16 (333 tensores, 0,89 GB), garantizando que las capacidades multimodales no se degraden por la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-step, con soporte de modo thinking (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión BF16 sin pérdida que preserva la calidad multimodal.
- Contexto extremadamente largo: 1.000.000 de tokens nativos, adecuado para documentos completos, repositorios de código o conversaciones prolongadas.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación al predecir múltiples tokens por paso.
- Capacidades multilingües: no se especifican los idiomas soportados en la información disponible.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base se sirve vía Qwen Cloud con herramientas integradas.
- Soporte de agentes y razonamiento multi-paso: el modelo base está orientado a aplicaciones agénticas de largo horizonte según la documentación de Qwen.

## Casos de uso

- Análisis de documentos extensos: gracias a la ventana de 1.000.000 de tokens y a la atención híbrida que reduce la caché KV, el modelo puede ingerir contratos, informes anuales o expedientes completos sin fragmentación, manteniendo coherencia entre secciones distantes.
- Asistencia en desarrollo sobre repositorios completos: con contexto suficiente para incluir múltiples ficheros de código, el modelo puede responder preguntas de arquitectura, sugerir refactorizaciones y detectar dependencias cruzadas en un solo paso de inferencia.
- Procesamiento multimodal de documentos escaneados: la torre de visión BF16 permite extraer información de facturas, formularios e imágenes junto con el texto, útil en pipelines de digitalización y auditoría.
- Despliegue local en estación de trabajo con GPU de 24 GB: la versión Balanced (22,63 GB) más el sidecar PLE-Q8_0 permite servir el modelo en una RTX 4090 o A10G, habilitando asistentes privados sin dependencia de la nube.
- Generación aumentada por recuperación (RAG) sobre corpus masivos: el contexto de 1M tokens permite inyectar muchos fragmentos recuperados sin truncamiento, reduciendo la pérdida de información que sufren modelos con ventanas de 8K-32K.
- Investigación en eficiencia de cuantización: los tres niveles Strata con métricas KL y top-1 publicadas permiten estudiar el compromiso precisión-tamaño en arquitecturas MoE multimodales, comparando Compact, Balanced y Ultra sobre el mismo modelo base.
- Prototipado de agentes autónomos: la decodificación especulativa MTP acelera los bucles de razonamiento multi-paso, y el contexto largo permite mantener el historial completo de acciones y observaciones sin resumen intermedio.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) frente al modelo BF16, medidas con `strata-q4-lite` (`--kv fp16`, PLE-Q8_0) sobre WikiText-2, chat y texto reservado:

| Nivel | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---|---|---|
| Compact | 11,49 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden únicamente la degradación introducida por la cuantización respecto al BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (según nivel):
  - Compact: 12-16 GB de VRAM.
  - Balanced: 24 GB de VRAM.
  - Ultra: 32 GB o más de VRAM.
- RAM del host para sidecar PLE: 16-32 GB con `PLE-Q4.gguf` (11,52 GB); 32 GB o más con `PLE-Q8_0.gguf` (21,76 GB).
- GPUs recomendadas: RTX 4090 (24 GB) para Balanced; A100 40/80 GB, H100 o RTX 6000 Ada para Ultra; RTX 4080/3090 o inferiores para Compact.
- Cabe en GPU de consumo: sí, Compact en GPUs de 12-16 GB y Balanced en RTX 4090/3090 (24 GB).
- Opciones de despliegue: exclusivamente `strata-q4-lite` (repositorio `Niko1221/Strata`, v0.1.74 o superior). No compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.strata`.
- Componentes opcionales: `MTP.strata` (0,36 GB) para decodificación especulativa y `Vision.strata` (0,89 GB) para capacidades multimodales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (este) | 35B totales / 3B activos | 1.000.000 | `.strata` (strata-q4-lite) | Apache 2.0 | Hugging Face, 2130 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Safetensors (Transformers, vLLM, SGLang, TokenSpeed) | Apache 2.0 | Hugging Face oficial |
| Cuantizaciones GGUF estándar de Qwen4-35B-A3B | 35B totales / 3B activos | 1.000.000 | GGUF (llama.cpp, Ollama) | Apache 2.0 | Según el publicador |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar) no está disponible en la información proporcionada. La diferencia principal frente al base es el formato: Strata ofrece menor huella de memoria pero requiere una herramienta específica, mientras que el base en safetensors necesita infraestructura mayor (BF16 completo) pero es compatible con el ecosistema estándar de inferencia.

## Limitaciones y advertencias

- El formato `.strata` es propietario y solo funciona con `strata-q4-lite`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que dificulta la integración en infraestructuras existentes y crea dependencia de un único mantenedor.
- La cuantización Compact presenta una degradación notable: 75,97% de acuerdo top-1 en WikiText-2 y KL media de 0,3377, lo que puede traducirse en errores factuales y de formato en producción.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe sin evaluación previa.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base Qwen4-35B-A3B y de la herramienta `strata-q4-lite` antes de un despliegue comercial.
- El repositorio tiene 0 likes y 2130 descargas en el momento de la consulta, lo que sugiere una validación comunitaria limitada; se recomienda evaluar la fidelidad de la cuantización en el dominio propio antes de adoptarla.
- La torre de visión y el drafter MTP son componentes opcionales que deben cargarse explícitamente; omitirlos desactiva las capacidades multimodales y la decodificación especulativa respectivamente.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta cuantización, por lo que el rendimiento absoluto debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de inferencia Strata: https://huggingface.co/Niko1221/Strata
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del cuantizador: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata/blob/main/BENCHMARKS.md
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
