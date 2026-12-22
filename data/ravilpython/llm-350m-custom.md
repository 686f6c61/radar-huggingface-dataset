# RavilPython/llm-350m-custom

## Resumen

RavilPython/llm-350m-custom es un modelo de lenguaje de 341.885.952 parámetros entrenado desde cero por el usuario RavilPython sobre una arquitectura propia de estilo LLaMA (RoPE, SwiGLU y RMSNorm) con un tokenizador BPE también propio de 16.384 tokens. El modelo está orientado a generación de texto en ruso e inglés y se distribuye bajo licencia Apache 2.0 en formato PyTorch.

El proyecto destaca por ser un ejercicio de entrenamiento completo desde cero (pre-entrenamiento, tokenizador y SFT) realizado en una única GPU consumer (RTX 3090), lo que lo convierte en una referencia útil para quienes quieren entender el coste real y las decisiones técnicas de construir un LLM pequeño. Con 7.000 millones de tokens de pre-entrenamiento y una ventana de contexto de solo 512 tokens, su rendimiento práctico es limitado frente a modelos de tamaño similar entrenados con presupuestos mucho mayores.

Su relevancia radica en la transparencia de la receta y en la posibilidad de reproducir o extender el pipeline en hardware asequible, no en competir con modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 341.885.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan versiones GGUF/INT8/INT4) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 1,4 GB, presumiblemente safetensors o .bin; no especificado) |

Dimensiones internas: hidden_size 1024, 24 capas, 16 cabezas de atención, intermediate_size 2816, vocab_size 16384.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con las innovaciones habituales de LLaMA: rotary position embeddings (RoPE), activación SwiGLU en la MLP y normalización RMSNorm. El tokenizador BPE fue entrenado también desde cero con un vocabulario de 16.384 tokens, lo que explica en parte el tamaño reducido del modelo y su orientación bilingüe ru/en.

El pre-entrenamiento consumió aproximadamente 7.000 millones de tokens procedentes de Wikipedia, FineWeb RU/EN, OpenWebMath, más de 1.000 libros y unos 100 millones de tokens de código Python. Posteriormente se aplicó SFT sobre 69.000 diálogos combinando OpenHermes-2.5 con Saiga y RuTurboAlpaca. Todo el entrenamiento se realizó en una única RTX 3090. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en ruso e inglés.
- Conversación multi-turno básica tras el SFT sobre 69.000 diálogos.
- Razonamiento matemático incipiente, con OpenWebMath en el corpus de pre-entrenamiento.
- Generación de código Python limitada, con 100 millones de tokens de código en el pre-entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe restringida a ruso e inglés.

## Casos de uso

- Experimentación académica y didáctica: el modelo sirve para estudiar el impacto de decisiones de arquitectura, tokenizador y composición de datos en un LLM pequeño, ya que la receta completa está documentada y es reproducible en una sola GPU.
- Fine-tuning ligero en ruso: con 341M de parámetros y licencia Apache 2.0, es viable ajustarlo con LoRA en una RTX 3090 o 4090 para dominios concretos (soporte, clasificación, resúmenes) partiendo de un modelo ya expuesto a ruso.
- Generación de texto corto en entornos con recursos limitados: su tamaño permite desplegarlo en CPU o en GPU de gama media para tareas de autocompletado o generación de titulares, siempre que las salidas no superen los 512 tokens de contexto.
- Prototipado de pipelines de SFT: el formato de diálogo usado (OpenHermes + Saiga + RuTurboAlpaca) sirve como plantilla para construir datasets de instrucciones bilingües ru/en.
- Base para investigación en tokenizadores BPE de vocabulario reducido: permite comparar el efecto de un vocabulario de 16.384 tokens frente a tokenizadores más grandes en calidad y velocidad.
- Evaluación comparativa de curricula de datos: al mezclar Wikipedia, FineWeb, OpenWebMath, libros y código en proporciones conocidas, es un caso de estudio para analizar cómo afecta cada fuente a las capacidades finales.
- No se recomienda para atención al cliente en producción ni para generación de código en CI/CD: la ventana de 512 tokens y los 7.000 millones de tokens de entrenamiento son insuficientes para esos escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,7 GB para los pesos (341M × 2 bytes) más overhead de activaciones y KV cache; en la práctica cabe holgadamente en 2-4 GB.
- VRAM estimada en cuantización INT8: en torno a 0,35 GB de pesos; en INT4, alrededor de 0,18 GB (no se distribuyen versiones cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; el autor lo entrenó en una RTX 3090, pero la inferencia funciona en GPUs muy inferiores.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con llama.cpp si se convierte a GGUF (no se proporciona conversión oficial).
- Opciones de despliegue: el repositorio incluye `chat.py` y `requirements.txt` para ejecución con PyTorch. No se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RavilPython/llm-350m-custom | 341,9M | 512 | ru, en | Apache 2.0 | Hugging Face, formato PyTorch |
| Qwen2.5-0.5B | ~500M | 32.768 | multilingüe (incluye ru/en) | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |
| SmolLM2-360M | 360M | 8.192 | principalmente inglés | Apache 2.0 | Hugging Face, GGUF, llama.cpp |
| TinyLlama-1.1B | 1,1B | 2.048 | inglés | Apache 2.0 | Hugging Face, GGUF, amplio ecosistema |

La comparativa se basa en datos públicos conocidos de esos modelos; no se dispone de benchmarks del modelo de RavilPython para contrastar calidad. A igualdad de parámetros, los modelos de la tabla ofrecen contextos mucho mayores y ecosistema de despliegue más maduro.

## Limitaciones y advertencias

- Ventana de contexto de solo 512 tokens: insuficiente para documentos largos, conversaciones extensas o RAG con varios fragmentos.
- Entrenamiento con 7.000 millones de tokens, muy por debajo de los presupuestos habituales (cientos de miles de millones a billones), lo que se traduce en capacidad de razonamiento y conocimiento factual limitados.
- Riesgo elevado de alucinación por el tamaño reducido y la cobertura limitada del corpus.
- Sesgos desconocidos: no se documenta análisis de sesgos ni filtrado del dataset; Wikipedia y FineWeb pueden introducir sesgos de dominio y de idioma.
- Soporte idiomático restringido a ruso e inglés; el español no está cubierto.
- No se documenta soporte de tool calling ni de agentes, por lo que no es apto para pipelines que requieran function calling.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se distribuyen cuantizaciones GGUF ni integraciones con servidores de inferencia estándar, lo que complica el despliegue en producción.
- El repositorio es de 1,4 GB, lo que sugiere pesos en formato PyTorch no cuantizado; verificar el formato exacto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RavilPython/llm-350m-custom
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la informacion disponible.
