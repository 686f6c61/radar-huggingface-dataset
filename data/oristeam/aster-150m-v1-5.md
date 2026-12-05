# OrisTeam/Aster-150M-v1.5

## Resumen

Aster-150M-v1.5 es un modelo de lenguaje causal decoder-only de 147 millones de parámetros, desarrollado por OrisTeam y entrenado desde inicialización aleatoria como parte de la familia Aster. Se trata de un modelo base (no ajustado por instrucciones) pensado como fundamento para preentrenamiento continuado, adaptación de dominio y fine-tuning, no como asistente conversacional. Su relevancia radica en que demuestra hasta dónde se puede llevar un modelo pequeño aplicando una receta de entrenamiento madurada en modelos anteriores en polaco, ahora trasladada al inglés, con un coste de cómputo de aproximadamente 105 dólares en 8 RTX 4090 durante 22,9 horas.

La arquitectura es un Transformer denso de 20 capas con tamaño oculto 768, atención de consulta agrupada (GQA) con 12 cabezas de consulta y 2 de clave-valor, FFN SwiGLU con tamaño intermedio 1.792, normalización RMSNorm y codificación posicional RoPE con theta 100.000. El vocabulario es de 32.768 tokens con un BPE byte-level propio. El contexto de entrenamiento es de 2.048 tokens, aunque la configuración admite 4.096 posiciones.

El modelo se entrenó con 50.000 millones de tokens en inglés procedentes de FineWeb-Edu, DCLM-baseline, Cosmopedia v2, FineMath, Wikipedia e InfiWebMath, usando el optimizador Muon para las matrices bidimensionales y AdamW para los embeddings y pesos de normalización. La licencia es CC BY-SA 4.0, lo que impone obligaciones de compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 20 capas, hidden size 768, GQA (12 Q / 2 KV), SwiGLU, RoPE, RMSNorm |
| Parametros totales | 147.096.832 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; 4.096 posiciones configuradas (no validadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only denso con 20 capas y dimensión oculta 768. La atención usa GQA con 12 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 64, con una puerta sigmoide sobre la salida de atención (768 → 768) aplicada antes de la proyección de salida, y QK-Norm mediante RMSNorm sobre la dimensión de cabeza. El FFN es SwiGLU con tamaño intermedio 1.792. La normalización es pre-RMSNorm calculada en FP32, con RMSNorm final. No hay sesgos lineales. Los embeddings de entrada y salida están atados (32.768 × 768 = 25,2M parámetros), lo que deja 121,9M para los 20 bloques; bajo el límite de 150M se priorizó la profundidad (20 × 768) frente a embeddings desatados.

El entrenamiento usó predicción del siguiente token con documentos empaquetados en ventanas de 2.048 tokens separadas por el token de fin de texto. Se procesaron 50.000.297.984 tokens en 47.684 actualizaciones, con batch global de 1.048.576 tokens por actualización (8 GPUs × micro-batch 8 × 2.048 × 8 pasos de acumulación). El optimizador fue Muon para todas las matrices bidimensionales de los bloques (momento Nesterov 0,95, 5 pasos Newton-Schulz, lr 0,02) y AdamW para el embedding atado (lr 3e-3, wd 0,1) y los pesos de normalización (lr 3e-3, wd 0, β = (0,9; 0,95)). El schedule fue warmup-stable-decay por tokens: 0,5B de warmup, constante hasta 40B, y decaimiento 1−√ hasta cero en los últimos 10B (20%). Se usó clipping de norma global 1,0, pesos maestros y estado del optimizador en FP32, autocast BF16, DDP de PyTorch, SDPA con backend FlashAttention y torch.compile. El throughput fue de aproximadamente 615k tokens/s (mediana), MFU ≈ 0,59 y 14,4 GB de memoria pico por GPU.

Los datos son exclusivamente en inglés, de fuentes públicas fijadas a revisiones concretas: FineWeb-Edu deduplicado (28,3B tokens entrenados de 30,93B únicos), DCLM-baseline (8,6B de 10,37B), Cosmopedia v2 (4,7B de 6,22B), FineMath 3+ (4,0B de 6,24B), Wikipedia EN (3,4B de 5,15B) e InfiWebMath 4+ (1,0B de 1,41B), sumando 50,0B entrenados sobre 60,32B únicos. No se generó datos sintéticos, no se usaron datos de instrucción o chat y no se añadieron particiones de benchmark al entrenamiento.

## Capacidades

- Generación de texto en inglés con fluidez gramatical, como modelo base de continuación de texto.
- Razonamiento básico y matemáticas elementales, favorecido por la inclusión de FineMath e InfiWebMath en el corpus.
- Generación de código y texto técnico, derivado de la presencia de DCLM-baseline y FineWeb-Edu.
- Conocimiento factual limitado, procedente de Wikipedia EN y corpus web filtrados.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste por instrucciones).
- No soporta agentes ni razonamiento multi-paso orquestado (requiere fine-tuning).
- Capacidades multilingües: solo inglés; no se entrenó con otros idiomas.
- No dispone de modo thinking, visión ni audio.
- Punto de partida para preentrenamiento continuado y adaptación de dominio.

## Casos de uso

- Preentrenamiento continuado en dominio específico: al ser un modelo base de 147M, se puede continuar el preentrenamiento con corpus propios (legal, médico, técnico) partiendo de pesos ya entrenados con 50B tokens, reduciendo el coste frente a entrenar desde cero.
- Fine-tuning para clasificación y etiquetado de texto: con 147M parámetros cabe en GPUs de consumo y permite ajustar tareas como análisis de sentimiento, detección de tópicos o extracción de entidades sobre texto en inglés.
- Generación de texto asistida en entornos con recursos limitados: el modelo puede ejecutarse en una sola GPU consumer o en CPU con cuantización, adecuado para prototipos de autocompletado o generación de borradores.
- Investigación en dinámica de entrenamiento de modelos pequeños: la model card documenta con detalle el schedule, el optimizador Muon, la mezcla de datos y el coste, lo que lo convierte en una referencia reproducible para estudiar recetas de entrenamiento a escala reducida.
- Base para experimentos de destilación: puede servir como alumno o profesor auxiliar en pipelines de destilación de conocimiento desde modelos mayores hacia modelos pequeños.
- Evaluación comparativa de recetas: al estar entrenado en una sola ejecución sin reinicios y con datos públicos fijados por revisión, es útil como línea base controlada en estudios de ablación de arquitectura, tokenizer o mezcla de datos.
- Generación de texto en aplicaciones educativas o de divulgación en inglés, siempre con revisión humana dado el riesgo de alucinación.

## Benchmarks y rendimiento

La model card menciona una puntuación de "Open SLM Intelligence Index: 21,51 (#22 de 253 modelos <150M?)", pero no se proporcionan resultados detallados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Open SLM Intelligence Index | 21,51 | Posición #22 de 253 modelos <150M (según el autor) |
| MMLU | no disponible | no publicado en la información disponible |
| HumanEval | no disponible | no publicado en la información disponible |
| GSM8K | no disponible | no publicado en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,3 GB para los pesos (147M × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en FP32: aproximadamente 0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en iGPU y CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también en Raspberry Pi y dispositivos embebidos con cuantización.
- Opciones de despliegue: transformers (biblioteca nativa), llama.cpp si se convierte a GGUF, Ollama, vLLM y TGI (aunque para 147M el overhead de estos servidores puede ser desproporcionado).
- Latencia y throughput: no se han publicado mediciones de inferencia; el throughput de entrenamiento fue de ~615k tokens/s en 8 RTX 4090, no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Aster-150M-v1.5 | 147M | 2.048 (4.096 config.) | CC BY-SA 4.0 | inglés | Modelo base, entrenado con 50B tokens, optimizador Muon |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | inglés | Modelo base de HuggingFace, comparable en tamaño y propósito |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | inglés | Modelo base de EleutherAI, referencia en investigación de escalado |
| MobileLLM-125M | 125M | 2.048 | CC BY-NC 4.0 | inglés | Optimizado para dispositivos móviles, licencia no comercial |

La comparación detallada de rendimiento en benchmarks no está disponible en la información proporcionada. Aster-150M-v1.5 se distingue por el uso del optimizador Muon y por una documentación de entrenamiento muy detallada, pero su licencia CC BY-SA 4.0 es más restrictiva que las licencias Apache 2.0 de SmolLM y Pythia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineación de seguridad; no debe usarse como asistente conversacional sin fine-tuning previo.
- Riesgo alto de alucinación: inventa hechos, números y nombres, y puede derivar o repetirse durante la generación.
- Contexto efectivo limitado a 2.048 tokens (prompt + salida); las 4.096 posiciones configuradas no están validadas como capacidad de contexto largo.
- Solo entrenado en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Sesgos conocidos: al entrenarse con corpus web (FineWeb-Edu, DCLM, Wikipedia), puede reproducir sesgos presentes en esos datos; no se documentan evaluaciones de sesgo.
- Licencia CC BY-SA 4.0: impone obligaciones de atribución y compartir-al-igual; el uso comercial es posible pero requiere liberar las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez adversarial.
- El nombre interno de entrenamiento fue Aster-150M-v2; los manifiestos de evaluación llevan ese nombre, lo que puede causar confusión al buscar artefactos.
- El repositorio incluye código personalizado (custom_code), lo que exige confiar en el código del autor para cargar el modelo con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/OrisTeam/Aster-150M-v1.5
- Dataset FineWeb-Edu / Cosmopedia v2: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset FineMath / InfiWebMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia EN: https://huggingface.co/datasets/wikimedia/wikipedia
