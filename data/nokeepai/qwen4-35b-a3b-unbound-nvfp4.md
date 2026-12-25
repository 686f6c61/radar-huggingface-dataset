# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una cuantización en formato NVFP4 (punto flotante de 4 bits con escalado por bloques, nativo de la arquitectura Blackwell de NVIDIA) del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep labs (nokeepai) sobre el checkpoint BF16 verificado del mismo autor. El modelo base parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, que nokeep reentrenó y editó en pesos con su pipeline propio para reducir rechazos ante instrucciones sensibles y mejorar el cumplimiento multilingüe.

La ficha destacada de esta versión es su empaquetado NVFP4: 11 ficheros de safetensors que suman 43,70 GiB, verificados con SHA-256 y listos para servirse en vLLM sobre GPUs Blackwell (B200, RTX 5090, RTX PRO 6000). El autor reporta una verificación en vivo con Tool-Eval-Bench (modo difícil, 109 escenarios): 197 de 218 puntos (90,4 %).

Es relevante ahora porque la cuantización NVFP4 permite desplegar un MoE de 35B con contexto declarado de hasta 65.536 tokens en una sola GPU Blackwell de consumo o workstation, yen servidores con llama.cpp y Ollama. Su condición de modelo "uncensored" lo hace atractivo para entornos de investigación, pero obliga a incorporar moderación propia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 (type qwen4_moe) con soporte de visión y MTP |
| Parametros totales | 35.000 millones (según nomenclatura 35B-A3B); recuento sin verificar en la ficha de Hugging Face |
| Parametros activos | 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (max-model-len usado en el quickstart de vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits con escalado por bloques), 8 bits (etiqueta 8-bit/modelopt), así como pesos BF16 en el checkpoint base |
| Idiomas soportados | Inglés y chino según la model card; etiqueta multilingual |
| Licencia | Apache 2.0 (con NOTICE asociado) |
| Formato de pesos | safetensors (11 shards, 43,70 GiB), más tokenizer y ficheros de configuración |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un transformer de mezcla de expertos: 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que mantiene el coste de inferencia cercano al de un modelo de 3B pese a la capacidad del modelo completo. La familia Qwen4 incluye capacidades multimodales (pipeline image-text-to-text, con preprocessor y video_preprocessor) y un módulo de predicción multi-token (MTP), además de etiquetas de razonamiento gestionadas por el parser `qwen4` en vLLM. El checkpoint Qwen4-35B-A3B-Unbound v2.0 reconstruido por nokeep labs aplica un pipeline propietario de edición de pesos y alineación posterior al entrenamiento orientado a bajo rechazo y cumplimiento multilingüe.

La conversión NVFP4 se realizó directamente desde los pesos BF16 verificados del v2.0, sin pasar por una cuantización intermedia. El repositorio incluye `hf_quant_config.json` y etiquetas de modelopt que documentan el proceso. No se han publicado en la información disponible datos sobre volumen de tokens, composición del dataset, RLHF o DPO del modelo base, ni sobre la pérdida de calidad introducida por la cuantización NVFP4 más allá de la verificación de Tool-Eval-Bench.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modo de razonamiento controlado mediante parser (`--reasoning-parser qwen4`).
- Generación de código, con parser de tool calling `qwen3_coder`.
- Llamada a herramientas y elección automática de herramientas (`--enable-auto-tool-choice`).
- Agentic workflows y razonamiento en varios pasos (validados con Tool-Eval-Bench en 109 escenarios).
- Capacidades multimodales: imagen-texto y vídeo (pipeline image-text-to-text).
- Predicción multi-token (MTP) del modelo base.
- Capacidades multilingües certificadas en inglés y chino, con etiqueta de multilingual.
- Política de bajo rechazo: responde instrucciones sensibles directamente (ver advertencias).

## Casos de uso

- Agentes de automatización con tool calling: el modelo integra elección automática de herramientas y parser específico en vLLM, con 197/218 en Tool-Eval-Bench; permite orquestar pipelines de herramientas sin intervención humana, aunque requiere moderación externa.
- Generación de código en producción: el parser `qwen3_coder` y los 3.000 millones de parámetros activos permiten servir un asistente de código de baja latencia en hardware Blackwell, con coste de memoria manejable.
- Atención al cliente multilingüe: ventana de 65.536 tokens con etiquetas de idioma inglés y chino; soporta conversaciones multi-turno largas y contextos de historial extensos.
- Análisis multimodal de imágenes y vídeo: la arquitectura incluye preprocesadores de imagen y vídeo, útil para clasificación de contenido audiovisual en pipelines de revisión manual asistida.
- Investigación sobre alineación y políticas de contenido: el modelo está explícitamente orientado a bajo rechazo, lo que permite estudiar comportamiento en dominios que normalmente se rechazan, siempre con revisión ética.
- Fine-tuning eficiente en dominios verticales: un MoE 35B-A3B en NVFP4 se ajusta con adaptadores LoRA/QLoRA en una sola GPU Blackwell, aprovechando la ranura de memoria liberada por la cuantización.
- Inferencia en producción edge o workstation: el tamaño de 43,70 GiB permite cargar el modelo en una RTX 5090 o RTX PRO 6000 y exponer una API compatible OpenAI mediante vLLM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| Tool-Eval-Bench `--hardmode` | 197/218 (90,4 %, 5/5 estrellas) | 109 escenarios, verificación en vivo en vLLM sobre Blackwell |

El autor remite a la model card del checkpoint BF16 principal (`nokeepai/Qwen4-35B-A3B-Unbound`) para las 16 tablas de benchmarks emparejadas, las tablas de chat en 10 idiomas y los desgloses de `unboundBench v3`. No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware

- Memoria de inferencia: el checkpoint NVFP4 ocupa 43,70 GiB en disco; en vLLM el quickstart usa `--gpu-memory-utilization 0.92` y una sola GPU (`--tensor-parallel-size 1`).
- GPUs de destino: NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000) por el soporte nativo de NVFP4 en vLLM.
- GPUs de generación anterior (A100, H100, RTX 4090) no ejecutan NVFP4 de forma nativa; requieren convertir a formatos como GGUF o usar el checkpoint BF16 de mayor tamaño.
- Despliegue: vLLM es la opción de referencia; el checkpoint base sí ofrece formatos compatibles con llama.cpp y Ollama, no documentados para esta cuantización NVFP4.
- Configuración recomendada de vLLM: `--max-model-len 65536 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen4 --trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 35B totales / 3B activos | 65.536 tokens | 197/218 en Tool-Eval-Bench | Apache 2.0 | Hugging Face (2814 descargas, 18 likes) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | 16 benchmarks publicados según el autor | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Otros MoE de 30-40B en cuantización 4 bits | 30-40B totales | variable | no disponible | variable | no disponible |

La comparativa se reduce en la práctica al eje Unbound frente a Qwen4 original: mismo tamaño, la versión de nokeep cambia el comportamiento de rechazo y añade cuantización NVFP4 y verificación de tool calling.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo sigue instrucciones dañinas y responde a peticiones sensibles sin rechazos; es imprescindible moderación y controles de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación elevado por la cuantización NVFP4 y por la política de bajo rechazo; los datos de precisión frente a BF16 no están detallados más allá del Tool-Eval-Bench.
- El recuento de parámetros de la ficha está marcado como sin verificar; no se debe inferir VRAM a partir de la etiqueta 35B-A3B sin comprobación.
- NVFP4 requiere hardware Blackwell; quienes tengan A100, H100 o RTX 4090 deben usar el checkpoint BF16 o convertir a GGUF, con el consiguiente aumento de memoria.
- Idiomas oficialmente soportados solo inglés y chino; la etiqueta "multilingual" no viene acompañada de lista cerrada de idiomas en la información disponible.
- Licencia Apache 2.0 con obligación de conservar el NOTICE del autor; para APIs alojadas el autor solicita atribución (no exigible contractualmente según la model card).
- El benchmark de referencia es Tool-Eval-Bench (109 escenarios); no hay resultados publicados de MMLU, GSM8K, HumanEval ni otros en la información disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Checkpoint BF16 base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo stock original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/
- API alojada mencionada en la model card: https://nokeep.ai/qwen4-35b-private-uncensored-api
- Fichero de sumas SHA-256 del repositorio: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4/blob/main/SHA256SUMS.txt
