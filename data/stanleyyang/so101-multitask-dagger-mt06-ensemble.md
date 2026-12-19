# StanleyYang/so101-multitask-dagger-mt06-ensemble

## Resumen

SO-101 multitask DAgger ensemble es un modelo de politica robotica para control de manipulacion multitarea, desarrollado por StanleyYang. Implementa un ensemble de tres politicas independientes inicializadas de forma separada que controlan tres tareas de manipulacion (Lift, Stack y Sort con dos brazos) sobre un robot SO-101 en simulacion. Cada miembro del ensemble procesa todas las tres tareas, y en cada decision se selecciona un unico miembro mediante un muestreo determinista por episodio.

El modelo resuelve el problema de aprendizaje por imitacion con DAgger (Dataset Aggregation) en un escenario simulado de manipulacion con action chunking. La arquitectura combina un backbone ResNet-18 (hasta la capa 3) para extraer tokens espaciales de las vistas RGB, tokens de brazo derivados de mediciones articulares y una representacion de tarea, procesados por 2 capas de encoder y 3 capas de decoder Transformer con ancho 192 y 6 cabezas de atencion. El checkpoint `round-30` alcanzo 292 de 300 simulaciones fijas exitosas (97,33%), con 99/100 en Lift, 98/100 en Stack y 95/100 en Sort.

La relevancia actual radica en que es un ejemplo concreto de ensemble de politicas para robotica con action chunking, entrenado con DAgger en simulacion, con un wrapper de inferencia autocontenido y un ejemplo ejecutable en CPU que no requiere robot fisico ni renderizador. El modelo tiene 16.734.774 parametros totales y un tamano de repositorio de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (2 capas encoder, 3 capas decoder, ancho 192, 6 cabezas) con backbone ResNet-18 hasta layer 3; ensemble de 3 politicas |
| Parametros totales | 16.734.774 (metadatos Hub); 16.720.542 parametros entrenables segun model card |
| Parametros activos | No aplica (no es MoE); un unico miembro del ensemble se ejecuta por decision |
| Longitud de contexto | Historial de episodio en pasos t-15, t-10, t-5 y t (4 observaciones); 108 tokens espaciales por vista y observacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no linguistico) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (safetensors en tags del Hub; checkpoint.pt mencionado en la model card) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres politicas independientemente inicializadas. Cada miembro tiene sus propios pesos, incluido el backbone. La entrada de cada miembro combina: tokens espaciales extraidos de las vistas RGB mediante ResNet-18 hasta la capa 3 (108 tokens espaciales por vista y observacion), tokens de brazo derivados de mediciones articulares, diferencias y la intencion de pinza, y un token de tarea. Estos tokens pasan por 2 capas de encoder Transformer y 3 capas de decoder Transformer con consultas de paso y de brazo, que producen 30 predicciones por brazo; se ejecutan las primeras 5 acciones para todos los brazos (action chunking). El Transformer usa ancho 192 y 6 cabezas de atencion.

El entrenamiento se realiza con DAgger en simulacion, con supervision adicional de localizacion de objetos y estado de agarre durante el entrenamiento (el wrapper de inferencia solo devuelve planes de accion). La seleccion de miembro se realiza mediante un generador NumPy por episodio sembrado con `[42, episode_seed, 713]`, que muestrea uniformemente con reemplazo cada cinco comandos (control a 30 Hz). Ambos brazos usan siempre el mismo muestreo. El miembro seleccionado codifica las cuatro observaciones reales, incluidas las recogidas bajo otros miembros; el historial faltante repite la primera observacion. La intencion previa de pinza y el estado del actuador persisten entre cambios de miembro, y el selector mantiene un historial separado por slot. Las tareas se definen como: ID 0 Lift (vista frontal y muneca derecha, brazo derecho), ID 1 Stack (vista frontal y muneca derecha, brazo derecho) e ID 2 Sort (vista frontal, muneca izquierda y muneca derecha, brazos izquierdo y derecho).

## Capacidades

- Control de manipulacion robotica multitarea en simulacion: Lift, Stack y Sort con dos brazos.
- Action chunking: devuelve 30 predicciones por brazo y ejecuta las primeras 5 acciones.
- Ensemble con seleccion determinista por episodio: tres miembros independientes, uno activo por decision, con historial y estado de pinza persistentes entre cambios.
- Procesamiento de observaciones RGB multi-vista (hasta tres vistas: frontal, muneca izquierda y muneca derecha) con ResNet-18 hasta layer 3.
- Procesamiento de estado articular: cinco angulos medidos en grados, apertura de pinza medida en porcentaje y ultima intencion binaria CLOSE.
- Soporte de inferencia en CPU sin robot, renderizador ni dataset de entrenamiento (ejemplo con entradas sinteticas).
- Supervision de localizacion de objetos y estado de agarre durante entrenamiento (no expuesta en inferencia).
- No es un modelo linguistico: no tiene capacidades de generacion de texto, codigo, matematicas, vision general ni tool calling.

## Casos de uso

- Evaluacion de politicas de imitacion en simulacion: el modelo permite reproducir las 300 simulaciones fijas de validacion (semillas 9.000.000, 9.010.000 y 9.020.000, plazo de 45 segundos) para comparar checkpoints y medir tasas de exito por tarea sin necesidad de robot fisico.
- Desarrollo de pipelines de control con action chunking: el wrapper devuelve arrays de forma (requests, 5, arms, 6) con cinco objetivos articulares absolutos y un logit CLOSE por fila, lo que permite integrar el modelo en un bucle de control a 30 Hz con llamadas cada cinco comandos.
- Investigacion sobre ensembles en robotica: los tres miembros independientes con seleccion por episodio permiten estudiar el efecto de la diversidad de politicas y del muestreo determinista en la robustez de la tarea.
- Prototipado de tareas de manipulacion con SO-101: las tareas Lift, Stack y Sort sirven como banco de pruebas para validar configuraciones de camaras (perfil `sim2real` con camara de muneca izquierda) y limites articulares definidos en `config.json`.
- Generacion de datos sinteticos y pruebas de integracion: el ejemplo en CPU con entradas sinteticas (RGB uint8 de forma vista x 144 x 192 x 3 y estado float32 de forma 1 x 7) permite validar el wrapper de inferencia y el formato de salida sin hardware.
- Analisis de transiciones entre miembros del ensemble: la persistencia de la intencion de pinza y del estado del actuador entre cambios de miembro permite estudiar la continuidad de comandos y la aplicacion de restricciones de slew y limites articulares por parte del llamador.
- Formacion y benchmarking interno: la tabla de 26 rondas de entrenamiento con tasas de exito por tarea proporciona una referencia para comparar metodos de entrenamiento DAgger y estrategias de seleccion de checkpoint.

## Benchmarks y rendimiento

Los datos de validacion corresponden a 100 episodios fijos por tarea (300 en total) con semillas 9.000.000, 9.010.000 y 9.020.000, plazo de 45 segundos, misma politica de conmutacion y perfil `sim2real` con camara de muneca izquierda (version de rango 3). El exito requiere mantener la elevacion tres segundos, una pila liberada estable o ambos cubos colocados de forma estable en las zonas asignadas. Segun la model card, estas puntuaciones se usaron para seleccionar el checkpoint y no estiman el rendimiento en un conjunto de test independiente.

| Checkpoint / ronda | Lift | Stack | Sort | Exitos | Media |
|---|---:|---:|---:|---:|---:|
| Round 1 | 43% | 50% | 21% | 114/300 | 38,0% |
| Round 5 | 91% | 69% | 13% | 173/300 | 57,7% |
| Round 10 | 99% | 71% | 20% | 190/300 | 63,3% |
| Round 15 | 97% | 85% | 64% | 246/300 | 82,0% |
| Round 20 | 98% | 91% | 90% | 279/300 | 93,0% |
| Round 22 | 97% | 97% | 94% | 288/300 | 96,0% |
| Round 25 | 99% | 89% | 95% | 283/300 | 94,3% |
| Round 26 | 98% | 97% | 80% | 275/300 | 91,7% |
| Round 30 (checkpoint publicado) | 99% | 98% | 95% | 292/300 | 97,33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 16,7 millones de parametros y un repositorio de 0,8 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo oficial esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano del modelo.
- Opciones de despliegue: el wrapper de inferencia `modeling_so101` con `load_policy()` sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robotica).
- Latencia y throughput estimados: no disponibles; el control opera a 30 Hz con llamadas cada cinco comandos, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de politicas de imitacion para robotica SO-101 con DAgger y action chunking, pero no se han facilitado alternativas de la misma categoria, tamano o tarea para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion: el rendimiento en robot fisico es desconocido, segun la propia model card.
- Las tasas de exito (97,33% en round 30) se obtuvieron sobre 300 episodios fijos usados para seleccion de checkpoint; no estiman el rendimiento en un conjunto de test independiente.
- La configuracion usa camaras de muneca montadas a la izquierda y un perfil `sim2real` concreto (version de rango 3); cambiar la configuracion de sensores o el perfil puede invalidar el rendimiento.
- La licencia no esta disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- El llamador debe aplicar los limites articulares y las restricciones de slew; el wrapper no los impone.
- El ejemplo incluido no realiza actuacion real; el simulador evalua el logit CLOSE contra cero y usa `BinaryGripper` con el objetivo de pinza previo, la apertura medida y el indice de comando.
- El modelo no es linguistico y no soporta generacion de texto, tool calling ni capacidades multilingues.
- El checkpoint `round-30` debe fijarse por revision para reproducir exactamente los resultados; incluye las tres politicas, estados de optimizador y estados de generador aleatorio.
- Riesgo de sobreajuste a las semillas de validacion fijas y a la distribucion de simulacion empleada en el entrenamiento.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento fuera de distribucion en escenarios no simulados.

## Enlaces

- Hugging Face: https://huggingface.co/StanleyYang/so101-multitask-dagger-mt06-ensemble
- Revision del checkpoint: https://huggingface.co/StanleyYang/so101-multitask-dagger-mt06-ensemble/tree/round-30
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
