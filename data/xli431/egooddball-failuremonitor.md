# xli431/EgoOddball-FailureMonitor

## Resumen

EgoOddball-FailureMonitor es un paquete de inferencia publicado por el autor xli431 (Zoe Li, Tengwen Fan, Anze Wang y Xu Chen) que estima si una tarea de manipulacion robotica simulada, todavia sin terminar, acabara fracasando al agotarse su presupuesto de tiempo. El artefacto no es una red neuronal profunda, sino un conjunto de nueve clasificadores logisticos congelados, sus escaladores de caracteristicas y sus umbrales de alarma, acompanados de cuatro bancos de caracteristicas visuales de referencia. Se evalua la trayectoria observada en el 25%, 50% o 75% del horizonte planificado.

Resuelve un problema concreto de monitorizacion: detectar el riesgo de fallo de forma anticipada en tareas como colocar una zanahoria en un plato o apilar cubos, usando solo estado del robot, posiciones articulares y acciones ejecutadas. Es relevante porque propone una linea base barata (regresion logistica sobre NumPy, sin GPU) y audita de forma critica si la novedad visual aporta realmente valor predictivo: la mejora observada en TEST-2 fue de 0,00347 de AUROC, por debajo del objetivo practico preespecificado de 0,02.

El repositorio pesa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia y esta marcado con `inference: false` en la model card: es un artefacto de investigacion offline, no un servicio desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores logisticos congelados (regresion logistica con pesos de clase equilibrados, estandarizacion de entrada, C=1 y optimizador L-BFGS); sin red neuronal en el monitor |
| Parametros totales | No disponible (nueve clasificadores logisticos; el numero de coeficientes no se publica) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible (no hay ventana de contexto textual; opera sobre prefijos de trayectoria de hasta L = 15/30/45 o 30/60/90 pasos segun la tarea) |
| Tipos de cuantizacion | No aplica; el embedding visual se redondea a float16 y el archivo numerico se carga con NumPy y pickle deshabilitado |
| Idiomas soportados | Ingles (`en`) en documentacion; el modelo consume senales numericas, no texto |
| Licencia | No disponible |
| Formato de pesos | Archivo numerico cargado con NumPy (pickle deshabilitado), mas `config.json` con hashes de fichero, umbrales y recuentos de referencia; `failure_monitor.py` como interfaz de inferencia |

## Arquitectura y entrenamiento

El monitor expone tres cabezas logisticas sobre caracteristicas de dimensionalidad creciente: `metadata` (6 caracteristicas: tarea y tiempo transcurrido), `kinematics` (69: metadatos, estado actual del robot, desplazamientos, diferencias recientes y acciones ejecutadas) y `visual` (70: las anteriores mas la distancia a fotogramas de referencia exitosos). Cada llamada devuelve las cabezas disponibles con puntuacion de fallo, umbral y alarma booleana; la alarma se dispara cuando la puntuacion supera estrictamente el umbral. La puntuacion ordena riesgo, pero no tiene calibracion probabilistica demostrada.

El entrenamiento partio de 640 rollouts de desarrollo de GR00T agrupados por configuracion dentro de cada tarea: 377 para ajuste, 131 para calibracion y 132 para construccion de referencias. Cada punto de control uso solo episodios sin terminar. Los umbrales se fijaron con el percentil 95 agrupado de las puntuaciones de calibracion de episodios exitosos, de modo que las tasas de falsa alarma pueden diferir entre tareas. La cabeza visual toma un vector de 512 dimensiones del fotograma RGB previo a la accion en L (crop registrado de 128x128, reescalado bilineal a 224x224 con `align_corners=False` y normalizacion por canales de ImageNet, extraido con ResNet-18 `IMAGENET1K_V1` en modo evaluacion y capa final sustituida por identidad) y calcula la distancia media a los cinco fotogramas de referencia exitosos mas cercanos. El codificador de imagen y la politica del robot son dependencias externas que no se incluyen en el repositorio.

## Capacidades

- Deteccion temprana de fallo en tareas de manipulacion simulada, evaluando prefijos en el 25%, 50% y 75% del horizonte planificado.
- Puntuacion por cabeza (`metadata`, `kinematics`, `visual`) con umbral y alarma booleana por llamada.
- Consumo de estado del robot (columnas 0-2: XYZ del efector final; 3-5: angulos de Euler en radianes; 7: senal de pinza), 8 posiciones articulares y 7 componentes de accion, respetando orden y escalas originales.
- Uso opcional de un embedding visual de 512 elementos para la cabeza de novedad visual.
- Gestion explicita de episodios ya exitosos: con `succeeded=True` la funcion devuelve `None` y no puntua tareas completadas.
- Compatibilidad con registros de ManiSkill Bridge para las cuatro tareas soportadas: `PutCarrotOnPlateInScene-v1`, `PutEggplantInBasketScene-v1`, `PutSpoonOnTableClothInScene-v1` y `StackGreenCubeOnYellowCubeBakedTexInScene-v1`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Auditoria offline de politicas de manipulacion: pasar por el monitor los rollouts registrados de ManiSkill Bridge y comparar la tasa de alarma anticipada frente al resultado final del simulador, para medir si la senal de riesgo es informativa.
- Analisis de ablacion de senal visual: ejecutar las cabezas `kinematics` y `visual` sobre el mismo prefijo y cuantificar cuanto aporta la novedad visual, replicando el resultado del paper (incremento pareado de 0,00347 de AUROC en TEST-2).
- Depuracion de politicas durante el desarrollo: usar la puntuacion de la cabeza `kinematics` en el 25% del horizonte para identificar configuraciones de tarea con riesgo sistematicamente alto antes de invertir en rollouts completos.
- Construccion de lineas base para nuevos detectores: el paquete sirve como referencia determinista y reproducible (menos de 1e-12 de diferencia de puntuacion frente al pipeline original de scikit-learn en 936 comparaciones sinteticas) contra la que medir modelos mas complejos.
- Investigacion academica sobre prediccion temprana de fallos: el codigo y los umbrales congelados permiten reproducir los experimentos descritos en el articulo EgoOddball sin reentrenar.
- Validacion de registros de simulacion: comprobar que los logs de ManiSkill Bridge tienen la forma esperada (pre-accion `policy_state[:L+1]` y `qpos[:L+1]`, y solo `action[:L]` ejecutadas) antes de alimentar otros analisis.
- Fuera de uso: no debe emplearse para controlar hardware, como enclavamiento de seguridad ni para medir el instante de inicio del fallo o el margen de aviso util, segun advierte el propio autor.

## Benchmarks y rendimiento

| Prueba publicada | Macro AUROC estado/accion | Con novedad visual | Interpretacion |
|---|---:|---:|---|
| TEST-1, 416 rollouts, cuatro tareas | 0,715 | 0,726 | Solo descriptivo; Eggplant tuvo cuatro exitos elegibles, por debajo de los cinco requeridos |
| TEST-2, 1.248 rollouts, Carrot y Spoon | 0,77172 | 0,77519 | En el cuarto de horizonte, 1.199 episodios seguian siendo elegibles |

En TEST-2 el incremento pareado fue de 0,00347 (intervalo del 95%: 0,00073-0,00615), por debajo del objetivo practico preespecificado de 0,02. El intervalo es condicional a las configuraciones fijas y a los modelos congelados. La cabeza visual recibe supervision adicional a traves del banco de referencias, y las acciones ejecutadas ya contienen informacion de la politica basada en vision.

## Requisitos de hardware

- Inferencia en CPU: el paquete solo requiere NumPy; no necesita GPU para puntuar estado y acciones.
- VRAM estimada para la cabeza visual: no disponible en la documentacion; depende del codificador ResNet-18 externo, que no se incluye en el repositorio.
- GPU recomendadas: no disponibles; el autor no publica requisitos de GPU. Cualquier GPU capaz de ejecutar ResNet-18 en modo evaluacion seria suficiente para el codificador, pero no se especifica.
- Cabe en GPU de consumo: si, en el caso de la parte numerica (solo NumPy); el codificador visual externo es de tamano moderado y no requiere hardware de datacenter.
- Opciones de despliegue: ejecucion directa con `python failure_monitor.py` tras `pip install numpy`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El artefacto esta marcado con `inference: false` y no se proporcionan mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoOddball-FailureMonitor (xli431) | No disponible (nueve clasificadores logisticos) | No aplica (prefijos de trayectoria) | Deteccion de fallo por regresion logistica sobre estado, acciones y novedad visual | No disponible | Hugging Face, repo de 0,0 GB, 0 descargas |
| EgoOddball-ArmPredictor (xli431) | No disponible | No aplica | Prediccion de trayectoria de brazo del mismo proyecto | No disponible | Hugging Face, referenciado en la model card |
| Otros detectores de fallo robotico | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables en la informacion consultada.

## Limitaciones y advertencias

- Sesgos: los resultados se obtuvieron con un WidowX simulado a 5 Hz y con 640 rollouts de GR00T agrupados por configuracion; las tasas de falsa alarma pueden variar entre tareas porque el umbral es un percentil 95 agrupado sobre exitos de calibracion.
- La puntuacion ordena riesgo pero no tiene calibracion probabilistica demostrada; no debe interpretarse como probabilidad de fallo.
- Alucinacion y generalizacion: los resultados solo conciernen resultados finales del simulador; no establecen el instante de inicio del fallo, un margen de aviso util, transferencia al mundo real ni beneficio derivado de intervenir.
- TEST-1 es solo descriptivo y la tarea Eggplant conto con cuatro exitos elegibles, por debajo del minimo de cinco exigido.
- La mejora por novedad visual queda por debajo del objetivo practico de 0,02 de AUROC, por lo que la cabeza `visual` no esta justificada como mejora sustancial.
- Restricciones de entrada estrictas: no se debe pasar la accion L ni observaciones futuras; hay que respetar el orden y las escalas originales de las 8 posiciones articulares y los 7 componentes de accion; no se debe puntuar una tarea ya completada.
- La licencia no esta declarada: no se puede asumir permiso de uso comercial sin consultar al autor.
- Limitacion de idioma: el paquete solo maneja senales numericas y documentacion en ingles; no hay capacidades multilingues.
- Uso previsto: investigacion offline exclusivamente; prohibido como control de hardware o enclavamiento de seguridad.
- Dependencias externas no incluidas: el codificador ResNet-18 y la politica del robot deben aportarse por separado.
- El repositorio tiene 0 descargas y 0 likes y se creo el 1 de enero de 2027, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xli431/EgoOddball-FailureMonitor
- Articulo y suplemento: https://arxiv.org/abs/2611.38981
- Repositorio de codigo de evaluacion: https://github.com/xli431/egooddball-benchmark
- Demo de auditoria (Space): https://huggingface.co/spaces/xli431/EgoOddball
- Modelo relacionado ArmPredictor: https://huggingface.co/xli431/EgoOddball-ArmPredictor
