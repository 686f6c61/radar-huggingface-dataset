# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" (sin capa de seguridad) del Qwen4-35B-A3B original de Alibaba. La publica nokeepai (nokeep labs) el 7 de diciembre de 2026 y esta pensada para ejecutarse de forma nativa en Apple Silicon mediante mlx-vlm, LM Studio u oMLX. Es un modelo multimodal image-text-to-text con arquitectura MoE (qwen4_exp) y una ventana de contexto de 1M de tokens.

El modelo parte de los pesos BF16 verificados del repositorio base y aplica una cuantizacion mixta de 6 bits (6.577 bits por peso de media, group_size=64) que preserva los routers del MoE en 8 bits, la torre de vision completa y la tabla PLE de n-gramas. El resultado ocupa 46,04 GB en disco y esta orientado a Macs con 64 GB o mas de memoria unificada, donde ofrece el mejor equilibrio calidad/tamano de la familia MLX.

Su relevancia actual radica en que permite ejecutar un modelo de ~35B parametros (56.800 millones totales segun safetensors) con vision y contexto de 1M en hardware de consumo Apple, incorporando la cabeza MTP "1207" para decodificacion especulativa en oMLX. La licencia Apache-2.0 facilita su uso comercial, aunque la ausencia de capa de seguridad exige moderacion propia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_exp) con torre de vision y tabla PLE de n-gramas |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | 35B (designacion A3B del modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 6 bits (6.577 bits/peso mixto, group_size=64, routers MoE en 8 bits); familia: 4bit, 6bit, 8bit, FP8, NVFP4, GGUF, Strata, Basalt |
| Idiomas soportados | Multilingue (18 idiomas segun benchmarks de pureza); lista oficial no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas model-mtp.safetensors (cabeza MTP, 0,71 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con arquitectura qwen4_exp, derivado del Qwen4-35B-A3B de Alibaba. Integra una torre de vision (model.visual.*) que lo habilita para tareas image-text-to-text, una tabla PLE (n-gram) intacta y la cabeza MTP "1207" de Qwen para decodificacion especulativa. La cuantizacion se realizo con mlx-vlm 0.8.4 desde los pesos BF16, manteniendo los routers del MoE en 8 bits para preservar la calidad de enrutamiento.

El post-entrenamiento del linaje Unbound se organiza en tres versiones: v1.0 (fundacion sin censura con paridad de codigo y vision en 1M de contexto), v1.1 (mejora de razonamiento, codigo, multilingue y roleplay) y v1.2 (ajuste de thinking en effort=low, coherencia espacial/narrativa multi-turno, pureza multilingue y precision en codigo y tool calling). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset. El proceso de "abliteration" elimina la capa de rechazo del modelo original, por lo que no se reincorpora ninguna capa de seguridad.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (reasoning_effort low/high).
- Comprension de imagenes (image-text-to-text) mediante torre de vision completa.
- Generacion de codigo, con 96,95% en HumanEval segun la model card.
- Tool calling / function calling, con 95,0% en BFCL.
- Razonamiento matematico y cientifico (GPQA Diamond 84,34% en v1.1).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues con 18 idiomas y bajas tasas de fuga CJK (2,45% any-leak).
- Decodificacion especulativa mediante cabeza MTP "1207" (solo en oMLX).
- Orientado a roleplay y narrativa (RP-Bench R4 4,107; EQ-Bench CW v3 2456,88 Elo).
- Sin capa de rechazo: sigue instrucciones que el modelo original declina.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo alcanza 4,107 en RP-Bench R4 y 2456,88 Elo en EQ-Bench CW v3, con coherencia espacial y narrativa multi-turno mejorada en v1.2, lo que lo hace adecuado para experiencias conversacionales de ficcion en local.
- Asistente de codigo en local para desarrolladores con Mac: con 96,95% en HumanEval y soporte de tool calling (95,0% BFCL), puede integrarse en flujos de edicion y generacion de codigo sin conexion.
- Analisis de documentos e imagenes: la torre de vision y el contexto de 1M tokens permiten procesar capturas, diagramas o documentos extensos en una sola pasada.
- Agentes multi-paso con herramientas: el soporte de function calling y razonamiento multi-paso habilita pipelines de automatizacion que orquestan APIs locales.
- Generacion creativa sin restricciones: para estudios de escritura, guiones o contenido editorial donde se requiere ausencia de filtros, con moderacion externa obligatoria.
- Prototipado de investigacion en seguridad de IA: util para estudiar comportamiento de modelos sin alineacion y evaluar mecanismos de moderacion propios.
- Traduccion y procesamiento multilingue: cobertura de 18 idiomas con baja fuga entre scripts, util para localizacion de contenido.

## Benchmarks y rendimiento

| Benchmark | v1.0 | v1.1 | v1.2 |
|---|---|---|---|
| RP-Bench R4 | 3,950 | 3,965 | 4,107 |
| R3 NSFW | no disponible | no disponible | 3,797 |
| EQ-Bench Elo | 2418,7 | no disponible | 2456,88 |
| GPQA Diamond | no disponible | 84,34% | no disponible |
| HumanEval | no disponible | 96,34% | 96,95% |
| BFCL | no disponible | no disponible | 95,0% |
| MMLU | no disponible | no disponible | 78,00% |
| unboundBench v3 | 80,1% | no disponible | 78,4% |
| Fuga CJK | no disponible | 0,25% | 2,45% any-leak |
| AI Slop | no disponible | 6,43 | 5,80 |

Los datos proceden de la model card del autor; no se dispone de comparacion directa con modelos de referencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: 46,04 GB de pesos; recomendado Mac con 64 GB o mas de memoria unificada para el punto dulce de calidad.
- GPU recomendadas: Apple Silicon (M-series) con 64 GB+; la familia MLX cubre 32-96 GB de memoria unificada segun cuantizacion (4bit, 6bit, 8bit).
- No esta pensado para GPU NVIDIA; para esas plataformas existen las variantes FP8, NVFP4, GGUF, Strata y Basalt del mismo linaje.
- Opciones de despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), LM Studio (backend MLX), oMLX (con MTP activable).
- Throughput y latencia: no disponibles; la decodificacion especulativa via MTP puede mejorar la velocidad en oMLX, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-6bit | 56,8B totales / 35B activos | 1M | Apache-2.0 | Apple Silicon (MLX) | Sin capa de seguridad, vision, MTP |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B totales / 35B activos | 1M | Apache-2.0 | vLLM/SGLang/Transformers (96 GB+) | Mismo modelo, sin cuantizar |
| Qwen4-35B-A3B-Unbound-FP8 | 56,8B totales / 35B activos | 1M | Apache-2.0 | H100, RTX 5090, L40S | 60,2 GB, block-128 |
| Qwen4-35B-A3B-Unbound-NVFP4 | 56,8B totales / 35B activos | 1M | Apache-2.0 | Blackwell, multi-24 GB | 46,9 GB, ModelOpt |

Las alternativas son variantes del mismo modelo base en distintos formatos; no se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": sigue instrucciones daninas que el Qwen4 original declina y no incorpora capa de seguridad; no desplegar directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto de 1M tokens: el rendimiento en ventanas muy largas no esta verificado de forma independiente.
- Idiomas: aunque se mencionan 18 idiomas, no hay lista oficial ni evaluaciones por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales; la responsabilidad recae en el desplegador.
- Requiere hardware Apple Silicon con 64 GB+ de memoria unificada para el rendimiento optimo; en equipos con menos memoria puede degradarse o no cargar.
- La cabeza MTP solo aporta decodificacion especulativa en oMLX; mlx-vlm ignora esos tensores.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / kit de reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
