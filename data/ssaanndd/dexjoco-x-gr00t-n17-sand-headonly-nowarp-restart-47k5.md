# ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-restart-47k5

## Resumen

`ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-restart-47k5` es un ajuste fino (fine-tune) del modelo base `nvidia/GR00T-N1.7-3B`, un modelo fundacional para robotica de NVIDIA orientado a manipulacion diestra. El checkpoint ha sido entrenado sobre el benchmark DexJoCo-X con la mano Inspire y 3 tareas de accion de 12 dimensiones, y pertenece a una coleccion de experimentos comparativos del autor `ssaanndd` que contrasta variantes `base` (fine-tuning estandar de GR00T-N1.7) frente a variantes `sand` (con una cabeza de accion SaND).

La relevancia de este checkpoint reside en su receta de entrenamiento: parte de un fine-tune completo de 20k pasos, congela el backbone y entrena una cabeza SaND con warp desactivado (`tau = s`) durante 27.5k pasos adicionales con reinicio de LR coseno, acumulando 47k5 pasos desde el modelo base. Es el modelo final de su ejecucion (`checkpoint-27500`) e incluye backbone y cabeza de accion en safetensors, junto con las configuraciones y estadisticas de normalizacion de GR00T en `experiment_cfg/` y `processor/`.

Se trata de un checkpoint de investigacion con muy baja adopcion (16 descargas, 0 likes) y cuya carga requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de GR00T-N1.7-3B; backbone congelado en la fase SaND) |
| Parametros totales | No disponible (el autor advierte que el recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo de 6.9 GB, pipeline `robotics`, modelo base `nvidia/GR00T-N1.7-3B`, creado y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de NVIDIA. La model card no detalla la arquitectura interna del backbone, por lo que este dato queda como no disponible. Lo que si se especifica es la receta de ajuste:

- Punto de partida: `base-20k`, resultado de un fine-tune completo de 20k pasos sobre GR00T-N1.7-3B.
- Fase SaND: backbone congelado y entrenamiento de una cabeza de accion SaND con warp desactivado (`tau = s`) durante 27.5k pasos, con reinicio de LR coseno.
- Pasos acumulados desde GR00T-N1.7-3B: 47k5. Este checkpoint corresponde al paso 27500 de su propia ejecucion (`checkpoint-27500`).
- Global batch size: 128.
- Datos: DexJoCo-X, mano Inspire, 3 tareas con accion de 12 dimensiones.
- Se incluyen `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en entrenamiento (rutas locales reemplazadas por relativas).

No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de robotica de este tipo).

## Capacidades

- Generacion de acciones para manipulacion diestra en robotica (acciones de 12 dimensiones sobre la mano Inspire).
- Ejecucion de politicas entrenadas para 3 tareas concretas del benchmark DexJoCo-X.
- Integracion con el ecosistema GR00T de NVIDIA (configuraciones y normalizacion incluidas en el repo).
- Cabeza de accion SaND (requiere el codigo correspondiente, pendiente de publicacion con el paper).
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes, capacidades multilingues o modos especiales. Este checkpoint es un modelo de robotica, no un modelo de lenguaje.

## Casos de uso

- Investigacion en manipulacion diestra: el checkpoint sirve como punto de partida o referencia para experimentos de manipulacion con la mano Inspire sobre las 3 tareas de DexJoCo-X, gracias a que incluye configuraciones y estadisticas de normalizacion listas para usar.
- Reproduccion de experimentos SaND: permite reproducir la receta "backbone congelado + cabeza SaND con warp off" y compararla con las variantes `base` y `sand` de la misma coleccion (`ssaanndd/dexjoco-x-gr00t-n17-base-47k5`, `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`).
- Evaluacion comparativa de cabezas de accion: al compartir backbone y datos con las variantes base, es adecuado para aislar el efecto de la cabeza SaND en el rendimiento de las tareas.
- Baseline para nuevos fine-tunes: el checkpoint final (`checkpoint-27500`) puede emplearse como inicializacion para ajustes posteriores en tareas de manipulacion relacionadas con DexJoCo-X.
- Estudio de estrategias de entrenamiento: la combinacion de congelacion del backbone, reinicio de LR coseno y 47k5 pasos acumulados lo convierte en un caso de estudio sobre estabilidad y convergencia en fine-tuning de modelos roboticos.
- Validacion en simulacion antes de despliegue real: al estar entrenado sobre un benchmark simulado (DexJoCo-X), es util para validar politicas en simulacion antes de transferirlas a hardware fisico con mano Inspire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros no verificado. El tamano del repo (6.9 GB) incluye backbone, cabeza de accion, configuraciones y estadisticas, pero no equivale a la huella de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan en la model card. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, pendiente de publicacion con el paper, por lo que el despliegue estandar con vLLM, llama.cpp, Ollama o TGI no esta documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-restart-47k5` (este) | No disponible (no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 16 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (misma coleccion) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (misma coleccion) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo oficial de NVIDIA) |

Las tres variantes de la coleccion comparten backbone, datos (DexJoCo-X, mano Inspire, 3 tareas de 12-D) y pasos acumulados (47k5), diferenciandose por el uso de la cabeza SaND y su configuracion. No hay datos de rendimiento publicados para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion con adopcion minima (16 descargas, 0 likes) y sin validacion externa documentada.
- Requiere el codigo de la cabeza de accion SaND para cargarse, y dicho codigo no esta disponible todavia (pendiente de publicacion con el paper).
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM ni tamano de pesos a partir de el.
- Entrenado para un conjunto muy restringido de tareas (3 tareas de DexJoCo-X con mano Inspire y acciones de 12 dimensiones); no hay evidencia de generalizacion fuera de ese dominio.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- Uso sujeto a la NVIDIA Open Model License; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Al derivar de `nvidia/GR00T-N1.7-3B`, hereda las limitaciones y condiciones de uso del modelo base, no detalladas en la informacion disponible.
- No hay datos de benchmarks, latencia ni throughput que permitan estimar su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-restart-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
