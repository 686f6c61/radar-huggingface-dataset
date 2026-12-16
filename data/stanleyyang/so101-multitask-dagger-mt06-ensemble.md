# StanleyYang/so101-multitask-dagger-mt06-ensemble

## Resumen

SO-101 multitask DAgger ensemble es un conjunto de tres politicas de imitacion para robotica manipulativa, desarrollado por StanleyYang, orientado a control de un brazo robotico SO-101 en tres tareas: Lift, Stack y Sort (esta ultima con dos brazos). Cada politica es una red neuronal independiente de aproximadamente 5,57 millones de parametros que procesa observaciones RGB, estado articular y un identificador de tarea, y devuelve planes de accion de cinco pasos para todos los brazos activos. En total el ensemble suma 16.720.542 parametros entrenables.

El modelo resuelve el problema de la generalizacion en aprendizaje por imitacion mediante DAgger (Dataset Aggregation): en cada ronda se recogen trayectorias del propio estudiante y se corrigen con un experto, de modo que la politica aprende a recuperarse de sus propios errores. La innovacion principal es el uso de action chunking (prediccion de 30 acciones por brazo, de las que se ejecutan las cinco primeras) combinado con un selector estocastico por episodio que elige un miembro del ensemble cada cinco comandos a 30 Hz.

La version publicada corresponde a la ronda 15, que alcanzo una tasa media de exito del 82,0% (246 de 300 simulaciones fijas) y fue seleccionada como `best-through-15`. Es relevante porque documenta de forma transparente la curva de aprendizaje ronda a ronda y porque el checkpoint incluye pesos, estados del optimizador y estados del generador aleatorio, lo que permite reproducir el entrenamiento. Todo el desarrollo y la evaluacion se hicieron en simulacion; el rendimiento en robot fisico es desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 politicas; cada una con backbone ResNet-18 (hasta layer 3), 2 capas de transformer encoder y 3 capas de transformer decoder con consultas de paso y brazo; anchura 192 y 6 cabezas de atencion |
| Parametros totales | 16.720.542 entrenables segun la model card (16.734.774 en metadatos del Hub) |
| Parametros activos | No es MoE; se ejecuta un solo miembro del ensemble por decision |
| Longitud de contexto | Historial de episodio en los pasos t-15, t-10, t-5 y t; 108 tokens espaciales por vista y observacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robotica); no disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint.pt`) y safetensors; repo de 0,3 GB |

## Arquitectura y entrenamiento

Cada miembro del ensemble tiene pesos propios, incluido el backbone. La entrada RGB pasa por una ResNet-18 truncada en layer 3 para producir tokens espaciales (108 por vista y observacion). Las mediciones articulares, sus diferencias y la intencion de pinza se codifican como tokens de brazo, y el identificador de tarea como token de tarea. El transformer (anchura 192, 6 cabezas) procesa estos tokens mediante 2 capas de encoder y 3 de decoder con consultas de paso y brazo, y emite 30 predicciones por brazo, de las que se aplican las 5 primeras. Durante el entrenamiento tambien se supervisan la localizacion de objetos y el estado de agarre; el wrapper de inferencia solo devuelve planes de accion.

El entrenamiento sigue un esquema DAgger por rondas. La ronda 1 uso tres epocas de behavior cloning sobre 1.000 demostraciones expertas exitosas por tarea. Cada ronda posterior recogio 200 trayectorias completas del estudiante por tarea con el ensemble congelado; el Sampler V3 retuvo hasta 20 correcciones por trayectoria a partir de como maximo 28 consultas. Todos los miembros compartieron los datos y se entrenaron juntos con shuffles y estados AdamW separados, recibiendo 750 actualizaciones por ronda en cinco bloques iguales. Desde la ronda 2, cada actualizacion muestreo 32 correcciones actuales y 32 ventanas de demostracion.

La seleccion de miembro es estocastica y reproducible: un generador NumPy por episodio sembrado con `[42, episode_seed, 713]` sortea uniformemente con reemplazo cada cinco comandos (control a 30 Hz), y ambos brazos usan siempre el mismo sorteo. El miembro seleccionado codifica las cuatro observaciones reales, incluidas las recogidas bajo otros miembros; el historial ausente repite la primera observacion, y la intencion previa de pinza y el estado del actuador persisten entre cambios. El selector mantiene un historial independiente por slot.

## Capacidades

- Control robotico multitarea: una misma politica (cada miembro) resuelve Lift, Stack y Sort mediante un identificador de tarea.
- Action chunking: predice 30 acciones por brazo y devuelve las 5 primeras en forma de objetivos articulares absolutos y un logit de cierre de pinza.
- Entrada multimodal: imagenes RGB (uint8, vistas x 144 x 192 x 3), estado articular (5 angulos en grados, apertura de pinza en porcentaje e intencion binaria de cierre).
- Soporte de dos brazos: la tarea Sort usa vista frontal y dos vistas de muneca (izquierda y derecha) con orden de brazos izquierdo y derecho.
- Ensemble con seleccion por episodio: tres miembros independientes elegidos de forma determinista a partir de la semilla del episodio.
- Supervisión auxiliar durante entrenamiento de localizacion de objetos y estado de agarre (no expuesta en inferencia).
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision general, tool calling ni capacidades multilingues.

## Casos de uso

- Manipulacion de laboratorio en simulacion: el modelo puede ejecutar las tareas Lift, Stack y Sort sobre el perfil `sim2real` con camaras montadas a la izquierda, lo que permite validar politicas antes de transferirlas a hardware.
- Generacion de datos sinteticos para entrenamiento: al ejecutar el ensemble en simulador se pueden recoger trayectorias etiquetadas de exito y fallo que alimenten rondas posteriores de DAgger o entrenamientos de otros modelos.
- Investigacion en aprendizaje por imitacion: la publicacion de la curva de exito por ronda (de 38,0% en la ronda 1 a 82,0% en la ronda 15) y de los estados del optimizador permite reproducir y analizar el efecto de DAgger y del ensemble.
- Evaluacion de robustez ante cambios de politica: el selector estocastico por episodio permite medir como se comporta el sistema cuando el miembro activo cambia cada cinco comandos, un escenario util para estudiar estabilidad de control.
- Integracion en pipelines de simulacion a 30 Hz: el wrapper devuelve arrays NumPy con forma (requests, 5, arms, 6) y el simulador aplica `BinaryGripper` con el objetivo previo de pinza, lo que facilita conectarlo a entornos existentes.
- Prototipado de control con restricciones fisicas: el llamador aplica limites articulares y restricciones de slew, de modo que el modelo puede usarse como generador de referencias dentro de un lazo de control con saturacion.
- Docencia y benchmarking de robotica: el ejemplo incluido en CPU con entradas sinteticas permite verificar la instalacion y el formato de entrada sin robot, renderizador ni dataset.

## Benchmarks y rendimiento

Los datos disponibles provienen de la validacion del autor en simulacion: 100 episodios fijos por tarea (semillas 9.000.000, 9.010.000 y 9.020.000), plazo de 45 segundos, misma politica de conmutacion y perfil `sim2real` con camara montada a la izquierda (version de rango 3). El exito exige mantener el levantamiento 3 segundos, una pila liberada estable o ambos cubos colocados en las zonas asignadas. Estas puntuaciones se usaron para seleccionar checkpoint y no estiman rendimiento en un conjunto de test independiente.

| Ronda | Lift | Stack | Sort | Exitos | Media |
|---:|---:|---:|---:|---:|---:|
| 1 | 43% | 50% | 21% | 114/300 | 38,0% |
| 2 | 45% | 39% | 9% | 93/300 | 31,0% |
| 3 | 49% | 34% | 10% | 93/300 | 31,0% |
| 4 | 89% | 60% | 18% | 167/300 | 55,7% |
| 5 | 91% | 69% | 13% | 173/300 | 57,7% |
| 6 | 93% | 75% | 23% | 191/300 | 63,7% |
| 7 | 95% | 77% | 33% | 205/300 | 68,3% |
| 8 | 95% | 58% | 56% | 209/300 | 69,7% |
| 9 | 98% | 75% | 54% | 227/300 | 75,7% |
| 10 | 99% | 71% | 20% | 190/300 | 63,3% |
| 11 | 97% | 86% | 43% | 226/300 | 75,3% |
| 12 | 98% | 79% | 19% | 196/300 | 65,3% |
| 13 | 98% | 76% | 58% | 232/300 | 77,3% |
| 14 | 96% | 85% | 39% | 220/300 | 73,3% |
| 15 | 97% | 85% | 64% | 246/300 | 82,0% |

La ronda 15 es la mejor en media (82,0%) y en Sort (64%), mientras que Lift se satura por encima del 95% desde la ronda 7. Sort muestra la mayor varianza entre rondas (del 9% en la ronda 2 al 64% en la 15), lo que refleja la dificultad de la tarea bimanual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 16,7 millones de parametros en float32 el peso de los tres miembros ronda los 67 MB, y el repo completo ocupa 0,3 GB.
- GPU recomendadas: no se especifican; el ejemplo de la model card esta disenado para ejecutarse en CPU con entradas sinteticas.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo; no se indica un modelo concreto de GPU.
- Opciones de despliegue: PyTorch con el wrapper `modeling_so101.load_policy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el control opera a 30 Hz y el sorteo de miembro se realiza cada cinco comandos.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La model card no cita alternativas de la misma categoria (politicas de imitacion para SO-101 o ensembles DAgger equivalentes), por lo que no es posible construir una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion: el rendimiento en robot fisico es desconocido.
- Perfil concreto de camaras: esta version usa camaras de muneca montadas a la izquierda; no se garantiza funcionamiento con otras configuraciones.
- Las puntuaciones de la tabla se usaron para seleccionar checkpoint sobre episodios fijos y no son una estimacion de rendimiento en test independiente.
- La licencia no esta disponible, por lo que el uso comercial queda sin definir y requiere consultar al autor.
- El modelo no incluye logica de actuacion: el llamador debe aplicar limites articulares y restricciones de slew, y el simulador debe interpretar el logit de cierre con `BinaryGripper`.
- La seleccion estocastica de miembro introduce variabilidad entre episodios con la misma semilla solo si cambia la semilla; la reproducibilidad depende de conservar la semilla de episodio.
- Requiere mantener continuidad de comandos y realimentacion entre planes; el historial ausente se rellena repitiendo la primera observacion, lo que puede degradar el comportamiento al inicio de episodios o tras reinicios.
- El ejemplo incluido no realiza actuacion real y solo valida el formato de entrada y salida.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/StanleyYang/so101-multitask-dagger-mt06-ensemble
- Revision recomendada: `best-through-15` (descarga con `hf download StanleyYang/so101-multitask-dagger-mt06-ensemble --revision best-through-15 --local-dir so101-ensemble`)
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
