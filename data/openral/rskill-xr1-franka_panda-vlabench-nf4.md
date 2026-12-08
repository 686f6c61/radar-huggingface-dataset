# OpenRAL/rskill-xr1-franka_panda-vlabench-nf4

## Resumen

OpenRAL/rskill-xr1-franka_panda-vlabench-nf4 es un paquete de habilidad (rskill) para robótica publicado por OpenRAL que envuelve el checkpoint XR-1 de Xiaomi Robotics ajustado al benchmark VLABench sobre el embodiment Franka Panda. Se trata de un modelo visión-lenguaje-acción (VLA) de 5.053.149.696 parámetros en formato safetensors (la model card cita 5,44B para el modelo base XR-1 5B), distribuido con pesos cuantizados en NF4 de 4 bits y licencia Apache-2.0. Resuelve el problema de conectar un policy preentrenado de Xiaomi con el contrato de observación y acción concreto del simulador VLABench.

La relevancia de este artefacto es de integración: no aporta un modelo nuevo, sino un empaquetado reproducible que define el orden de cámaras, la normalización de estado efector final, la integración de deltas relativos a objetivos absolutos y la replanificación cada cinco acciones. El tamaño del repositorio es de 3,2 GB y las descargas registradas son 24, lo que sitúa el paquete en una fase temprana de adopción.

El modelo consume tres vistas RGB de 480x480 (frontal, segunda y muñeca) más un estado de 7 dimensiones (XYZ, Euler, pinza) y emite chunks de 10 acciones de 7 dimensiones. Está pensado para evaluación en simulador y despliegue en hosts modestos: la propia model card reporta ejecución en una RTX 4070 Laptop de 8 GB con 3,66 GiB de VRAM de proceso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de XR-1 5B; detalles internos de la arquitectura no disponibles |
| Parámetros totales | 5.053.149.696 (safetensors); la model card cita 5,44B para el modelo base |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NF4 (4 bits) como variante `int4`; el paquete abierto carga fp32, fp16 y bf16; int8, fp8, int4/NF4 y nvfp4 requieren OpenRAL Pro |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB); pack NF4 pre-cuantizado para la variante `int4` |
| Pipeline | robotics |
| Embodiment | `franka_panda` (Franka Panda en VLABench) |
| Entrada | 3 RGB 480x480 (`camera1` frontal, `camera2` base/segunda, `camera3` muñeca) + `observation.state` (7,) |
| Salida | chunk de acciones (10, 7): pose absoluta integrada + pinza |
| Runtime | PyTorch sidecar, dtype bf16 (variante `int4` = NF4 pre-cuantizado) |
| VRAM mínima declarada | 4,0 GB |
| Presupuesto de latencia | 2000 ms por chunk |
| Uso comercial | permitido (`is_commercial_use_allowed: yes`) |

## Arquitectura y entrenamiento

El paquete es un wrapper de OpenRAL sobre el checkpoint `XiaomiRobotics/Xiaomi-Robotics-1-VLABench` (commit fijado `2dfc33b`), un VLA de la familia XR-1 de Xiaomi Robotics con 5,44B parámetros según la model card. La información disponible no detalla la arquitectura interna (composición de torre visual, encoder de lenguaje, cabeza de acciones, uso de attention linear o decodificación especulativa); únicamente se confirma que requiere código custom de Transformers y que la carga exige `OPENRAL_ALLOW_REMOTE_CODE=1`. Los datos de entrenamiento corresponden a VLABench.

La innovación relevante está en la capa de integración, no en el modelo. El sidecar recibe el estado relativo de 7 dimensiones del efector final, XR-1 predice diez deltas de 7 dimensiones, OpenRAL los integra en objetivos absolutos que consume VLABench y ejecuta cinco antes de replanificar. El escalar de pinza usa el umbral 0,2 de Xiaomi y se mapea a comandos normalizados cerrado/abierto de OpenRAL. El orden de cámaras es crítico y replica el evaluador de Xiaomi: `camera1=front` (índice bruto 2), `camera2=base/second` (índice bruto 0), `camera3=wrist` (índice bruto 3), sin volteo de fotogramas (`flip_180: false`).

El pack NF4 se exportó desde el BF16 fijado y se verificó bit-idéntico al NF4 en tiempo de ejecución sobre la misma entrada con semilla (MAE=0, error máximo=0). En el host de referencia, la inicialización del policy bajó de aproximadamente 18,0 s a 10,1 s. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Manipulación robótica de tipo grasp, pick y place sobre frutas y objetos de sobremesa en escenas VLABench.
- Política visión-lenguaje-acción que combina tres vistas RGB simultáneas con estado propioceptivo del efector final.
- Predicción de chunks de acción de 10 pasos con replanificación cada 5 acciones.
- Control de pinza mediante umbral escalar (0,2) mapeado a comandos normalizados.
- Integración de deltas relativos en objetivos absolutos de pose, compatible con el contrato de VLABench.
- Ejecución en tiempo real con presupuesto de latencia de 2000 ms por chunk (medido: 0,81 s en escena real caliente sobre RTX 4070 Laptop).
- Cuantización NF4 pre-empaquetada para reducir VRAM y tiempo de inicialización.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso genérico, matemáticas, generación de código ni multimodalidad de audio.

## Casos de uso

- Evaluación reproducible de políticas VLA en VLABench: el paquete fija commits, orden de cámaras y contrato de observación, de modo que dos equipos obtienen la misma configuración de entrada y pueden comparar resultados sin divergencias de preprocesado.
- Investigación en manipulación con Franka Panda en simulación: permite entrenar o ajustar variantes sobre el mismo embodiment y contrastar contra un baseline XR-1 con integración ya resuelta.
- Prototipado en hardware de consumo: con 3,66 GiB de VRAM de proceso medidos en una RTX 4070 Laptop de 8 GB, un investigador puede iterar sobre políticas VLA sin acceso a clústeres.
- Despliegue en robótica embebida: la model card reporta una ejecución en bucle cerrado en Jetson Thor (400 pasos, semillas 0–4) con éxito en 3 de 5 episodios a unos 150 pasos cada uno, lo que sirve como prueba de viabilidad en plataformas de borde.
- Benchmarking interno de pipelines de cuantización: al estar verificado el pack NF4 como bit-idéntico al runtime, sirve para medir el impacto de la cuantización en latencia de inicialización (18,0 s a 10,1 s) sin confundirlo con cambios de precisión.
- Integración en un stack de agentes robóticos: el rol `s1` y el manifiesto del paquete permiten encadenarlo como etapa de percepción-acción dentro de un pipeline mayor orquestado por OpenRAL.
- Docencia y demostraciones: el paquete incluye un rollout de ejemplo en vídeo y un comando `just` de arranque rápido, útil para mostrar el ciclo observación-acción de un VLA en clase o en talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el paquete no incluye puntuación hasta que se complete una ejecución real en simulador. Los datos de ejecución reportados son comprobaciones locales, no puntuaciones de benchmark:

| Métrica | Valor | Contexto |
|---|---|---|
| VRAM de proceso | 3,66 GiB | RTX 4070 Laptop 8 GB, NF4 |
| Latencia primer chunk sintético | 1,35 s | RTX 4070 Laptop 8 GB |
| Latencia chunk real caliente | 0,81 s | RTX 4070 Laptop 8 GB |
| Inicialización del policy (NF4 pre-empaquetado) | 10,1 s | Host de referencia |
| Inicialización del policy (BF16) | ~18,0 s | Host de referencia |
| Éxito en bucle cerrado | 3/5 episodios (~150 pasos) | Jetson Thor, 400 pasos, semillas 0–4 |

## Requisitos de hardware

- VRAM mínima declarada por el autor: 4,0 GB. Medición real en NF4: 3,66 GiB de VRAM de proceso.
- Cabe en GPU de consumo: verificado en RTX 4070 Laptop de 8 GB. Por el consumo medido, es viable en tarjetas de 6–8 GB; no se documenta prueba en GPUs de 4 GB.
- GPUs de gama alta (A100, H100) no aportan ventaja funcional documentada para este paquete, dado el tamaño del modelo y el presupuesto de latencia de 2000 ms; no hay datos de throughput en esas plataformas.
- Plataforma de borde: ejecución validada en Jetson Thor con NF4 a través de OpenRAL Pro.
- Opciones de despliegue: sidecar PyTorch de OpenRAL (runtime declarado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de política robótica y no de generación de texto.
- Latencia: 0,81 s por chunk en escena real caliente y 1,35 s en el primer chunk sintético sobre RTX 4070 Laptop; el presupuesto del manifiesto es de 2000 ms por chunk.
- Requisito de software: `OPENRAL_ALLOW_REMOTE_CODE=1` para cargar el código custom de Transformers del checkpoint.
- La variante `int4` (NF4) requiere OpenRAL Pro; la ejecución abierta usa bf16 desde el checkpoint upstream fijado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRAL/rskill-xr1-franka_panda-vlabench-nf4 | 5,05B (safetensors); 5,44B según model card | no disponible | VLA para Franka Panda en VLABench, wrapper con contrato de observación/acción | apache-2.0 | Hugging Face, 24 descargas |
| XiaomiRobotics/Xiaomi-Robotics-1-VLABench | 5,44B | no disponible | Checkpoint upstream XR-1 5B ajustado a VLABench | apache-2.0 | Hugging Face |
| OpenRAL/rskill-xr1-franka_panda-vlabench (bf16) | mismo modelo base | no disponible | Variante sin cuantizar del mismo paquete | apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos VLA comparables (por ejemplo, familias tipo RT-2, OpenVLA u Octo) con parámetros, contexto o rendimiento verificables, por lo que la comparación se limita a las variantes del propio XR-1.

## Limitaciones y advertencias

- No hay puntuación de benchmark publicada; el propio autor advierte que la evaluación valida ejecución, no éxito de tarea ni la puntuación de Xiaomi.
- El resultado de 3/5 episodios en Jetson Thor es una comprobación local con 5 semillas, sin significación estadística suficiente para inferir robustez.
- El modelo solo declara soporte de inglés (`en`); no se documenta comportamiento multilingüe.
- La variante NF4 no es usable con el paquete abierto: requiere OpenRAL Pro, lo que introduce una dependencia de licencia comercial ajena a la Apache-2.0 de los pesos.
- La carga exige ejecutar código remoto (`OPENRAL_ALLOW_REMOTE_CODE=1`), lo que implica riesgos de seguridad en entornos de producción y obliga a auditar el código custom del checkpoint.
- El orden de cámaras y la ausencia de volteo son críticos; un error en el mapeo de índices invalida silenciosamente las predicciones sin fallo explícito.
- La ejecución completa requiere el bundle de assets externo de VLABench, que no se distribuye con el paquete.
- El ámbito de habilidad es estrecho: grasp, pick y place sobre frutas y objetos de sobremesa en escenas VLABench; no se documenta generalización a otros entornos u objetos.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución para este policy; al ser un modelo de acción, el riesgo se traduce en acciones físicas incorrectas más que en texto erróneo.
- El paquete tiene 24 descargas y 0 likes, con una validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-xr1-franka_panda-vlabench-nf4
- Modelo base: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-VLABench
- Paper Xiaomi-Robotics-1: https://arxiv.org/abs/2607.15330
- Vídeo de rollout de ejemplo (VLABench select_fruit): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/vlabench-select-fruit_xr1-nf4_fail/full.mp4
- Póster del rollout: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/vlabench-select-fruit_xr1-nf4_fail/poster.jpg
- Configuración de escena referenciada: `scenes/benchmark/vlabench_select_fruit.yaml`
- Documentación de compatibilidad VLA referenciada: `docs/reference/vla_compatibility.md`
