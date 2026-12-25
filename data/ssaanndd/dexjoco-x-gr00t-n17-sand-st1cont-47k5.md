# ssaanndd/dexjoco-x-gr00t-n17-sand-st1cont-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-st1cont-47k5` es un modelo de robotica derivado de NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. Se trata de un ajuste fino completo (backbone y cabeza de accion) sobre el conjunto de datos DexJoCo-X para manipulacion diestra con la mano Inspire y tres tareas con acciones de 12 dimensiones. El pipeline declarado es `robotics`, no generacion de texto.

El checkpoint corresponde al paso 47500 de su propia ejecucion, con un batch global de 128 y una receta denominada SaND: los primeros 10000 pasos usan una tau independiente de 0,5 y despues se aplica una beta de PCA inversa de 0,02 junto con un warp `sine_soft`. El nombre sigue el esquema `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, pensado para compararse con las lineas base emparejadas de la misma coleccion.

Su relevancia es acotada: es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, y su carga requiere el codigo de cabeza de accion de SaND, que el autor indica que se publicara junto con el articulo. No es un modelo listo para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de NVIDIA GR00T-N1.7-3B; backbone mas cabeza de accion) |
| Parametros totales | no disponible (el identificador del modelo base sugiere 3B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades de lenguaje declaradas) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Batch global de entrenamiento | 128 |
| Paso del checkpoint | 47500 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Se sabe que es un ajuste fino completo de NVIDIA GR00T-N1.7-3B que incluye tanto el backbone como la cabeza de accion, y que el pipeline declarado es de robotica. El modelo base pertenece a la familia GR00T de NVIDIA, orientada a politicas de control robotico, pero la model card no detalla numero de capas, tipo de atencion ni mecanismo de fusion de observaciones.

El entrenamiento se realizo sobre DexJoCo-X con la mano Inspire y tres tareas de 12 dimensiones de accion. La receta SaND consiste en un ajuste fino completo en una unica ejecucion de 47500 pasos: los primeros 10000 pasos emplean una tau independiente de 0,5 y a partir de ahi se aplica una beta de PCA inversa de 0,02 combinada con un warp `sine_soft`. No se documentan el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de robotica. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en entrenamiento, con las rutas locales sustituidas por relativas.

## Capacidades

- Generacion de acciones de control robotico de 12 dimensiones para manipulacion diestra con la mano Inspire.
- Ejecucion de tres tareas especificas dentro del benchmark DexJoCo-X.
- Ajuste fino completo sobre GR00T-N1.7-3B, con backbone y cabeza de accion entrenados de forma conjunta.
- Integracion con las configuraciones y estadisticas de normalizacion proporcionadas en `experiment_cfg/` y `processor/`.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision en el sentido de un modelo de lenguaje.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes multi-paso.
- No se documentan capacidades multilingues ni modo de razonamiento extendido.
- Requiere el codigo de cabeza de accion de SaND para su carga, segun indica el autor.

## Casos de uso

- Investigacion en manipulacion diestra: el checkpoint sirve como punto de partida o referencia para reproducir la receta SaND sobre DexJoCo-X con la mano Inspire y comparar frente a las lineas base emparejadas de la coleccion.
- Comparativa controlada de metodos de ajuste: al existir variantes `base` y `sand` con el mismo presupuesto de pasos, permite aislar el efecto de la receta SaND frente al ajuste fino convencional de GR00T-N1.7.
- Desarrollo de politicas para tareas de 12 dimensiones: las tres tareas de DexJoCo-X con mano Inspire pueden usarse como banco de pruebas para evaluar generalizacion de politicas de accion.
- Reproduccion de experimentos: los directorios `experiment_cfg/` y `processor/` permiten reconstruir el pipeline de normalizacion y las configuraciones de entrenamiento en un entorno local.
- Estudio de metodos de regularizacion en robotica: la combinacion de tau independiente, PCA inversa con beta 0,02 y warp `sine_soft` es un objeto de estudio concreto para analizar su efecto en el espacio de acciones.
- Base para ajustes posteriores: al ser un modelo completo en safetensors, puede servir como inicializacion para nuevos ajustes finos en tareas de manipulacion relacionadas, siempre que se respete la licencia NVIDIA Open Model License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 12,6 GB en safetensors, pero no se documenta la precision de los pesos ni el desglose entre backbone y cabeza de accion, por lo que no se puede derivar una cifra fiable de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). La carga requiere el codigo de cabeza de accion de SaND, que el autor indica que se publicara con el articulo.
- Latencia y throughput: no disponible.
- Nota: el recuento de parametros de la plataforma no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-st1cont-47k5` | no disponible | no disponible | no disponible | nvidia-open-model-license | publico en Hugging Face, 0 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible | no disponible | no disponible | no disponible | referenciado en la model card como linea base emparejada |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible | no disponible | no disponible | no disponible | referenciado en la model card como linea base emparejada |
| `nvidia/GR00T-N1.7-3B` | no disponible (el nombre sugiere 3B) | no disponible | no disponible | nvidia-open-model-license | modelo base en Hugging Face |

No hay datos de rendimiento publicados para ninguno de los modelos de la comparativa en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Requiere el codigo de cabeza de accion de SaND para cargarse, y ese codigo no estaba disponible cuando se publico la model card.
- Entrenado para un entorno y una configuracion concretos: DexJoCo-X, mano Inspire y tres tareas de 12 dimensiones de accion. No hay garantia de transferencia a otras manos, tareas o morfologias.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; en robotica estos riesgos se traducen en politicas de control potencialmente inseguras fuera de la distribucion de entrenamiento.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue; la model card remite al acuerdo en la web de NVIDIA.
- No se documentan idiomas soportados ni capacidades de lenguaje, por lo que no debe evaluarse como modelo de texto.
- El recuento de parametros de la plataforma no esta verificado; no se deben inferir requisitos de VRAM a partir de el.
- El checkpoint corresponde a un paso intermedio de una ejecucion con receta experimental (tau independiente, PCA inversa y warp `sine_soft`); los resultados pueden no ser comparables con ajustes finos estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-st1cont-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Linea base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Linea base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
