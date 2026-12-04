# TAPTIC/2026-12-04_cardv2_haptic_base

## Resumen

TAPTIC/2026-12-04_cardv2_haptic_base es una politica robotica de manipulacion (un modelo de accion tipo vision-language-action) desarrollada por TAPTIC para la tarea concreta de insertar una tarjeta de credito en una cartera. No es un modelo de lenguaje general: es un policy fine-tuneado sobre el modelo base T3 (un modelo multimodal mid-entrenado sobre datos con feedback tactil) que parte de Qwen3-VL-2B-Instruct como backbone de percepcion y anade un encoder tactil discreto (VQ-VAE). El modelo genera comandos de accion planificando 1,6 segundos hacia delante a partir de entradas de camara de muneca, tactil y una instruccion de tarea en lenguaje natural.

El modelo se ha entrenado con 130 grabaciones de demostraciones de teleoperacion (100 de la recoleccion del 2 de diciembre mas 30 adicionales cerca de las mismas poses), registradas con feedback tactil al operador mediante guante. Es el modelo de referencia del estudio de ablacion sobre tacto de la serie cardv2: los otros modelos (`..._haptic_visiondeg`, `..._haptic_forcetargets`, `..._haptic_nowrist`, `..._cardv2_nohaptic_base`) son esta misma receta con un cambio cada uno, lo que permite comparar el efecto del tacto y de la camara de muneca de forma controlada.

Su relevancia es acotada y practica: es un artefacto de investigacion reproducible para estudiar como el feedback tactil y la vision influyen en el exito de una tarea de insercion de precision, con self-test verificado en cluster (L40S, 7,9 GiB de VRAM, 0,25 s por decision) y evaluacion offline publicada. No esta pensado como modelo de proposito general ni como servicio de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action policy sobre backbone Qwen3-VL-2B-Instruct con encoder tactil VQ-VAE (k64x2, delta) |
| Parametros totales | no disponible (pesos de 8,4 GB en `model.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (la instruccion de tarea se da en ingles: "Take the credit card and insert it in the wallet.") |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), mas `training_args.json`, `stats_data.json`, `config.json` y `processor/`; encoder tactil en `touch_encoder/vq2_v3_k64x2_delta.pt` |
| Entradas | camara de muneca (referencia), senal tactil, instruccion de texto |
| Horizonte de planificacion | 1,6 s por decision |
| Latencia por decision | ~0,25-0,26 s |
| Epocas / pasos de entrenamiento | 17 epocas, ~10.000 pasos |
| Datos de entrenamiento | 130 grabaciones de demostracion (teleoperacion con feedback tactil por guante) |

## Arquitectura y entrenamiento

La politica combina un backbone vision-language Qwen3-VL-2B-Instruct (que procesa la imagen de la camara de muneca y la instruccion de tarea) con un encoder tactil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta`), que convierte la senal de fuerza/tacto en tokens discretos. Sobre esa representacion multimodal el modelo genera comandos de accion para un horizonte de 1,6 s. El modelo parte de T3, un base model mid-entrenado sobre datos con feedback tactil y el mismo numero de grabaciones por tarea que la base sin feedback, y se fine-tunea con las 130 grabaciones de `TAPTIC/credit_card_new`.

El entrenamiento usa grabaciones completas (incluida la fase de liberacion, repitiendo la ultima accion mas alla del final) y conserva los frames alrededor de las pausas de teleoperacion del operador, una correccion presente en todos los modelos del estudio de tacto. Se realizaron 17 epocas (~10.000 pasos), equivalentes a los modelos piggybank. La normalizacion se aplica automaticamente desde `stats_data.json`. El repositorio incluye un self-test con 8 decisiones de una demostracion held-out cuyas salidas se calcularon en el cluster de entrenamiento, lo que permite verificar la reproducibilidad de la inferencia (diferencia esperada de ~1 mm en GPUs distintas de la L40S).

## Capacidades

- Generacion de comandos de accion para manipulacion robotica de precision (insercion de tarjeta en cartera) a partir de vision, tacto e instruccion de texto.
- Planificacion de trayectoria a corto plazo: 1,6 s por decision, con re-planificacion recomendada cada 3-4 slots (2,5-3 decisiones por segundo).
- Uso de feedback tactil: la ablacion "touch off" muestra que el modelo consume la senal tactil (degradacion de +0,01 / +0,14 mm en grabaciones con guante al anularla).
- Percepcion visual de la camara de muneca; el modelo puede ejecutarse con la camara desactivada (`wrist_off`) o con el tacto desactivado (`touch_off=True`), registrando el flag en cada salida.
- Condicionamiento por instruccion en lenguaje natural (caption de tarea).
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modos de razonamiento tipo thinking: es una policy de accion, no un modelo conversacional.

## Casos de uso

- Estudio de ablacion tactil en robotica: ejecutar este modelo como referencia y compararlo con `..._cardv2_nohaptic_base` en las mismas posiciones de tarjeta y cartera para cuantificar la contribucion del feedback tactil al exito de la tarea.
- Evaluacion de politicas de insercion de precision: usar la metrica offline de distancia media entre movimiento planificado y del operador (24,8 mm en grabaciones con guante; 28,3 mm en grabaciones sin guante) para clasificar variantes antes de pruebas en robot.
- Despliegue en robot real con camara de muneca: el modelo planifica 1,6 s por delante con ~0,26 s por decision, adecuado para bucles de control que re-planifican 2,5-3 veces por segundo.
- Recoleccion de datos comparativos: el autor pide registrar por ensayo exito, modo de fallo (fallo de agarre, tarjeta resbalada, choque con el borde de la cartera, tarjeta doblada, exceso de fuerza, no liberada, hesitacion), posiciones y tiempos, lo que permite construir un dataset de fallos para futuras iteraciones.
- Investigacion sobre robustez a oclusion: la evaluacion con ambas camaras enmascaradas cerca del contacto (+12,2 mm con guante, +8,0 mm sin guante) sirve para medir cuanto depende la politica de la vision en el momento critico.
- Validacion de reproducibilidad en nuevo hardware: el self-test incluido (8 decisiones held-out) permite verificar que la inferencia en una GPU distinta reproduce las salidas del cluster con ~1 mm de diferencia.
- Docencia y prototipado en laboratorio: al partir de Qwen3-VL-2B-Instruct y ejecutarse con el codigo `gcaddeo/taptic-piggybank` sin cambios, sirve como ejemplo completo de pipeline VLA con encoder tactil discreto.

## Benchmarks y rendimiento

Evaluacion offline del autor: distancia media (mm) entre el movimiento planificado y el del operador sobre el plan de 1,6 s (menor es mejor; solo ordena modelos, la decision final la toma el robot).

| Grabaciones held-out | Grabacion completa | Release | Camaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Con feedback de guante (TAPTIC, tipo propio) | 24,8 mm | 49,3 mm | +12,2 mm | +0,01 / +0,14 mm |
| Sin feedback de guante (NOHAPTIC) | 28,3 mm | 48,9 mm | +8,0 mm | +0,02 / +0,22 mm |

Verificaciones en cluster (job 8152):

| Comprobacion | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas tactiles identicas; 0,25 s por decision; 7,9 GiB de VRAM |
| Wrapper vs evaluacion offline (88 decisiones de 3 demostraciones held-out) | 1,0 mm de media (una muestra a la vez en lugar de batch) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB medidos en NVIDIA L40S durante el self-test, incluyendo backbone Qwen3-VL-2B-Instruct y encoder tactil.
- GPU recomendadas: NVIDIA L40S (verificada); cualquier GPU con al menos ~8 GiB de VRAM libre deberia poder ejecutar la inferencia, aunque el self-test puede diferir ~1 mm en otro tipo de GPU.
- Cabe en GPUs de consumo con 8 GiB o mas (por ejemplo, RTX 3060 Ti/4060 Ti de 8 GiB, RTX 4070/4080/4090), si bien no se documenta prueba en estas.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con el codigo de la rama `gcaddeo/taptic-piggybank` (o `gcaddeo/taptic-force`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~0,25-0,26 s por decision; re-planificar cada 3-4 slots para mantener 2,5-3 decisiones por segundo; nunca dejar que un plan se agote.
- Almacenamiento: repositorio de 8,4 GB; verificar integridad con `sha256sum -c SHA256SUMS` tras copiar.

## Comparativa con modelos similares

| Modelo | Tacto | Camara de muneca | Datos | Distancia offline (grabacion completa, con guante) | Notas |
|---|---|---|---|---|---|
| `..._cardv2_haptic_base` (este) | Si | Si | 130 grabaciones con feedback | 24,8 mm | Referencia del estudio |
| `..._cardv2_nohaptic_base` | No | Si | Demostraciones sin feedback | no disponible | Aisla el efecto del tacto |
| `..._cardv2_haptic_nowrist` | Si | No | 130 grabaciones con feedback | no disponible | Aisla el efecto de la camara de muneca |
| `..._cardv2_haptic_visiondeg` | Si | Si (variante) | 130 grabaciones con feedback | no disponible | Cambio de arquitectura de vision |
| `..._cardv2_haptic_forcetargets` | Si | Si (variante) | 130 grabaciones con feedback | no disponible | Cambio de arquitectura de objetivos de fuerza |

No se dispone de resultados numericos de los modelos comparables en la informacion proporcionada; el autor indica que deben ejecutarse en las mismas posiciones de tarjeta y cartera, alternando y con el mismo numero de ensayos.

## Limitaciones y advertencias

- Modelo de tarea unica: solo ejecuta la instruccion "Take the credit card and insert it in the wallet."; no es un modelo general ni responde a otras tareas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no documentados; la instruccion de tarea se proporciona en ingles.
- Riesgo de fallo fisico en robot real: el autor lista modos de fallo concretos (fallo de agarre, tarjeta resbalada o caida, choque con el borde de la cartera, tarjeta doblada, exceso de fuerza, no liberar, hesitacion o parada), con implicaciones de seguridad en el entorno de manipulacion.
- Dependencia de la calibracion: requiere `stats_data.json` para la normalizacion y el encoder tactil exacto `vq2_v3_k64x2_delta.pt`; usar otro encoder invalida las predicciones.
- Sensibilidad a la vision: enmascarar ambas camaras cerca del contacto degrada la distancia offline en +12,2 mm (con guante) y +8,0 mm (sin guante).
- Reproducibilidad dependiente del hardware: el self-test puede diferir ~1 mm en GPUs distintas de la L40S.
- No se documentan sesgos sociales (no es un modelo de lenguaje), pero si un posible sobreajuste a las 130 grabaciones y a las poses concretas de tarjeta y cartera usadas en la recoleccion.
- No hay informacion sobre cuantizacion ni despliegue en entornos de produccion a gran escala; el rendimiento en robot real solo puede confirmarse con los ensayos que el autor solicita registrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_base
- Modelo comparable sin feedback: https://huggingface.co/TAPTIC/2026-12-04_cardv2_nohaptic_base
- Modelo comparable sin camara de muneca: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_nowrist
- Modelo comparable con cambio de vision: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_visiondeg
- Modelo comparable con objetivos de fuerza: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_forcetargets
- Dataset de entrenamiento: https://huggingface.co/TAPTIC/credit_card_new
- Backbone de percepcion: Qwen3-VL-2B-Instruct (ruta local esperada `~/models/Qwen3-VL-2B-Instruct`; repositorio no enlazado en la informacion disponible)
- Codigo de despliegue: ramas `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force` del repositorio del proyecto (URL no proporcionada en la informacion disponible)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
