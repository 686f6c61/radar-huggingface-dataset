# ylee-sling/Brain-VPA

## Resumen

Brain-VPA es un sistema de control encarnado (embodied control) para UAVs desarrollado por Yeonseok Lee y publicado junto al articulo arXiv:2612.16461, titulado "Brain-VPA: A Unified Eight-Part Cortico-Cerebellar Architecture for Multi-Rate Embodied Control". No es un modelo de lenguaje generativo clasico, sino un nucleo sensorimotor de arquitectura cortico-cerebelar en ocho partes pensado para conciliar deliberacion lenta de alto nivel con actuacion en tiempo real y garantias de seguridad, mediante proyeccion descendente de objetivos, gating de incertidumbre calibrada, ejecucion rapida de chunks de trayectoria, shielding deterministico por profundidad y recuperacion acotada ante estancamiento.

Este repositorio corresponde al release "Pilot Core v1" (Milestone 16 / Run 6) e incluye los checkpoints preentrenados con 3 semillas (`seed0`, `seed1`, `seed2`) del nucleo sensorimotor inferior, previo a la conexion del planificador cortical de alto nivel basado en VLM. Se compone de tres modulos por semilla: `stage1` (~70 MB, representacion visual-espacial y codificacion de objetivo, 20.000 pasos en FP32 estricto), `pdown` (~72 MB, proyeccion descendente de objetivo) y `stage2` (~72 MB, politica de chunks de accion a multiples tasas y selector de primitivas).

Es relevante ahora porque demuestra un control de navegacion autonomo en bucle cerrado sobre PX4 + Gazebo SITL con 200 pares de mundos obstaculo y 1.400 vuelos totales, logrando un 84,8% de exito agregado (509/600 en el caso del aprendiz) con cero colisiones y cero contactos, y con determinismo en tiempo real (decisiones con p99 de 17,9-18,4 ms). Su relevancia es tanto tecnica (arquitectura cognitiva hibrida aplicada a robotica) como metodologica (evaluacion estadistica pre-registrada R1-R6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cortico-cerebelar unificada en ocho partes (multi-rate embodied control), modulos `stage1`, `pdown` y `stage2` |
| Parametros totales | No disponible (tamanos por modulo: ~70 MB `stage1`, ~72 MB `pdown`, ~72 MB `stage2`, en FP32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de control encarnado, no de contexto textual) |
| Tipos de cuantizacion | No disponible (entrenamiento y evaluacion en FP32 estricto) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | Checkpoints PyTorch (`best.pt`, `models.pt`) |

## Arquitectura y entrenamiento

Brain-VPA propone una arquitectura cortico-cerebelar de ocho partes para control encarnado a multiples tasas. El objetivo es separar la deliberacion espacial y semantica lenta de nivel superior de la actuacion sensorimotora estricta en tiempo real, manteniendo garantias de seguridad. Los componentes tecnicos destacados son la proyeccion descendente de objetivos (`P_down`), el gating de incertidumbre calibrada, el chunking de trayectorias para ejecucion rapida, el shielding deterministico de profundidad y la deteccion de estancamiento metrico con recuperacion acotada (`D13(c)`: presupuesto de 5 cm de progreso metrico en 2,0 s).

El release cubre `stage1` (representacion visual-espacial / estado latente y codificacion de objetivo, entrenado 20.000 pasos), `pdown` (proyeccion descendente de objetivo con calibracion de respaldo ante soporte fuera de distribucion) y `stage2` (politica multi-rate de chunks de accion y selector de primitivas entrenado sobre decisiones activas, `D15`). El entrenamiento es supervisado por etapas; no se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de RL. Los detalles completos de entrenamiento, composicion de datos y calibracion por semilla se encuentran en el articulo arXiv:2612.16461 y en el repositorio GitHub `ylee-sling/Brain_VPA`.

## Capacidades

- Representacion visual-espacial del entorno y codificacion de objetivos de navegacion 3D.
- Proyeccion descendente de objetivos de alto nivel hacia acciones ejecutables (`P_down`).
- Politica de chunks de accion a multiples tasas con selector de primitivas.
- Navegacion autonoma de UAV en entornos con obstaculos, validada en PX4 + Gazebo SITL.
- Shielding deterministico por profundidad (depth-clearance) como capa de seguridad.
- Deteccion de estancamiento metrico con recuperacion acotada (`D13(c)`).
- Calibracion de incertidumbre con umbrales por semilla (`tau`, `theta_0`, `kappa_stale`, sostenimiento de `UNCERTAINTY`).
- Integracion con PX4 y Gazebo para simulacion en bucle cerrado.
- No se documentan capacidades de generacion de texto, tool calling, agentes conversacionales ni multilinguismo.

## Casos de uso

- Navegacion autonoma de UAV en simulacion SITL: el modelo controla un dron en PX4 + Gazebo en tiempo real, con decisiones p99 de 17,9-18,4 ms y factor de tiempo real 0,996-1,000, adecuado como base para validacion previa a vuelo.
- Investigacion en arquitecturas cognitivas hibridas: sirve como sustrato cortico-cerebelar para estudiar la separacion entre deliberacion lenta y actuacion rapida en agentes encarnados.
- Desarrollo de politicas de control seguras con shielding: la combinacion de politica neuronal y shielding deterministico de profundidad reduce el riesgo de colision (0 colisiones y 0 contactos en 1.400 vuelos).
- Evaluacion reproducible con estadistica pre-registrada: los readings `R1`-`R6` y los informes `eval-*/report.md` permiten comparar configuraciones con pruebas de signos por mundo (p = 1,13 x 10^-5).
- Base para planificacion de alto nivel con VLM: los modulos `stage1` y `pdown` estan disenados para recibir objetivos de un planificador cortical de nivel superior (aun no incluido en este release).
- Prototipado en laboratorios de robotica aerea de bajo presupuesto: los checkpoints son ligeros (~214 MB por semilla en FP32) y se ejecutan en una GPU NVIDIA L4, lo que facilita la reproduccion de experimentos.
- Recuperacion de misiones ante bloqueos: la logica de deteccion de estancamiento con presupuesto de 5 cm en 2,0 s proporciona un mecanismo de back-off acotado util en entornos congestionados.

## Benchmarks y rendimiento

Resultados de bucle cerrado PX4 + Gazebo SITL sobre 200 pares de mundos obstaculo (Run 6, FP32 estricto):

| Politica / Semilla | Control (Run 5) | Por defecto (`D13(c)` + `D15`) | Ganancia | Colisiones / Contactos | Invalidez temporal |
|---|---|---|---|---|---|
| `seed0` (200 mundos) | 153/200 (76,5%) | 173/200 (86,5%) | +10,0 p.p. | 0 / 0 | 0 / 200 |
| `seed1` (200 mundos) | 147/200 (73,5%) | 162/200 (81,0%) | +7,5 p.p. | 0 / 0 | 0 / 200 |
| `seed2` (200 mundos, recomendada) | 164/200 (82,0%) | 174/200 (87,0%) | +5,0 p.p. | 0 / 0 | 0 / 200 |
| Aprendiz agregado (600 vuelos) | 464/600 (77,3%) | 509/600 (84,8%) | +7,5 p.p. (p = 1,13 x 10^-5) | 0 / 0 | 0 / 600 |
| Referencia experta (200 mundos) | 194/200 (97,0%) | — | — | 0 / 0 | 0 / 200 |

No se han publicado resultados de benchmarks adicionales tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo no es de lenguaje. Si se documentan metricas de tiempo real: p99 de computo de decision 17,9-18,4 ms, p99 de antiguedad de chunk 36,9-37,9 ms y factor de tiempo real del simulador 0,996-1,000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB en total, y cada semilla ronda los ~214 MB en FP32 (`stage1` ~70 MB, `pdown` ~72 MB, `stage2` ~72 MB).
- GPU recomendada: NVIDIA L4 (usada en todas las evaluaciones del articulo).
- Ejecucion en GPU de consumo: no disponible de forma explicita, pero el tamano reducido de los checkpoints sugiere que cabe en GPUs consumer modernas; no hay datos publicados del articulo al respecto.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue previsto es en simulacion PX4 + Gazebo SITL y scripts propios del repositorio GitHub.
- Latencia y throughput: p99 de 17,9-18,4 ms por decision, p99 de 36,9-37,9 ms de antiguedad de chunk, factor de tiempo real 0,996-1,000 sobre NVIDIA L4.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de arquitectura cortico-cerebelar de ocho partes o pilot cores equivalentes para control multi-rate de UAV. La referencia directa es el "Expert Reference" del propio articulo, con un 97,0% (194/200) de exito en los mismos 200 mundos, frente al 84,8% agregado del aprendiz.

| Modelo | Parametros | Contexto | Rendimiento (200 mundos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brain-VPA `seed2` | ~214 MB (FP32) | No aplica | 87,0% (174/200) | GPL-3.0 | Hugging Face |
| Brain-VPA agregado | No disponible | No aplica | 84,8% (509/600) | GPL-3.0 | Hugging Face |
| Brain-VPA Expert Reference | No disponible | No aplica | 97,0% (194/200) | No disponible | No disponible |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones fuera del simulador PX4 + Gazebo SITL; no hay datos de vuelo real.
- El release cubre solo el nucleo sensorimotor inferior; el planificador cortical de alto nivel basado en VLM no esta incluido.
- La licencia GPL-3.0 impone obligaciones copyleft fuerte, lo que puede limitar su integracion en productos propietarios de produccion.
- Los resultados se validaron con 3 semillas y 200 pares de mundos obstaculo (1.400 vuelos); no hay garantia de generalizacion a otros dominios, sensores o configuraciones de dron.
- No se han publicado sesgos conocidos ni estudios de robustez frente a perturbaciones ambientales fuera del conjunto evaluado.
- Riesgo de alucinacion no aplica de forma convencional al ser un modelo de control, pero existe riesgo de decisiones erroneas ante situaciones fuera de distribucion, mitigado parcialmente por el shield de profundidad y la deteccion de estancamiento.
- La calibracion de umbrales (`tau`, `theta_0`, `kappa_stale`, sostenimiento de `UNCERTAINTY`) es especifica por semilla; usar umbrales de una semilla en otra puede degradar el rendimiento.
- `seed1` muestra un exito notablemente inferior (81,0%) que `seed0` (86,5%) y `seed2` (87,0%); se recomienda `seed2` segun el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de terceros es nulo.
- No se documentan idiomas soportados, cuantizaciones ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ylee-sling/Brain-VPA
- arXiv: https://arxiv.org/abs/2612.16461
- DOI: https://doi.org/10.48550/arXiv.2612.16461
- Codigo: https://github.com/ylee-sling/Brain_VPA
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0
