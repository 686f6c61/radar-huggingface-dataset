# ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k

## Resumen

`dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k` es un ajuste fino del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd y orientado a manipulacion diestra con la mano Allegro en el banco de pruebas DexJoCo. Se trata de un checkpoint experimental de la linea SaND (sand), en concreto una ablacion de la receta `sand-temporal-actexp-50k`, que parte de `base-ddp-20k` y congela el backbone para entrenar unicamente la cabeza de accion (action expert) durante 30.000 pasos adicionales, hasta alcanzar 50.000 pasos acumulados desde el modelo base.

El modelo resuelve el problema de control de politicas de accion en 6 tareas de brazo unico con un espacio de acciones de 22 dimensiones, lo que lo enmarca en robótica de manipulacion diestra con alta dimensionalidad de control. Su relevancia radica en dos aspectos: por un lado, es una ablacion controlada que permite aislar el efecto de la funcion de warp `sine_soft`, de un calendario temporal sobre grupos de chunks de 4 pasos y de desactivar la perdida inversa (beta = 0); por otro, documenta una receta reproducible con configuraciones y estadisticas de normalizacion incluidas en el repositorio.

La arquitectura subyacente es la de GR00T-N1.7-3B, un modelo fundacional de vision-lenguaje-accion (VLA) con aproximadamente 3.000 millones de parametros de backbone. El modelo se distribuye en safetensors con un tamano de repositorio de 12,6 GB y bajo la NVIDIA Open Model License, lo que restringe su uso comercial segun los terminos del acuerdo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en GR00T-N1.7-3B, con backbone congelado y cabeza de accion entrenada |
| Parametros totales | No disponible (el nombre indica 3B para el modelo base GR00T-N1.7-3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica; no se publica lista de idiomas) |
| Licencia | NVIDIA Open Model License (etiquetada como `license: other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion); incluye `experiment_cfg/` y `processor/` con configuraciones y estadisticas de normalizacion |
| Tamano del repositorio | 12,6 GB |
| Pipeline | robotics |
| Entrenamiento | 50.000 pasos acumulados desde GR00T-N1.7-3B; este checkpoint corresponde al paso 30.000 de su propia ejecucion |
| Batch size global | 128 |
| Espacio de accion | 22 dimensiones (brazo unico, mano Allegro) |
| Tareas | 6 tareas de brazo unico en DexJoCo |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de tipo vision-lenguaje-accion. En esta variante concreta la receta es una ablacion: se parte de `base-ddp-20k`, se congela el backbone y se entrena unicamente el action expert durante 30.000 pasos adicionales, hasta los 50.000 pasos acumulados. El entrenamiento emplea un batch size global de 128 y se ejecuta sobre DexJoCo con la mano Allegro, cubriendo 6 tareas de brazo unico con acciones de 22 dimensiones.

Las innovaciones tecnicas de esta variante son tres y estan explicitamente documentadas: la aplicacion de la funcion de warp `sine_soft` sobre las acciones, la inclusion de un calendario temporal sobre grupos de chunks de 4 pasos y la desactivacion de la perdida inversa (beta = 0). No se indica en la informacion disponible el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al ser un ajuste fino de robotica sobre un modelo base ya entrenado, estas etapas no se documentan en la model card. Tampoco se detalla la composicion del dataset de DexJoCo mas alla del conjunto de tareas y la morfologia de la mano.

## Capacidades

- Prediccion de acciones roboticas de 22 dimensiones para manipulacion diestra con mano Allegro en un brazo unico.
- Control de politicas sobre 6 tareas del banco DexJoCo.
- Generacion de chunks de acciones con agrupacion temporal en grupos de 4 pasos.
- Carga del modelo completo (backbone + cabeza de accion) en safetensors.
- Incluye `experiment_cfg/` y `processor/` para reproducir la normalizacion usada en entrenamiento.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision de proposito general, tool calling, agentes, capacidades multilingues ni modo de razonamiento (thinking mode).
- La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el articulo.

## Casos de uso

- Reproduccion de la ablacion `sand-temporal-actexp-50k`: sirve como checkpoint de referencia (paso 30.000) para comparar el efecto del warp `sine_soft` y el calendario temporal de chunks frente a baselines emparejados de la misma coleccion.
- Investigacion en manipulacion diestra: permite evaluar politicas de 22 dimensiones con la mano Allegro en las 6 tareas de DexJoCo sin partir del modelo base, gracias a los pesos ya ajustados.
- Estudio del congelado de backbone: al mantener fijo el backbone y entrenar solo el action expert, el checkpoint aislа la contribucion de la cabeza de accion, util para analisis de transferencia de representaciones.
- Comparativa de perdida inversa: al estar desactivada (beta = 0), sirve para cuantificar el impacto de eliminar la perdida inversa en el rendimiento de las tareas.
- Banco de pruebas de normalizacion: el directorio `processor/` con estadisticas de normalizacion permite validar pipelines de preprocesado de acciones y observaciones en laboratorio.
- Experimentos de chunking temporal: el calendario temporal sobre grupos de 4 pasos habilita probar estrategias de replanificacion y ejecucion por bloques en entornos de simulacion o robot real.
- Base para nuevos ajustes: al ser un fine-tune completo sobre GR00T-N1.7-3B, puede reutilizarse como punto de partida para otras tareas de manipulacion con la misma morfologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 12,6 GB en safetensors, pero no se detalla el desglose de pesos ni el regimen de cuantizacion.
- GPU recomendadas: no disponibles. Al tratarse de un derivado de GR00T-N1.7-3B, cabe esperar requisitos propios de un modelo de ~3.000 millones de parametros de backbone mas cabeza de accion, pero la informacion no lo confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, llama.cpp, Ollama, TGI u otros). La carga requiere, para las variantes SaND, el codigo de la cabeza de accion SaND que el autor indica que se publicara con el articulo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k` | Backbone GR00T-N1.7-3B (~3B indicado en el nombre); total no disponible | No disponible | Sin benchmarks publicados | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B indicado en el nombre | No disponible | No disponible en la informacion | NVIDIA Open Model License | Hugging Face (nvidia) |
| `base-ddp-20k` (baseline emparejado de la misma coleccion) | Derivado de GR00T-N1.7-3B | No disponible | No disponible en la informacion | NVIDIA Open Model License | Coleccion del autor (no verificada) |
| `sand-temporal-actexp-50k` (receta original de la que esta es ablacion) | Derivado de GR00T-N1.7-3B | No disponible | No disponible en la informacion | NVIDIA Open Model License | Coleccion del autor (no verificada) |

## Limitaciones y advertencias

- Modelo de robotica experimental: es una ablacion de investigacion, no un modelo de proposito general; no debe usarse para generacion de texto ni tareas fuera de manipulacion.
- Dependencia de codigo externo: la carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que aun no se ha publicado segun la model card.
- Restricciones de licencia: la NVIDIA Open Model License condiciona el uso comercial; es necesario revisar el acuerdo antes de desplegar en produccion.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero no hay datos sobre la fiabilidad de las trayectorias generadas en entornos no vistos.
- Alcance limitado: solo 6 tareas de brazo unico en DexJoCo con mano Allegro y acciones de 22 dimensiones; no hay evidencia de generalizacion a otras morfologias.
- Sin benchmarks publicados: no existen metricas de exito por tarea en la informacion disponible, lo que impide validar el rendimiento frente a los baselines.
- Sin informacion de cuantizacion ni de contexto: no se puede planificar un despliegue en hardware concreto sin validar previamente los requisitos.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Articulo de SaND: no disponible (el autor indica que se publicara junto con el codigo de la cabeza de accion)
- Repositorio de codigo SaND: no disponible
