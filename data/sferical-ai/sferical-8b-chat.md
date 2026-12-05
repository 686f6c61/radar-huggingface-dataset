# sferical-ai/sferical-8B-chat

## Resumen

sferical-8B-chat es un modelo de lenguaje de 7.390.629.888 parámetros (7,39B) desarrollado por sferical-ai, publicado bajo licencia CC BY-SA 4.0. Se trata del ajuste fino conversacional (chat) del modelo base sferical-8B, un transformer decoder-only de estilo Llama entrenado desde cero con 300.000 millones de tokens. El modelo está pensado como un ejercicio educativo de entrenamiento completo de un LLM: preentrenamiento, mezcla de datos, annealing y SFT están documentados con detalle inusual en la model card.

La arquitectura sigue el patrón Llama clásico: 32 capas, anchura de 4.096, 32 cabezas de consulta con 8 cabezas clave/valor (grouped-query attention), feed-forward SwiGLU de 14.336 y embeddings atados. La longitud de contexto es de 4.096 tokens y el vocabulario de 100.352 entradas se construye sobre el tokenizador tiktoken `cl100k_base` más cuatro tokens de chat.

Su relevancia es doble: por un lado, ofrece un punto de referencia reproducible y totalmente abierto sobre qué rendimiento se obtiene con 300B tokens en un modelo de 8B; por otro, su licencia ShareAlike y su origen educativo lo convierten en un caso interesante para estudiar obligaciones de licencia en pesos de modelos. No compite con modelos de producción de frontera: sus benchmarks lo sitúan por debajo de Llama 2 7B en MMLU y GSM8K pese a tener más parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 7.390.629.888 (7,39B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería pytorch; repo de 14,8 GB) |

Detalles adicionales de arquitectura: 32 capas, anchura 4.096, 32 cabezas de consulta y 8 cabezas clave/valor (GQA), feed-forward de 14.336 con SwiGLU, embeddings atados y vocabulario de 100.352 (tiktoken `cl100k_base` más cuatro tokens de chat). Precisión de los pesos en el repo: bfloat16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atención de múltiples consultas agrupadas (32 cabezas Q, 8 cabezas KV), activación SwiGLU y embeddings atados entre entrada y salida. El preentrenamiento cubrió 300.000 millones de tokens en 59.450 pasos de 5.046.272 tokens cada uno, ejecutados en 44 GPU NVIDIA GB300 durante 74,6 horas. La mezcla de datos combina ocho fuentes: FineWeb-Edu (112,0B tokens en la fase principal y 9,5B en annealing), DCLM-baseline 1.0 (104,0B), StarCoderData con 17 subconjuntos de lenguajes (38,0B), FineMath 3+ e InfiWebMath 3+ (28,0B), FineMath 4+ (6,5B), Cosmopedia v2 (5,0B) y Wikipedia en inglés (4,58B). El 90% inicial de los pasos usa la mezcla principal y el 10% final, con decaimiento de learning rate, usa una mezcla de annealing con mayor peso de datos de alta calidad (FineWeb-Edu score >= 4, FineMath 4+, Cosmopedia v2).

El ajuste fino supervisado (SFT) se realizó sobre 21.422 conversaciones sintéticas ancladas en FineWeb-Edu (20.923 conversaciones grounded más 499 de identidad generadas a partir de una ficha de datos del modelo), lo que deja 20.296 conversaciones de entrenamiento y 1.126 de validación tras el filtrado por longitud. El conjunto suma 3,27M tokens, de los cuales 2,65M son tokens del asistente. El SFT se ejecutó durante una época con learning rate 2e-5 y 635 pasos en una sola GPU. Las conversaciones fueron generadas por Kimi K3.1-Pro, cuya licencia permite este uso sin obligar a abrir los pesos resultantes. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con formato conversacional multi-turno mediante tokens de rol (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por su presupuesto de entrenamiento (300B tokens).
- Generación de código en 17 lenguajes presentes en StarCoderData (Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, Ruby, Shell, SQL, HTML, CSS, Markdown y scripts de Jupyter).
- Razonamiento matemático elemental, apoyado por la inclusión de FineMath e InfiWebMath en el preentrenamiento.
- Seguimiento de instrucciones conversacionales gracias al SFT sobre conversaciones sintéticas.
- Capacidad de identidad: el SFT incluye 499 conversaciones de identidad generadas a partir de una ficha del propio modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación educativa sobre entrenamiento de LLM: el modelo permite reproducir y estudiar el efecto de mezclas de datos, annealing y SFT con una model card que detalla tokens, pasos, hardware y tiempos, algo poco habitual.
- Experimentación académica con modelos de 8B: sirve como línea base controlada para comparar arquitecturas, tokenizadores o estrategias de datos frente a Pythia-6.9B o Llama 2 7B en entornos de laboratorio.
- Generación de código en entornos controlados: con 38B tokens de StarCoderData en el preentrenamiento, puede asistir en tareas de autocompletado o generación de snippets en los 17 lenguajes cubiertos, siempre con revisión humana.
- Fine-tuning posterior con datos propios: al ser un modelo pequeño y con licencia abierta, es viable reentrenar o adaptar con LoRA en una sola GPU para dominios específicos en inglés.
- Estudio de licencias ShareAlike en IA: por su elección explícita de CC BY-SA 4.0 para los pesos, es un caso práctico para analizar cómo se propagan las obligaciones de atribución y compartición en modelos derivados.
- Evaluación de robustez y sesgos: al estar entrenado solo en inglés y con datos web filtrados, sirve para medir cómo se comportan modelos de presupuesto bajo en tareas de clasificación, respuesta a preguntas y generación controlada.
- Docencia y demostraciones de chat: su formato de chat simple (tokens de rol y `<|end|>`) facilita explicar el funcionamiento interno de un asistente conversacional en cursos.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness, todos los modelos evaluados de la misma forma. HellaSwag, ARC-Challenge, PIQA y WinoGrande en zero-shot; MMLU y GSM8K en 5-shot. Se antepone `<|endoftext|>` a cada prompt.

| Modelo | HellaSwag | ARC-Challenge | MMLU | GSM8K |
|---|---:|---:|---:|---:|
| sferical-8B-chat | 0,685 | 0,496 | 0,330 | 0,221 |
| sferical-8B base | 0,694 | 0,480 | 0,328 | 0,213 |
| Pythia-6.9B (300B tokens) | 0,629 | 0,351 | 0,259 | 0,025 |
| Llama 2 7B (2T tokens) | 0,762 | 0,448 | 0,459 | 0,134 |
| Llama 3.1 8B (15T tokens) | 0,794 | 0,550 | 0,654 | 0,502 |

Resultados adicionales zero-shot para sferical-8B-chat: ARC-Easy 0,739, PIQA 0,774 y WinoGrande 0,660. Para sferical-8B base, HumanEval pass@1 es 0,134 y MBPP pass@1 es 0,184.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 15 GB solo para pesos (14,8 GB de repo), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto completo de 4.096 tokens.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits, en torno a 4-5 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o GB300 para bfloat16 sin cuantizar. En consumer, RTX 3090/4090 (24 GB) pueden ejecutar el modelo en bfloat16 con margen ajustado, y GPUs de 12-16 GB requerirían cuantización.
- Cabe en GPU consumer de 24 GB en bfloat16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: PyTorch nativo (transformers), vLLM y TGI para serving en bfloat16; llama.cpp u Ollama requerirían convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento usó 44 GB300 durante 74,6 horas para 300B tokens, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| sferical-8B-chat | 7,39B | 4.096 | 0,330 | 0,221 | CC BY-SA 4.0 | Hugging Face, pesos safetensors |
| Pythia-6.9B (300B tokens) | 6,9B | 2.048 | 0,259 | 0,025 | Apache 2.0 | Hugging Face, EleutherAI |
| Llama 2 7B (2T tokens) | 6,7B | 4.096 | 0,459 | 0,134 | Llama 2 Community License | Hugging Face, Meta |
| Llama 3.1 8B (15T tokens) | 8,0B | 131.072 | 0,654 | 0,502 | Llama 3.1 Community License | Hugging Face, Meta |

Frente a Pythia-6.9B, con un presupuesto de tokens comparable (300B), sferical-8B-chat mejora en todas las métricas reportadas, especialmente en GSM8K. Frente a Llama 2 7B y Llama 3.1 8B, entrenados con 2T y 15T tokens respectivamente, queda por debajo en MMLU y GSM8K, lo que refleja la diferencia de presupuesto de datos más que de arquitectura. La ventaja de sferical es su licencia completamente abierta con ShareAlike y la transparencia total del proceso de entrenamiento.

## Limitaciones y advertencias

- Presupuesto de entrenamiento limitado: 300B tokens frente a los 2T de Llama 2 7B o los 15T de Llama 3.1 8B; el rendimiento en conocimiento factual y razonamiento es notablemente inferior.
- Solo inglés: no se documenta entrenamiento ni evaluación en otros idiomas, por lo que el uso en castellano u otras lenguas no está respaldado.
- Contexto corto: 4.096 tokens, insuficiente para tareas de contexto largo, análisis de documentos extensos o agentes con memoria amplia.
- Riesgo de alucinación: al ser un modelo de 8B con 300B tokens, la probabilidad de generar información factual incorrecta es alta, especialmente en dominios especializados.
- Sesgos: los datos provienen de web filtrada (FineWeb-Edu, DCLM, Wikipedia), con los sesgos propios de esas fuentes; no se documenta ninguna mitigación mediante RLHF o DPO.
- Licencia ShareAlike: CC BY-SA 4.0 obliga a atribuir y a compartir bajo la misma licencia las obras derivadas; la aplicación de ShareAlike a pesos de modelos es jurídicamente discutida, como reconoce el propio autor, lo que introduce incertidumbre para uso comercial.
- Datos de código con licencias originales: StarCoderData deriva de The Stack, con licencias permisivas por repositorio; el autor remite a los términos de BigCode, pero no se garantiza la ausencia de código con obligaciones adicionales.
- Sin soporte documentado de tool calling, agentes ni cuantizaciones oficiales: para producción habría que convertir pesos y validar el comportamiento.
- Formato de chat específico: requiere anteponer `<|endoftext|>` y usar los tokens de rol; un uso incorrecto degrada la calidad de las respuestas.
- Sin datos de latencia ni throughput publicados: la planificación de producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-8B-chat
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Proyecto DCLM: https://datacomp.ai/dclm
- StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- The Stack (términos de uso): https://huggingface.co/datasets/bigcode/the-stack#terms-of-use-for-the-stack
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- SmolLM-Corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Wikipedia en inglés (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
- Kimi K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Términos de Wikimedia: https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
