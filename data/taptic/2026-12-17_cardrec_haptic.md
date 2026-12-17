# TAPTIC/2026-12-17_cardrec_haptic

## Resumen

TAPTIC/2026-12-17_cardrec_haptic es un modelo de politica robotica (visuomotor policy) entrenado para la tarea de manipulacion "Take the credit card and insert it in the wallet". Lo desarrolla TAPTIC y se publica como checkpoint de un sistema de control de robot basado en un modelo de vision-lenguaje Qwen3-VL-2B-Instruct combinado con un encoder tactil (VQ-VAE) y un modulo de planificacion de acciones.

El modelo se entrena sobre 47 grabaciones de teleoperacion con demostraciones deliberadas de recuperacion: el operador desalinea la tarjeta a proposito, golpea el borde o falla, corrige y finalmente inserta. La innovacion principal es que el entrenamiento excluye los tramos de aproximacion a cada error planificado, de modo que el modelo aprende la correccion y la insercion pero no la intencion de fallar. Esto lo distingue de la variante base (solo demostraciones fluidas, 0 de 86 inserciones) y de la variante con errores deliberados completos.

La relevancia practica es que demuestra que un policy de ~2B de parametros con entrada multimodal (camaras + tacto) puede planificar a 1,6 s de horizonte con ~0,29 s por decision y ~8 GiB de VRAM, lo que lo hace desplegable en GPUs de centro de datos y potencialmente en GPUs de consumo de gama alta con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy visuomotor sobre Qwen3-VL-2B-Instruct con encoder tactil VQ-VAE (vq2_v3_k64x2_delta) |
| Parametros totales | no disponible (checkpoint de 8,4 GB; el backbone base es Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instruccion de tarea esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), mas `training_args.json`, `stats_data.json`, `config.json` y carpeta `processor/` |

## Arquitectura y entrenamiento

El modelo es un policy de manipulacion que combina un backbone de vision-lenguaje Qwen3-VL-2B-Instruct con un encoder tactil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`, con 64 codigos y factor de 2). La entrada consiste en imagenes de camaras, senal tactil del guante y una instruccion textual de tarea; la salida es una secuencia de comandos motores planificada a 1,6 s de horizonte. El checkpoint ocupa 8,4 GB en `model.pt` y se acompana de estadisticas de normalizacion que se aplican automaticamente.

El entrenamiento se realizo sobre el dataset `TAPTIC/credit_card_recovery` (16 de diciembre), con 60 grabaciones de las que 47 terminan en insercion (52 de 60; 5 reservadas para validacion). Las grabaciones se hicieron con feedback de guante tactil. El modelo parte de T3 (igual que los modelos card v2) y se entrena durante 48 epocas, aproximadamente 10.000 pasos, con grabaciones completas (incluida la fase de release y la ultima accion repetida tras el final) y conservando los fotogramas alrededor de las pausas de teleoperacion. La diferencia clave respecto a la variante con errores deliberados completos es que aqui se excluyen los tramos de aproximacion a cada bloqueo y a cada fallo planificado, de modo que solo se entrenan el impacto, la correccion y la insercion.

## Capacidades

- Generacion de comandos motores para manipulacion robotica de precision (insercion de tarjeta en cartera).
- Planificacion de acciones a 1,6 s de horizonte con re-planificacion cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusion multimodal de vision (camaras) y tacto (guante con encoder VQ-VAE).
- Recuperacion de errores: el modelo ha sido entrenado especificamente para corregir desalineaciones y fallos de insercion.
- Modo de ablacion tactil (`touch_off=True`) para estudios de contribucion de la senal tactil.
- Ejecucion de una instruccion textual de tarea en ingles.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Insercion de tarjetas en carteras o fundas en entornos de produccion robotica: el modelo planifica a 1,6 s y corrige desalineaciones, lo que lo hace adecuado para tareas de insercion con tolerancias sub-milimetricas.
- Manipulacion de objetos deformables o rigidos con tolerancia estrecha en lineas de montaje: la combinacion de vision y tacto permite detectar contacto y ajustar la trayectoria.
- Investigacion en aprendizaje por imitacion con demostraciones de recuperacion: el modelo sirve como referencia para estudiar como entrenar politicas que se recuperen de errores sin aprender a provocarlos.
- Estudios de ablacion de modalidades (tacto, vision): el flag `touch_off` y el enmascarado de camaras permiten cuantificar la contribucion de cada modalidad en el rendimiento.
- Benchmarking de politicas roboticas en tareas de insercion: el modelo incluye un self-test con 8 decisiones grabadas y comparativas con las variantes `cardv2_haptic_base` y `cardv2rec_haptic`.
- Despliegue en robot con GPU de centro de datos: con 8 GiB de VRAM y 0,30 s por decision en H200 NVL, es viable en estaciones de trabajo con A100, H100 o H200.
- Evaluacion offline de politicas antes de despliegue fisico: el modelo reporta distancia media entre trayectoria planificada y la del operador (20,4 mm en held-out propio, 36,5 mm en el test de card v2).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Self-test en NVIDIA H200 NVL (job 9257) | PASS: 0,00 mm, 0,00 deg, entradas tactiles identicas; 0,30 s por decision; 8,0 GiB de VRAM |
| Wrapper vs evaluacion offline (70 decisiones de 3 demos held-out) | 0,4 mm de media |
| Distancia media planificada vs operador, held-out propio (tarjeta deliberada) | 20,4 mm |
| Distancia media planificada vs operador, test card v2 (10 grabaciones) | 36,5 mm |
| Camaras enmascaradas cerca del contacto, held-out propio | +16,5 mm |
| Camaras enmascaradas cerca del contacto, test card v2 | +0,4 mm |
| Touch off (clean / camaras enmascaradas), held-out propio | +0,02 / +0,08 mm |
| Touch off (clean / camaras enmascaradas), test card v2 | -0,02 / +0,02 mm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo de politica robotica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,0 GiB en NVIDIA H200 NVL segun el self-test oficial.
- GPU recomendadas: NVIDIA H200 NVL (verificado), A100, H100 (por encima del minimo de 8 GiB).
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni otras GPUs de consumo; el checkpoint de 8,4 GB en `model.pt` sugiere que podria caber en GPUs de 24 GB con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con subcomando `selftest`; clase `TapticPolicy` de Python; ramas de codigo `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,30 s por decision en H200 NVL; se recomienda re-planificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que el plan expire.
- Diferencia esperada en self-test en otra GPU: aproximadamente 1 mm, que sigue pasando el test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAPTIC/2026-12-17_cardrec_haptic | no disponible (backbone Qwen3-VL-2B) | no disponible | 20,4 mm held-out propio; 36,5 mm test card v2 | no disponible | Hugging Face |
| `..._cardv2_haptic_base` | no disponible | no disponible | 0 de 86 inserciones (4 dic) | no disponible | Hugging Face |
| `..._cardv2rec_haptic` | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de desplegar en produccion.
- El modelo esta especializado en una unica tarea ("Take the credit card and insert it in the wallet") y no es un modelo de proposito general.
- El rendimiento offline solo ordena modelos; la evaluacion real la decide el robot.
- Los resultados de self-test pueden variar ~1 mm en GPUs distintas a la H200 NVL.
- La senal tactil contribuye poco en el test card v2 (-0,02 / +0,02 mm), lo que sugiere que el modelo podria no aprovechar el tacto en escenarios fuera de su distribucion de entrenamiento.
- El modelo se entrena con grabaciones que incluyen la fase de release y la ultima accion repetida tras el final, lo que puede introducir artefactos si se usa fuera de ese protocolo.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de comandos motores incorrectos en situaciones no vistas; se recomienda validacion en banco antes de despliegue fisico.
- No se documentan sesgos conocidos ni limitaciones de idioma mas alla de que la instruccion de tarea esta en ingles.
- El modelo requiere re-planificacion frecuente (cada 3-4 slots) y no debe dejarse que el plan expire.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-17_cardrec_haptic
- Dataset de entrenamiento: `TAPTIC/credit_card_recovery` (16 de diciembre, referenciado en la model card)
- Rama de codigo: `gcaddeo/taptic-piggybank`
- Rama de codigo alternativa: `gcaddeo/taptic-force`
- README de despliegue: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Backbone base: `~/models/Qwen3-VL-2B-Instruct` (Qwen3-VL-2B-Instruct)
