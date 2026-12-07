# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Mistral-7B-v0.3-GGUF es una cuantización en formato GGUF del modelo base Mistral-7B-v0.3, publicada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Mistral AI, es un transformer decoder-only de 7.248 millones de parámetros (7,25 B) con una ventana de contexto de 32 000 tokens, entrenado sobre datos multilingües y publicado bajo licencia Apache 2.0. Esta versión concreta no añade capacidades nuevas: es una conversión de pesos a un único fichero Q4_K_M de 4,373 GB.

La relevancia de esta ficha reside en que permite ejecutar un modelo base de 7 B con contexto de 32K en hardware de consumo, con una pérdida de fidelidad respecto a BF16 medida y documentada por el autor (KL media de 0,008046 sobre WikiText-2 y top-1 del 95,789 %). Es una opción práctica para tareas de continuación de texto, generación condicionada y como punto de partida para fine-tuning ligero en entornos con VRAM limitada.

Conviene subrayar que se trata de un modelo base, no de un modelo instruido: no incorpora plantilla de chat ni alineamiento por RLHF o DPO, por lo que su uso esperado es la continuación de prefijos de texto, no el diálogo conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 2, con GQA y RoPE) |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 000 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo) |
| Idiomas soportados | en, ko (segun metadatos del autor); el modelo base original declara capacidades multilingues mas amplias, no verificadas aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only denso de 7,25 B de parametros con atención de consultas agrupadas (GQA) y embeddings rotatorios (RoPE), que extiende la ventana de contexto de la version v0.1/v0.2 hasta 32 000 tokens mediante un vocabulario ampliado. La model card de esta cuantización no aporta detalles sobre el corpus de entrenamiento original (número de tokens, composición del dataset, procesos de alineamiento); esa información corresponde a la release original de Mistral AI y no se reproduce aquí.

La innovación técnica de esta publicación es exclusivamente el proceso de cuantización: Xylolabs aplica Full-Hessian Block-OBS combinado con Intra-Block GPTQ para generar el fichero Q4_K_M, y publica métricas de fidelidad frente a BF16 (divergencia KL y top-1 sobre WikiText-2 y sobre un conjunto held-out). No hay decodificación especulativa, atención lineal ni mecanismos híbridos: es una conversión estándar a GGUF ejecutable con llama.cpp.

## Capacidades

- Generación y continuación de texto a partir de un prefijo (modelo base, sin plantilla de chat).
- Razonamiento de un solo paso y respuesta a instrucciones simples, siempre que se formateen como texto de continuación.
- Generación de código y matemáticas a nivel de modelo base de 7 B (sin alineamiento específico).
- Capacidades multilingües heredadas del modelo original; los metadatos de esta ficha declaran en y ko.
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruido).
- No está diseñado para agentes ni razonamiento multi-paso con planificación explícita.
- No dispone de modo thinking, visión ni audio.
- Compatible con endpoints de inferencia estándar de llama.cpp (tag endpoints_compatible).

## Casos de uso

- Continuación de texto y autocompletado en local: el fichero Q4_K_M de 4,4 GB cabe en GPUs de 8-12 GB y permite autocompletar documentos largos gracias a los 32K tokens de contexto.
- Generación aumentada por recuperación (RAG) sobre documentos extensos: con 32K de contexto se pueden inyectar varios fragmentos recuperados y pedir una síntesis; al ser modelo base, requiere prompts de continuación bien diseñados.
- Preprocesado y etiquetado de corpus: clasificación, extracción de entidades o resumen mediante prompts de continuación, ejecutado en lote sobre CPU o GPU modesta.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y en formato GGUF, sirve como referencia para comparar adaptadores LoRA entrenados sobre el modelo original.
- Prototipado de pipelines de NLP en estaciones de trabajo sin GPU dedicada: llama.cpp permite ejecutarlo en CPU con cuantización Q4_K_M y contexto completo.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten medir el impacto de la cuantización en tareas downstream propias.
- Generación de código asistida en entornos air-gapped: el modelo puede completar fragmentos de código sin conexión, aunque sin la fiabilidad de modelos instruidos especializados.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Metrica | Q4_K_M | Tamano |
|---|---|---|
| KL media WikiText-2 | 0,008046 | 4,373 GB |
| Top-1 WikiText-2 | 95,789 % | 4,373 GB |
| KL media held-out | 0,008078 | 4,373 GB |
| Top-1 held-out | 95,265 % | 4,373 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 4,373 GB; con overhead de contexto de 32K conviene reservar entre 6 y 8 GB de VRAM o memoria unificada.
- GPU recomendadas segun la model card: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, B200, B300, DGX Spark y Apple Silicon (M5 Max/Ultra) con memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, etc.) usando Q4_K_M y contexto reducido si la VRAM es justa.
- Opciones de despliegue: llama.cpp (build indicado en la model card), llama-completion, y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, servidores OpenAI-compatibles basados en llama.cpp). vLLM y TGI no consumen GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3-GGUF (esta ficha) | 7,25 B | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantizacion con metricas KL publicadas |
| mistralai/Mistral-7B-v0.3 (original) | 7,25 B | 32K | safetensors BF16 | Apache 2.0 | Pesos de referencia, requiere ~14,5 GB en BF16 |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32K | safetensors / GGUF de terceros | Apache 2.0 | Version instruida, apta para chat y tool calling |
| Otras cuantizaciones GGUF de Mistral-7B-v0.3 (QuantFactory, mradermacher) | 7,25 B | 32K | GGUF | Apache 2.0 | Mismo modelo base, distintos esquemas de cuantizacion |

La comparativa de rendimiento entre cuantizaciones se limita a las metricas KL y top-1 publicadas por el autor; no hay datos de benchmarks de capacidad para comparar directamente.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable ni mantiene formato de chat; requiere prompts de continuación.
- Riesgo de alucinación inherente a un modelo de 7 B sin alineamiento; no apto para producción sin validación y filtros.
- Sesgos potenciales heredados del corpus de entrenamiento original, no evaluados en esta ficha.
- Idiomas declarados limitados a en y ko en los metadatos; el rendimiento en castellano no está verificado.
- La cuantización Q4_K_M introduce una pérdida medible (KL ~0,008, top-1 ~95,3-95,8 %), aceptable para la mayoría de usos pero no despreciable en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo original y citar la release de Mistral AI.
- El repositorio solo publica un fichero Q4_K_M; no hay variantes Q5, Q6 u Q8 en este repo.
- Fechas de creación y actualización del repositorio (2026) posteriores a la release original; verificar integridad de los pesos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del autor: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/LICENSE
