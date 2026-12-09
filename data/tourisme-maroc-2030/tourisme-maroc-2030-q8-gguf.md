# tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf

## Resumen

El modelo `tourisme-maroc-2030-q8-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el equipo del proyecto de máster IGOV-TAM (FSR Rabat) como asistente turístico multilingüe para el Mundial de Fútbol 2030 en Marruecos (Rabat, Casablanca y Marrakech). Se distribuye como un único archivo GGUF cuantizado en Q8_0 (3,3 GB) que integra la fusión del adaptador LoRA con el modelo base, listo para su uso con Ollama, llama.cpp o LM Studio.

El modelo no almacena conocimiento factual propio: el ajuste LoRA (QLoRA, r=16, alpha=32, 3 épocas, lr 2e-4) enseña la *forma* de la respuesta —contestar a partir de los pasajes RAG aportados en el prompt, citar la fuente y rechazar cuando la información no está en dichos pasajes—. Los hechos provienen de un sistema RAG externo (ChromaDB con el modelo de embeddings `paraphrase-multilingual-MiniLM-L12-v2`). Está entrenado exclusivamente con 179 ejemplos (160 de entrenamiento, 19 de validación) en francés, inglés y español.

Su relevancia es limitada y muy contextual: es un artefacto académico de nicho, con licencia de investigación no comercial, cero descargas y sin benchmarks publicados más allá de una evaluación interna de 30 preguntas. Resulta útil como referencia de patrón de despliegue (QLoRA + RAG + GGUF Q8_0) más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens configurados en el Modelfile (`num_ctx 4096`); el modelo base soporta hasta 32.768 tokens, aunque el ajuste se realizó con contexto corto |
| Tipos de cuantizacion | GGUF Q8_0 (única cuantización publicada en este repo) |
| Idiomas soportados | fr, en, es (darija no soportada) |
| Licencia | qwen-research (Qwen Research License Agreement), uso no comercial |
| Formato de pesos | GGUF (`qwen25-3b-tourisme-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.086 millones de parámetros con atención de causalidad estándar y soporte de contexto largo nativo. Sobre él se aplicó un ajuste QLoRA ejecutado en Google Colab con GPU T4, con rango 16, alpha 32, 3 épocas y tasa de aprendizaje 2e-4. El conjunto de datos consta de 179 ejemplos (160 de entrenamiento, 19 de validación) en francés, inglés y español, con los pasajes RAG insertados en el prompt y ejemplos explícitos de rechazo. La pérdida de validación final fue de 0,467.

Tras el entrenamiento, el adaptador se fusionó en fp16 mediante `merge_and_unload` y se convirtió directamente a GGUF Q8_0 con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp. El Modelfile incluido fija `num_ctx 4096` y `temperature 0.3`, con la plantilla de chat de Qwen. No se aplicaron técnicas de RLHF ni DPO adicionales sobre el ajuste; la alineación proviene del modelo base.

## Capacidades

- Generación de texto conversacional multilingüe en francés, inglés y español.
- Respuesta fundamentada en pasajes RAG: cita la fuente y rechaza cuando la información no está en los pasajes.
- Formato de rechazo aprendido ante preguntas fuera del contexto documental.
- Integración con Ollama, llama.cpp y LM Studio mediante el archivo GGUF.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta tool calling ni function calling de forma nativa verificada.
- No soporta razonamiento multi-paso agéntico ni modo thinking.
- No soporta visión, audio ni otras modalidades.
- No soporta darija (respondería en francés).

## Casos de uso

- Asistente turístico de demostración para el Mundial 2030: desplegado con Ollama (`ollama run hf.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf`) y alimentado con pasajes RAG sobre Rabat, Casablanca y Marrakech, responde consultas de visitantes citando la fuente documental.
- Prototipo académico de pipeline RAG: sirve como referencia reproducible de QLoRA + ChromaDB + GGUF Q8_0 para trabajos de fin de máster o investigación docente.
- Evaluación de formato de rechazo: útil para estudiar cómo un ajuste fino pequeño (179 ejemplos) modifica la tasa de rechazos correctos e incorrectos frente al modelo base.
- Chatbot de información cultural y patrimonial: con pasajes RAG sobre monumentos y eventos, responde en tres idiomas con temperatura baja (0.3) para respuestas estables.
- Base para experimentos de cuantización: al estar solo en Q8_0, permite comparar frente a otras cuantizaciones del mismo ajuste (Q4_K_M, Q5_K_M) en términos de calidad y huella de memoria.
- Integración en aplicaciones de escritorio sin GPU dedicada: el archivo de 3,3 GB cabe en memoria RAM y funciona en CPU con llama.cpp o LM Studio.
- Docencia sobre limitaciones del RAG: el propio autor documenta que la recuperación de pasajes es el principal factor limitante, lo que lo hace útil como caso de estudio de errores de recuperación.

## Benchmarks y rendimiento

Evaluación interna del autor: 30 preguntas, notas de 0 a 2 en tres criterios (exactitud, fuente citada, idioma), total sobre 6 (máximo 180 puntos).

| Metrica | Este modelo (Q8_0) | Qwen2.5-3B base (Q4_K_M) |
|---|---|---|
| Puntuación total (30 preguntas) | 105/180 | 103/180 |
| Errores afirmados (alucinaciones) | 4 | 8 |
| Rechazos incorrectos | 11 | 8 |

Reservas declaradas por el autor: una sola ejecución, un solo evaluador y comparación entre cuantizaciones distintas (Q8_0 frente a Q4_K_M). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en Q8_0 el archivo pesa 3,3 GB; se recomienda al menos 4-5 GB de memoria disponible (GPU o RAM) para cargar el modelo con contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El ajuste se entrenó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también funciona en CPU.
- Opciones de despliegue: Ollama (vía `hf.co/...` o `Modelfile`), llama.cpp, LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tourisme-maroc-2030-q8-gguf | 3,09 B | 4096 configurado (32k nativo del base) | qwen-research (no comercial) | GGUF Q8_0 en HF | Ajuste LoRA de nicho con RAG |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | qwen-research (no comercial) | Múltiples formatos en HF | Modelo base; mayor cobertura de cuantizaciones |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | qwen-research (no comercial) | Múltiples formatos en HF | Alternativa más ligera para CPU |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Múltiples formatos en HF | Contexto mucho mayor; licencia con restricciones de uso |

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial (investigación y evaluación); no apta para producción comercial sin licencia adicional de Alibaba Cloud.
- El modelo no almacena hechos: sin pasajes RAG en el prompt puede inventar información, tal como advierte el autor.
- La recuperación de pasajes es el principal factor limitante del sistema completo.
- Tasa elevada de rechazos incorrectos (11 de 30 preguntas) frente al modelo base (8 de 30).
- Los horarios de tren no son fiables según el propio autor.
- La darija no está soportada; el modelo responde en francés ante entradas en ese idioma.
- Contexto configurado de solo 4096 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenamiento con solo 179 ejemplos: riesgo alto de sobreajuste al formato y escasa generalización.
- Evaluación débil: una sola ejecución, un solo evaluador y comparación entre cuantizaciones distintas.
- Sin descargas ni validación externa; artefacto académico sin mantenimiento verificado.
- No soporta tool calling ni capacidades agénticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf
- Adaptador LoRA: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio del proyecto (referencia a `eval/bilan_tour27.md`): no disponible como URL pública en la información proporcionada
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
