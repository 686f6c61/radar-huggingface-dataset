# Xylolabs/ETA0-27B-MLX-6bit

## Resumen
ETA0-27B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo OpenMOSS-Team/ETA0-27B, desarrollada por Xylolabs. El modelo base es un agente encarnado (embodied agent) de 27B parametros publicado por el equipo OpenETA del Shanghai Innovation Institute, afinado a partir de Qwen3.8-27B. Su funcion es leer multiples vistas de camara y el estado del robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que el bucle de control OpenETA ejecuta y devuelve como observaciones.

Esta variante cuantizada reduce el peso de los pesos de 54,7 GB en BF16 a 23,42 GB, lo que la hace viable en hardware con memoria limitada, en particular Apple Silicon mediante MLX. La cuantizacion emplea tecnicas de reconstruccion por bloques (Full-Hessian OBS, Gauss-Seidel refit) y conserva sin modificar los pesos BF16 del vision tower (333 tensores en `model-vision.safetensors`), aunque la inferencia con entrada de imagen no fue probada por el autor de la cuantizacion.

Es relevante ahora porque permite ejecutar localmente un agente robotico multimodal de 27B con perdida de calidad medida y acotada: una divergencia KL media de 0,018302 frente a la referencia BF16 y una tasa de acierto en el chequeo de respuestas de 38/40, identica al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.8-27B, con vision tower y modulo de multi-token prediction (MTP) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 23,4 GB de repositorio; incluye `model-vision.safetensors` en BF16 |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal afinado desde Qwen3.8-27B. Procesa varias vistas de camara junto con el estado del robot y genera llamadas a herramientas estructuradas (formato XML verificado en esta cuantizacion) que un ejecutor externo, OpenETA, lleva a cabo devolviendo observaciones; el modelo entonces comprueba el resultado y ajusta la accion siguiente. El checkpoint publicado corresponde al paso JSON 2279 en BF16 e incluye pesos de multi-token prediction (MTP); en el modelo upstream esos pesos estan a cero (`min=0, max=0, std=0`), por lo que la cuantizacion los omite.

La cuantizacion de Xylolabs aplica Full-Hessian OBS con refit Gauss-Seidel y reconstruccion por bloques sobre los pesos de texto, y mantiene intactos los 333 tensores del vision tower en BF16. Las mediciones de calidad se realizaron en una NVIDIA H200 con el backend CUDA de MLX (mlx 0.32.5, mlx-lm 0.32.3.dev27), no en Apple Silicon. La referencia BF16 para el calculo de KL se obtuvo con llama.cpp b12973 (`-ngl 99`), con un control de auto-KL de 0,000000.

## Capacidades
- Razonamiento multimodal: ingiere multiples vistas de camara y estado del robot para decidir la siguiente accion.
- Emision de llamadas a herramientas estructuradas en XML, verificadas en esta cuantizacion.
- Bucle agente de varios pasos: ejecuta una accion, recibe observaciones y corrige el plan.
- Modo de razonamiento con etiquetas think, empleado en 7 de las 40 pruebas del chequeo de respuestas.
- Generacion de texto conversacional y respuesta a instrucciones (pipeline image-text-to-text, tag conversational).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Inferencia de imagen: los pesos de vision estan presentes y sin modificar, pero el autor no ejecuto pruebas con entrada de imagen.

## Casos de uso
- Manipulacion robotica en simulacion: integrado en el bucle OpenETA, el modelo recibe vistas de camara y estado articular, emite llamadas de herramienta y ajusta la trayectoria tras cada observacion; los resultados publicados en LIBERO (89,75%) y LIBERO-Pro (82,38%) respaldan este uso.
- Prototipado en Apple Silicon: con 23,42 GB en 6 bits, cabe en Mac con memoria unificada de 32 GB o superior mediante `mlx-lm`, lo que permite iterar sobre el bucle agente sin GPU dedicada.
- Evaluacion de agentes encarnados: sirve como checkpoint de referencia cuantizado para comparar politicas y entornos sin necesidad de un H200.
- Investigacion en planificacion de varios pasos: el modo de razonamiento con etiquetas think y la emision de tool calls permiten estudiar la cadena decision-accion-observacion en tareas de horizonte largo como RoboCasa Cosmos.
- Despliegue en estaciones de trabajo con memoria limitada: la variante 6-bit ofrece un equilibrio medido entre tamano (23,42 GB) y fidelidad (KL medio 0,018302), adecuado cuando no se dispone de los 54,7 GB del BF16.
- Generacion de texto asistida por herramientas: el soporte de tool calling en XML permite integrarlo en pipelines que necesiten razonamiento estructurado con verificacion externa.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base (checkpoint BF16, evaluacion del equipo OpenETA):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Global | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10.

Calidad de la cuantizacion frente a la referencia BF16 (medida en H200 con backend CUDA de MLX):

| Variante | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL held-out | top-1 | KL medio | Chequeo de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit | 23,42 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 (BF16 38/40) |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |

El chequeo de respuestas de 40 items (33 prompts normales y 7 de razonamiento, decodificacion greedy) muestra 1 perdida y 0 regresiones frente a BF16 en la variante 6-bit.

## Requisitos de hardware
- VRAM/memoria estimada: 23,42 GB de pesos para la variante 6-bit; el BF16 completo ocupa aproximadamente 54,7 GB.
- GPU recomendadas: NVIDIA H200 (empleada por el autor para las mediciones de calidad); no se han publicado pruebas en otras GPU.
- Apple Silicon: el formato MLX esta pensado para memoria unificada; se requiere un Mac con 32 GB o mas para acomodar los pesos con margen para el contexto.
- GPU de consumo: no disponible; no se han publicado mediciones en RTX 4090 ni similares.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-6bit --prompt "Hello"`), con carga en modo `strict=True`. Para el bucle completo se requiere el repositorio OpenETA.
- Latencia y throughput: no disponibles para esta variante; los tiempos de la evaluacion de simulacion incluyen esperas de inferencia y simulacion en CPU con TP2 y DFlash2 (K=7), por lo que no aislan el rendimiento del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Enfoque |
|---|---|---|---|---|---|
| ETA0-27B-MLX-6bit (esta ficha) | 27,36B | no disponible | MLX safetensors, 23,42 GB | Apache-2.0 | Agente encarnado multimodal cuantizado |
| Xylolabs ETA0-27B-MLX-8bit | 27,36B | no disponible | MLX safetensors, 29,704 GB | Apache-2.0 | Misma base, mayor fidelidad (KL medio 0,011014) y mayor tamano |
| Xylolabs ETA0-27B-MLX-4bit | 27,36B | no disponible | MLX safetensors, 17,382 GB | Apache-2.0 | Misma base, menor tamano pero KL medio 0,072102 y top-1 del 94,48% |
| OpenMOSS-Team/ETA0-27B (BF16) | 27,36B | no disponible | safetensors BF16, ~54,7 GB | Apache-2.0 | Referencia sin cuantizar, incluye pesos MTP |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Los resultados de LIBERO, LIBERO-Pro y RoboCasa Cosmos corresponden al checkpoint BF16 bajo la configuracion del equipo OpenETA; no establecen tasas de exito en robots fisicos ni en variantes cuantizadas.
- El autor no ejecuto inferencia con entrada de imagen: los pesos del vision tower estan presentes y sin modificar, pero su comportamiento en esta cuantizacion no esta verificado.
- Las mediciones de KL se realizaron en NVIDIA H200 con el backend CUDA de MLX; no se midieron en Apple Silicon, el objetivo principal del formato.
- Los pesos MTP del modelo upstream estan a cero y se omitieron; cualquier flujo que dependa de multi-token prediction no funcionara con este repositorio.
- La ventana de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- La variante 6-bit conserva 38/40 en el chequeo de respuestas, pero Chat KL (0,050398) es notablemente superior al de WikiText-2 (0,001730), lo que sugiere mayor deriva en conversacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un derivado de Qwen3.8-27B, hereda los sesgos de su modelo base, no cuantificados aqui.
- Licencia Apache-2.0, que permite uso comercial; deben conservarse los avisos de licencia y atribucion al modelo base OpenMOSS-Team/ETA0-27B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit/blob/main/BENCHMARKS.md
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
