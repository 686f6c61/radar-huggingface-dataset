# Xylolabs/Ornith-1.5-9B-EXL3-5.0bpw

## Resumen

Ornith-1.5-9B-EXL3-5.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El objetivo es ofrecer una versión de aproximadamente 7,8 GB en disco que pueda ejecutarse con TabbyAPI y ExLlamaV3 sobre GPU de consumo de gama alta, manteniendo una divergencia KL media de 0,0136 y un 95,49 % de acuerdo top-1 frente a los pesos BF16 originales. Es relevante porque permite desplegar un modelo de ~9B de la familia qwen3_5 con capas de visión en hardware muy por debajo de los requisitos de los pesos sin cuantizar, con pérdida de precisión medida y documentada.

La arquitectura subyacente es la del modelo base (familia qwen3_5, transformer con soporte multimodal según las capas de visión que la model card menciona). Esta ficha recoge únicamente los datos disponibles en la información proporcionada; los detalles de entrenamiento, idiomas, contexto y benchmarks del modelo base no están incluidos en la model card de la cuantización y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, modelo base ornith-ai/Ornith-1.5-9B); incluye capas de visión según la model card |
| Parametros totales | 3.912.945.024 en los pesos cuantizados (metadatos del Hub); ~9B nominales según el nombre del modelo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 5,0 bits por peso (5-bit); las capas de visión elegibles usan 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT (con términos base Apache-2.0, ver LICENSE.base) |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento en formato EXL3 para ExLlamaV3, generada a partir del checkpoint `489cb97981` de ornith-ai/Ornith-1.5-9B. La cuantización aplica 5,0 bits por peso de forma global y eleva a 6 bpw las capas de visión que el pipeline considera elegibles, de modo que la parte multimodal conserve mayor fidelidad que el resto de la red. El modelo base pertenece a la familia qwen3_5 y está etiquetado como `text-generation` con etiqueta `conversational`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni el uso de RLHF/DPO. La model card solo documenta el procedimiento de cuantización y la evaluación de precisión frente a BF16.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades multimodal de visión: la model card indica que las capas de visión del modelo base se cuantizan a 6 bpw, lo que confirma que el modelo base incluye componente visual. El alcance exacto (entrada de imagen, OCR, grounding) no está detallado.
- Razonamiento, código, matemáticas y tool calling: no disponibles como datos explícitos en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Soporte multilingüe: no disponible.
- Modo de pensamiento o etiquetas think: no documentado en la model card.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint ocupa 7,826 GB y está pensado para cargarse en TabbyAPI con ExLlamaV3, lo que permite servir el modelo en una RTX 4090 o similar sin recurrir a los pesos BF16.
- Sustitución de BF16 en producción con pérdida controlada: el 95,49 % de acuerdo top-1 y una KL media de 0,0136 permiten usar esta cuantización cuando el presupuesto de VRAM impide cargar el modelo original.
- Servicio de chat conversacional vía API: el modelo se expone como servidor con `./start.sh --model-name Ornith-1.5-9B-EXL3-5.0bpw`, encajando en backends compatibles con la API de OpenAI sobre TabbyAPI.
- Pipelines de evaluación y regresión de cuantizaciones: los ficheros BENCHMARKS.md y accuracy-by-size.csv incluidos permiten comparar esta variante de 5,0 bpw con otras cuantizaciones del mismo modelo base.
- Prototipado multimodal con capas de visión a 6 bpw: útil si se necesita la componente visual del modelo base en un presupuesto de memoria reducido.
- Investigación de técnicas de cuantización: caso de referencia para medir KL y acuerdo top-1 de EXL3 frente a BF16 en la arquitectura qwen3_5.

## Benchmarks y rendimiento

Evaluación de cuantización de ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 reservadas (held-out), medidas como divergencia KL y acuerdo top-1 frente a BF16:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Acuerdo top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5,0 bpw | `model.safetensors` | 7,826136 GB | 0,012501124 | 0,016866485 | 0,011318624 | 0,013562078 | 95,4932 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 7,826 GB, por lo que la carga de pesos en GPU requiere en torno a 8 GB de VRAM; a ello hay que añadir la caché KV y el overhead de activaciones, cuyo tamaño depende de la longitud de contexto (no disponible) y del runtime de ExLlamaV3.
- GPU recomendadas: NVIDIA H200 es la plataforma empleada por el autor para la evaluación de precisión. Para inferencia, cualquier GPU NVIDIA compatible con ExLlamaV3 con suficiente memoria sirve; el autor no publica lista de GPU soportadas.
- GPU de consumo: sí cabe en GPU de consumo de gama alta con 12-16 GB de VRAM (por ejemplo, RTX 4090 o RTX 4080) siempre que la longitud de contexto no exija una caché KV grande. No hay confirmación explícita del autor para modelos concretos.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 es la vía documentada (`hf download ... --local-dir models/...` y arranque con `./start.sh`). No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, dado el formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-EXL3-5.0bpw | 3.912.945.024 (cuantizados, ~9B nominales) | no disponible | EXL3 / safetensors | MIT con términos base Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| ornith-ai/Ornith-1.5-9B (base, BF16) | ~9B nominales | no disponible | safetensors | no disponible en la información proporcionada | Hugging Face (commit `489cb97981`) |
| Otras cuantizaciones del modelo base (por ejemplo, otros bpw de EXL3) | similar | no disponible | EXL3 / safetensors | según el publicador | no disponible |

No hay información en la fuente que permita comparar rendimiento de tarea frente a otros modelos de la misma categoría; la única comparación cuantitativa disponible es frente a los pesos BF16 del propio modelo base.

## Limitaciones y advertencias

- Pérdida de precisión medida: KL media de 0,0136 y acuerdo top-1 del 95,49 % respecto a BF16; un ~4,5 % de discrepancias en top-1 puede ser apreciable en tareas sensibles a tokens exactos (código, cifras, instrucciones estrictas).
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de idioma; hay que heredar las del modelo base, que no están descritas en la fuente.
- Longitud de contexto no disponible: no se puede dimensionar la caché KV ni el coste por secuencia sin consultar la ficha del modelo base.
- Licencia: MIT junto con términos base Apache-2.0 (LICENSE.base, LICENSE, NOTICE); conviene revisar NOTICE antes de uso comercial.
- Compatibilidad de runtime restringida al ecosistema ExLlamaV3 / TabbyAPI; no se documenta soporte en otros motores de inferencia.
- Repositorio recién creado (0 descargas, 0 likes): ausencia de validación comunitaria.
- No hay confirmación explícita de que el modelo cuantizado haya sido evaluado en tareas de visión, pese a cuantizar las capas visuales a 6 bpw.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de evaluación citados en la model card: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face del modelo)
