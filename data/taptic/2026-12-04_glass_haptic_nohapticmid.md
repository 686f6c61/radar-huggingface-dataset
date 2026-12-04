# TAPTIC/2026-12-04_glass_haptic_nohapticmid

## Resumen

TAPTIC/2026-12-04_glass_haptic_nohapticmid es una politica robotica de manipulacion (vision-lenguaje-accion) desarrollada por TAPTIC, un equipo de investigacion en robotica tactil. El modelo resuelve la tarea "agarrar suavemente un vaso de plastico y moverlo al punto objetivo" mediante control de un brazo robotico con entrada multimodal: imagenes de camara, senal tactil de un guante y una instruccion en lenguaje natural. Se trata de un fine-tuning del modelo base T-Rex sobre las demostraciones de entrenamiento del dataset `TAPTIC/grasp_plastic_glasses`.

El interes tecnico del modelo reside en su caracter de experimento de control cruzado (cross control): aplica demostraciones con feedback haptico sobre un modelo base entrenado con datos sin feedback haptico (T4). Esto permite aislar si el agarre suave proviene de las demostraciones del vaso o de los datos de pre-entrenamiento. La comparacion con `2026-12-02_glass_haptic_base` y `2026-12-02_glass_nohaptic_base` permite atribuir el comportamiento observado a la fuente correcta.

El repositorio ocupa 8,4 GB e incluye los pesos en formato PyTorch (`model.pt`), el encoder tactil, estadisticas de normalizacion y un self-test con 8 decisiones grabadas. La politica planifica 1,6 s por delante y requiere aproximadamente 0,29 s por decision, lo que impone un re-planificado cada 3-4 slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-lenguaje-accion basada en T-Rex (fine-tuning sobre Qwen3-VL-2B-Instruct como backbone de percepcion) |
| Parametros totales | no disponible (backbone Qwen3-VL-2B-Instruct; total del sistema no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` sin cuantizar) |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`, 8,4 GB); encoder tactil en `.pt`; self-test en `.npz` |

## Arquitectura y entrenamiento

El modelo es una politica de imitacion (behavior cloning) construida sobre T-Rex, que combina un backbone vision-lenguaje Qwen3-VL-2B-Instruct con un encoder tactil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`). Las entradas son imagenes de camara, senal tactil del guante del operador y una instruccion textual; la salida es una secuencia de acciones de 1,6 s de horizonte. El entrenamiento se realizo sobre las demostraciones de `TAPTIC/grasp_plastic_glasses` con 60 epocas, incluyendo grabaciones completas (con liberacion y ultima accion repetida) y los fotogramas alrededor de las pausas de teleoperacion de los operadores.

La innovacion metodologica es el control cruzado: este modelo parte del modelo base T4 (mid-entrenado con datos feedback-OFF), pero se fine-tunea con demostraciones que incluyen feedback haptico. La receta, datos, entradas y numero de pasos son identicos a los de los modelos base; solo cambia el modelo de partida. Esto permite comparar con `2026-12-02_glass_haptic_base` (mismas demostraciones, base haptico) y `2026-12-02_glass_nohaptic_base` (mismo base, demostraciones sin haptico) para aislar el efecto del feedback tactil en el agarre.

## Capacidades

- Manipulacion robotica de precision: agarre suave y transporte de objetos fragiles (vasos de plastico) a un punto objetivo.
- Percepcion multimodal: vision (camaras), tacto (encoder VQ-VAE sobre senal del guante) y lenguaje natural (instruccion de tarea).
- Planificacion de acciones a 1,6 s de horizonte con re-planificado cada 3-4 slots (2,5-3 decisiones por segundo).
- Operacion con entrada tactil desactivada (`touch_off=True`) para ablaciones en robot, usando las entradas de entrenamiento para tacto ausente.
- Robustez parcial ante oclusion visual: el modelo mantiene cierto rendimiento con camaras enmascaradas cerca del contacto (degradacion de ~53 mm en distancia media).
- Ejecucion en tiempo real: 0,29 s por decision en NVIDIA H200 NVL.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de LLM; es una politica robotica cerrada.

## Casos de uso

- Investigacion en robotica tactil: el modelo sirve como condicion experimental en un estudio controlado sobre el efecto del feedback haptico en el agarre, comparandose con los modelos base y el otro modelo cruzado.
- Agarre de objetos fragiles en linea de montaje: la politica puede integrarse en una celda robotica para manipular vasos de plastico u objetos deformables con control de fuerza, usando el encoder tactil para modular la presion.
- Benchmarking de politicas VLA: sirve como referencia para evaluar recetas de fine-tuning (control cruzado) frente a modelos base con la misma arquitectura.
- Ablacion de modalidades en produccion: la opcion `touch_off` permite desplegar el modelo en robots sin sensor tactil, midiendo la perdida de rendimiento en el mismo entorno.
- Recoleccion de datos de evaluacion: el modelo esta disenado para registrar resultados por ensayo (exito, fallo, posiciones, latencia), lo que facilita la generacion de datasets de evaluacion estandarizados.
- Prototipado de politicas de imitacion: el checkpoint y el self-test incluidos permiten validar el pipeline de despliegue (`taptic_policy.py`) antes de integrarlo en un robot real.
- Estudio de robustez ante oclusion: con las camaras enmascaradas cerca del contacto, el modelo cuantifica la contribucion de la vision frente al tacto, util para disenar sistemas con sensores limitados.

## Benchmarks y rendimiento

Resultados offline proporcionados por el autor (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones held-out | Grabacion completa | Release | Camaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC) (tipo propio) | 22,7 mm | 29,3 mm | +53,7 mm | +0,26 / +0,13 mm |
| Vasos sin feedback de guante (NOHAPTIC) | 31,2 mm | 37,6 mm | +52,8 mm | +0,06 / -0,11 mm |

Verificaciones en el cluster de entrenamiento (job 8188):

| Comprobacion | Resultado |
|---|---|
| Self-test en NVIDIA H200 NVL | PASS: 0,00 mm, 0,00 grados, entradas tactiles identicas; 0,29 s por decision, 8,0 GiB de memoria GPU |
| Wrapper vs evaluacion offline (27 decisiones de 3 demostraciones held-out) | 0,5 mm de media (una muestra a la vez en lugar de batch) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 8,0 GiB de memoria GPU en inferencia (medido en NVIDIA H200 NVL con el checkpoint sin cuantizar).
- GPU recomendadas: NVIDIA H200 NVL (entorno de referencia); cualquier GPU con al menos 8 GiB de VRAM libre y soporte para PyTorch deberia poder ejecutar el checkpoint, aunque la latencia puede variar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GiB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 en adelante), aunque no se han publicado mediciones de latencia en estas.
- Opciones de despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-piggybank` o `gcaddeo/taptic-force`); requiere el backbone `Qwen3-VL-2B-Instruct` descargado aparte en `~/models/Qwen3-VL-2B-Instruct`.
- Latencia y throughput: 0,29 s por decision en H200 NVL; re-planificar cada 3-4 slots (2,5-3 decisiones por segundo); nunca dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Base de partida | Demostraciones | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TAPTIC/2026-12-04_glass_haptic_nohapticmid` (este) | T4 (mid-entrenado feedback-OFF) | Con feedback haptico | Control cruzado | no disponible | Hugging Face |
| `TAPTIC/2026-12-02_glass_haptic_base` | Base haptico | Con feedback haptico | Base con haptico | no disponible | Hugging Face |
| `TAPTIC/2026-12-02_glass_nohaptic_base` | T4 (mid-entrenado feedback-OFF) | Sin feedback haptico | Base sin haptico | no disponible | Hugging Face |
| `TAPTIC/..._glass_nohaptic_hapticmid` | Base haptico | Sin feedback haptico | Control cruzado inverso | no disponible | Hugging Face |

No se dispone de comparacion con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ejecuta la tarea "agarrar suavemente un vaso de plastico y moverlo al punto objetivo"; no es un modelo de proposito general.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Dependencia del backbone externo: requiere descargar `Qwen3-VL-2B-Instruct` por separado, con su propia licencia y condiciones.
- Riesgo de fallo fisico: el modelo puede fallar el agarre, aplastar o deformar el vaso, dejar caer el objeto, no liberar o liberar en el lugar equivocado; requiere las comprobaciones de seguridad del README de despliegue.
- Sensibilidad a la oclusion: con camaras enmascaradas cerca del contacto, la distancia media empeora ~53 mm, lo que indica dependencia critica de la vision en esa fase.
- Uso limitado del tacto en esta variante: la ablacion touch-off muestra variaciones minimas (+0,26 / +0,13 mm en TAPTIC), lo que sugiere que el modelo cruzado apenas aprovecha la senal tactil en esta condicion.
- Diferencias entre GPUs: el self-test puede desviarse ~1 mm en hardware distinto al de entrenamiento.
- Sin datos de sesgos, idiomas ni contexto: no se han publicado evaluaciones de robustez mas alla de las grabaciones held-out descritas.
- Los resultados offline solo ordenan modelos; la validacion definitiva requiere ejecucion en el robot con las mismas colocaciones y ensayos alternados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-04_glass_haptic_nohapticmid
- Modelo base con haptico: https://huggingface.co/TAPTIC/2026-12-02_glass_haptic_base
- Modelo base sin haptico: https://huggingface.co/TAPTIC/2026-12-02_glass_nohaptic_base
- Modelo cruzado inverso: https://huggingface.co/TAPTIC/2026-12-04_glass_nohaptic_hapticmid
- Dataset de demostraciones: https://huggingface.co/TAPTIC/grasp_plastic_glasses
- Backbone de percepcion: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Codigo de despliegue: ramas `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force` del repositorio del autor (no se proporciona URL directa)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
