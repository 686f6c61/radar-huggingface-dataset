# redherring21/WorldTokens

## Resumen

WorldTokens-2B-LIBERO es un checkpoint de política encarnada (vision-language-action, VLA) desarrollado por el equipo Autonomous-Agent-Team y publicado como parte del artículo de ICLR 2027 *World Tokens: Enhancing Embodied Policies with Training-Time World Modeling*. El modelo parte del backbone Qwen3-VL-2B-Instruct y le añade un adaptador de mundo de 12 capas (~0,5B parámetros) que condiciona 256 consultas aprendibles sobre los estados ocultos de visión-lenguaje para producir 256 "World Tokens", más una cabeza de acción basada en un DiT-B con flow-matching que genera chunks de acción de 8 pasos y 7-DoF para el entorno LIBERO.

La innovación clave es que el modelado del mundo (mediante Cosmos-Predict2.5-2B) se utiliza únicamente durante el entrenamiento y se elimina por completo en inferencia, de modo que el checkpoint final de 6,20 GB en bfloat16 es autocontenido y no requiere descargar pesos de Qwen ni modelos de vídeo. El modelo alcanza un 98,2 % de éxito medio en las cuatro suites de LIBERO y un 75,3 % ponderado en el conjunto perturbado zero-shot LIBERO-Plus (10.026 tareas), con ~62 ms por chunk de acción en una H100.

Su relevancia actual radica en que demuestra que el modelado del mundo en tiempo de entrenamiento puede mejorar políticas encarnadas sin penalizar la latencia ni la complejidad del despliegue, y se distribuye con código de inferencia y servidor WebSocket para reproducir la evaluación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3-VL-2B-Instruct fine-tuned + World Adapter (Transformer de 12 capas) + Action Head Flow-matching DiT-B |
| Parametros totales | ~2B (backbone Qwen3-VL-2B) + ~0,5B (World Adapter); total no disponible explícitamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (backbone y processor) + MIT (contribuciones originales World Tokens) |
| Formato de pesos | PyTorch (.pt) con config.yaml, dataset_statistics.json y processor/ |

## Arquitectura y entrenamiento

El modelo combina tres componentes. El primero es el backbone Qwen3-VL-2B-Instruct, que se ajusta conjuntamente y aporta la comprensión visión-lenguaje. El segundo es el World Adapter, un Transformer de 12 capas (~0,5B parámetros) que condiciona 256 consultas aprendibles sobre los estados ocultos de visión-lenguaje para emitir 256 World Tokens. El tercero es la cabeza de acción, un DiT-B con flow-matching que produce chunks de acción de 8 pasos con 7 grados de libertad (acciones delta de LIBERO) y 4 pasos de denoising Euler.

Durante el entrenamiento se emplea Cosmos-Predict2.5-2B como modelo del mundo, que se elimina completamente en el despliegue: la inferencia no tiene dependencia de ningún modelo de vídeo. El checkpoint resultante es autocontenido (6,20 GB en bfloat16) e incluye el tokenizador y la configuración del processor de Qwen3-VL bajo `processor/`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 7-DoF en chunks de 8 pasos para el benchmark LIBERO.
- Comprensión visión-lenguaje heredada del backbone Qwen3-VL-2B-Instruct (fine-tuned conjuntamente).
- Modelado del mundo en tiempo de entrenamiento mediante World Tokens (256 tokens producidos por el World Adapter).
- Evaluación zero-shot en LIBERO-Plus con perturbaciones de cámara, robot, lenguaje, iluminación, fondo, ruido y layout.
- Despliegue mediante servidor WebSocket (`server_policy.py`) con soporte de bfloat16 en CUDA.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Evaluación reproducible de políticas VLA en LIBERO: el checkpoint permite reproducir los resultados de las cuatro suites (Spatial, Object, Goal, Long) con un único fichero de 6,20 GB y sin dependencias externas de pesos, lo que facilita la comparación entre métodos.
- Investigación en modelado del mundo para robótica: sirve como referencia para estudiar cómo los World Tokens mejoran la política sin coste adicional en inferencia, al haberse eliminado Cosmos-Predict2.5-2B del despliegue.
- Benchmarking zero-shot en LIBERO-Plus: el mismo checkpoint evalúa 10.026 tareas perturbadas, útil para medir robustez ante cambios de cámara, iluminación, fondo o lenguaje.
- Prototipado de pipelines de control robótico en simulación: el servidor WebSocket (`server_policy.py`) expone la política en localhost para integrarla en bucles de control de un simulador.
- Estudio de cabezas de acción con flow-matching: la cabeza DiT-B con 4 pasos Euler y chunks de 8 acciones sirve como base para experimentar con esquemas de denoising en robótica.
- Desarrollo de adaptadores de mundo: el World Adapter de 12 capas y 256 consultas aprendibles es un componente reutilizable para investigar representaciones latentes de mundo en políticas encarnadas.
- Referencia para despliegue eficiente en H100: con ~62 ms por chunk de acción, el modelo es adecuado para experimentos que requieren inferencia en tiempo casi real en una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LIBERO (media 4 suites) | 98,2 % |
| LIBERO Spatial | 99,6 % |
| LIBERO Object | 98,8 % |
| LIBERO Goal | 97,4 % |
| LIBERO Long | 97,0 % |
| LIBERO-Plus (zero-shot, 10.026 tareas, ponderado) | 75,3 % |
| LIBERO-Plus Camera | 58,7 % |
| LIBERO-Plus Robot | 57,1 % |
| LIBERO-Plus Language | 85,6 % |
| LIBERO-Plus Light | 94,0 % |
| LIBERO-Plus Background | 92,5 % |
| LIBERO-Plus Noise | 74,3 % |
| LIBERO-Plus Layout | 75,6 % |
| Latencia por chunk de acción | ~62 ms en 1× H100 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos VLA en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 6,20 GB en bfloat16; se recomienda al menos ~8-12 GB de VRAM para cargar el modelo y el processor en inferencia, aunque no se especifica un mínimo oficial.
- GPU recomendadas: H100 (donde se reportan ~62 ms por chunk de acción). No se documentan resultados en A100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en GPU consumer).
- Opciones de despliegue: servidor WebSocket propio (`deployment/model_server/server_policy.py`) con `--use_bf16 --cuda 0`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~62 ms por chunk de acción en 1× H100; throughput no disponible.
- Nota de seguridad: el servidor WebSocket no tiene autenticación y limita los mensajes entrantes a 16 MiB; debe usarse solo en localhost o en una red privada de confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldTokens-2B-LIBERO | ~2B + ~0,5B adaptador | No disponible | 98,2 % (media 4 suites) | Apache-2.0 + MIT | Hugging Face + GitHub |
| Qwen3-VL-2B-Instruct (base) | ~2B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos VLA para LIBERO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de otros modelos VLA comparables en LIBERO o LIBERO-Plus, por lo que la comparativa cuantitativa queda limitada al backbone base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- El modelo está especializado en el entorno LIBERO (acciones delta de 7-DoF) y no se documenta su generalización a otros robots o entornos reales.
- El rendimiento cae de forma notable en LIBERO-Plus bajo perturbaciones de cámara (58,7 %) y robot (57,1 %), frente a iluminación (94,0 %) o fondo (92,5 %).
- El servidor WebSocket incluido no tiene autenticación y admite mensajes de hasta 16 MiB; no debe exponerse a redes públicas.
- La licencia es mixta (Apache-2.0 para backbone y processor, MIT para contribuciones originales); es necesario revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinación en el sentido de LLM, ni límites de idioma o contexto.
- El checkpoint requiere el directorio completo (`config.yaml`, `dataset_statistics.json`, `processor/` y `checkpoints/WorldTokens-2B-LIBERO.pt`), no la raíz del repositorio de Hugging Face.
- No se especifican requisitos de cuantización ni soporte para formatos GGUF o safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redherring21/WorldTokens
- Carpeta del checkpoint: https://huggingface.co/redherring21/WorldTokens/tree/main/WorldTokens-2B-LIBERO
- Repositorio GitHub: https://github.com/Autonomous-Agent-Team/WorldTokens
- Instrucciones de entorno: https://github.com/Autonomous-Agent-Team/WorldTokens#environment-setup
- Licencia MIT: https://github.com/Autonomous-Agent-Team/WorldTokens/blob/main/LICENSE
- Avisos de terceros: https://github.com/Autonomous-Agent-Team/WorldTokens/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Código de cabeza de acción adaptado: https://github.com/NVIDIA/Isaac-GR00T
