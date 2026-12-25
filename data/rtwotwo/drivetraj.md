# Rtwotwo/DriveTraj

## Resumen

DriveSTA (publicado en el repositorio de Hugging Face como `Rtwotwo/DriveTraj`) es un sistema de conduccion autonoma extremo a extremo orientado a la planificacion de trayectorias, desarrollado por investigadores de la Universidad de Nanjing, la Universidad de Pekin y EABOT.AI. El modelo aprende a partir de varias trayectorias plausibles para una misma escena en lugar de una unica demostracion humana: se generan alternativas de trayectoria offline, se puntuan en simulacion y se entrena un modelo de propuestas junto con un refinador y un selector que comparten caracteristicas de video.

La relevancia actual del modelo radica en sus resultados en los benchmarks NAVSIM y HUGSIM. El checkpoint Ultra S2 para NAVTEST alcanza 95,95 PDMS sobre 12.146 escenas de NAVSIM v1, mientras que el checkpoint Ultra S2 para HUGSIM obtiene 57,71 de route completion y 48,45 de HD-Score en 345 escenarios de simulacion cerrada. El repositorio ocupa 169,1 GB e incluye pesos en formato PyTorch (`.ckpt`) y bancos de trayectorias.

Se trata de un modelo especializado en dominio (no es un modelo de lenguaje general): su entrada son datos de escena de conduccion y su salida son poses del ego vehiculo. La informacion disponible no detalla el numero de parametros, la arquitectura interna concreta ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de dos etapas: propuestas, refinamiento y seleccion con caracteristicas de video compartidas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (predice 8 poses del ego-frame en 4 segundos por escena) |
| Tipos de cuantizacion | No disponible (checkpoints nativos en `.ckpt` de PyTorch) |
| Idiomas soportados | No aplica (modelo de conduccion autonoma); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (`.ckpt`) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Benchmarks de referencia | NAVSIM v1 (NAVTEST, 12.146 escenas), HUGSIM (345 y 436 escenarios cerrados) |
| Escenas de entrenamiento | 299.580 escenas elegibles de una coleccion de 308k (103.263 Navtrainval y 196.317 SimScale) |
| Perfiles de inferencia | `--profile scale` (Ultra S2) y `--profile scale_proposal` (Ultra S1) |
| Tamano del repositorio | 169,1 GB |
| Fecha de creacion | 15 de noviembre de 2026 |
| Ultima actualizacion | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento

DriveSTA sigue un esquema de dos etapas. En la primera etapa, un modelo de propuestas aprende maniobras diversas a partir de trayectorias alternativas generadas offline y puntuadas en simulacion. En la segunda etapa, un refinador y un selector utilizan caracteristicas de video compartidas para mejorar el plan y elegir la trayectoria final. Los checkpoints se distribuyen en dos familias: Base, entrenada con 103.263 escenas, y Scale, entrenada con la coleccion completa de 299.580 escenas (103.263 de Navtrainval y 196.317 de SimScale).

El checkpoint S1 (propuestas compartidas) se entrena durante 23 epocas. A partir de el se derivan dos checkpoints S2 autocontenidos para inferencia: uno para NAVTEST (16 epocas) y otro para HUGSIM (11 epocas). La informacion disponible no especifica el backbone visual, el tipo de transformer ni el uso de refuerzo o preferencia (RLHF/DPO); unicamente indica que el entrenamiento combina generacion offline de trayectorias, puntuacion en simulacion y aprendizaje supervisado de propuestas y refinamiento.

## Capacidades

- Planificacion de trayectorias de conduccion extremo a extremo: predice 8 poses del ego-frame a lo largo de 4 segundos por escena.
- Generacion de maniobras diversas: la etapa de propuestas aprende multiples trayectorias plausibles por escena.
- Refinamiento y seleccion de planes: el refinador mejora la trayectoria candidata y el selector elige la mas adecuada mediante caracteristicas de video compartidas.
- Evaluacion en simulacion cerrada (HUGSIM) y abierta (NAVSIM v1 / NAVTEST).
- Aprendizaje a partir de trayectorias puntuadas en simulacion, no solo de demostraciones humanas.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues: es un modelo de dominio especifico.

## Casos de uso

- Evaluacion de planificadores en NAVSIM: usar el checkpoint `ultra_s2_navtest.ckpt` con `--profile scale` para obtener PDMS en las 12.146 escenas de NAVTEST y comparar configuraciones de entrada o de preprocesado.
- Validacion en simulacion cerrada con HUGSIM: emplear `ultra_s2_hugsim.ckpt` para medir route completion y HD-Score en 345 o 436 escenarios antes de llevar un planificador a pruebas en pista.
- Investigacion en aprendizaje a partir de alternativas: reutilizar el pipeline de generacion offline de trayectorias y puntuacion en simulacion para estudiar como afecta el numero y la calidad de alternativas al rendimiento del planificador.
- Generacion de bancos de trayectorias para entrenamiento: el repositorio incluye el directorio `weights/Trajectories`, utilizable como fuente de candidatos puntuados para nuevos experimentos o para destilacion.
- Integracion en pipelines de investigacion con PyTorch: los checkpoints S2 son autocontenidos para inferencia y se ejecutan con el script `navsim.planning.script.run_inference` del repositorio de codigo, lo que facilita reproducir resultados en un entorno CUDA.
- Comparativa de arquitecturas de refinamiento: la separacion entre S1 (propuestas) y S2 (refinamiento) permite aislar el efecto de la etapa de refinamiento frente a la de propuestas en el mismo conjunto de escenas.
- Baseline para nuevos metodos de conduccion extremo a extremo: los valores publicados (95,95 PDMS en NAVTEST; 57,71 RC y 48,45 HD-Score en HUGSIM 345) sirven como referencia cuantitativa para trabajos posteriores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Checkpoint | Epocas | NAVTEST PDMS (↑) | HUGSIM 345 RC / HD-Score (↑) | HUGSIM 436 RC / HD-Score (↑) |
|---|---:|---:|---:|---:|
| Ultra S1 (propuestas compartidas) | 23 | 95,51 | 55,02 / 46,34 | 51,65 / 43,37 |
| Ultra S2 NAVTEST | 16 | 95,95 | — | — |
| Ultra S2 HUGSIM | 11 | 95,85 | 57,71 / 48,45 | 53,55 / 44,91 |

Notas: NAVTEST cubre 12.146 escenas de NAVSIM v1. Las dos columnas de HUGSIM corresponden a evaluaciones cerradas independientes. Cada par muestra route completion (RC) seguido de HD-Score, ambos en escala 0-100. El guion indica que el autor reporta el otro checkpoint S2 para ese benchmark. No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones numericas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 169,1 GB, pero incluye varios checkpoints, datos y trayectorias, por lo que el tamano del repositorio no equivale a la memoria necesaria para cargar un checkpoint.
- GPU recomendadas: no disponible. El ejemplo de inferencia del autor utiliza `--device cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible; no se indica si los checkpoints caben en GPUs como RTX 4090.
- Opciones de despliegue: inferencia mediante el script `python -m navsim.planning.script.run_inference` del repositorio de codigo, con perfiles `scale` y `scale_proposal` y checkpoints `.ckpt` de PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: variables como `OPENSCENE_DATA_ROOT` apuntando a los datos de OpenScene y ejecucion del script `scripts/environment.sh` del repositorio antes de la inferencia.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos de planificacion de trayectorias en NAVSIM o HUGSIM. Como referencia interna, la comparativa entre checkpoints del propio modelo es la siguiente:

| Modelo / checkpoint | Escenas de entrenamiento | Etapa | NAVTEST PDMS | HUGSIM 345 RC / HD-Score | Licencia |
|---|---:|---|---:|---:|---|
| DriveSTA Ultra S1 | 299.580 | Propuestas | 95,51 | 55,02 / 46,34 | Apache 2.0 |
| DriveSTA Ultra S2 NAVTEST | 299.580 | Propuestas + refinamiento | 95,95 | — | Apache 2.0 |
| DriveSTA Ultra S2 HUGSIM | 299.580 | Propuestas + refinamiento | 95,85 | 57,71 / 48,45 | Apache 2.0 |
| DriveSTA Base | 103.263 | Propuestas (+ refinamiento) | No disponible en la informacion | No disponible en la informacion | Apache 2.0 |

No se dispone de datos de terceros para establecer una comparativa externa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado con datos de conduccion de simulacion y conjuntos como Navtrainval y SimScale, su comportamiento puede no transferir directamente a condiciones reales no representadas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de predicciones de trayectoria fisicamente invalidas o suboptimas en escenas fuera de distribucion; no se aportan tasas de fallo.
- Limitacion de contexto: no hay informacion sobre la ventana temporal de entrada; la salida cubre 4 segundos (8 poses) por escena, lo que limita la planificacion a ese horizonte.
- Idioma: no aplica; el modelo no procesa lenguaje natural.
- Licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales, pero conviene revisar el aviso de la licencia en el repositorio de codigo.
- Reproducibilidad: requiere preparar datos de OpenScene y seguir los documentos `INSTALL.md` y `DATA_PREPARATION.md` del repositorio; sin ellos no es posible ejecutar la inferencia.
- Advertencia de produccion: los resultados proceden de simulacion (NAVSIM y HUGSIM) y no sustituyen validacion en vehiculo real; el modelo predice trayectorias, no senales de control, y no incluye capa de seguridad.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente (noviembre de 2026) y el soporte de la comunidad es minimo.
- Consistencia de nombres: el ID del repositorio es `Rtwotwo/DriveTraj`, mientras que la model card y los enlaces apuntan a `DriveSTA` y `Rtwotwo/DriveSTA`; algunas rutas citadas en la model card (por ejemplo, checkpoints Base) aparecen truncadas en la informacion disponible.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/Rtwotwo/DriveTraj
- Hugging Face (repositorio de pesos referenciado en la model card): https://huggingface.co/Rtwotwo/DriveSTA
- Checkpoints: https://huggingface.co/Rtwotwo/DriveSTA/tree/main/weights/Checkpoints
- Banco de trayectorias: https://huggingface.co/Rtwotwo/DriveSTA/tree/main/weights/Trajectories
- Paper (arXiv:2611.27515): https://arxiv.org/abs/2611.27515
- Pagina del proyecto: https://rtwotwo.github.io/DriveSTA/
- Repositorio de codigo: https://github.com/Rtwotwo/DriveSTA
- Guia de instalacion: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/INSTALL.md
- Preparacion de datos: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/DATA_PREPARATION.md
- Guia de inferencia y evaluacion: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/INFERENCE.md
- Video de demostracion: https://rtwotwo.github.io/DriveSTA/#film
- Licencia: https://github.com/Rtwotwo/DriveSTA/blob/main/LICENSE
- Contacto: yoloredal@gmail.com
