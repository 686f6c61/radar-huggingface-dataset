# OpenRAL/rskill-lingbot_vla_v2-aloha_agilex-robotwin

## Resumen

LingBot-VLA 2.0 es un modelo vision-language-action (VLA) de 6,38 mil millones de parametros desarrollado por Robbyant, disenado para control de manipulacion robotica de doble brazo. Combina un backbone Qwen3-VL-4B con un experto de accion basado en un transformer de mezcla de expertos dispersa (sparse-MoE) sobre Qwen2, entrenado con flow matching. El modelo predice comandos de articulaciones absolutos de 14 grados de libertad a partir de tres vistas RGB (cabeza y munecas) y una instruccion en lenguaje natural.

Esta ficha concreta, `OpenRAL/rskill-lingbot_vla_v2-aloha_agilex-robotwin`, es un paquete de la OpenRAL que contiene unicamente el manifiesto de integracion: los pesos reales residen en `lerobot/lingbot_vla_v2_robotwin`, fijados por commit, y corresponden al post-entrenamiento RoboTwin 2.0 del checkpoint upstream `robbyant/lingbot-vla-v2-6b-robotwin` (paso global 50000). Se ejecuta en proceso mediante la politica `LingbotVLAV2Policy` empaquetada en lerobot, sin necesidad de entorno sidecar ni kernels Triton-MoE.

Es relevante porque demuestra un flujo de trabajo reproducible de VLA generalista aplicado a tareas de manipulacion (recoger, colocar, pasar y verter) sobre el embodiment AgileX Cobot Magic en simulacion SAPIEN, con latencia de inferencia de 105 ms por paso en una RTX 5090 en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: backbone Qwen3-VL-4B + experto de accion sparse-MoE (Qwen2) con flow matching |
| Parametros totales | 6,38 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (soportado); fp32 (referencia, 25,5 GB de VRAM) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors via lerobot (snapshot fijado por commit) |
| Chunk de accion | 50 pasos predichos / 25 pasos de replay |
| Dimension estado/accion | 14 / 14 (6 DoF por brazo + 1 pinza por brazo) |
| Pasos de denoising | 10 |
| Entradas | 3 vistas RGB (cabeza, muneca izquierda, muneca derecha), 256x256, HWC uint8 |
| VRAM minima | 12,8 GB (bf16); 25,5 GB (fp32) |
| Latencia por paso | 105 ms (RTX 5090, bf16) |
| Runtime | PyTorch / lerobot >= 0.7 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura VLA de dos torres: un backbone de vision-lenguaje Qwen3-VL-4B que procesa las tres imagenes RGB y la instruccion textual, y un experto de accion basado en un transformer sparse-MoE derivado de Qwen2 que genera las acciones mediante flow matching con 10 pasos de denoising. La salida es un chunk de 50 pasos de un comando de articulaciones absoluto de 14 dimensiones, del cual se reproducen 25 pasos antes de recalcular. El pipeline del checkpoint aplica normalizacion por cuantiles, mapea el estado/accion de 14-D a 55 ranuras canonicas, gestiona el parcheo de imagenes de Qwen3-VL con padding a 256x256 y aplica la plantilla de chat y tokenizacion.

El entrenamiento parte del checkpoint fundacional `robbyant/lingbot-vla-v2-6b-robotwin` y se post-entrena sobre RoboTwin 2.0 (paso global 50000). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El paper asociado es "From Foundation to Application: Improving VLA Models in Practice" (arXiv 2607.06403). La inferencia se ejecuta bajo autocast bf16 porque la torre de vision empaquetada en lerobot interpola sus embeddings posicionales con pesos fp32.

## Capacidades

- Manipulacion robotica de doble brazo: prediccion de comandos de articulaciones absolutos de 14 DoF (dos brazos de 6 DoF mas dos pinzas).
- Generacion de chunks de accion de 50 pasos con replay de 25, orientada a control en bucle cerrado.
- Comprension de instrucciones en lenguaje natural (en) para condicionar la tarea.
- Fusion de tres vistas RGB (cabeza y dos munecas) para percepcion espacial.
- Ejecucion de tareas de la familia RoboTwin 2.0: pick, place, handover y pouring sobre bloques, tazas, botellas y cuencos.
- Integracion en proceso con lerobot mediante `LingbotVLAV2Policy`, sin sidecar ni kernels Triton-MoE.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion reproducible de VLA en simulacion: ejecutar `openral benchmark scene` sobre `robotwin/place_empty_cup` con semillas fijas (0 y 1) para verificar el comportamiento del post-entrenamiento en SAPIEN con el embodiment aloha_agilex.
- Benchmark de suites RoboTwin: lanzar `openral benchmark run --suite robotwin` para poblar el directorio `eval/` con metricas de exito y latencia por tarea en tarjetas de 16 GB o mas.
- Prototipado de politicas de doble brazo: usar el modelo como linea base generalista para tareas de pick-and-place antes de adaptar a un embodiment propio.
- Investigacion en flow matching aplicado a control: estudiar el efecto del chunk de 50 pasos y el replay de 25 sobre la estabilidad del bucle de control.
- Comparacion de arquitecturas VLA: contrastar el rendimiento del backbone Qwen3-VL con experto MoE frente a alternativas densas en las mismas tareas RoboTwin.
- Validacion de integracion lerobot: emplear el manifiesto y el contrato de observacion/accion (14-D estado, 14-D accion, tres camaras a 256x256) como referencia para portar el modelo a otros pipelines.
- Docencia y divulgacion: reproducir una demo completa de manipulacion (por ejemplo, "place the empty cup on the cup mat") con un clip grabado y latencia medida.

## Benchmarks y rendimiento

| Tarea | Episodios | Exito | Latencia media por paso | Host |
|---|---|---|---|---|
| robotwin/place_empty_cup | 2 (semillas 0, 1) | 2/2 | 105 ms | RTX 5090, bf16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es el exito 2/2 en la tarea `place_empty_cup` con latencia de 105 ms por paso en bf16 sobre RTX 5090.

## Requisitos de hardware

- VRAM estimada: 12,8 GB en bf16; 25,5 GB en fp32.
- GPU recomendadas: RTX 5090 (verificado, 105 ms por paso), cualquier GPU con 16 GB o mas para incluir el renderizador SAPIEN en simulacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB (por ejemplo, RTX 4090, RTX 5090); el minimo estricto de pesos es 12,8 GB pero el entorno de simulacion exige margen adicional.
- Opciones de despliegue: lerobot >= 0.7 con `lerobot.policies.lingbot_vla_v2`, ejecucion en proceso mediante `openral_sim.policies.lingbot_vla_v2`; no requiere sidecar, Triton-MoE ni pin de `transformers==4.57`.
- Latencia y throughput: 105 ms por paso medidos en RTX 5090 con bf16; el manifiesto declara una latencia de referencia de 1500 ms y un minimo de 12,8 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-lingbot_vla_v2-aloha_agilex-robotwin (este) | 6,38 B | no disponible | VLA doble brazo RoboTwin 2.0 | apache-2.0 | Hugging Face (manifiesto OpenRAL) |
| lingbot-vla2-robotwin | 6,38 B | no disponible | VLA doble brazo RoboTwin 2.0 | apache-2.0 | Hugging Face (checkpoint fundacional, sidecar) |
| lingbot-vla-v2-6b-robotwin (upstream) | 6,38 B | no disponible | VLA doble brazo RoboTwin 2.0 | apache-2.0 | Hugging Face (checkpoint upstream) |

No se dispone en la informacion proporcionada de modelos alternativos de otros autores con los que comparar parametros, contexto o rendimiento. Las tres entradas anteriores son variantes del mismo modelo base y no constituyen una comparativa frente a terceros.

## Limitaciones y advertencias

- Solo soporta el embodiment `aloha_agilex` (AgileX Cobot Magic) en simulacion SAPIEN; no se documenta uso en robot real.
- El paquete contiene unicamente el manifiesto de OpenRAL; los pesos deben obtenerse del snapshot fijado `lerobot/lingbot_vla_v2_robotwin@54f79a4b...`.
- El modelo solo entiende instrucciones en ingles (`en`); no hay soporte multilingue documentado.
- La evaluacion publicada se limita a 2 episodios de una unica tarea (`place_empty_cup`); no hay evidencia de robustez en el resto de la familia RoboTwin.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de accion, el riesgo principal es la ejecucion de comandos incorrectos en el robot.
- La licencia apache-2.0 permite uso comercial de codigo y pesos, pero el uso en robot real requiere validacion propia de seguridad.
- Requiere GPU CUDA de al menos 16 GB para pesos bf16 mas el renderizador SAPIEN; por debajo de ese umbral no es desplegable en el flujo documentado.
- La torre de vision empaquetada en lerobot interpola embeddings posicionales con pesos fp32, lo que obliga a ejecutar bajo autocast bf16 y puede afectar a la reproducibilidad numerica exacta.
- No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de riesgos de generalizacion.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/OpenRAL/rskill-lingbot_vla_v2-aloha_agilex-robotwin
- Pesos en lerobot: https://huggingface.co/lerobot/lingbot_vla_v2_robotwin
- Checkpoint upstream: https://huggingface.co/robbyant/lingbot-vla-v2-6b-robotwin
- Paper: https://huggingface.co/papers/2607.06403
- Codigo: https://github.com/Robbyant/lingbot-vla-v2
- Variante fundacional OpenRAL: https://huggingface.co/OpenRAL/lingbot-vla2-robotwin
