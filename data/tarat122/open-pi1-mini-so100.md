# tarat122/open-pi1-mini-so100

## Resumen
open-pi1-mini-so100 es un modelo vision-lenguaje-accion (VLA) de pequeno tamano desarrollado por el autor tarat122, disenado especificamente para los brazos roboticos SO-100 y SO-101. El modelo recibe una camara de escena, una camara de muneca, las posiciones articulares y una instruccion en ingles, y devuelve los siguientes 8 objetivos de movimiento del brazo (1,6 segundos a 5 Hz). Utiliza Qwen/Qwen3-1.7B-Base como modelo de lenguaje y google/siglip2-large-patch16-256 como encoder visual, con un total de 2.870 millones de parametros.

El modelo se distribuye con licencia Apache-2.0 en formato de checkpoint PyTorch (`policy.pt`, 11,5 GB) y se integra con el ecosistema LeRobot. Fue entrenado sobre grabaciones reales de brazos de multiples propietarios y demostraciones simuladas, e incluye un flujo de fine-tuning especifico para adaptarlo a un brazo concreto con 10-20 demos. Su relevancia actual radica en que ofrece una base abierta y ligera para experimentacion en robotica de manipulacion de bajo coste, aunque el propio autor advierte que requiere fine-tuning antes de uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con LLM Qwen3-1.7B-Base y encoder visual SigLIP2-large-patch16-256 |
| Parametros totales | 2,87 mil millones (2.870 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`policy.pt`, 11,5 GB) con checksum SHA-256 |

## Arquitectura y entrenamiento
El modelo combina un backbone de lenguaje Qwen3-1.7B-Base con un encoder visual SigLIP2-large-patch16-256 para procesar las dos vistas de camara (escena y muneca) junto con las posiciones articulares, generando como salida los objetivos de movimiento del brazo. No se detalla en la informacion disponible la arquitectura interna del modulo de accion ni si emplea decodificacion especulativa u otras tecnicas de inferencia.

El entrenamiento parte de un run previo de 98.500 pasos sobre grabaciones SO-100, SO-101 y BridgeData V2 (brazo WidowX), denominado "base" en su version de paso 110.000. Sobre esa base se realizaron 30.000 pasos adicionales con una mezcla de datos: 89,1% grabaciones reales SO-100/SO-101 de la comunidad (63.416 episodios, 1.582 datasets de 831 propietarios, 308 horas), 10,0% demostraciones simuladas propias (2.335 episodios, 7 horas) y 0,9% grabaciones reales de ArmNetBench (892 episodios, 3 horas). Los datasets reales tienen licencias Apache-2.0, MIT o CC BY 4.0 y se listan en `training_datasets.csv`. No se menciona RLHF ni DPO.

## Capacidades
- Generacion de acciones roboticas: predice los siguientes 8 objetivos articulares del brazo a partir de instrucciones en ingles y observaciones visuales.
- Procesamiento multimodal: integra dos camaras (escena y muneca) y las posiciones articulares actuales.
- Control a 5 Hz: cada llamada genera 8 pasos de control (1,6 segundos de trayectoria).
- Adaptacion por fine-tuning: incluye herramienta de fine-tuning con 10-20 demos y validacion automatica con salida READY/NOT READY.
- Soporte de tareas de pick-and-place: tareas como `cube_in_bowl`, `cube_on_plate`, `ball_in_bowl` y `red_not_blue` en simulacion.
- No se documentan capacidades de tool calling, agentes, vision general ni multilingues mas alla de instrucciones en ingles.

## Casos de uso
- Manipulacion experimental con brazos SO-100/SO-101: servir como punto de partida para investigacion en VLA de bajo coste, con fine-tuning previo sobre el brazo objetivo.
- Recogida y colocacion de objetos en laboratorio: el modelo predice trayectorias de 8 pasos por llamada, adecuado para tareas cortas de pick-and-place tras adaptacion.
- Generacion de datos sinteticos para entrenamiento: usar el modelo en simulacion para generar rollouts y expandir datasets de demostraciones.
- Evaluacion comparativa de arquitecturas VLA: servir como baseline abierto con metricas publicadas de error articular (12,75 grados en owners no vistos).
- Prototipado de politicas por imitacion: el flujo de fine-tuning con 10-20 demos permite iterar rapidamente sobre tareas nuevas.
- Educacion e investigacion en robotica: modelo ligero (2,87 B) y de codigo abierto para ensenar conceptos de VLA e imitacion.
- Benchmarking de pipelines de servido roboticos: el servidor de simulacion y la guia de brazo real permiten probar integraciones LeRobot.

## Benchmarks y rendimiento
Los resultados publicados son de error articular en grabaciones reales (no son tasas de exito) y de exito en simulacion. "Arm error" es el error medio en los cinco joints del brazo y 8 pasos, con media de 8 muestras.

| Test | Quieto | Base | Este modelo | Mejor que base en |
|---|---|---|---|---|
| 30 datasets de owners no vistos | 14,33° | 14,09° | 12,75° | 25 de 30 |
| 52 datasets de owners no vistos | 12,19° | 11,09° | 10,23° | 35 de 52 |
| 18 datasets vistos (episodios reservados) | 13,81° | 6,32° | 6,49° | 8 de 18 |

Correlaciones por joint en owners nuevos (1 = perfecto):

| Test | Base rotation | Shoulder | Elbow | Wrist bend | Wrist roll |
|---|---|---|---|---|---|
| 30 datasets, owners nuevos | 0,63 | 0,71 | 0,66 | 0,30 | 0,23 |
| 52 datasets, owners nuevos | 0,73 | 0,75 | 0,71 | 0,35 | 0,32 |

Resultados en simulacion (no son zero-shot; el simulador aporto 10% de los datos de entrenamiento):

| Servido | Tareas entrenadas (2) | Tareas no entrenadas (2) | Total |
|---|---|---|---|
| 1 muestra, 2 pasos por llamada | 32 de 40 | 29 de 40 | 61 de 80 |
| 1 muestra, 4 pasos por llamada | 33 de 40 | 24 de 40 | 57 de 80 |
| Media de 8 muestras, 2 pasos | 36 de 40 | 24 de 40 | 60 de 80 |
| Media de 8 muestras, 4 pasos | 36 de 40 | 25 de 40 | 61 de 80 |
| Todos los ajustes | 137 de 160 | 102 de 160 | 239 de 320 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 16 GB de GPU para el servidor de inferencia; unos 17 GB durante el fine-tuning segun las pruebas del autor.
- GPU recomendadas: el autor exige NVIDIA GPU; no especifica modelo concreto, pero 16-17 GB encajan en RTX 4090, A100 40GB, H100 y similares.
- Cabe en consumer GPU: si, en GPU con al menos 16 GB de VRAM como la RTX 4090; no en GPUs de 8-12 GB sin cuantizacion (no se documentan opciones de cuantizacion).
- Opciones de despliegue: servidor propio `stages/02-base-vla/sim_server.py` del repositorio open-pi (rama v2-preflight, commit ab3d47e) con `uv`; no es compatible con `transformers` ni con `from_pretrained` de LeRobot.
- Latencia y throughput: no disponibles; la salida cubre 8 pasos a 5 Hz por llamada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. El propio modelo se compara con su version "base" (mismo familia, paso 110.000) en las tablas de resultados, y existe mencion a BridgeData V2 como dataset de entrenamiento de un run previo, pero no hay benchmarks cruzados con otros VLA publicos en la informacion disponible.

## Limitaciones y advertencias
- El autor recomienda explicitamente hacer fine-tuning en el brazo propio antes de usarlo; con brazos no vistos apenas supera a "quedarse quieto" en su comprobacion de grabaciones.
- No se ha probado en un brazo real segun la model card.
- El wrist (muneca) es la parte debil: correlaciones de 0,23-0,35 en wrist bend y wrist roll frente a 0,63-0,75 en base, shoulder y elbow.
- El checkpoint `policy.pt` es PyTorch propio: no carga con `transformers` ni con LeRobot `from_pretrained`; no puede usarse como modelo de chat o generacion de texto general.
- Los resultados en simulacion no son zero-shot (10% de los datos de entrenamiento provienen del mismo simulador) y los cuatro ajustes no son tests independientes.
- No se documentan sesgos, tasas de exito reales ni comportamiento en produccion.
- Las instrucciones deben darse en ingles segun la model card.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias individuales (Apache-2.0, MIT, CC BY 4.0) listadas en `training_datasets.csv`.

## Enlaces
- Hugging Face: https://huggingface.co/tarat122/open-pi1-mini-so100
- Repositorio open-pi: https://github.com/TarunTomar122/open-pi/tree/v2-preflight
- Guia de brazo real: https://github.com/TarunTomar122/open-pi/blob/ab3d47e/tools/so100_kit/README.md
- Dataset ArmNetBench: https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101
- Documentacion de uv: https://docs.astral.sh/uv/
