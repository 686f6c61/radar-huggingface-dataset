# vikkash27/reality-check-learned-vla

## Resumen

Reality Check learned joint trajectory experiment es un checkpoint experimental de politica motora aprendida publicado por el usuario vikkash27 en Hugging Face. Se trata de un modelo de vision-lenguaje-accion (VLA) de escala muy reducida, entrenado exclusivamente sobre trayectorias simuladas exitosas de una celda robotica con brazo UR12e en tareas de manipulacion de tornilleria (bolt-to-tray, washer-to-tray, nut-to-tray y nut-to-pocket). No emplea pesos preentrenados ni una red neuronal profunda convencional: son cuatro cabezas de regresion ridge que predicen una trayectoria completa de seis articulaciones y un calendario absoluto de apertura de pinza.

El modelo resuelve el problema de generar comandos de articulacion condicionados a una observacion inicial (JPEGs de muneca actual y objetivo, contexto de instruccion y propiocepcion). Su relevancia no radica en el rendimiento, sino en su valor como experimento de validacion: la model card documenta de forma explicita fallos de transferencia y cruces de limites de fuerza, y concluye que el release geometrico congelado sigue siendo la recomendacion actual. Es, por tanto, un artefacto de investigacion sobre behavior cloning y reality check, no un modelo listo para produccion.

El entrenamiento se realizo sobre solo 20 layouts exitosos de un panel de 32, con 5.294 filas de accion. La evaluacion final sobre 16 layouts industriales independientes arrojo 2 colocaciones completadas de 16 solicitudes y ocho paradas por fuerza en el TCP simulado. El autor declara explicitamente que su tasa de exito y de paradas de fuerza son inadecuadas para release o uso en brazo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro cabezas de regresion ridge condicional sobre caracteristicas de vision y propiocepcion; no es un transformer |
| Parametros totales | no disponible (matrices de coeficientes con rango acotado por el numero de padres de entrenamiento exitosos independientes menos uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado a una unica observacion inicial de paso cero; sin actualizacion visual durante el episodio) |
| Tipos de cuantizacion | no disponible (pesos en NPZ, sin cuantizacion publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (cuatro cabezas), model_config.json con checksums, carpeta runtime/ |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo generativo de tokens. Se compone de cuatro cabezas de regresion ridge ajustadas condicionalmente, cada una con 64 nudos (knots), seis objetivos de articulacion comandada y una apertura absoluta de pinza por nudo. Cada cabeza recibe 233 caracteristicas de entrada y produce 448 valores de salida. Las caracteristicas provienen de JPEGs publicos de muneca actual y objetivo, JPEGs izquierdo y derecho, contexto de instruccion y propiocepcion inicial; el registro geometrico RGB aporta estimaciones iniciales de origen y destino, y seis reducciones RGB gruesas aportan contexto de escena.

No hay pesos preentrenados externos. El entrenamiento admitio 20 layouts exitosos de un panel de 32 (siete bolt-to-tray, cuatro washer-to-tray, cuatro nut-to-tray y cinco nut-to-pocket), cuyas 5.294 filas de accion son diferencias realmente aplicadas en el objetivo de articulacion mas la apertura absoluta de pinza, verificadas por el escritor de trazas contra estados de comando adyacentes. Los fallos no aportaron etiquetas de imitacion. Se incluyen reintentos exitosos de bolt y trayectorias de empuje y readquisicion de nut. Un tracker generico emite fragmentos de cuatro pasos de incrementos de objetivo de articulacion acotados a 0,018 rad por paso de 50 ms. El modelo no actualiza las caracteristicas visuales de escena durante el episodio.

## Capacidades

- Prediccion de una trayectoria completa de referencia de seis articulaciones y un calendario absoluto de apertura de pinza condicionada a una observacion inicial.
- Control de un brazo UR12e en simulacion de forma independiente del dispatcher adaptativo.
- Soporte de cuatro contextos de tarea: bolt-to-tray, washer-to-tray, nut-to-tray y nut-to-pocket.
- Abtencion explicita ante composiciones ordenadas no entrenadas o ante falta de registro visual.
- Generacion de incrementos de comando de articulacion en fragmentos de cuatro pasos con limite de 0,018 rad por paso de 50 ms.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni razonamiento simbolico.
- Capacidad multilingue limitada al ingles como idioma de instruccion.

## Casos de uso

- Investigacion sobre behavior cloning: servir como linea base reproducible de imitacion pura sobre trayectorias simuladas, con trazabilidad completa de las 5.294 filas de accion y hashes de fisica, para comparar contra metodos con actualizacion visual.
- Estudio de reality check y transferencia sim-a-real: el checkpoint documenta fallos medidos de transferencia (2/16 colocaciones, ocho paradas de fuerza), lo que lo hace util como caso de analisis de brechas de dominio en celdas UR12e.
- Evaluacion de abtencion ante composiciones no vistas: permite medir si una politica aprende a no actuar cuando la instruccion cae fuera de distribucion, comparando sus cero iniciaciones en el bloque M16-insertion con el dispatcher adaptativo.
- Pruebas de infraestructura de inferencia local: el snapshot pasa el self-test del organizador 10/10 en una imagen CPU bloqueada de red, con 82 llamadas HTTP y 0,171 s acumulados de act, util como banco de pruebas de serving sin GPU.
- Analisis de ablacion de caracteristicas visuales: la ablacion que elimina solo el pooling RGB grueso mantiene el rendimiento en 2/8 en desarrollo, lo que permite estudiar la contribucion marginal de cada bloque de caracteristicas.
- Reproduccion de experimentos de trayectoria articular: los cuatro NPZ y el model_config.json con checksums permiten reproducir bit a bit las acciones aprendidas y verificar la paridad con el hash nativo.

## Benchmarks y rendimiento

Los datos de evaluacion publicados en la model card son los siguientes:

| Metrica | Learner standalone | Comparacion adaptativa |
|---|---|---|
| Iniciaciones (16 solicitudes finales canonicas) | 16 | 15 |
| Recogidas (pickup) | 3 | 10 |
| Colocaciones completadas | 2 | 8 |
| Paradas de fuerza TCP simuladas | 8 | 0 |
| Iniciaciones con parafrasis compuestas no familiares | 16 | 0 |
| Colocaciones con parafrasis compuestas | 2 | 8 (mismas dos) |
| Bloque M16-insertion + washer-to-tray no visto | 0 iniciaciones, 0 ensamblajes | 0 iniciaciones, 0 ensamblajes |
| Controles publicos de regresion (4) | 0 completados, 2 paradas de fuerza | 3 completados |
| Desarrollo (8 layouts) | 2/8 | 6/8 |
| Ablacion sin pooling RGB grueso (desarrollo) | 2/8 | no aplica |

Las dos colocaciones aprendidas exitosas (semillas 7793102 y 7793106) fueron ambas nuevos exitos nut-to-tray frente a la comparacion canonica, pero se perdieron ocho colocaciones de la comparacion. El self-test del organizador paso 10/10 en la imagen CPU rc-policy-v13; un episodio HTTP local completo realizo 82 llamadas con 0,171 s de tiempo acumulado de act y arranque de 0,015 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo son matrices ridge en NPZ de tamano muy reducido y el repo ocupa 0,0 GB, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; la model card documenta ejecucion en una imagen CPU bloqueada de red (rc-policy-v13), sin requisito de GPU.
- Cabe en cualquier GPU consumer e incluso en CPU; no se requiere acelerador.
- Opciones de despliegue: ejecucion offline con `OPENBLAS_NUM_THREADS=1 python run_inference.py observation.json`; serving persistente mediante el punto de entrada `learned_motion.participant:LearnedMotorPolicy`; todos los ficheros se cargan localmente desde `/weights`.
- Latencia y throughput: 0,171 s de tiempo HTTP acumulado en 82 llamadas para un episodio completo; arranque de 0,015 s. No se dispone de throughput sostenido medido en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reality-check-learned-vla (este) | no disponible (ridge) | una observacion inicial | 2/16 colocaciones, 8 paradas de fuerza | Apache 2.0 | Hugging Face, 1 descarga |
| Dispatcher adaptativo (referencia interna de la model card) | no disponible | no disponible | 8/16 colocaciones, 0 paradas de fuerza | no disponible | no disponible |
| Release geometrico congelado (referencia interna) | no disponible | no disponible | no disponible (recomendacion actual del autor) | no disponible | no disponible |

No se dispone de informacion sobre otros modelos VLA comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito inadecuada para release o uso en brazo real: 2/16 colocaciones finales y ocho paradas de fuerza TCP simuladas.
- El propio autor declara que el release geometrico congelado sigue siendo la recomendacion actual.
- El checkpoint esta ligado a la celda de simulacion y a la calibracion de camara; el comportamiento en brazo real, geometria desconocida y ensamblaje multi-paso general no se ha establecido.
- No actualiza las caracteristicas visuales de escena durante el episodio, lo que limita la correccion ante desviaciones.
- Solo captura cuatro familias cortas de movimiento y falla en transferencia amplia.
- Se abstiene en composiciones ordenadas no entrenadas y ante falta de registro visual; cero iniciaciones en el bloque M16-insertion.
- Entrenado sobre solo 20 layouts y 5.294 filas de accion; los fallos no aportaron etiquetas de imitacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de comandos incorrectos con consecuencias fisicas (paradas de fuerza).
- Idioma de instruccion limitado al ingles.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan cualquier despliegue en produccion.
- Las dimensiones y el orden de las camaras publicas se asumen; desviaciones de calibracion degradan el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/vikkash27/reality-check-learned-vla
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
