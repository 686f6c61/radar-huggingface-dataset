# Tegnh/arabic-gpt-small

## Resumen

arabic-gpt-small es un modelo de lenguaje de tipo GPT-2 entrenado desde cero para árabe por el desarrollador independiente Tegnh. Con aproximadamente 110 millones de parámetros, 12 capas, 12 cabezas de atención y una dimensión de embedding de 768, sigue una arquitectura transformer decoder-only clásica con pre-LayerNorm, sin sesgos, weight tying y atención con SDPA (Flash attention). Su ventana de contexto es de 1024 tokens y emplea un tokenizador BPE a nivel de byte con vocabulario de 32.000 tokens entrenado específicamente sobre corpus árabe, sin token `<unk>`.

El modelo se ha preentrenado en cinco rondas sucesivas sobre una mezcla de corpus árabes que incluye Wikipedia, FineWeb-2, FineWeb2-HQ, CulturaX, el corpus de 101 billion Arabic Words, poesía (Tarab), dialectos (ArSyra), noticias y libros de patrimonio literario. Posteriormente se ha sometido a un ajuste supervisado (SFT) sobre el conjunto CIDAR más pares instrucción-respuesta destilados y curados, con la pérdida calculada únicamente sobre los tokens de respuesta y formato ChatML.

Su relevancia radica en ser un modelo pequeño, completamente abierto (Apache-2.0) y entrenado de forma nativa para árabe, un idioma tradicionalmente infrarrepresentado en los modelos multilingües de gran escala. No obstante, es un modelo experimental de investigación, no un modelo de producción: requiere un cargador personalizado en PyTorch puro porque no es compatible con `transformers` ni con `AutoModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LayerNorm, sin bias, weight tying, activación tanh-GELU, atención SDPA (Flash attention) |
| Parametros totales | ~110M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en fp16 PyTorch; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Árabe (ar), incluyendo árabe estándar moderno y datos dialectales |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`pytorch_model_sft.pt`), tokenizador en formato `tokenizers` (`tokenizer.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con normalización previa a cada subcapa, capas lineales sin término de bias, atado de pesos entre el embedding de entrada y la cabeza de salida, activación GELU aproximada con tanh y atención causal implementada mediante `scaled_dot_product_attention`. El modelo consta de 12 bloques, 12 cabezas y 768 dimensiones, con embeddings posicionales aprendidos de 1024 posiciones. El tokenizador es un BPE a nivel de byte entrenado sobre el corpus árabe, con un rendimiento aproximado de 3,5 caracteres por token en árabe estándar moderno.

El preentrenamiento se realizó en cinco rondas acumulativas, alcanzando aproximadamente 20 tokens por parámetro vistos al final (unos 2.200 millones de tokens). La primera ronda usó Wikipedia árabe y FineWeb-2 (`arb_Arab`); las rondas posteriores añadieron FineWeb2-HQ, libros de Hindawi, datos de dialecto del Golfo, noticias árabes (abuelkhair), el corpus de 101 billion Arabic Words, CulturaX, poesía (Tarab) y dialectos (ArSyra). Se aplicó deduplicación casi exacta entre rondas con MinHash + LSH y se barajaron los documentos antes de la división train/validación. El entrenamiento se hizo en fp16 con GradScaler en una GPU T4. El SFT se construyó sobre el checkpoint base corpus5, usando CIDAR más un conjunto destilado de pares instrucción-respuesta, con pérdida solo sobre la respuesta y formato ChatML.

## Capacidades

- Generación de texto en árabe: continuación de texto, redacción y respuestas conversacionales básicas.
- Instrucciones simples: el checkpoint SFT sigue instrucciones elementales en formato ChatML.
- Comprensión de árabe estándar moderno y cierta cobertura de dialectos árabes, gracias a los corpus dialectales del preentrenamiento.
- Generación de texto libre con el checkpoint base (no SFT) para tareas de continuación.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe prácticamente nula: el vocabulario y el corpus son exclusivamente árabes.
- No soporta agentes ni razonamiento multi-paso de forma fiable.

## Casos de uso

- Investigación académica sobre modelos de lenguaje en árabe: sirve como línea base pequeña y reproducible para experimentos de tokenización, preentrenamiento desde cero y ajuste supervisado en un idioma de bajos recursos.
- Generación de texto árabe en entornos con recursos limitados: al tener ~110M parámetros, se puede ejecutar en CPU o en GPU de gama baja para tareas de continuación de texto y redacción asistida sin infraestructura dedicada.
- Experimentación con tokenizadores árabes: su BPE de 32.000 tokens sin `<unk>` y su ratio de ~3,5 caracteres/token permiten estudiar el impacto de la tokenización en la eficiencia de modelos árabes.
- Fine-tuning específico de dominio: al ser Apache-2.0 y de tamaño reducido, se puede reajustar para dominios concretos (texto legal, religioso, periodístico) con un presupuesto de cómputo modesto.
- Evaluación de técnicas de deduplicación y mezcla de corpus: el modelo documenta explícitamente sus rondas de preentrenamiento y el uso de MinHash + LSH, lo que lo hace útil como caso de estudio metodológico.
- Prototipado de asistentes conversacionales en árabe a pequeña escala: el checkpoint SFT con ChatML permite probar flujos de diálogo básicos antes de escalar a modelos mayores.
- Docencia y demostraciones: su cargador autocontenido en PyTorch puro y su ejecución en Colab o Kaggle lo convierten en un ejemplo didáctico de implementación de un GPT-2 desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo menciona la existencia de un archivo `metrics.json` con métricas de entrenamiento y evaluación, sin cifras en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,22 GB para los pesos (~110M parámetros × 2 bytes), más overhead de activaciones y caché KV para 1024 tokens; en la práctica cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una T4. Funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo `transformers` ni tiene pesos GGUF. El despliegue requiere el cargador personalizado en PyTorch puro incluido en la model card, ejecutable en CPU o GPU.
- Latencia y throughput estimados: no disponible. Por su tamaño, la inferencia en CPU es viable para generación interactiva de pocos cientos de tokens, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| arabic-gpt-small (Tegnh) | ~110M | 1024 | Árabe | Apache-2.0 | PyTorch puro, cargador propio |
| AraGPT2-base | ~135M | 1024 | Árabe | MIT (según versión) | `transformers` |
| CamelBERT-base | ~110M | 512 | Árabe | Apache-2.0 | `transformers` (encoder, no generativo) |

La comparación con AraGPT2 y CamelBERT se ofrece como referencia de categoría (modelos árabes de tamaño pequeño); no se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de rendimiento. A diferencia de AraGPT2, arabic-gpt-small no es compatible con el ecosistema `transformers`, lo que limita su integración en pipelines estándar. Frente a CamelBERT, la diferencia clave es que arabic-gpt-small es generativo y CamelBERT es un encoder para tareas de clasificación y extracción.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor lo describe como un modelo pequeño y básico de seguimiento de instrucciones; no está validado para producción.
- Riesgo elevado de alucinación: con ~110M parámetros y ~2.200 millones de tokens de entrenamiento, la factualidad es limitada y puede generar contenido plausible pero incorrecto.
- Contexto muy corto: 1024 tokens restringen conversaciones multi-turno largas, documentos extensos y razonamiento con cadenas largas.
- Sin soporte en `transformers`: `AutoModel`, `pipeline` y las herramientas estándar no funcionan; requiere el cargador personalizado, lo que complica el despliegue y el mantenimiento.
- Cobertura lingüística limitada al árabe: no es adecuado para tareas multilingües ni para mezclar árabe con otros idiomas de forma fiable.
- Sesgos potenciales: los corpus de preentrenamiento (Wikipedia, noticias, libros, redes) pueden introducir sesgos culturales, religiosos, políticos y de género propios de las fuentes; no se documenta ninguna mitigación.
- Datos dialectales y de poesía pueden producir registros inconsistentes según el contexto.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el cumplimiento normativo y la calidad de las salidas.
- Repositorio de 155,4 GB: el tamaño del repo es desproporcionado respecto al modelo, lo que puede encarecer la descarga y el almacenamiento; conviene descargar solo los archivos necesarios.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): no hay una vía directa para despliegue en llama.cpp u Ollama.
- Sin datos de benchmarks publicados: no es posible evaluar su calidad frente a alternativas con cifras objetivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tegnh/arabic-gpt-small
- Dataset CIDAR (usado en SFT): https://huggingface.co/datasets/arbml/CIDAR
- Dataset Arabic Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset The Arabic E-Book Corpus: https://huggingface.co/datasets/mohres/The_Arabic_E-Book_Corpus
- Dataset 101 Billion Arabic Words: https://huggingface.co/datasets/ClusterlabAi/101_billion_arabic_words_dataset
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Dataset Tarab (poesía): https://huggingface.co/datasets/drelhaj/Tarab
