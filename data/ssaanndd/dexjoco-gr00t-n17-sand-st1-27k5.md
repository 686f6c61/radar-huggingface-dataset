# ssaanndd/dexjoco-gr00t-n17-sand-st1-27k5

## Resumen

dexjoco-gr00t-n17-sand-st1-27k5 es un ajuste fino (fine-tune) del modelo de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo esta especializado en manipulacion diestra (dexterous manipulation) sobre el benchmark DexJoCo, con mano Allegro y seis tareas de brazo unico con acciones de 22 dimensiones. Pertenece a la familia de variantes "SaND" del autor, que aplican un esquema de entrenamiento en dos etapas con congelacion del backbone y entrenamiento de la cabeza de accion con tau independiente.

La relevancia de este checkpoint es experimental: forma parte de una comparativa controlada entre ajuste fino estandar de GR00T-N1.7 y la receta SaND, con baselines emparejados en la misma coleccion (por ejemplo, `ssaanndd/dexjoco-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-gr00t-n17-sand-47k5`). El repositorio ocupa 6,9 GB en formato safetensors e incluye el modelo completo (backbone mas cabeza de accion), junto con las configuraciones de entrenamiento y las estadisticas de normalizacion del procesador. El modelo tiene un uso muy nicho y experimental, con solo 16 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de robotica basado en NVIDIA GR00T-N1.7-3B (arquitectura exacta no disponible) |
| Parametros totales | No disponible (el nombre del modelo base sugiere ~3B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponible (modelo de robotica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Tamano del repositorio | 6,9 GB |
| Entrenamiento acumulado | 27k5 pasos desde GR00T-N1.7-3B (checkpoint-7500 de su propia ejecucion) |
| Batch global | 128 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo de proposito general para robotica (visuomotor policy) orientado a control de robots y manipulacion. La model card no detalla la arquitectura interna del backbone ni el numero de tokens de entrenamiento; solo indica que es un ajuste fino completo (backbone mas cabeza de accion) sobre el modelo base.

El entrenamiento sigue la receta "Two-stage SaND": la etapa 1 parte de un checkpoint "base-20k" (ajuste fino completo de 20k pasos), congela el backbone y entrena la cabeza de accion con un tau independiente de 0,5 durante 7,5k pasos. El checkpoint publicado corresponde al paso 7500 de esa ejecucion, lo que suma 27k5 pasos acumulados desde GR00T-N1.7-3B. El ajuste se realizo sobre DexJoCo con mano Allegro y seis tareas de brazo unico con acciones de 22 dimensiones. No se documentan datos sobre RLHF, DPO ni innovaciones adicionales de decodificacion o atencion.

## Capacidades

- Control de robot para manipulacion diestra en tareas de brazo unico (DexJoCo, mano Allegro).
- Generacion de acciones de 22 dimensiones (22-D action) para politicas visuomotor.
- Ajuste especifico sobre seis tareas del benchmark DexJoCo.
- Variante SaND con cabeza de accion entrenada de forma independiente tras congelar el backbone.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue; el pipeline es exclusivamente `robotics`.
- No se documenta soporte de modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion en manipulacion diestra: usar el checkpoint como punto de partida para reproducir o comparar la receta SaND frente al ajuste fino estandar de GR00T-N1.7 en DexJoCo, aprovechando los baselines emparejados de la misma coleccion.
- Evaluacion de politicas visuomotor: desplegar el modelo en simulacion de DexJoCo con mano Allegro para medir tasas de exito en las seis tareas de brazo unico y comparar con `base-47k5` y `sand-47k5`.
- Estudio de congelacion de backbone: analizar el efecto de congelar el backbone y entrenar solo la cabeza de accion con tau independiente (0,5) durante 7,5k pasos frente a ajuste completo.
- Transferencia a tareas de manipulacion con manos antropomorficas: reutilizar el checkpoint como inicializacion para nuevos benchmarks con acciones de 22 dimensiones y manos similares a Allegro.
- Analisis de normalizacion y configuracion: emplear `experiment_cfg/` y `processor/` (con rutas relativas) como referencia para reproducir el pipeline de entrenamiento y las estadisticas de normalizacion.
- Ablacion academica de recetas de ajuste fino en robotica: comparar el paso 27k5 (SaND etapa 1) con los checkpoints de 47k5 para estudiar el escalado de pasos y el efecto de la receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito ni metricas de evaluacion para DexJoCo; solo describe la receta y los checkpoints comparables de la coleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 6,9 GB en safetensors, pero no se confirma el numero de parametros ni el regimen de cuantizacion.
- GPU recomendadas: no disponible. Al derivar de un modelo base de ~3B (segun el nombre `GR00T-N1.7-3B`, dato no verificado), es plausible que quepa en GPUs de consumo de gama alta, pero no hay confirmacion en la documentacion.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que se publicara con el paper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ssaanndd/dexjoco-gr00t-n17-sand-st1-27k5 | No disponible (~3B segun nombre base) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (16 descargas) |
| ssaanndd/dexjoco-gr00t-n17-base-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (mencionado en la model card) |
| ssaanndd/dexjoco-gr00t-n17-sand-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (mencionado en la model card) |
| nvidia/GR00T-N1.7-3B | ~3B (segun nombre, no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

Los tres primeros son variantes del mismo autor y la misma coleccion, por lo que la comparativa directa es entre receta `base` y `sand` y entre pasos acumulados 27k5 y 47k5. No hay datos de rendimiento publicados para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- Modelo altamente experimental y de nicho: solo 16 descargas y 0 likes en el momento de la consulta; no hay validacion externa documentada.
- La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que aun no se ha publicado (se liberara con el paper); sin ese codigo el checkpoint no es directamente utilizable.
- Licencia NVIDIA Open Model License: es necesario revisar sus terminos para uso comercial y redistribucion, ya que es una licencia "other" con condiciones especificas.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; al ser un modelo de robotica, no aplican las metricas habituales de modelos de lenguaje.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del nombre del modelo base.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su rendimiento frente a los baselines de la coleccion.
- Las rutas locales de `experiment_cfg/` y `processor/` se han sustituido por rutas relativas; es necesario revisar la configuracion antes de reutilizarla.
- El modelo esta especializado en DexJoCo con mano Allegro y seis tareas concretas; su generalizacion a otros robots, manos o tareas no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-st1-27k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Baseline `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
