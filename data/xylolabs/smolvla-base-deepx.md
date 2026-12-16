# Xylolabs/SmolVLA-base-DEEPX

## Resumen

SmolVLA-base-DEEPX es una conversión a grafos DXNN del modelo de visión-lenguaje-acción (VLA) lerobot/smolvla_base, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. Se trata de un modelo de robótica que, a partir de dos fotogramas de cámara, un prompt textual y el estado articular del robot, genera un chunk de 50 acciones (6 valores FP32 en grados, con el gripper en porcentaje) mediante un bucle de flow matching con 10 pasos de denoising.

La relevancia de esta versión radica en que traslada la inferencia de un VLA completo a una NPU de borde: las capas lineales del codificador visual, el modelo de lenguaje y el experto de acción se ejecutan en la NPU como 198 grafos INT8 con pesos GPTQ de 8 bits, mientras el host codifica las entradas a 8 bits y ejecuta la atención, las normalizaciones y el bucle de flow matching. El paquete ocupa 1,1 GB en el repositorio y los grafos en tarjeta 349 MiB, con un pico de 60 MiB de memoria en host.

La licencia es Apache 2.0, heredada de lerobot/smolvla_base. El proyecto es independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) SmolVLA: codificador visual + modelo de lenguaje + experto de acción con flow matching; inferencia en NPU como 198 grafos DXNN |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 con pesos GPTQ de 8 bits (lineales en NPU); opción de dos planos (residual de redondeo) en proyecciones qkv y down de feed-forward |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (INT8/GPTQ) + `pack/` con tokenizer y configuración; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es lerobot/smolvla_base, un VLA compuesto por un codificador visual, un modelo de lenguaje y un experto de acción que genera trayectorias mediante flow matching. En esta conversión, las capas lineales de los tres componentes se compilan a 198 grafos DXNN ejecutables en la NPU DX-M1 con pesos cuantizados a INT8 mediante GPTQ; el host se encarga de la codificación de entradas a 8 bits, la atención, las normalizaciones y el bucle iterativo de flow matching (10 pasos de denoising para producir un chunk de 50 acciones).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta versión es la ejecución híbrida NPU/host con entradas cruzando PCIe como códigos de 8 bits (cambio introducido el 2026-12-16 que redujo el tiempo por chunk de 1,31 s a 1,11 s con acciones bit-idénticas), además de la opción de dos planos que añade el residual de redondeo como segundo plano de 8 bits en las proyecciones qkv y down de feed-forward.

## Capacidades

- Generación de chunks de acción robótica: 50 acciones × 6 valores FP32 en grados (gripper en porcentaje) a partir de dos fotogramas RGB, prompt textual y estado articular.
- Control de robots manipuladores tipo SO-100 (el conjunto de evaluación contiene 64 observaciones de SO-100).
- Condicionamiento por lenguaje natural mediante IDs de token del tokenizer incluido en `pack/tokenizer.json`.
- Ejecución en NPU de borde DEEPX DX-M1 con runtime dx-open-runtime (Rust, Linux).
- Evaluación integrada: el binario `dx_open_vla` permite ejecutar y puntuar el conjunto `eval/`.
- Modo de dos planos opcional para mayor precisión (64/64 casos frente a 63/64, con un 21 % más de latencia).
- No se documentan capacidades de tool calling, agentes multi-paso, visión generalista ni multilingüismo más allá del condicionamiento por prompt del VLA.

## Casos de uso

- Manipulación robótica de brazos SO-100 en laboratorio: el modelo genera chunks de 50 acciones a partir de dos cámaras y el estado articular, adecuado para políticas de imitación en robots de bajo coste.
- Control de robots en el borde sin GPU: al ejecutarse en una NPU DX-M1 M.2 (PCIe Gen3 x4) con 349 MiB de grafos y 60 MiB de memoria de host, encaja en plataformas embebidas con presupuesto térmico y energético reducido.
- Evaluación reproducible de políticas VLA: el repositorio incluye 64 observaciones en `eval/` y un modo `--score` que compara contra la política PyTorch FP32 con umbral de 2° por articulación (5 puntos en el gripper).
- Integración en pipelines de robótica con condicionamiento por lenguaje: el prompt textual permite seleccionar tareas sin reentrenar, usando los IDs de token del tokenizer incluido.
- Despliegue en estaciones de trabajo Linux con runtime propio: el flujo de compilación con Cargo y el binario `dx_open_vla` permiten reproducir la inferencia y auditar la latencia por etapa (visión 0,72 s, prefijo de lenguaje 0,11 s, experto de acción 0,28 s).
- Aplicaciones de investigación en flow matching para acción: la opción de dos planos permite estudiar el compromiso precisión/latencia (error L2 relativo medio 0,0034 frente a 0,0099, a cambio de +21 % de tiempo por chunk).

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`. Un chunk son 50 acciones con 10 pasos de denoising desde dos fotogramas, el prompt y el estado articular; tiempos medios de 40 chunks en rondas que arrancan a 70 °C o menos. La precisión se compara contra la política PyTorch FP32 sobre las 64 observaciones SO-100 de `eval/`; un caso pasa si sus 5 primeras acciones están dentro de 2° por articulación (5 puntos en el gripper).

| Métrica | Valor |
|---|---:|
| Chunk de acción | 1,11 s (rango 1,08 a 1,22 s) |
| Visión / prefijo de lenguaje / experto de acción | 0,72 / 0,11 / 0,28 s |
| Casos que pasan | 63/64 |
| Error L2 relativo medio | 0,0099 |
| Peor error en cualquier chunk | 21,7° (shoulder lift) |
| Grafos en la tarjeta | 349 MiB |
| Memoria de host, pico | 60 MiB |
| Opción de dos planos: casos que pasan | 64/64 |
| Opción de dos planos: error L2 relativo medio | 0,0034 |
| Opción de dos planos: peor error | 4,4° |
| Opción de dos planos: tiempo por chunk | 1,34 s (+21 %) |

El episodio 6, fotograma 0, falla en shoulder lift.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con driver `dxm1-open 3.2.2` o superior; los grafos ocupan 349 MiB en la tarjeta.
- Host Linux x86-64 (el benchmark usa Ryzen 5 9600X) con 60 MiB de memoria de host en pico; no se especifica RAM total ni VRAM porque la inferencia no usa GPU.
- No es un modelo para GPU de consumo: requiere la NPU DX-M1 y el runtime dx-open-runtime (compilado con Cargo, commit `a4cf0ff` o posterior).
- Despliegue: binario `dx_open_vla` del repositorio dx-open-runtime; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,11 s por chunk de 50 acciones (10 pasos de denoising); desglose por etapa 0,72 s visión, 0,11 s prefijo de lenguaje, 0,28 s experto de acción. Throughput no disponible.
- Repositorio de 1,1 GB en disco para pesos, grafos y conjunto de evaluación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Ejecución |
|---|---|---|---|---|---|
| SmolVLA-base-DEEPX | VLA en grafos DXNN para NPU DX-M1 | no disponible | no disponible | Apache 2.0 | NPU DX-M1 + host Linux |
| lerobot/smolvla_base | VLA original en PyTorch | no disponible | no disponible | Apache 2.0 | GPU/CPU con PyTorch |
| Otros VLA de robótica (p. ej. familias OpenVLA o pi0) | VLA en PyTorch | no disponible en la información proporcionada | no disponible | no disponible | GPU |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único punto de referencia directo es el propio modelo base lerobot/smolvla_base en FP32, frente al cual esta versión logra 63/64 casos dentro de tolerancia con un error L2 relativo medio de 0,0099.

## Limitaciones y advertencias

- Un caso de los 64 falla (episodio 6, fotograma 0, en shoulder lift) y el peor error por chunk alcanza 21,7° en esa articulación; la opción de dos planos lo reduce a 4,4° pero aumenta la latencia un 21 %.
- La cuantización INT8/GPTQ introduce desviaciones frente a la política FP32; el error L2 relativo medio es 0,0099 en el modo por defecto.
- Dependencia estricta de hardware y software: NPU DEEPX DX-M1, driver `dxm1-open` y runtime dx-open-runtime en un commit concreto; no hay rutas de despliegue alternativas documentadas.
- El proyecto es independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio robótico SO-100; el modelo está orientado a una tarea y morfología concretas.
- Licencia Apache 2.0 heredada de lerobot/smolvla_base; deben respetarse las condiciones de atribución del modelo base y el archivo NOTICE.
- No hay información sobre robustez ante cambios de iluminación, oclusiones o configuraciones de cámara distintas de las del conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Documentación de dx_open_vla: https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime#dx_open_vla
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio del modelo)
- Licencia: LICENSE (incluido en el repositorio del modelo)
