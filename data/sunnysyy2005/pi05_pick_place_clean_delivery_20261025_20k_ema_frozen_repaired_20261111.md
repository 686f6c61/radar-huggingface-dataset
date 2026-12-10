# SUNNYsyy2005/pi05_pick_place_clean_delivery_20261025_20k_ema_frozen_repaired_20261111

## Resumen

π0.5 Piper pick-and-place es un checkpoint de inferencia de un modelo de politica robotica (vision-language-action, VLA) basado en la arquitectura OpenPI π0.5, desarrollado por el usuario SUNNYsyy2005. Concretamente, se trata de un export de inferencia "reparado" del checkpoint de 20.000 pasos entrenado sobre el dataset `pick_place_clean_delivery_20261025`, orientado a tareas bimano de recogida y entrega (pick-and-place) con un robot Piper. El modelo no es un modelo de lenguaje de proposito general, sino una politica de control que mapea observaciones visuales y de estado a acciones motoras de 14 dimensiones.

El checkpoint incorpora un experto de vision y accion completo, un adaptador LoRA sobre el modelo de lenguaje y entrenamiento con RTC (real-time chunking) con retardos de hasta 12 pasos. La "reparacion" del export cambia la seleccion de parametros congelados conservando los valores EMA originales de los parametros entrenables, sin anadir pasos de entrenamiento. El esquema de estado es de 20 dimensiones y el contrato de accion es de tipo EEF (end-effector) bimano.

Es relevante para quien trabaje en manipulacion robotica con el stack OpenPI, ya que proporciona pesos listos para inferencia en tiempo real sobre hardware real, aunque su alcance es muy especifico de proyecto y requiere el runtime `bimanual-vla` con las estadisticas de normalizacion del dataset de entrenamiento. El repositorio ocupa 7,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI π0.5 (VLA: modelo de lenguaje con experto de vision y accion, LoRA en el LM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint JAX/Orbax en precision original) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoint JAX / OpenPI Orbax (no Transformers `from_pretrained`) |
| Dimension de estado | 20D |
| Dimension de accion | 14D (contrato EEF bimano) |
| Checkpoint | 20.000 pasos |
| Entrenamiento | Vision y accion completos, LoRA en LM, RTC con retardos hasta 12 pasos |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de OpenPI, un enfoque vision-language-action en el que un modelo de lenguaje actua como columna vertebral y un experto de vision y accion genera las acciones motoras. En este checkpoint concreto, el experto de vision y accion se entrena a fondo mientras que el modelo de lenguaje se ajusta mediante LoRA, lo que reduce el coste de entrenamiento manteniendo la capacidad de condicionamiento linguistico. La politica opera con un esquema bimano de entrega con acciones expresadas en el espacio del efector final (EEF), con estado de 20 dimensiones y accion de 14 dimensiones.

El entrenamiento se realizo sobre el dataset `pick_place_clean_delivery_20261025` durante 20.000 pasos, con RTC (real-time chunking) configurado para tolerar retardos de hasta 12 pasos, lo que es critico para la ejecucion en tiempo real sobre robot fisico. El export "reparado" no anade entrenamiento: solo modifica la seleccion de parametros congelados y conserva los valores EMA originales de los parametros entrenables. El checkpoint de origen es `pick_place_delivery_fullvision_llmlora_rtc12_h200_20k_20261025/20000`. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Control robotico bimano de recogida y entrega (pick-and-place) mediante politica VLA.
- Generacion de acciones de 14 dimensiones en el espacio del efector final (EEF) a partir de observaciones visuales y estado de 20 dimensiones.
- Condicionamiento por instrucciones en lenguaje natural (en) a traves del modelo de lenguaje con LoRA.
- Ejecucion en tiempo real con RTC y tolerancia a retardos de hasta 12 pasos.
- Inferencia sobre robot fisico Piper con el runtime `bimanual-vla`.
- No soporta tool calling, function calling ni razonamiento multi-paso de proposito general: es una politica de control, no un asistente.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Recogida y entrega de objetos en entorno de laboratorio: el modelo ejecuta la politica bimano sobre el robot Piper usando el contrato EEF y las estadisticas de normalizacion del dataset, adecuado para experimentos de manipulacion reproducibles.
- Evaluacion de politicas VLA en tiempo real: gracias al entrenamiento con RTC y retardos de hasta 12 pasos, sirve para medir el comportamiento bajo latencias reales de control.
- Base para fine-tuning en tareas de pick-and-place: al ser un checkpoint de 20.000 pasos con LoRA en el LM, puede servir como punto de partida para adaptar la politica a nuevos objetos o entornos.
- Investigacion en manipulacion bimano: el esquema de estado 20D y accion 14D permite estudiar coordinacion de dos brazos en tareas de entrega.
- Reproduccion de experimentos OpenPI: el checkpoint incluye el contrato de accion y las estadisticas de normalizacion, lo que facilita replicar los resultados del autor con el runtime `bimanual-vla`.
- Despliegue en pipelines de robotica con JAX: al ser un checkpoint Orbax, se integra en flujos de inferencia JAX/OpenPI en lugar de en stacks de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 7,2 GB, lo que da una cota inferior orientativa del peso de los parametros, pero no se especifica el consumo en ejecucion.
- GPU recomendadas: no disponible; el nombre del checkpoint de origen menciona H200, lo que sugiere entrenamiento en NVIDIA H200, pero no se confirma el hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `bimanual-vla` (JAX/OpenPI); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo Transformers.
- Latencia y throughput: no disponible; el entrenamiento con RTC hasta 12 pasos sugiere requisitos de control en tiempo real, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints π0.5 comparables ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo especifico de proyecto: solo valido para la tarea de pick-and-place del dataset `pick_place_clean_delivery_20261025` y el robot Piper; no es un modelo de proposito general.
- Requiere el runtime `bimanual-vla` y las estadisticas de normalizacion del dataset; no funciona con `from_pretrained` de Transformers.
- Solo incluye pesos de inferencia; no contiene estado de optimizador ni estado completo de entrenamiento, por lo que no sirve para reanudar entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idioma limitado al ingles en los metadatos.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser una politica de control, el riesgo se traduce en acciones incorrectas sobre el robot, con implicaciones de seguridad fisica.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.
- El export "reparado" modifica la seleccion de parametros congelados respecto al checkpoint original; conviene verificar la equivalencia funcional antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SUNNYsyy2005/pi05_pick_place_clean_delivery_20261025_20k_ema_frozen_repaired_20261111
- Dataset de entrenamiento: https://huggingface.co/datasets/SUNNYsyy2005/pick_place_clean_delivery_20261025
- Runtime bimanual-vla: https://github.com/SUNNYsyy2005/bimanual-vla
