# ssaanndd/dexjoco-x-gr00t-n17-base-47k5

## Resumen

`dexjoco-x-gr00t-n17-base-47k5` es un fine-tune completo del modelo fundacional de robotica `nvidia/GR00T-N1.7-3B`, publicado por el usuario `ssaanndd` en Hugging Face. El ajuste se ha realizado sobre el conjunto de datos DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones, durante 47.500 pasos con un batch global de 128 y un schedule de learning rate coseno. El resultado es un checkpoint final (`checkpoint-47500`) que incluye tanto el backbone como la cabeza de accion, en formato safetensors.

La relevancia de esta ficha radica en que documenta un baseline reproducible de fine-tuning completo para manipulacion diestra, pensado para compararse con las variantes `sand` (con SaND) de la misma coleccion. No es un modelo de proposito general: es una politica visuomotora especializada en un benchmark concreto, derivada de un modelo de 3.000 millones de parametros con arquitectura Gr00tN1d7 y pipeline de robotica.

Al tratarse de un modelo de robotica y no de un LLM conversacional, muchas de las especificaciones habituales (idiomas, cuantizacion, tool calling) no aplican o no estan documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo fundacional de robotica; detalles internos no disponibles) |
| Parametros totales | 3B (heredados del modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de 3.000 millones de parametros con arquitectura Gr00tN1d7. El fine-tune es completo (backbone y cabeza de accion), no un ajuste de adaptadores, y se ha ejecutado durante 47.500 pasos con batch global de 128 y learning rate coseno. El checkpoint publicado corresponde al paso final de esa ejecucion.

Los datos de entrenamiento provienen de DexJoCo-X, con la mano Inspire y tres tareas de manipulacion diestra que generan acciones de 12 dimensiones. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con las rutas locales reemplazadas por relativas. No se documenta el numero total de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de robotica. La innovacion tecnica destacable es la propia receta de fine-tuning completo como baseline reproducible frente a las variantes con SaND.

## Capacidades

- Generacion de acciones motrices para manipulacion diestra en robotica (12 dimensiones por accion).
- Control visuomotor para tres tareas especificas del benchmark DexJoCo-X con la mano Inspire.
- Integracion con el pipeline de robotica de GR00T (configuraciones y estadisticas de normalizacion incluidas).
- No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Baseline de manipulacion diestra en DexJoCo-X: usar este checkpoint como referencia para medir mejoras de variantes experimentales como las `sand` en las tres tareas del benchmark.
- Evaluacion de politicas visuomotoras: cargar el modelo con las configuraciones de `experiment_cfg/` y `processor/` para reproducir la evaluacion del run de 47.500 pasos.
- Investigacion en fine-tuning completo de modelos fundacionales de robotica: sirve como receta de referencia (batch 128, LR coseno, 47,5k pasos) para comparar con ajustes parciales o con adaptadores.
- Desarrollo de controladores para mano Inspire: el modelo produce acciones de 12 dimensiones especificas para esa mano, util en prototipos de laboratorio con ese hardware.
- Comparacion controlada de metodos de cabeza de accion: al compartir receta y datos con las variantes `sand`, permite aislar el efecto del metodo SaND en el rendimiento.
- Reproducibilidad de experimentos: los ficheros de configuracion y normalizacion incluidos permiten reconstruir el entorno de inferencia y normalizacion de entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene 3.000 millones de parametros y el repositorio ocupa 6,9 GB en safetensors, pero no se documenta el consumo real en inferencia ni el de la cabeza de accion.
- GPU recomendadas: no disponible. Por tamano del backbone (3B) es razonable esperar que quepa en GPUs de gama alta de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; no disponible.
- Opciones de despliegue: no disponible. El modelo se distribuye como safetensors con configuraciones de GR00T, no como GGUF ni con soporte documentado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | 3B (base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (20 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | 3B (base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (variante con SaND) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

Las tres entradas comparten backbone y licencia; la diferencia principal es el ajuste sobre DexJoCo-X y, en el caso `sand`, el metodo SaND en la cabeza de accion. No hay datos de rendimiento publicados para comparar numericamente.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo cubre tres tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no es un modelo de proposito general.
- No es un LLM: no tiene capacidades linguisticas, de codigo ni de razonamiento textual documentadas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero no hay evaluacion de robustez de la politica en entornos fuera de distribucion.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar sus terminos antes de cualquier uso comercial.
- Las variantes `sand` requieren codigo de cabeza de accion SaND que aun no se ha publicado (pendiente del paper); este checkpoint `base` no lo necesita.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Repositorio con muy poca traccion (20 descargas, 0 likes) y sin evaluacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
