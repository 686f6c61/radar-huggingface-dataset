# TreeLoys/MicroLLM-336M-ru-en-instruct

## Resumen

MicroLLM-336M-ru-en-instruct es un modelo de lenguaje bilingüe (ruso e inglés) de 336.865.280 parámetros, desarrollado por TreeLoys y entrenado desde cero en una única GPU de consumo (NVIDIA GeForce RTX 5070, 12 GB). Es la versión con ajuste por instrucciones del modelo base MicroLLM-336M-ru-en, al que se añadió una ronda de instruction tuning de 0,20B tokens sobre los 2,58B tokens de preentrenamiento.

El modelo emplea una arquitectura Transformer decoder-only de estilo Llama, con 20 capas, tamaño oculto de 1280, atención con RoPE y GQA (20 cabezas de consulta de 64 dimensiones y 4 cabezas de clave/valor), FFN SwiGLU y normalización RMSNorm. La longitud de contexto es de 1024 tokens y el vocabulario de 32.735 tokens BPE a nivel de byte. El entrenamiento completo consumió aproximadamente 46 horas de GPU.

Su relevancia es como artefacto de investigación y línea base para experimentos con modelos pequeños: demuestra que es posible entrenar desde cero un modelo bilingüe competente en gramática y formato de asistente con recursos muy limitados. El propio autor lo describe como un baseline, no como un asistente utilizable en producción, ya que carece de conocimiento factual fiable y de capacidad aritmética.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 336.865.280 (294,9M sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | mixed-data-research-only (etiqueta `other`) |
| Formato de pesos | safetensors (nativo `LlamaForCausalLM`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de estilo Llama con 20 capas, dimensión oculta de 1280, atención causal con RoPE (theta 10.000) y GQA con 20 cabezas de consulta de 64 dimensiones y 4 cabezas de clave/valor. La FFN usa SwiGLU con dimensión intermedia de 2816, la normalización es RMSNorm (eps 1e-6) en configuración pre-norm sin QK-norm, y los embeddings de entrada y salida están atados. El vocabulario es de 32.735 tokens BPE a nivel de byte, heredado sin cambios del modelo de 64M de la serie.

El preentrenamiento consumió 2,58B tokens con una mezcla que incluye Wikipedia en ruso (19,0 %), web rusa de fineweb-2 (19,0 %), web educativa inglesa de fineweb-edu (15,2 %), libros de texto sintéticos de cosmopedia (13,3 %), diccionario enciclopédico ruso km2013 (4,8 %), código Python de starcoderdata (9,6 %), código de github-code-clean (3,8 %), Saiga como texto plano (3,8 %), posts de 4chanpol (3,8 %), smoltalk (2,9 %) y conjuntos de instrucciones rusas (aproximadamente 5,8 %). El ajuste por instrucciones añadió 0,20B tokens con pérdida calculada solo sobre los tokens del asistente, con un 27 % de tokens en ruso, en una única ronda. El modelo base ya respondía en formato de chat porque aproximadamente una décima parte de los datos de preentrenamiento eran diálogos.

## Capacidades

- Generación de texto en ruso e inglés con gramática correcta y formato de asistente.
- Escritura de funciones cortas y correctas en Python.
- Respuesta a preguntas simples de forma correcta en ocasiones.
- Conversación multi-turno mediante plantilla de chat con etiquetas `<|im_start|>` y `<|im_end|>`; el prompt de sistema es opcional.
- Mantenimiento de límites de longitud declarados en algunas respuestas (de forma intermitente).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Línea base para experimentos de entrenamiento de modelos pequeños: sirve como referencia reproducible para comparar arquitecturas, mezclas de datos y estrategias de ajuste en modelos de ~300M de parámetros entrenados desde cero.
- Investigación sobre bilingüismo ruso-inglés en modelos compactos: permite estudiar cómo se distribuye la capacidad entre dos idiomas con un presupuesto de cómputo de 46 horas de GPU.
- Evaluación de mezclas de datos de instruction tuning: el modelo permite medir el efecto de una ronda de 0,20B tokens sobre un modelo base ya entrenado, con métricas comparables (bits/byte y nats/token) frente a los modelos de 64M y 128M de la misma serie.
- Generación de código Python a pequeña escala: puede producir funciones cortas y correctas, útil como caso de estudio de capacidades de código en modelos de 336M.
- Docencia y divulgación: ejemplo práctico de pipeline completo de preentrenamiento y ajuste por instrucciones con PyTorch puro, sin frameworks distribuidos, ejecutable en una GPU de consumo.
- Prototipado de plantillas de chat y pipelines de inferencia: permite validar integraciones con transformers y text-generation-inference antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Métrica | Base | Este modelo (instruct) | 128M instruct | 64M instruct |
|---|---|---|---|---|
| Web en inglés (bits/byte) | 1,048 | 1,057 | 1,124 | 1,210 |
| Web en ruso (bits/byte) | 0,609 | 0,617 | 0,661 | 0,749 |
| Respuestas de chat en inglés (nats/token) | 2,77 | 2,66 | 2,79 | 2,93 |
| GSM8K zero-shot | 2,4 % | 2,4 % | 2,0 % | 1,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (336,9M parámetros × 2 bytes) más overhead de activaciones y KV-cache; alrededor de 0,35 GB en cuantización de 8 bits y 0,2 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; el modelo se entrenó en una RTX 5070 de 12 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- Opciones de despliegue: transformers (nativo, sin `trust_remote_code`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible. El autor recomienda muestreo con temperatura 0,2–0,3 y top_k 40, ya que la decodificación greedy repite frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento GSM8K |
|---|---|---|---|---|---|
| MicroLLM-336M-ru-en-instruct | 336,9M | 1024 | ru, en | mixed-data-research-only | 2,4 % |
| MicroLLM-128M-ru-en-instruct | ~128M | 1024 | ru, en | mixed-data-research-only | 2,0 % |
| MicroLLM-64M-ru-en-instruct | ~64M | 1024 | ru, en | mixed-data-research-only | 1,5 % |
| MicroLLM-336M-ru-en (base) | 336,9M | 1024 | ru, en | mixed-data-research-only | 2,4 % |

La comparativa se limita a los modelos de la misma serie publicados por el autor; no se dispone de datos de benchmarks frente a modelos externos de tamaño comparable.

## Limitaciones y advertencias

- Casi sin conocimiento factual fiable: el modelo no puede responder preguntas de cultura general con precisión.
- Incapacidad aritmética: GSM8K zero-shot de 2,4 %, prácticamente aleatorio.
- Ignora restricciones en respuestas de más de dos frases; el cumplimiento de límites de longitud es intermitente.
- La decodificación greedy produce repeticiones de frases; es necesario usar muestreo con temperatura 0,2–0,3.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos potenciales derivados de fuentes de datos como 4chanpol y de mezclas web sin filtrar.
- Riesgo de alucinación alto por la ausencia de conocimiento factual y el tamaño reducido.
- Licencia `mixed-data-research-only`: restringe el uso a investigación; no se autoriza uso comercial.
- El propio autor lo califica como artefacto de investigación y no como asistente utilizable en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TreeLoys/MicroLLM-336M-ru-en-instruct
- Modelo base: https://huggingface.co/TreeLoys/MicroLLM-336M-ru-en
- Paper relacionado (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
- Paper relacionado (arxiv:2402.03599): https://arxiv.org/abs/2402.03599
- Paper relacionado (arxiv:2203.15556): https://arxiv.org/abs/2203.15556
