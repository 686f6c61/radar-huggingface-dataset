# Xylolabs/SmolVLA-base-DX-M1

## Resumen

SmolVLA-base-DX-M1 es una compilación de grafos DXNN del modelo lerobot/smolvla_base, empaquetada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 a través del runtime dx-open-runtime. Se trata de un modelo de visión-lenguaje-acción (VLA) orientado a robótica de borde, que transforma observaciones multimodales (dos cámaras, prompt textual y estado articular) en chunks de 50 acciones articulares.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino una cuantización y compilación específica de hardware: las capas lineales del codificador visual, el modelo de lenguaje y el experto de acción se ejecutan en la NPU como 198 grafos INT8 con pesos GPTQ de 8 bits, mientras que la atención, las normalizaciones y el bucle de flow-matching permanecen en el host. El resultado es un despliegue de robótica de bajo consumo sobre una tarjeta M.2, con una huella de 349 MiB en la NPU y 67 MiB de pico en memoria del host.

El modelo hereda la arquitectura y los pesos de lerobot/smolvla_base, por lo que sus capacidades lingüísticas y de razonamiento son las del modelo base; esta variante aporta exclusivamente la ruta de ejecución optimizada para DX-M1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de SmolVLA; codificador visual, modelo de lenguaje y experto de acción con capas lineales cuantizadas, más módulo de flow-matching para generación de acciones |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 con pesos GPTQ de 8 bits para las capas lineales; activaciones FP32 en el host; opción de doble pasada (twopass) sobre entrada de 8 bits y su residuo de redondeo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (198 grafos INT8) para la NPU, más pesos y artefactos del runtime en el repositorio; tamaño del repo 0.6 GB |

## Arquitectura y entrenamiento

SmolVLA-base-DX-M1 no es un modelo entrenado de nuevo, sino una recompilación del checkpoint lerobot/smolvla_base (commit 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6). La arquitectura subyacente es un VLA compuesto por un codificador visual que procesa dos fotogramas de cámara, un modelo de lenguaje que consume el prompt tokenizado y un experto de acción que genera las acciones; la generación de acciones se realiza mediante un bucle de flow-matching con 10 pasos de denoising que produce chunks de 50 acciones.

La innovación técnica de esta variante es la partición de cómputo entre NPU y host: las capas lineales de los tres componentes (codificador visual, lenguaje y experto de acción) se despliegan como 198 grafos INT8 con pesos GPTQ de 8 bits, mientras que la atención, las normalizaciones y el bucle de flow-matching se ejecutan en el host. El modelo incluye además un plan opcional de doble pasada (`plans/plan-qkv/twoplane.txt`) que ejecuta cada proyección qkv y cada down projection del feed-forward dos veces, sobre la entrada de 8 bits y sobre su residuo de redondeo, a cambio de un 46 % más de tiempo por chunk. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de acciones robóticas: produce chunks de 50 × 6 valores FP32 en grados para las articulaciones y en porcentaje para el gripper, a partir de dos fotogramas RGB, prompt textual y estado articular.
- Percepción visual multimodal: consume dos cámaras RGB a tamaño nativo como parte de la observación.
- Condicionamiento por lenguaje: acepta prompts tokenizados mediante `pack/tokenizer.json`.
- Ejecución en NPU de borde: inferencia sobre DEEPX DX-M1 mediante dx-open-runtime y el driver dxm1-open.
- Evaluación integrada: el runtime incluye modo `--score` para comparar contra la política PyTorch FP32 sobre el conjunto `eval/` (64 observaciones SO-100).
- Modo de doble pasada opcional para mayor precisión numérica (64/64 casos, L2 relativo medio 0.0033, error máximo 7.1°).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o generación de código en la información proporcionada.

## Casos de uso

- Control de brazos robóticos SO-100 en borde: el modelo genera chunks de 50 acciones articulares en 1.35 s sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4), lo que permite cerrar el bucle de control en un robot de bajo coste sin GPU dedicada.
- Despliegue en robots móviles o embebidos con restricción térmica: el benchmark se midió en rondas que arrancan a 70 °C o menos, con 349 MiB de grafos en la NPU y 67 MiB de pico en el host, lo que encaja en plataformas con presupuesto de memoria y potencia reducidos.
- Manipulación con gripper en tareas de pick-and-place: las acciones se emiten en grados por articulación y porcentaje de gripper, directamente consumibles por el controlador del robot sin postprocesado.
- Evaluación offline de políticas VLA: el runtime permite ejecutar `--obs` sobre el conjunto `eval/` y puntuar con `--score` contra PyTorch FP32, útil para validar cuantizaciones antes de desplegar en hardware.
- Investigación en cuantización GPTQ para robótica: el repositorio expone los planes de compilación (`plans/plan-qkv/twoplane.txt`) y los grafos, lo que facilita estudiar el compromiso entre precisión y latencia (63/64 casos a 1.35 s frente a 64/64 a 1.97 s).
- Integración en pipelines de robótica con LeRobot: al derivar de lerobot/smolvla_base, el formato de observaciones (frames RGB, token IDs, estado articular, ruido inicial opcional) es compatible con el ecosistema LeRobot.
- Prototipado de control por lenguaje en laboratorio: el prompt tokenizado permite condicionar la política con instrucciones textuales, adecuado para experimentos de imitación condicionada por lenguaje.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`. Un chunk son 50 acciones con 10 pasos de denoising a partir de dos fotogramas de cámara, el prompt y el estado articular; los tiempos son la media de 40 chunks en rondas que arrancan a 70 °C o menos. La precisión se mide contra la política PyTorch FP32 sobre las 64 observaciones SO-100 de `eval/`; un caso pasa si sus 5 primeras acciones están dentro de 2° por articulación y 5 puntos en el gripper.

| Metrica | Valor |
|---|---|
| Chunk de acciones | 1.35 s (rango 1.28 a 1.42 s) |
| Desglose prefijo visión / lenguaje / experto de acción | 0.89 / 0.14 / 0.32 s |
| Casos que pasan | 63/64 |
| Error L2 relativo medio del chunk | 0.0099 |
| Peor error en cualquier chunk | 21.7° (shoulder lift) |
| Grafos en la tarjeta | 349 MiB |
| Memoria del host, pico | 67 MiB |
| Tiempo de cómputo en NPU | 0.21 s (de 1.02 s en llamadas NPU; el resto es movimiento de activaciones FP32 por PCIe) |
| Modo doble pasada | 64/64 casos, L2 relativo medio 0.0033, peor error 7.1°, 1.97 s por chunk (+46 %) |

El caso fallido es el episodio 6, frame 0, y falla en shoulder lift. No se han publicado resultados de benchmarks en la información disponible para tareas de lenguaje (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 (M.2, PCIe Gen3 x4), con 349 MiB de grafos cargados en la tarjeta.
- Memoria del host: pico de 67 MiB durante la inferencia.
- Host de referencia: Ryzen 5 9600X con driver `dxm1-open 3.2.2`; el runtime se compila con Rust (`cargo build --release --manifest-path runtime/Cargo.toml`) sobre Linux.
- GPU: no se requiere GPU; no aplica el cálculo de VRAM para este despliegue.
- Cabe en GPU consumer: no aplica, el destino es la NPU DX-M1.
- Opciones de despliegue: dx-open-runtime (binario `dx_open_vla`) con el driver dxm1-open; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia: 1.35 s por chunk de 50 acciones (10 pasos de denoising); 0.21 s de cómputo efectivo en NPU y el resto dominado por transferencia de activaciones FP32 por PCIe.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-base-DX-M1 | No disponible | No disponible | 63/64 casos, L2 0.0099, 1.35 s/chunk en DX-M1 | Apache 2.0 | Hugging Face (repo 0.6 GB) |
| lerobot/smolvla_base | No disponible | No disponible | Política PyTorch FP32 de referencia (base de la comparación) | Apache 2.0 | Hugging Face |
| Otras políticas VLA (p. ej. familias abiertas tipo OpenVLA o RT-2) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con lerobot/smolvla_base, del que este modelo es una cuantización y compilación: la variante DX-M1 reproduce la política FP32 en 63 de 64 casos con un error L2 relativo medio de 0.0099 y un peor error de 21.7°, a cambio de ejecutarse en una NPU de borde en 1.35 s por chunk. No se dispone de datos comparativos con otras familias VLA en la información proporcionada.

## Limitaciones y advertencias

- Precisión: un caso de 64 falla en shoulder lift con un peor error de 21.7°; para aplicaciones que exijan tolerancias estrictas puede ser necesario activar el modo de doble pasada (64/64, peor error 7.1°), con un coste del 46 % en latencia.
- Cuello de botella de comunicación: de los 1.02 s en llamadas NPU, solo 0.21 s son cómputo; el resto es transferencia de activaciones FP32 por PCIe Gen3 x4, por lo que el rendimiento depende del ancho de banda del bus.
- Dependencia de hardware y software: requiere una NPU DEEPX DX-M1, el driver dxm1-open y dx-open-runtime en el commit c2c0b31 o posterior; no es portable a GPU sin recompilar.
- Licencia: Apache 2.0, según lo declarado para lerobot/smolvla_base; se recomienda revisar el archivo NOTICE del repositorio.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Alucinación: no se documenta evaluación de alucinación; el modelo es una política de acción, no un generador de texto libre.
- Idiomas y contexto: no disponibles; el condicionamiento textual depende del tokenizador de SmolVLA y de su modelo de lenguaje base.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Robustez fuera de distribución: los benchmarks se limitan a 64 observaciones SO-100; no hay datos sobre generalización a otras morfologías de robot o condiciones de iluminación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Documentación de `dx_open_vla`: https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime#dx_open_vla
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (dentro del repositorio de Hugging Face)
- Licencia: LICENSE (dentro del repositorio de Hugging Face)
- Aviso legal: NOTICE (dentro del repositorio de Hugging Face)
