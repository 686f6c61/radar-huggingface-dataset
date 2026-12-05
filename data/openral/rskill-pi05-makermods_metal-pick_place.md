# OpenRAL/rskill-pi05-makermods_metal-pick_place

## Resumen

rskill-pi05-makermods_metal-pick_place es un adaptador LoRA publicado por OpenRAL sobre el modelo base π0.5 de Physical Intelligence (referencia arXiv:2504.16054), orientado a una tarea concreta de manipulacion robotica: coger un cubo de una mesa y depositarlo en una marca. El adaptador lo entrena MakerMods sobre el brazo MakerMods Metal y OpenRAL lo empaqueta como "rSkill", un formato que anade un archivo `rskill.yaml` con la comprobacion de capacidades, las unidades fisicas (grados y recorrido de pinza), la base temporal de 30 Hz y la referencia a los pesos base para fusionar el LoRA en carga.

El modelo combina PaliGemma 3B como columna vertebral vision-lenguaje con un experto de accion basado en flow matching de 10 pasos de denoising. Recibe dos vistas RGB (camara fija `top` y camara de muneca `wrist`, ambas 480x640) y el estado articular de 7 dimensiones, y emite trozos de 50 acciones de posiciones articulares absolutas en grados mas el recorrido de pinza. El LoRA tiene rango 16 y alfa 32 sobre 76 capas lineales, con 3.195.904 parametros, y se fusiona en el base en tiempo de carga sin dependencia de peft.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo real de empaquetado reproducible de politicas VLA (vision-language-action) para un brazo concreto; por otro, sus propios resultados de evaluacion en gemelo MuJoCo son deliberadamente pesimistas (7 de 9 episodios ni siquiera levantan el cubo), lo que convierte al modelo en un caso de estudio sobre los limites de transferir politicas entrenadas con 100 episodios de teleoperacion a un simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: PaliGemma 3B (vision-lenguaje) + experto de accion flow matching (10 pasos de denoising) |
| Parametros totales | Base π0.5 de aproximadamente 3B mas LoRA de 3.195.904 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (unico dtype declarado); no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | permissive-research (pesos base de PI: uso comercial requiere acuerdo con el proveedor) |
| Formato de pesos | safetensors del base lerobot/pi05_base (14,5 GB fp32); adaptador LoRA de 12,8 MB con `adapter_config.json` y 152 tensores lora_A/lora_B |
| Entrada | `observation.images.top` (1,3,480,640), `observation.images.wrist` (1,3,480,640), `observation.state` (1,7), `task` (string) |
| Salida | Chunk de acciones (50,7): joint1..6 en grados + recorrido de pinza |
| Frecuencia | 30 Hz; chunk_size = n_action_steps = 50 |
| Normalizacion | Quantiles (estado y accion) |
| VRAM minima | 9,5 GB |
| Latencia declarada | 500 ms |
| Runtime | PyTorch, dtype bf16 |
| Libreria | lerobot |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno π0.5: un modelo vision-lenguaje PaliGemma de 3B parametros procesa las dos imagenes (redimensionadas con padding a 224x224 por lerobot) junto con la instruccion de tarea, y un experto de accion independiente genera las posiciones articulares mediante flow matching con 10 pasos de denoising. La salida es un chunk de 50 acciones de posiciones articulares absolutas que se reproduce completo antes de la siguiente inferencia, lo que reduce la frecuencia efectiva de inferencia respecto a los 30 Hz del dataset.

El entrenamiento del adaptador se realizo con lerobot durante 30.000 pasos, batch 1, optimizador AdamW con learning rate 2,5e-5, LoRA de rango 16 y alfa 32. El dataset `HappyEthan/metal_pick_place` contiene 100 episodios de teleoperacion real con 76.865 frames a 30 FPS sobre el robot `metal_follower` (licencia Apache-2.0). La fusion del LoRA se hace en fp32 con `W += 2.0 · B @ A` y un casteo final a bf16; el log del adaptador reporta 76 modulos fusionados y un cambio relativo maximo de peso del 5,2 %. Las capas objetivo son `q_proj` y `v_proj` de todas las capas de lenguaje de PaliGemma y del experto de accion, mas `action_in_proj`, `action_out_proj`, `time_mlp_in` y `time_mlp_out`. El adaptador rechaza cualquier configuracion que no sea LoRA plano, claves que no correspondan a pesos lineales objetivo o un base distinto de `lerobot/pi05_base`. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Manipulacion robotica pick-and-place: coger un cubo de una superficie de mesa y depositarlo en una marca, con las acciones `pick`, `place` y `pick_and_place`.
- Percepcion visual multi-vista: procesa simultaneamente una camara fija orientada a la mesa y una camara de muneca.
- Control articular absoluto: emite posiciones de joint1..6 en grados con los signos y ceros del URDF del brazo MakerMods Metal, mas el recorrido de pinza (0 a 125, aproximadamente 100 abierta y 2,5 cerrada).
- Conversion de unidades integrada: el codec convierte radianes a grados y la pinza normalizada [0 cerrado, 1 abierto] a recorrido en ambos sentidos, con recorte a apertura total si el recorrido supera 100.
- Seguimiento de instruccion en lenguaje natural: la tarea se especifica con la cadena de entrenamiento "Pick up the cube and place it at the marked location".
- Ejecucion en lazo cerrado con chunks de 50 acciones a 30 Hz.
- Capacidades generales de VLA heredadas del base π0.5: no se documentan en esta ficha tool calling, agentes multi-paso, matemáticas ni vision general fuera del dominio de manipulacion.

## Casos de uso

- Pick-and-place de laboratorio: el modelo sirve como politica de referencia para tareas de coger y colocar un cubo en una mesa con el brazo MakerMods Metal, usando las dos vistas RGB y el estado articular a 30 Hz. Es adecuado porque el contrato de observacion y accion esta completamente especificado.
- Banco de pruebas de transferencia sim-a-real: al incluir un gemelo MuJoCo y resultados de evaluacion publicados, permite medir la brecha entre teleoperacion real y simulacion antes de desplegar en hardware.
- Base para fine-tuning con LoRA: el adaptador es un ejemplo reproducible de entrenamiento LoRA (r=16, alfa=32, 30.000 pasos, batch 1) sobre π0.5, util para equipos que quieran replicar el pipeline con sus propios datos.
- Validacion de empaquetado rSkill: el repositorio demuestra como declarar unidades, frecuencia, comprobacion de capacidades y referencia a pesos base en un `rskill.yaml`, lo que facilita la integracion en orquestadores de habilidades roboticas.
- Prototipado de control articular absoluto: el modelo emite posiciones articulares en grados con los ceros del URDF, lo que simplifica la integracion con controladores que esperan consignas absolutas en lugar de incrementos.
- Docencia e investigacion en VLA: con 100 episodios y un unico objeto, es un caso acotado para estudiar el efecto del tamano de dataset y de la fusion LoRA en el exito de la tarea.
- Evaluacion de limites de politicas de imitacion: los resultados publicados (7 de 9 episodios sin levantar el cubo) lo convierten en un ejemplo util para discutir cuando una politica entrenada con pocos datos no generaliza.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son los del gemelo MuJoCo (layout A2, 9 episodios de benchmark):

| Metrica | Resultado |
|---|---|
| Episodios evaluados | 9 |
| Episodios con exito completo | 0 |
| Mejor episodio (seed 2) | Parcial: levanta el cubo y lo deposita a 2,6 cm de la marca, 16 % de solapamiento |
| Episodios que no levantan el cubo | 7 de 9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM minima declarada: 9,5 GB en bf16 para inferencia.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, una RTX 4090 (24 GB) o una A100/H100 cubren el requisito con holgura. Una GPU consumer de 12 GB o mas deberia ser suficiente en bf16, aunque no esta confirmado en la model card.
- Cabe en GPU consumer: si, segun el minimo de 9,5 GB, en tarjetas de 12 GB o superiores.
- Opciones de despliegue: el paquete usa PyTorch y la libreria lerobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 500 ms por inferencia, con chunks de 50 acciones a 30 Hz (el chunk cubre aproximadamente 1,67 s de ejecucion, por lo que la inferencia de 500 ms deja margen dentro del chunk).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-pi05-makermods_metal-pick_place | ~3B + LoRA 3,2M | No disponible | 0/9 exitos en MuJoCo; mejor episodio parcial a 2,6 cm | permissive-research (comercial requiere acuerdo) | Hugging Face, 0 descargas |
| lerobot/pi05_base | ~3B | No disponible | No disponible en esta ficha | Segun PI (no detallada aqui) | Hugging Face |
| makermods/pi05_metal_pick_place_lora | LoRA 12,8 MB | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos VLA en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en simulacion: 7 de 9 episodios del benchmark MuJoCo no levantan el cubo y ninguno completa la tarea; el mejor caso queda a 2,6 cm de la marca con 16 % de solapamiento.
- Entrenado con solo 100 episodios de teleoperacion real, lo que limita la generalizacion a variaciones de posicion, iluminacion u objetos.
- Dominio muy estrecho: un unico objeto (cubo), una unica escena (tabletop) y un unico embodiment (brazo MakerMods Metal).
- Idioma: solo ingles; la instruccion de tarea debe coincidir con la cadena de entrenamiento.
- Licencia permissive-research: los pesos base de Physical Intelligence requieren un acuerdo con el proveedor para uso comercial.
- Dependencia estricta del base `lerobot/pi05_base` en la revision fijada; el adaptador rechaza otros bases.
- Unidades y convenciones especificas: grados con signos y ceros del URDF, pinza como recorrido 0-125; un uso incorrecto del codec produce acciones invalidas.
- Riesgo de alucinacion visual y de acciones fuera de rango: no se documentan salvaguardas mas alla del recorte de la pinza a apertura total.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del gemelo MuJoCo.
- El repositorio no incluye pesos (0,0 GB): solo apunta al LoRA y al base, por lo que la disponibilidad depende de esos repositorios externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-pi05-makermods_metal-pick_place
- LoRA de MakerMods: https://huggingface.co/makermods/pi05_metal_pick_place_lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/HappyEthan/metal_pick_place
- Paper π0.5: https://arxiv.org/abs/2504.16054
- Video de rollout en MuJoCo (parcial): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/simulation/metal-pick-place_pi05-metal-pick-place_fail/full.mp4
