# rsu/Dense_750M_ja_instruct

## Resumen

Dense_750M_ja_instruct es un modelo de lenguaje causal de 746,7 millones de parámetros desarrollado por el usuario rsu, especializado en conversación e instrucciones en japonés. Se construye a partir del modelo base Dense_750M_ja, entrenado desde cero sobre 20.000 millones de tokens en una única GPU de consumo (RTX 4060 Ti de 8 GB), al que se añaden 1.000 millones de tokens de preentrenamiento continuado (mid-training con schedule WSD) y una fase de SFT con respuestas nativas japonesas concisas. El resultado es un modelo pequeño, ligero y totalmente compatible con `LlamaForCausalLM` de Hugging Face, pensado para ejecutarse en hardware modesto.

La relevancia de este modelo reside en su filosofía de entrenamiento: demuestra que es posible completar un pipeline completo (preentrenamiento, mid-training y SFT) en una sola GPU de consumo, con un vocabulario SentencePiece de 28.000 tokens y una arquitectura Llama con GQA (12 cabezas de atención y 4 de KV). Está orientado a diálogos breves y naturales en japonés, así como a operaciones aritméticas y lógicas básicas de una sola frase.

El modelo se publica bajo licencia Apache 2.0, sin datos con restricción no comercial, y soporta japonés e inglés. Su ventana de contexto es limitada (1.024 tokens), lo que lo posiciona como una opción para asistentes conversacionales ligeros, prototipado e investigación en entornos con recursos restringidos, más que para tareas de razonamiento extenso o generación de código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, Pre-Norm, SwiGLU, RoPE) |
| Parametros totales | 746.694.144 (≈747M) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de transformers/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estilo Llama con 24 capas, dimensión oculta de 1.536, dimensión FFN de 4.608 con activación SwiGLU, normalización RMSNorm (eps=1e-6) en configuración Pre-Norm y atención con Grouped-Query Attention en ratio 3:1 (12 cabezas de atención, 4 de KV). El vocabulario es de 28.000 tokens vía SentencePiece, con embeddings no atados (tied embeddings = False). La longitud máxima de secuencia es de 1.024 tokens con RoPE (theta=10000.0).

El entrenamiento se divide en tres fases. El preentrenamiento cubre 20.000 millones de tokens (305.176 pasos, batch efectivo 64, seq_len 1.024) con una mezcla de FineWeb-2 Edu japonés (55%), Wikipedia japonesa (25%), código Python permisivo de CodeParrot (15%) y Aozora Bunko (5%), alcanzando una valid loss fija de 2,5531 (PPL 12,85). El mid-training añade 1.000 millones de tokens con schedule WSD (stable_ratio=0,70, peak_lr=8e-5, 15.259 pasos) sobre una mezcla de replay de preentrenamiento (40%), Wikipedia (20%), datos SFT/Q&A (16%), Magpie Ultra y aritmética/lógica con pasos (20%) y diálogo multiturno limpio (4%). Finalmente, el SFT se realiza sobre un subconjunto conciso de `llm-jp/magpie-sft-v1.0` (respuestas de 20 a 160 caracteres, 4.838 ejemplos), 1.800 problemas aritméticos y lógicos de una frase y saludos básicos en japonés, durante 2 épocas (420 pasos, batch efectivo 32, lr=2e-5, schedule coseno). Todo el pipeline se ejecutó en una RTX 4060 Ti de 8 GB con BF16, FastSRAdafactor y master residual FP32 offloaded a CPU.

## Capacidades

- Generación de texto conversacional en japonés con respuestas breves y naturales (20 a 160 caracteres), evitando el tono de traducción y las rupturas a mitad de frase típicas en modelos de escala 750M.
- Aritmética básica de una frase: sumas, comparación de decimales y operaciones sencillas (por ejemplo, comparar 9,9 y 9,11).
- Razonamiento lógico elemental con pasos explícitos, reforzado durante el mid-training.
- Diálogo multiturno básico mediante `apply_chat_template` y el formato de prompt `ユーザー: {user}\nアシスタント: {assistant}</s>`.
- Comprensión y generación limitada en inglés, aunque el foco principal es el japonés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional ligero en japonés: el modelo gestiona saludos, small talk y respuestas breves de forma natural, adecuado para chatbots de atención básica o prototipos donde el coste de inferencia debe ser mínimo.
- Despliegue en hardware de consumo: al ocupar aproximadamente 1,5 GB en BF16, puede ejecutarse en GPUs de 4 a 8 GB o incluso en CPU/MPS, lo que lo hace idóneo para demos locales y entornos embebidos.
- Prácticas educativas de aritmética: resuelve sumas y comparaciones de decimales de una frase, útil como tutor elemental o generador de ejercicios con respuesta.
- Generación de respuestas cortas para formularios o FAQ: su SFT con respuestas concisas lo hace apropiado para completar campos de texto breve en japonés.
- Investigación en entrenamiento de bajo presupuesto: sirve como referencia reproducible de un pipeline completo (preentrenamiento, mid-training y SFT) ejecutado en una sola RTX 4060 Ti.
- Filtrado o etiquetado conversacional ligero: puede clasificar o reformular mensajes cortos en japonés dentro de pipelines de preprocesamiento, gracias a su baja latencia y reducido consumo de memoria.
- Base para fine-tuning específico de dominio: al ser Apache 2.0 y compatible con `LlamaForCausalLM`, es un punto de partida económico para adaptar a un nicho concreto con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: valid loss fija de 2,5531 y perplejidad de 12,85 en el preentrenamiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16 (tamaño del repo); en FP16 similar; en cuantización de 8 bits alrededor de 0,8 GB y en 4 bits alrededor de 0,4 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más; el propio autor entrenó el modelo en una RTX 4060 Ti de 8 GB. Funciona en GPUs de gama de entrada y en Apple Silicon vía MPS.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4060 Ti, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Dense_750M_ja_instruct | 747M | 1.024 | ja, en | Apache 2.0 | Entrenado desde cero en una GPU de consumo; SFT conciso en japonés |
| rsu/Dense_750M_ja (modelo base) | 747M | 1.024 | ja, en | Apache 2.0 | Mismo modelo sin SFT; solo preentrenamiento y mid-training |
| Modelos japoneses de escala similar (por ejemplo, variantes de ~1B de llm-jp) | ~1B | variable | ja | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas de rendimiento con benchmarks frente a alternativas en la información disponible.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1.024 tokens): no apta para documentos largos, conversaciones extensas ni recuperación de contexto amplio.
- Escala de 750M: propensa a alucinaciones y a errores en razonamiento complejo, matemáticas de varios pasos o conocimiento factual detallado.
- Capacidad multilingüe reducida: el foco es el japonés; el inglés es secundario y puede degradarse.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- El SFT se limita a respuestas concisas (20 a 160 caracteres); puede no satisfacer peticiones que requieran explicaciones largas o estructuradas.
- Sesgos conocidos: no documentados por el autor; al entrenarse con FineWeb-2, Wikipedia, código y Aozora Bunko, puede heredar sesgos de estas fuentes.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento incluyen `tokyotech-llm/swallow-magpie-ultra-v0.1` bajo Llama 3.1 Community License, lo que conviene revisar para usos derivados.
- No recomendado para producción crítica sin evaluación adicional: no hay benchmarks publicados ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsu/Dense_750M_ja_instruct
- Modelo base: https://huggingface.co/rsu/Dense_750M_ja
- Dataset de preentrenamiento: https://huggingface.co/datasets/rsu/japanese-pretrain-20b
- Dataset FineWeb-2 Edu japonés: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset CodeParrot Clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset Magpie SFT v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset Wikipedia QA JA 100k: https://huggingface.co/datasets/alfredplpl/wikipedia-qa-ja-100k
- Dataset Swallow Magpie Ultra v0.1: https://huggingface.co/datasets/tokyotech-llm/swallow-magpie-ultra-v0.1
- Dataset OASST1 Chat 44k JA: https://huggingface.co/datasets/kunishou/oasst1-chat-44k-ja
