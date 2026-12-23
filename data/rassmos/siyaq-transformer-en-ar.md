# rassmos/siyaq-transformer-en-ar

## Resumen

SIYAQ Transformer Base v2 (EN -> AR, From Scratch) es un modelo de traduccion automatica ingles-arabe desarrollado por el usuario rassmos. Se trata de una implementacion desde cero en PyTorch de la arquitectura Transformer original de Vaswani et al. (2017), con bloques residuales Pre-Norm (Xiong et al., 2020) y weight tying de la seccion 3.4, adaptada del repositorio `theg4br/siyaq` y entrenada en Google Colab Pro con una GPU NVIDIA L4 en `bfloat16`.

El modelo cuenta con 56.424.896 parametros, 6 capas de encoder y 6 de decoder, una dimension de modelo de 512, FFN de 2048 y 8 cabezas de atencion. Utiliza un tokenizador SentencePiece BPE compartido de 24.000 tokens para ambos idiomas, lo que reduce el tamano del vocabulario y permite compartir representaciones entre ingles y arabe.

Su relevancia radica en que es un ejemplo didactico de entrenamiento desde cero de un sistema de traduccion completo, con resultados medidos (BLEU 17,47 y chrF 45,35 en un conjunto held-out de 300 ejemplos) y una progresion documentada de tres ejecuciones que muestra el impacto de cambiar de Post-Norm a Pre-Norm y de ampliar los datos de entrenamiento. Es un modelo pequeno, de licencia no especificada y con cero descargas en el momento de la consulta, orientado a experimentacion e investigacion mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Pre-Norm, weight tying) |
| Parametros totales | 56.424.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`: `model_weights.pt` y `best_checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer original con 6 capas de encoder y 6 de decoder, `d_model=512`, FFN de 2048 con dropout de 0,1, 8 cabezas de atencion con `d_k=64` y normalizacion Pre-Norm con un LayerNorm final. Emplea weight tying entre las proyecciones de entrada y salida, y un tokenizador SentencePiece BPE compartido de 24.000 tokens. El codigo esta adaptado del repositorio `theg4br/siyaq` (archivo `transformer.py` con `pre_norm=True` y `tie_weights=True`).

El entrenamiento se realizo en Google Colab Pro con una NVIDIA L4 en `bfloat16`. La model card documenta tres ejecuciones: la original SIYAQ (50.000 pasos, Post-Norm, conjunto UN, NLL de validacion 6,1951 y 0/7 en los prompts SIYAQ), la Run 1 (15.000 pasos, Post-Norm, 500.000 ejemplos, NLL 4,0271, BLEU 1,80, 4/7 prompts) y la Run 2 final (20.000 pasos, Pre-Norm, 909.000 ejemplos limpios, NLL 2,2999, precision de token 55,49%, BLEU 17,47, chrF 45,35 y 7/7 prompts). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF o DPO (en un modelo de traduccion supervisada no seria lo habitual).

## Capacidades

- Traduccion automatica de ingles a arabe (direccion EN -> AR segun el nombre del modelo).
- Generacion de texto condicionada a la secuencia fuente mediante decoder autorregresivo.
- Decodificacion con beam search (`k=4, alpha=0.8` en los ejemplos de la model card).
- Manejo de frases cortas y oraciones de dominio general (saludos, preguntas, frases administrativas).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a los dos idiomas del tokenizador compartido (en y ar).

## Casos de uso

- Traduccion de frases cortas en aplicaciones de mensajeria: el modelo traduce saludos y preguntas sencillas (`Hello.` -> `مرحبا`, `How are you?` -> `كيف حالك؟`) con beam search, adecuado para prototipos de chat bilingue.
- Prototipado academico de sistemas NMT: al ser una implementacion desde cero con codigo incluido (`transformer.py`), sirve para estudiar el efecto de Pre-Norm, weight tying y tamano de dataset en un pipeline reproducible.
- Generacion de pares de traduccion para aumento de datos: puede producir traducciones EN-AR de frases de dominio general para construir corpus sinteticos de bajo coste.
- Traduccion de notificaciones y mensajes administrativos breves: los ejemplos de la model card incluyen frases como `The committee approved the resolution.` o `Please send me the report before the meeting.`, utiles en entornos de correo o tareas internas.
- Evaluacion comparativa de tecnicas de entrenamiento: la progresion documentada (Post-Norm vs Pre-Norm, 500k vs 909k ejemplos) permite reproducir experimentos de ablacion en entornos con recursos limitados (una sola L4).
- Despliegue en entornos con restricciones de VRAM: con ~56M de parametros y pesos de ~226 MB, cabe en GPUs consumer y en CPU para inferencia por lotes pequenos, util en entornos educativos o de investigacion sin infraestructura dedicada.

## Benchmarks y rendimiento

| Ejecucion | Pasos | Normalizacion | Datos | Val NLL | Precision de token | BLEU held-out (300) | chrF held-out | Prompts SIYAQ (7) |
|---|---:|---|---|---:|---:|---:|---:|---:|
| SIYAQ original | 50.000 | Post-Norm | UN | 6,1951 | 20,02% | no disponible | no disponible | 0/7 |
| Run 1 | 15.000 | Post-Norm | 500.000 | 4,0271 | 29,97% | 1,80 | 17,88 | 4/7 |
| Run 2 (final) | 20.000 | Pre-Norm | 909.000 limpios | 2,2999 | 55,49% | 17,47 | 45,35 | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WMT, etc.) en la informacion disponible. Los datos anteriores son los unicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en `float32` (226 MB de pesos mas estados de atencion y beam search); menos de 0,5 GB en `bfloat16` o `float16`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA L4. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: al ser pesos PyTorch (`.pt`) con codigo propio (`transformer.py`), el despliegue se hace cargando el script y `model_weights.pt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; no hay pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles. El checkpoint `best_checkpoint.pt` (~678 MB) incluye el estado del optimizador AdamW y no es necesario para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIYAQ Transformer Base v2 (EN->AR) | 56,4M | no disponible | BLEU 17,47 / chrF 45,35 (held-out 300) | no disponible | Hugging Face (0 descargas) |
| Helsinki-NLP/opus-mt-en-ar | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (ampliamente usado) |
| Facebook NLLB-200 (variantes 600M/1.3B) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Modelos Transformer base de Vaswani et al. | ~65M | no disponible | no disponible | no disponible | Referencia academica |

La comparativa se limita a modelos de la misma categoria (traduccion EN-AR de tamano pequeno o medio). No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus no especificado (909.000 ejemplos "limpios"), puede heredar sesgos del dataset fuente.
- Riesgo de alucinacion: propio de un modelo de traduccion neuronal; con BLEU 17,47 y precision de token 55,49%, la fidelidad en oraciones largas o complejas es limitada.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada; los ejemplos de la model card son frases cortas y oraciones simples.
- Limitaciones de idioma: solo soporta ingles y arabe; no se documenta variante de arabe (MSA vs dialectos).
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en Hugging Face; no hay pesos en formatos estandar de despliegue (GGUF, safetensors) ni integracion con servidores de inferencia. El checkpoint `best_checkpoint.pt` incluye estado del optimizador y no debe usarse para inferencia. No se documenta el proceso de tokenizacion ni la direccion exacta del pipeline mas alla del nombre del modelo (EN -> AR).

## Enlaces

- Hugging Face: https://huggingface.co/rassmos/siyaq-transformer-en-ar
- Repositorio base del que se adapta el codigo: https://github.com/theg4br/siyaq
- Paper de referencia de la arquitectura: Vaswani et al., "Attention Is All You Need" (2017)
- Paper de referencia de Pre-Norm: Xiong et al., "On Layer Normalization in the Transformer Architecture" (2020)
