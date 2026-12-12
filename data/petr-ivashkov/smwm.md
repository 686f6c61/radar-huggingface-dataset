# petr-ivashkov/smwm

## Resumen

SMWM (Sensorimotor World Models) es una familia de checkpoints publicada por Petr Ivashkov junto con el artículo "Sensorimotor World Models: Perception for Action via Inverse Dynamics" (arXiv:2606.20104). No es un modelo de lenguaje, sino un conjunto de modelos del mundo (world models) orientados a robótica y aprendizaje de representaciones: aprenden la dinamica del entorno a partir de observaciones y acciones para permitir planificacion en el espacio latente. El paquete incluye 100 checkpoints finales que cubren cuatro entornos (TwoRoom, Reacher, Push-T y OGBench-Cube), cinco metodos de aprendizaje (SMWM, SIGReg, forward-only, PLDM y DINO-WM) y cinco semillas de entrenamiento por combinacion.

La relevancia del release es comparativa y reproducible: al publicar todos los metodos y semillas en un unico repositorio con configuraciones, pesos y resultados de evaluacion episodio a episodio, permite reproducir el benchmark de planificacion del articulo y auditar la varianza entre semillas. Los pesos son diccionarios de estado de PyTorch para CPU, sin estado del optimizador, y el repo ocupa 9,2 GB en total. La licencia es dual: los pesos entrenados con SMWM son MIT y el codificador congelado DINOv2-small que usa la linea base DINO-WM es Apache-2.0.

Conviene subrayar que el pipeline declarado en Hugging Face es "robotics" y que los checkpoints estan pensados para cargarse con el codigo del repositorio asociado (`build_jepa`), no como un modelo autonomo de proposito general. No hay informacion sobre idiomas ni sobre capacidades de generacion de texto: el modelo opera sobre imagenes y acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo tipo JEPA con dinamica inversa (segun codigo `build_jepa` y articulo); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la configuracion de entrenamiento usa longitud de historial 1 |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen como `weights.pt` en punto flotante estandar de PyTorch |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre observaciones visuales y acciones) |
| Licencia | MIT para los pesos SMWM y metadatos; Apache-2.0 para el codificador DINOv2-small incluido en la linea base DINO-WM |
| Formato de pesos | `weights.pt` (diccionario de estado de PyTorch para CPU, incluye el encoder, sin estado del optimizador); configuracion en `config.yaml` y metricas en `metrics.json` |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia de arquitecturas JEPA (joint-embedding predictive architecture): aprende representaciones latentes del entorno y modela la transicion entre estados dada una accion, en lugar de reconstruir píxeles. La innovacion central del articulo es el uso de dinamica inversa (inverse dynamics) como senal de entrenamiento: predecir la accion que conecta dos observaciones consecutivas obliga al encoder a capturar informacion relevante para el control (percepcion para la accion), no solo para la reconstruccion. El codigo de referencia expone `build_jepa(config)` para instanciar el modelo a partir de la configuracion de cada checkpoint.

Los detalles de entrenamiento documentados son: 10 epocas, tamano de lote efectivo 256 y longitud de historial 1. SMWM usa un coeficiente lambda de 10; la variante SIGReg usa un peso de 0,09. La linea base DINO-WM emplea embeddings de parches congelados de DINOv2-small y solo píxeles y acciones. El paquete cubre cuatro entornos (TwoRoom, Reacher, Push-T, OGBench-Cube) y cinco metodos, con cinco semillas por combinacion, lo que da los 100 checkpoints. No se especifica en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Aprendizaje de representaciones latentes del estado del entorno a partir de observaciones visuales.
- Modelado de dinamica hacia adelante: predecir el siguiente estado latente dada una accion.
- Dinamica inversa: inferir la accion que conecta dos observaciones consecutivas.
- Planificacion en el espacio latente mediante muestreo tipo CEM (cross-entropy method) con horizonte 5 x 5 acciones, 300 candidatos, 30 iteraciones y 30 elites.
- Evaluacion de tareas de control robotico con objetivo visual (goal-conditioned) en cuatro entornos.
- No soporta tool calling, function calling, agentes linguisticos ni razonamiento multi-paso en lenguaje natural.
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo de razonamiento extendido.

## Casos de uso

- Planificacion de movimiento en entornos simulados de navegacion: el checkpoint de TwoRoom alcanza 96,8 % de exito con CEM, por lo que sirve para prototipar planificadores basados en modelos del mundo antes de trasladarlos a un robot real.
- Manipulacion de objetos deformables y rigidos en simulacion: los checkpoints de Push-T (83,6 %) y OGBench-Cube (80,6 %) permiten experimentar con tareas de empuje y colocacion usando solo observaciones visuales y acciones.
- Control de brazo robotico en tareas de alcance: el checkpoint de Reacher (68,4 %) es util para estudiar el efecto de la dinamica inversa en tareas de cinematica simple y comparar con lineas base.
- Investigacion en representaciones para control: el conjunto de 100 checkpoints con cinco semillas permite medir la varianza entre semillas y auditar la estabilidad de cada metodo, algo poco habitual en publicaciones de world models.
- Reproduccion de resultados academicos: cargando `weights.pt` con `build_jepa` y la configuracion correspondiente se pueden replicar las tablas del articulo y ejecutar los cuadernos de analisis de representaciones.
- Comparacion de metodos de entrenamiento: al incluir SMWM, SIGReg, PLDM, DINO-WM y forward-only bajo el mismo protocolo, sirve como banco de pruebas para decidir que objetivo de entrenamiento conviene en un nuevo entorno.
- Desarrollo de planificadores con CEM: el codigo de evaluacion y las metricas episodio a episodio permiten ajustar hiperparametros del planificador (horizonte, numero de candidatos, elites) contra un baseline publicado.

## Benchmarks y rendimiento

Porcentaje de exito, media ± desviacion tipica muestral sobre las semillas 0-4. Cada ejecucion evalua 100 tareas reservadas con desplazamiento de objetivo 25, presupuesto 50 y horizonte CEM de 5 x 5 acciones (300 candidatos, 30 iteraciones, 30 elites).

| Entorno | SMWM | SIGReg | PLDM | DINO-WM | Random | Forward-only |
|---|---|---|---|---|---|---|
| TwoRoom | 96,8 ± 0,8 | 94,4 ± 0,5 | 99,2 ± 0,4 | 100,0 ± 0,0 | 30,0 ± 5,7 | 35,0 ± 6,8 |
| Reacher | 68,4 ± 3,4 | 69,2 ± 1,9 | 68,2 ± 6,5 | 61,6 ± 4,6 | 13,6 ± 5,1 | 7,6 ± 2,1 |
| Push-T | 83,6 ± 1,9 | 89,8 ± 1,5 | 70,4 ± 2,1 | 72,2 ± 1,8 | 2,8 ± 1,5 | 1,8 ± 1,3 |
| OGBench-Cube | 80,6 ± 3,6 | 59,2 ± 3,4 | 58,2 ± 2,9 | 67,0 ± 4,3 | 43,0 ± 1,9 | 43,8 ± 1,3 |

Lectura de los datos: SMWM lidera en OGBench-Cube con una ventaja de 13,6 puntos sobre DINO-WM y de 21,4 sobre SIGReg; SIGReg supera a SMWM en Push-T (89,8 frente a 83,6) y en Reacher (69,2 frente a 68,4, dentro del margen de error); PLDM y DINO-WM dominan TwoRoom, donde la tarea parece mas sencilla y casi todos los metodos con modelo del mundo superan el 94 %. Los metodos sin modelo del mundo (Random y forward-only) quedan muy por debajo en Reacher, Push-T y OGBench-Cube.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo completo ocupa 9,2 GB, pero cada checkpoint individual es una fraccion de ese total; el tamano por checkpoint no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Los pesos se publican como diccionarios de estado para CPU, lo que sugiere que la inferencia puede ejecutarse en CPU, aunque la planificacion con CEM (300 candidatos, 30 iteraciones) se beneficia de aceleracion en GPU.
- Cabe en GPU de consumo: probablemente si, dado que los pesos se cargan desde CPU y el codificador de la linea base DINO-WM es DINOv2-small, pero no hay confirmacion ni cifras de VRAM en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch y el codigo del repositorio (`build_jepa`, `eval.py`); descarga selectiva con `snapshot_download` y `allow_patterns`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMWM (este release) | no disponible | historial 1 en entrenamiento | JEPA con dinamica inversa | MIT (pesos) y Apache-2.0 (DINOv2) | Hugging Face, 100 checkpoints |
| DINO-WM (linea base incluida) | no disponible (encoder DINOv2-small congelado) | no disponible | Prediccion en espacio de parches DINOv2 | Apache-2.0 (encoder) | Incluido en el mismo repo |
| PLDM (linea base incluida) | no disponible | no disponible | Modelo del mundo latente | no disponible en la informacion | Incluido en el mismo repo |
| SIGReg (linea base incluida) | no disponible | no disponible | Modelo del mundo con regularizacion | no disponible en la informacion | Incluido en el mismo repo |

La comparativa mas informativa es interna al propio release, ya que las tres alternativas (DINO-WM, PLDM y SIGReg) se distribuyen con el mismo protocolo de evaluacion. Frente a otros world models publicos de robotica no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Los checkpoints estan atados a cuatro entornos concretos (TwoRoom, Reacher, Push-T, OGBench-Cube); no hay evidencia de generalizacion a otros dominios o a robots reales.
- La longitud de historial usada en entrenamiento es 1, lo que limita la modelizacion de dependencias temporales largas.
- El rendimiento en Reacher es moderado (68,4 %) y con alta varianza entre semillas (±3,4), lo que desaconseja usar ese checkpoint como referencia de calidad sin ajuste.
- Riesgo de sobreajuste a la configuracion de evaluacion publicada (objetivo 25, presupuesto 50, CEM 5 x 5); los resultados pueden no transferirse a otros presupuestos u horizontes.
- La licencia es dual y requiere atencion: los pesos SMWM son MIT, pero cualquier uso del codificador DINOv2-small queda sujeto a Apache-2.0 y a las condiciones de Meta; el repositorio incluye `LICENSE.dinov2` para ello.
- El campo de licencia en Hugging Face figura como "other" con nombre "mit-and-apache-2.0", por lo que conviene revisar ambos ficheros de licencia antes de un uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento etico, dado que el modelo no procesa lenguaje; el riesgo principal es de robustez ante cambios de distribucion visual.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/petr-ivashkov/smwm
- Articulo: https://arxiv.org/abs/2606.20104
- Codigo: https://github.com/petr-ivashkov/sensorimotor-world-model
- Datos de analisis: https://huggingface.co/datasets/petr-ivashkov/smwm-analysis
- Codificador DINOv2-small: https://huggingface.co/facebook/dinov2-small
