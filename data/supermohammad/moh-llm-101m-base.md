# superMohammad/Moh-llm-101m-base

## Resumen

Moh-llm-101m-base es un modelo de lenguaje de 100,7 millones de parámetros entrenado desde cero para árabe e inglés por Mohammad Almalke (superMohammad), un autor individual que lo desarrolló como proyecto de clase. Emplea una arquitectura tipo Qwen3 (transformer decoder-only con RoPE y atención GQA) implementada y entrenada con MaxText sobre JAX, con un vocabulario propio byte-level BPE de 16.384 tokens y una ventana de contexto de 2.048 tokens.

El modelo se ha preentrenado con 2.000 millones de tokens en una única RTX 3090 durante 8,72 horas, con una mezcla de datos del 50 % en árabe, 40 % en inglés y 10 % de matemáticas. Es un modelo base: continúa texto, no mantiene conversación. Para uso conversacional el autor publica variantes SFT y RL dentro de la misma familia.

Su relevancia es acotada pero clara: demuestra que es viable preentrenar un modelo bilingüe árabe-inglés completo con hardware de consumo y un stack JAX/MaxText, y ofrece un punto de partida ligero y de licencia Apache 2.0 para experimentación, fine-tuning y despliegue en entornos con recursos muy limitados. No compite en capacidad con modelos de escala media o grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Qwen3 (RoPE, GQA, embeddings de entrada y salida separados) |
| Parametros totales | 100.684.032 (100,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | El repo base publica safetensors en precisión original; la familia incluye variantes W4A16 y W8A16 con AutoRound y ONNX fp32/q8 (en los modelos RL) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); ONNX disponible solo en la variante RL de la familia |

Detalles arquitectónicos adicionales: 12 capas, dimensión oculta 768, MLP de 2.048, 12 cabezas de consulta y 4 de clave-valor con dimensión de cabeza 64, vocabulario de 16.384 tokens.

## Arquitectura y entrenamiento

El modelo sigue el layout de Qwen3: transformer decoder-only con normalización y atención agrupada (GQA) de 12 cabezas de consulta frente a 4 de clave-valor, codificación posicional rotatoria (RoPE) y matrices de embedding de entrada y salida no compartidas. El vocabulario es un BPE byte-level propio de 16.384 tokens, construido para cubrir árabe e inglés. El entrenamiento se realizó íntegramente con MaxText sobre JAX, no con PyTorch.

El preentrenamiento consumió 2.000 millones de tokens en 30.517 pasos de 65.536 tokens, con optimizador AdamW y decaimiento de learning rate coseno, sobre una sola RTX 3090 durante 8,72 horas a 64.407 tokens/s. La mezcla de datos fue 50 % árabe (AraMix, FineWeb2-HQ arb_Arab, Wikipedia ar), 40 % inglés (FineWeb-Edu, Cosmopedia, Wikipedia en) y 10 % matemáticas (FineMath-4plus). La pérdida final fue de 2,97. No se documenta RLHF, DPO ni ninguna etapa de alineación en este checkpoint base.

## Capacidades

- Generación y continuación de texto en árabe e inglés, con fluidez en fragmentos cortos.
- Modelado de lenguaje bilingüe con vocabulario compartido árabe-inglés.
- Cobertura parcial de contenido matemático básico por la inclusión de FineMath-4plus en el entrenamiento.
- Capacidad de servir como base para fine-tuning supervisado (el autor publica una variante SFT) y para RL con recompensa verificable (variante RL con GRPO).
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento extendido, etiquetas think, visión ni audio.
- No está entrenado para diálogo multi-turno; el uso conversacional corresponde a las variantes SFT y RL.

## Casos de uso

- Experimentación educativa y reproducción de pipelines: sirve para estudiar el ciclo completo de preentrenamiento con MaxText/JAX en una sola GPU, incluida la tokenización BPE propia y la mezcla de datos bilingüe.
- Fine-tuning específico de dominio en árabe: al ser un base de 100 M con licencia Apache 2.0, se puede ajustar con datasets pequeños (clasificación, extracción, resumen de titulares) en una GPU de consumo.
- Generación de texto corto en aplicaciones embebidas: su tamaño permite ejecutarlo en CPU o GPU de gama baja para autocompletado, plantillas o texto de relleno donde la precisión factual no es crítica.
- Base para modelos de chat ligeros: partiendo de este checkpoint se puede replicar la ruta SFT/RL del autor y obtener un asistente conversacional de bajo coste para demostraciones.
- Investigación en cuantización: la familia incluye variantes W4A16, W8A16 y ONNX, lo que permite comparar impacto de cuantización en un modelo pequeño con métricas reproducibles (bits per byte).
- Evaluación de modelos bilingües árabe-inglés: útil como línea base de referencia en experimentos académicos sobre eficiencia de tokenización y cobertura lingüística.
- Despliegue en navegador o edge: la variante ONNX q8 de la familia RL permite inferencia en cliente con Transformers.js para demos interactivas.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de evaluación disponible es bits per byte sobre 1.500 documentos retenidos por idioma (menor es mejor):

| Metrica | Valor |
|---|---|
| Bits per byte, arabe | 0,849 |
| Bits per byte, ingles | 1,147 |
| Perdida final de entrenamiento | 2,97 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,4 GB de pesos; en fp16/bf16 alrededor de 0,2 GB. El repo ocupa 0,4 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja concurrencia.
- GPU de entrenamiento documentada: 1× RTX 3090 (24 GB) para el preentrenamiento completo en 8,72 horas.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (el modelo está etiquetado como compatible con endpoints), ONNX Runtime y Transformers.js para la variante ONNX, y MaxText/JAX para entrenamiento.
- Throughput de entrenamiento medido: 64.407 tokens/s en una RTX 3090. No se documenta latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Moh-llm-101m-base | 100,7 M | 2.048 | ar, en | Apache 2.0 | Preentrenado desde cero con MaxText/JAX, 2B tokens |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe | Apache 2.0 | Layout de referencia, mucho mayor y con alineación |
| SmolLM2-135M | 135 M | 8.192 | en (principalmente) | Apache 2.0 | Base pequeña con más tokens de entrenamiento |
| GPT-2 small | 124 M | 1.024 | en | MIT | Referencia histórica de tamaño comparable |

La comparación es orientativa: no se dispone de benchmarks comunes entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Con 100 M de parámetros la capacidad factual y de razonamiento es muy limitada; el propio autor advierte que el modelo inventa hechos y no debe usarse para consejo ni información factual.
- No ha recibido ajuste de seguridad ni alineación; puede generar contenido inapropiado o sesgado.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en árabe e inglés; no hay soporte para otras lenguas.
- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene diálogo de forma fiable.
- Calidad limitada por el volumen de entrenamiento (2B tokens) y por un único ciclo en hardware de consumo; el rendimiento en árabe (0,849 bpb) es mejor que en inglés (1,147 bpb) pero ambos quedan lejos de modelos de mayor escala.
- Licencia Apache 2.0 para los pesos, pero los datasets de entrenamiento tienen licencias propias que deben revisarse (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By); esto puede afectar a la redistribución o al uso comercial de derivados.
- Proyecto de clase sin mantenimiento garantizado ni soporte; descargas y likes nulos en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-base
- Variante SFT: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- Variante RL: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Variante cuantizada W4A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Variante cuantizada W8A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Variante ONNX: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- MaxText (framework de entrenamiento): https://github.com/AI-Hypercomputer/maxtext
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
