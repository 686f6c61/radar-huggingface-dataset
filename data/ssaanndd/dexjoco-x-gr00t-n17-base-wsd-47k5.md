# ssaanndd/dexjoco-x-gr00t-n17-base-wsd-47k5

## Resumen

`dexjoco-x-gr00t-n17-base-wsd-47k5` es un ajuste fino completo del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd`. El modelo esta especializado en manipulacion diestra sobre el conjunto de datos DexJoCo-X, con mano Inspire y tres tareas con espacio de accion de 12 dimensiones. Se trata de un checkpoint de investigacion orientado a la evaluacion de tecnicas de entrenamiento en robotica, no de un modelo de proposito general.

El modelo parte de un checkpoint intermedio (`base-wsd-20k`) y aplica 27.500 pasos adicionales de ajuste fino completo con decaimiento coseno del learning rate hasta cero, sin la tecnica SaND. El total acumulado de pasos desde GR00T-N1.7-3B es de 47.500, con un tamano de lote global de 128. El repositorio ocupa 6,9 GB e incluye tanto el backbone como la cabeza de accion en formato safetensors.

Su relevancia es metodologica: forma parte de una coleccion de checkpoints emparejados (`base` frente a `sand`) que permiten comparar recetas de entrenamiento sobre la misma base y el mismo benchmark, lo que facilita analisis controlados de tecnicas de ajuste en politicas roboticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robotica; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | No disponible (el nombre de la base indica 3B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (backbone + cabeza de accion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robotica que combina un backbone con una cabeza de accion. La model card no detalla la arquitectura interna (tipo de transformer, mecanismos de atencion, etc.), por lo que no se puede confirmar mas alla de lo indicado.

El entrenamiento consistio en un ajuste fino completo desde el checkpoint `base-wsd-20k`, con 27.500 pasos adicionales, learning rate con decaimiento coseno hasta cero y SaND desactivado. El lote global fue de 128. Los datos de entrenamiento corresponden a DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones. El checkpoint publicado es el paso 27.500 de esta ejecucion (`checkpoint-27500`), que acumula 47.500 pasos desde el modelo base. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con rutas locales convertidas a relativas.

## Capacidades

- Generacion de acciones de control para manipulacion diestra en robotica (espacio de accion de 12 dimensiones).
- Ejecucion de politicas para tres tareas especificas del benchmark DexJoCo-X con la mano Inspire.
- Ajuste fino completo del backbone y de la cabeza de accion, lo que permite adaptacion a tareas concretas.
- No es un modelo de lenguaje: no se documentan capacidades de generacion de texto, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.

## Casos de uso

- Investigacion comparativa de recetas de ajuste fino: el checkpoint sirve como referencia `base` (sin SaND) para comparar contra las variantes `sand` de la misma coleccion en igualdad de condiciones de pasos y lote.
- Manipulacion diestra con mano Inspire: el modelo puede desplegarse para ejecutar las tres tareas de DexJoCo-X para las que fue entrenado, usando las estadisticas de normalizacion incluidas en `processor/`.
- Reproduccion de experimentos: al incluir `experiment_cfg/` y `processor/` con rutas relativas, facilita la replicacion del pipeline de entrenamiento y evaluacion.
- Punto de partida para nuevos ajustes: al ser un ajuste fino completo del backbone y la cabeza, puede servir como inicializacion para dominios roboticos cercanos.
- Evaluacion de politicas en simulacion: util para medir el rendimiento de politicas entrenadas sobre DexJoCo-X antes de transferir a hardware real.
- Analisis de estabilidad del entrenamiento: el decaimiento coseno hasta cero y el registro de pasos acumulados permiten estudiar la convergencia de la politica en funcion del presupuesto de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6,9 GB en safetensors, pero no se especifica el desglose entre backbone y cabeza de accion ni la precision de los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks de inferencia especificos (vLLM, llama.cpp, Ollama, TGI, etc.). El modelo requiere el codigo de GR00T para cargar la configuracion y las estadisticas de normalizacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Pasos acumulados | Receta | Licencia |
|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-base-wsd-47k5` (este) | GR00T-N1.7-3B | 47.500 | Ajuste fino completo, SaND off | NVIDIA Open Model License |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | GR00T-N1.7-3B | 47.500 | Ajuste fino base (referencia emparejada) | NVIDIA Open Model License |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | GR00T-N1.7-3B | 47.500 | Con SaND (requiere codigo de cabeza SaND) | NVIDIA Open Model License |

Los tres checkpoints comparten base, benchmark y presupuesto de pasos, por lo que la comparacion entre ellos es directa. No se dispone de datos de rendimiento numerico para ninguno en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en tres tareas concretas de DexJoCo-X con mano Inspire; no es un modelo de proposito general ni de lenguaje.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no se puede evaluar su calidad frente a otras politicas.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo base.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.
- Las variantes `sand` requieren codigo adicional de la cabeza de accion que aun no se ha publicado (pendiente de la publicacion del articulo).
- Al ser un checkpoint de investigacion con 13 descargas y 0 likes, no hay evidencia de validacion externa ni de uso en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-wsd-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
