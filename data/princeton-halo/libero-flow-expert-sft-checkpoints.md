# princeton-halo/libero-flow-expert-sft-checkpoints

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo al uso, sino una coleccion de checkpoints intermedios de un "experto de flujo" (flow-matching action expert) entrenado por Princeton Halo para control robótico en los entornos LIBERO-Object y LIBERO-Spatial. Cada experto es una cabeza de accion ligera (unos 27 millones de parametros) que se acopla a un backbone de vision-lenguaje congelado: por un lado Ministral 3 3B Instruct y, por otro, la release GEM-4-VLA de LIBERO-Object (construida sobre Gemma-4-E2B). El experto lee los estados ocultos de una capa intermedia del backbone y genera acciones mediante flow matching, mientras el backbone permanece intacto.

El repositorio forma parte de la participacion de Princeton Halo en la White Circle Halo Competition. Su interes tecnico esta en que publica la evolucion del entrenamiento cada 1.000 pasos (de `expert-1000` a `expert-10000`, mas `final` en el paso 10.140), junto con la receta de SFT, las metricas de perdida en validacion y las huellas sha256 de cada checkpoint. Esto permite estudiar como converge un experto de flujo sobre representaciones congeladas y elegir un punto de partida para un posterior ajuste por refuerzo.

La relevancia practica es acotada: son checkpoints de investigacion para robótica simulada, no un modelo listo para produccion. El propio autor advierte que ninguno de los checkpoints de este repositorio se ha evaluado en bucle cerrado, y que la perdida en validacion no correlaciona con la tasa de exito en simulador. La licencia es Apache 2.0 y el tamaño total del repositorio es de 2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching action expert (transformer de 6 capas) sobre backbone VLM congelado; vision-lenguaje-accion |
| Parametros totales | 27.570.183 (experto `ministral-sft`); 26.783.751 (experto `gemma-4-sft`); el backbone se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el experto opera sobre 13 tokens y ventanas de accion) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`flow_heads.safetensors`), mas `config.json` y `conditioning.json` |

Detalles adicionales del experto: 6 capas, anchura 512, 8 cabezas, MLP de anchura 2048, sobre 13 tokens. El backbone `ministral-sft` lee los estados ocultos tras la capa 13 de 26, con fotogramas a 280 px. El backbone `gemma-4-sft` lee los estados ocultos tras la capa 15 de 35, mas la salida de la propia cabeza de accion de la release.

## Arquitectura y entrenamiento

La arquitectura separa representacion y accion. Un backbone de vision-lenguaje (Ministral 3 3B Instruct o Gemma-4-E2B via GEM-4-VLA) procesa observaciones y contexto y permanece congelado en bf16, sin retropropagacion. Sobre sus estados ocultos se entrena un experto de flujo en fp32 que modela la distribucion de acciones mediante flow matching. El experto incluye la proyeccion de las caracteristicas del backbone y normaliza estados y acciones con cotas q01/q99 registradas en `conditioning.json`, que tambien fija el nombre, la revision y la huella de pesos del backbone.

El entrenamiento consistio en 3 epocas sobre 108.137 ventanas de accion, 10.140 pasos con batch 32 en una unica GPU H200: 1 h 46 min para Ministral y 1 h 10 min para GEM-4-VLA. Se uso AdamW con tasa de aprendizaje 3e-4, 100 pasos de calentamiento y decaimiento coseno hasta 3e-5. Los datos son las demostraciones de LeRobot `lerobot/libero_object_image` (revision e1e080d7) y `lerobot/libero_spatial_image` (revision d86c0b94), con particion 90/10 por semilla 0: 801 trayectorias de entrenamiento (411 Object, 390 Spatial) y 85 reservadas. Los manifiestos de particion estan publicados en `princeton-halo/libero-object-spatial-splits-halo`. Los checkpoints repetidos difieren de los de las releases anteriores porque el entrenamiento en GPU no es determinista a nivel de bit, aunque las perdidas se mantienen dentro de 0,01 en cada evaluacion.

## Capacidades

- Generacion de acciones robóticas por flow matching en los entornos simulados LIBERO-Object y LIBERO-Spatial.
- Acondicionamiento sobre representaciones internas de un VLM congelado (capa 13 de 26 en Ministral; capa 15 de 35 en Gemma-4-E2B).
- Aprovechamiento de la salida de la cabeza de accion original en la variante `gemma-4-sft`.
- Serializacion autocontenida del experto con metadatos de acondicionamiento (backbone, revision, huella de pesos, capa leida, cotas de normalizacion).
- Punto de partida para ajuste por refuerzo (recetas GRPO disponibles en el repositorio de Halo).
- No se documentan capacidades de texto, codigo, matematicas, vision general, audio ni tool calling; el pipeline es exclusivamente de robótica.

## Casos de uso

- Investigacion en aprendizaje por imitacion para manipulacion: usar los checkpoints para estudiar la convergencia del flow matching sobre representaciones congeladas, comparando la perdida en validacion entre pasos y entre backbones.
- Punto de partida para RL en simulador: cargar `expert-5000` o `final` y lanzar las recetas GRPO (`ministral3-3b-flow-grpo.yaml`, `gem4-flow-grpo.yaml`) para pulir la politica antes de evaluar en bucle cerrado.
- Comparativa de backbones para VLA: el repositorio permite contrastar Ministral 3 3B y GEM-4-VLA con la misma receta, datos y codigo, aislando el efecto de la representacion del backbone en la perdida del experto.
- Reproduccion de experimentos: las recetas YAML, las particiones y las huellas sha256 permiten replicar el entrenamiento en una H200 en menos de dos horas.
- Analisis de estabilidad del entrenamiento: la curva de perdida cada 1.000 pasos (de 0,2575 a 0,1427 en Ministral; de 0,2326 a 0,1256 en GEM-4-VLA) sirve para estudiar mesetas y planificar paradas tempranas.
- Desarrollo de infraestructura de evaluacion: integrar estos expertos en pipelines de simulador LIBERO para medir tasas de exito en bucle cerrado, tarea aun pendiente segun el autor.
- Docencia y prototipado en robotica: el tamaño reducido del experto (unos 27 M de parametros) y su carga via `resolve_libero_flow_family` facilitan experimentos en un solo nodo con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM generativo. La unica metrica publicada es la perdida de flow matching en 1.514 ventanas reservadas (cada 8 pasos de 85 trayectorias):

| Paso | `ministral-sft` | `gemma-4-sft` |
|---|---|---|
| 1.000 | 0,2575 | 0,2326 |
| 2.000 | 0,2022 | 0,2019 |
| 3.000 | 0,1925 | 0,1916 |
| 4.000 | 0,1825 | 0,1700 |
| 5.000 | 0,1678 | 0,1528 |
| 6.000 | 0,1600 | 0,1463 |
| 7.000 | 0,1532 | 0,1367 |
| 8.000 | 0,1456 | 0,1298 |
| 9.000 | 0,1457 | 0,1305 |
| 10.000 | 0,1409 | 0,1259 |
| 10.140 (`final`) | 0,1427 | 0,1256 |

La perdida se aplana a partir del paso 8.000 aproximadamente. El autor advierte explicitamente que esta metrica no ordena a los expertos en bucle cerrado: en las releases anteriores, el experto de GEM-4-VLA obtuvo la menor perdida y la menor tasa de exito en LIBERO-Object. No hay tasas de exito publicadas para ningun checkpoint de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El experto en fp32 ocupa unos 110 MB (27,5 M parametros x 4 bytes); el grueso lo consume el backbone congelado en bf16 (Ministral 3 3B o Gemma-4-E2B), que requiere varios GB adicionales.
- GPU recomendadas: el entrenamiento se realizo en una H200. Para inferencia se puede usar cualquier GPU con memoria suficiente para el backbone en bf16; no se documentan requisitos minimos.
- Compatibilidad con GPU de consumo: no confirmada. El experto cabe en cualquier GPU moderna, pero el backbone de 3B en bf16 exige al menos una GPU de gama alta con memoria suficiente; no hay datos oficiales.
- Opciones de despliegue: exclusivamente el stack de Halo (`halo.robotics.policies.libero_flow_families.resolve_libero_flow_family`), con la rama principal en el commit `a0838513` o posterior y las imagenes Hopper o Blackwell. El ajuste por refuerzo requiere `5b69dada` o posterior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 1 h 46 min (Ministral) y 1 h 10 min (GEM-4-VLA) en una H200 para 10.140 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (experto Ministral) | 27,5 M (experto) + backbone 3B | no disponible | LIBERO-Object, LIBERO-Spatial | apache-2.0 | Hugging Face |
| Este repositorio (experto GEM-4-VLA) | 26,8 M (experto) + backbone Gemma-4-E2B | no disponible | LIBERO-Object | apache-2.0 | Hugging Face |
| `princeton-halo/ministral-3-3b-libero-flow-expert` | mismo experto, solo estado final | no disponible | LIBERO-Object, LIBERO-Spatial | apache-2.0 | Hugging Face |
| `princeton-halo/gem4-vla-libero-flow-expert` | mismo experto, solo estado final | no disponible | LIBERO-Object | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en bucle cerrado ni de benchmarks comparables con otros VLA (OpenVLA, RT-2, pi-0) en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Ningun checkpoint de este repositorio se ha evaluado en bucle cerrado; las tasas de exito citadas en las releases anteriores corresponden a expertos de ejecuciones previas.
- La perdida en validacion no correlaciona con el exito en simulador; el autor recomienda evaluar en el simulador antes de elegir checkpoint para RL.
- El entrenamiento en GPU no es determinista a nivel de bit: los pesos difieren de las releases anteriores aunque las perdidas coincidan.
- El experto depende de una revision concreta del backbone y de su huella de pesos; cargarlo con otra revision puede romper la reproducibilidad.
- Uso limitado a los entornos LIBERO-Object y LIBERO-Spatial en simulacion; no hay evidencia de transferencia a robot real.
- Requiere el stack propietario de Halo en commits e imagenes concretos; no es portable a frameworks estandar sin trabajo adicional.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el modelo no genera texto.
- La licencia Apache 2.0 permite uso comercial, pero el backbone base (Ministral o Gemma) puede tener condiciones propias que deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/princeton-halo/libero-flow-expert-sft-checkpoints
- Release Ministral (estado final): https://huggingface.co/princeton-halo/ministral-3-3b-libero-flow-expert
- Release GEM-4-VLA (estado final): https://huggingface.co/princeton-halo/gem4-vla-libero-flow-expert
- Particiones de datos: https://huggingface.co/datasets/princeton-halo/libero-object-spatial-splits-halo
- Dataset LIBERO-Object: https://huggingface.co/datasets/lerobot/libero_object_image
- Dataset LIBERO-Spatial: https://huggingface.co/datasets/lerobot/libero_spatial_image
- Backbone Ministral 3 3B Instruct: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Backbone GEM-4-VLA LIBERO-Object: https://huggingface.co/takaki99/GEM-4-FT-libero-object
- Paper de referencia (LIBERO): https://arxiv.org/abs/2306.03310
