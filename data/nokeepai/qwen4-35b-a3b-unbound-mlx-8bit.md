# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" (sin capa de rechazo) del Qwen4-35B-A3B de Alibaba. La desarrolla nokeep labs (usuario nokeepai) partiendo de los pesos BF16 verificados del modelo base y empleando mlx-vlm 0.8.4 con arquitectura qwen4_exp, group_size=64 y routers MoE preservados a 8 bits. El objetivo es ejecutar el modelo de forma nativa en Apple Silicon, con torre de visión y tabla PLE de n-gramas intactas.

El modelo es un MoE con 56.823.261.843 parámetros totales declarados en safetensors y aproximadamente 3B activos por token (de ahí el sufijo A3B), lo que lo sitúa en la categoría de modelos grandes pero con coste de inferencia contenido. El repositorio ocupa 149,0 GB e incluye cabezal MTP 1207 para decodificación especulativa, pensado para Macs con 96–128 GB de memoria unificada como referencia casi sin pérdida.

Su relevancia actual radica en dos factores: por un lado, ofrece una vía práctica para correr un MoE multimodal de ~57B parámetros en hardware de consumo Apple; por otro, al estar "abliterated" y sin capa de seguridad añadida, se orienta a roleplay, narrativa y flujos donde el modelo base rechazaría instrucciones. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el propio autor advierte de la necesidad de moderación propia si se despliega de cara al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformer MoE con visión y tabla PLE de n-gramas), implementada en mlx-vlm |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3B (sufijo A3B; dato no desglosado en la información disponible) |
| Longitud de contexto | 1M tokens (mencionado como "full 1M-context" en la model card) |
| Tipos de cuantizacion | 8 bits MLX, group_size=64, routers MoE a 8 bits, 8.560 bits/peso efectivos (mixta) |
| Idiomas soportados | No disponible (la model card menciona pureza en 18 idiomas y métricas CJK, pero no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con model-mtp.safetensors adicional para MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 57B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de cada paso de decodificación. Incluye una torre de visión (model.visual.*) que habilita entrada image-text-to-text, una tabla PLE de n-gramas y un cabezal MTP 1207 de Qwen para decodificación especulativa. Esta cuantización MLX conserva la torre de visión y la tabla PLE íntegras, y mantiene los routers MoE a 8 bits para no degradar el enrutamiento.

El proceso de entrenamiento del modelo Unbound parte de los pesos BF16 del Qwen4-35B-A3B original y aplica un post-entrenamiento orientado a eliminar el comportamiento de rechazo (abliteration), con versiones sucesivas v1.0, v1.1 y v1.2. La v1.1 reporta mejoras en razonamiento, código, multilingüe y roleplay; la v1.2 (actual) refina el modo de pensamiento con effort=low, la coherencia narrativa y espacial multi-turno, la pureza multilingüe y la precisión en código y tool calling, preservando visión, PLE y MTP. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento configurable mediante reasoning_effort (low para chat/roleplay, high para razonamiento y código).
- Generación de código: la model card reporta HumanEval del 96,95 % en v1.2.
- Tool calling y function calling: BFCL del 95,0 % en v1.2.
- Capacidades de agente y razonamiento multi-turno, con especial énfasis en coherencia narrativa y espacial.
- Visión: pipeline image-text-to-text con torre visual intacta.
- Multilingüe: métricas de pureza en 18 idiomas y reducción de fugas CJK al 2,45 % (any-leak) en v1.2.
- Roleplay y narrativa: RP-Bench R4 de 4,107 y EQ-Bench CW v3 de 2456,88 Elo en v1.2.
- Decodificación especulativa mediante cabezal MTP 1207 (soportado en oMLX; mlx-vlm omite los tensores extra).
- Comportamiento sin capa de rechazo (abliterated/uncensored), orientado a instrucciones que el modelo stock declina.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo mantiene coherencia multi-turno y espacial gracias a su ventana de 1M tokens y a las mejoras de v1.2 en RP-Bench, lo que permite sesiones largas con contexto acumulado en una Mac de 96–128 GB.
- Asistente de escritura creativa sin filtros: útil para generar escenas, diálogos y borradores que el modelo stock rechazaría, con temperatura recomendada de 0,6–0,8 y top_p 0,95.
- Desarrollo de código en estación de trabajo Apple: con HumanEval del 96,95 % y soporte de tool calling, puede integrarse en flujos locales de generación y revisión de código mediante el servidor compatible con OpenAI de mlx-vlm.
- Automatización de agentes con herramientas: el BFCL del 95,0 % y el razonamiento multi-paso permiten encadenar llamadas a funciones en pipelines locales, por ejemplo para consultas a APIs internas o gestión de ficheros.
- Análisis de imágenes con descripción y razonamiento: la torre de visión permite tareas image-text-to-text como captioning, extracción de información de capturas o preguntas sobre documentos escaneados.
- Atención al cliente o chat multi-turno con moderación propia: su contexto largo y su capacidad conversacional encajan en asistentes internos, siempre que se añada una capa de moderación porque el modelo no rechaza instrucciones dañinas.
- Investigación sobre alineación y seguridad: sirve como referencia "uncensored" para comparar comportamientos frente al Qwen4-35B-A3B stock en experimentos de evaluación de rechazos y sesgos.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (v1.2 salvo indicación). No se han verificado de forma independiente en la información disponible.

| Benchmark | v1.0 | v1.1 | v1.2 |
|---|---|---|---|
| RP-Bench R4 | 3.950 | 3.965 | 4.107 |
| R3 NSFW | no disponible | no disponible | 3.797 |
| R3 Anatomy/Spatial | no disponible | no disponible | 4.237 |
| EQ-Bench Elo | 2418.7 | no disponible | 2456.88 |
| AI Slop | no disponible | 6.43 | 5.80 |
| GPQA Diamond | no disponible | 84.34 % | no disponible |
| HumanEval | no disponible | 96.34 % | 96.95 % |
| BFCL | no disponible | no disponible | 95.0 % |
| MMLU | no disponible | no disponible | 78.00 % |
| unboundBench v3 | 80.1 % | no disponible | 78.4 % (Bison) |
| Fugas CJK | no disponible | 0.25 % | 2.45 % any-leak (18 idiomas) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 149,0 GB, aunque el peso cuantizado se describe como 59,91 GB a 8.560 bits/peso; el autor recomienda Macs con 96–128 GB de memoria unificada para una referencia casi sin pérdida.
- GPU recomendadas: Apple Silicon de gama alta (M-series Pro/Max/Ultra) con 96 GB o más de memoria unificada. Para GPUs NVIDIA se ofrecen repositorios hermanos en FP8, NVFP4 y GGUF.
- ¿Cabe en GPU de consumo? En Apple Silicon de 32–96 GB existen variantes MLX de 4 y 6 bits; la versión de 8 bits requiere el tramo alto (96–128 GB). En GPUs NVIDIA de consumo se recomienda la variante NVFP4 o GGUF.
- Opciones de despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), LM Studio con backend MLX y oMLX. Para otras plataformas, vLLM/SGLang con FP8 o NVFP4, y llama.cpp/Ollama con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El cabezal MTP 1207 permite decodificación especulativa en oMLX, lo que puede reducir la latencia de generación.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-8bit | 56,8B / ~3B | 1M | Apache-2.0 | MLX (Apple Silicon) |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B / ~3B | 1M | Apache-2.0 | vLLM, SGLang, Transformers |
| Qwen4-35B-A3B-Unbound-FP8 | 56,8B / ~3B | 1M | Apache-2.0 | vLLM, SGLang (H100, RTX 5090, L40S) |
| Qwen4-35B-A3B-Unbound-GGUF | 56,8B / ~3B | 1M | Apache-2.0 | llama.cpp, LM Studio, Ollama |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes (por ejemplo, alternativas MoE de tamaño similar); ese dato figura como no disponible.

## Limitaciones y advertencias

- Modelo abliterated sin capa de seguridad: sigue instrucciones dañinas que el Qwen4-35B-A3B stock rechaza; el autor advierte explícitamente de no desplegarlo directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se documentan tasas específicas; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en modo effort=low.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ausencia de filtros traslada al integrador la responsabilidad legal y ética del contenido generado.
- Idiomas: la model card cita métricas de pureza en 18 idiomas, pero no se lista la cobertura oficial; pueden aparecer fugas de idioma (2,45 % any-leak en v1.2).
- Contexto: aunque se anuncia 1M tokens, el rendimiento efectivo en ventanas muy largas no está verificado de forma independiente en la información disponible.
- Dependencia de hardware Apple: esta cuantización concreta solo se ejecuta en MLX; para otras plataformas hay que usar los repositorios hermanos (FP8, NVFP4, GGUF).
- Datos de benchmarks autoinformados por el autor y no verificados de forma independiente; conviene tratarlos con cautela.
- El repositorio incluye pesos MTP adicionales que mlx-vlm ignora; su uso requiere oMLX con MTP activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Colección del proyecto: https://huggingface.co/collections/nokeepai/qwen4-35b-a3b-unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante LoRA / kit de reproducción: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Variante MLX 4 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Página del proyecto en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Anuncio en X: https://x.com/nokeepai/status/2130036604886749428
- Segundo anuncio en X: https://x.com/nokeepai/status/2130765154354855995
- Repositorio de API no oficial: https://github.com/Oathbreaker-AI/qwen4-35b-a3b-abliterated
