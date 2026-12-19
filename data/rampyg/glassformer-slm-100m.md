# rampyg/GlassFormer-SLM-100M

## Resumen

GlassFormer-SLM-100M es un modelo de lenguaje causal de 100,68 millones de parámetros entrenado íntegramente desde cero por el autor independiente rampyg (GlassFormer Lab). Se trata de un modelo de tipo transformer denso con 12 bloques, dimensión 768, atención con GQA (12 cabezas de query y 4 de clave/valor, ratio 3:1), RoPE, RMSNorm con upcast a FP32 y FFN SwiGLU. Su rasgo diferencial es una máscara causal de control de flujo de información (IFC, Information-Flow Control) integrada en la atención, que impide que los tokens marcados como confiables atiendan a tokens marcados como no confiables.

El modelo se entrenó sobre 2.000 millones de tokens (aproximadamente 1× Chinchilla) del corpus FineWeb-Edu (`sample-10BT`) con un pequeño añadido sintético de semilla Hinglish, usando un tokenizador Byte-BPE propio de 32.768 tokens implementado en Rust. La longitud de contexto nativa es de 1.024 tokens. Se publica como baseline de investigación con licencia MIT, junto con el código de arquitectura, el tokenizador y los informes de entrenamiento y evaluación.

Su relevancia radica en que demuestra, con un presupuesto de entrenamiento muy reducido, que es posible incorporar mecanismos de control de flujo de información en la atención causal con fuga nula verificada (0.000e+00 en la auditoría de fuga al permutar tokens no confiables), lo que lo convierte en una referencia útil para investigación en seguridad y aislamiento de contexto en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con RoPE, RMSNorm, SwiGLU y GQA 3:1; máscara causal IFC nativa |
| Parametros totales | 100.682.496 (100,68 M), con embeddings atados (weight tying) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (`max_seq_len = 1,024`) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`glassformer_100m.pt`); repo de 0,4 GB |
| Vocabulario | 32.768 tokens, Byte-BPE propio (`tokenizer_32k.json`) |
| Capas / dimension | 12 bloques / 768 |
| Cabezas de atencion | 12 query heads (`head_dim = 64`), 4 KV heads |
| FFN | SwiGLU, `hidden = 2.048` (multiplicador 2,667×) |
| Posicionamiento | RoPE, `theta = 10.000` |
| Normalizacion | RMSNorm con upcast a FP32 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 12 bloques y dimensión 768, con embeddings de entrada y salida atados, atención multi-cabeza con query grouping (GQA 3:1: 12 cabezas de query y 4 de clave/valor con `head_dim = 64`), codificación posicional rotatoria RoPE con `theta = 10.000`, normalización RMSNorm con upcast a FP32 y capa feed-forward SwiGLU con dimensión oculta de 2.048. La innovación principal es la máscara causal IFC nativa: una máscara de confianza binaria (`trust[q] == 1` no puede atender a `trust[k] == 0`) aplicada directamente en la atención, que permite aislar tramos de contexto no confiables. La auditoría de fuga causual reportada es de 0.000e+00 (desplazamiento exactamente nulo al permutar tokens no confiables).

El entrenamiento se realizó desde cero sobre 1.998.848.000 tokens (aproximadamente 2,00 B, equivalente a 1× Chinchilla), en 30.500 pasos de 65.536 tokens por paso, con datos en streaming de `HuggingFaceFW/fineweb-edu` (`sample-10BT`) más una pequeña mezcla sintética de semilla Hinglish. El hardware fue una única GPU: NVIDIA L4 de 24 GB en Colab Pro, retomado en una A100 de 40 GB, en `bfloat16`, con un pico de aproximadamente 81.917 tokens/s. La perplejidad de validación en FineWeb-Edu retenido es de 22,7 (`val_loss = 3.1224`, partiendo de 36.465,6 en el paso 0). No se reporta RLHF ni DPO: es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generación de texto causal en inglés, en modo base (continuación de secuencia).
- Modelado de lenguaje autoregresivo con contexto de hasta 1.024 tokens.
- Aislamiento de información mediante la máscara IFC: permite marcar tokens como confiables o no confiables y bloquear la atención de los primeros hacia los segundos.
- Capacidad de investigación en control de flujo de información y seguridad de contexto (auditoría de fuga verificada).
- No dispone de modo de razonamiento explícito (etiquetas think) ni de capacidades de visión o audio.
- No soporta tool calling ni function calling de forma nativa.
- No está ajustado para agentes ni para razonamiento multi-paso; es un modelo base.
- Capacidad multilingüe limitada al inglés (con presencia residual de Hinglish por la mezcla sintética de entrenamiento).

## Casos de uso

- Investigación en seguridad de contexto: usar la máscara IFC para aislar tramos de texto no confiables (por ejemplo, contenido recuperado de terceros) y verificar que no influyen en la generación de los tokens confiables, gracias a la auditoría de fuga nula reportada.
- Baseline académico para experimentos de escalado: con 100,68 M de parámetros y 2,0 B de tokens, sirve como punto de referencia reproducible (1× Chinchilla) para comparar arquitecturas o técnicas de enmascaramiento en modelos pequeños.
- Evaluación de tokenizadores Byte-BPE: el tokenizador propio de 32.768 tokens en Rust permite estudiar el efecto del vocabulario y la tokenización en modelos de 100 M.
- Prototipado de modelos de lenguaje en entornos con recursos limitados: cabe en una GPU de consumo y permite iterar rápidamente en pipelines de generación de texto en inglés con contexto corto (1.024 tokens).
- Docencia y formación: su código de arquitectura (`model.py`), el resumen de entrenamiento y el informe de evaluación publicados facilitan reproducir el entrenamiento completo desde cero en una sola GPU.
- Estudio de contaminación de contexto en RAG: simular documentos recuperados marcados como no confiables y medir el impacto en la generación de respuestas confiables gracias al control de flujo de información.
- Análisis de fugas posicionales: el propio autor documenta la fuga por longitud de RoPE estándar, lo que convierte al modelo en un caso de estudio para investigar codificaciones posicionales independientes (`model_trusted_pos.py`).

## Benchmarks y rendimiento

| Modelo | Tokens de entrenamiento | HellaSwag | ARC-Easy | PIQA |
|---|---|---|---|---|
| GlassFormer-SLM-100M (este checkpoint) | 2,0 B | 28,2 % | 42,9 % | 61,7 % |
| GPT-2 124M | no publicado | 29,6 % | 38,3 % | 63,3 % |
| Pythia-160M | 300 B | 28,1 % | 35,2 % | 58,2 % |
| SmolLM2-135M | 2,0 T | 41,8 % | 58,8 % | 67,7 % |

Todos los modelos se evaluaron con el mismo arnés (`eval_slm.py`) y conjuntos de test completos. El autor advierte que el `eval_report.json` incluido del notebook de Colab evaluó solo los primeros 500 ítems (36,2 / 43,4 / 63,0), lo que inflaba HellaSwag; las cifras de conjunto completo (28,2 / 42,9 / 61,7) son las autoritativas. Con 2,0 B de tokens, el modelo queda a la par de GPT-2 124M, por delante de Pythia-160M (entrenado con 300 B de tokens) y muy por detrás de SmolLM2-135M (1.000× más tokens de entrenamiento). Perplejidad de validación en FineWeb-Edu retenido: 22,7 (`val_loss = 3.1224`).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB de pesos (100,68 M de parámetros × 4 bytes), más overhead de activaciones y contexto; holgado por debajo de 1 GB.
- VRAM estimada en `bfloat16`/FP16: aproximadamente 0,2 GB de pesos, más activaciones; cabe en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entrenó en NVIDIA L4 de 24 GB (Colab Pro) y A100 de 40 GB, pero la inferencia es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con amplio margen; también es viable en CPU para inferencia con baja concurrencia.
- Opciones de despliegue: el checkpoint se distribuye como `.pt` de PyTorch con código propio (`model.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible. El uso previsto es mediante PyTorch y la librería `tokenizers`.
- Latencia y throughput: el autor reporta un pico de entrenamiento de aproximadamente 81.917 tokens/s en A100 40 GB en `bfloat16`; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | HellaSwag | ARC-Easy | PIQA |
|---|---|---|---|---|---|---|---|
| GlassFormer-SLM-100M | 100,68 M | 1.024 | 2,0 B | MIT | 28,2 % | 42,9 % | 61,7 % |
| GPT-2 124M | 124 M | 1.024 | no publicado | MIT | 29,6 % | 38,3 % | 63,3 % |
| Pythia-160M | 160 M | 2.048 | 300 B | Apache 2.0 | 28,1 % | 35,2 % | 58,2 % |
| SmolLM2-135M | 135 M | 2.048 | 2,0 T | Apache 2.0 | 41,8 % | 58,8 % | 67,7 % |

GlassFormer-SLM-100M se sitúa en el rango de GPT-2 124M y Pythia-160M en tareas de sentido común, con un presupuesto de entrenamiento muy inferior al de Pythia (2,0 B frente a 300 B de tokens) y sin las 2,0 T de SmolLM2-135M. Su ventaja diferencial no es el rendimiento en benchmarks, sino la máscara IFC nativa con fuga verificada y la publicación completa del pipeline de entrenamiento. La longitud de contexto (1.024) es inferior a la de Pythia y SmolLM2 (2.048).

## Limitaciones y advertencias

- Es un modelo base de 100 M de parámetros, no ajustado por instrucciones ni alineado para chat; no debe usarse como asistente conversacional.
- Fuga de longitud con RoPE estándar: aunque la máscara IFC bloquea la atención de tokens confiables hacia no confiables, la longitud del tramo no confiable desplaza las posiciones de los tokens confiables y altera sus salidas (documentado en `model_trusted_pos.py` y en la nota negativa del Test 3).
- Hallazgo negativo del autor: construir la máscara de confianza desde el paso 0 no aportó ventaja medible frente a añadirla a posteriori en el ablation de 46 M de parámetros (aproximadamente 0,05 nats en tokens confiables tras un tramo no confiable en ambos casos).
- Riesgo de alucinación propio de un modelo de 100 M entrenado con 2,0 B de tokens; su calidad de generación es limitada y comparable a GPT-2 pequeño.
- Contexto máximo de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Soporte de idiomas limitado al inglés; la mezcla Hinglish es residual y no garantiza calidad multilingüe.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no hay restricciones adicionales documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigación sin comunidad establecida ni soporte.
- El `eval_report.json` incluido del notebook de Colab evaluó solo 500 ítems e inflaba HellaSwag; deben usarse las cifras de conjunto completo.
- No se documentan métodos de cuantización ni formatos GGUF, por lo que el despliegue en herramientas de inferencia estándar requeriría conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/rampyg/GlassFormer-SLM-100M
- Repositorio GlassFormer Lab: https://github.com/rampyg/glassformer-lab
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
