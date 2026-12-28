# ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-native-30k-seed1

## Resumen

dexjoco-x-gr00t-n17-sand-7hand-native-30k-seed1 es un checkpoint de robotica derivado de NVIDIA GR00T-N1.7-3B, un modelo de base de 3B de parametros para manipulacion robotica. Lo publica el usuario ssaanndd en Hugging Face como parte de una coleccion de experimentos de ajuste fino sobre el benchmark DexJoCo-X, en concreto sobre la variante de siete manos diestras con tres tareas y acciones de dimension 32.

El checkpoint corresponde al paso 30.000 acumulado de entrenamiento, con tamano de lote global de 128, y se publica como modelo completo (backbone mas cabeza de accion) en formato safetensors. La variante "sand" incorpora SaND en la cabeza de accion, una modificacion que el autor describe como pendiente de publicacion junto con su articulo; la variante "base" es el ajuste fino directo de GR00T-N1.7 sin esa modificacion.

Su relevancia es acotada pero concreta: sirve como referencia reproducible (semilla 1) para comparar recetas de ajuste fino sobre DexJoCo-X frente a las lineas base emparejadas de la misma coleccion. No es un modelo de proposito general, sino un artefacto de investigacion en manipulacion diestra, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (no se detalla en la model card) |
| Parametros totales | No disponible; el modelo base es de 3B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (campo `license: other`) |
| Formato de pesos | Safetensors (modelo completo: backbone + cabeza de accion) |
| Tamano del repositorio | 12,6 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pasos de entrenamiento | 30.000 acumulados desde el modelo base |
| Tamano de lote global | 128 |
| Configuracion incluida | `experiment_cfg/` y `processor/` con rutas relativas |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; unicamente indica que se trata de un ajuste fino de NVIDIA GR00T-N1.7-3B y que el checkpoint publicado contiene el modelo completo, es decir, backbone y cabeza de accion. El autor etiqueta el resultado con la arquitectura Gr00tN1d7 en los tags del repositorio.

El entrenamiento se realizo sobre DexJoCo-X con siete manos diestras, tres tareas y acciones de dimension 32, con lote global de 128 y un total de 30.000 pasos acumulados desde el modelo base. La variante "sand" aplica la receta SaND, y el autor advierte que cargarla requiere el codigo de la cabeza de accion de SaND, que se publicara con el articulo. Se incluyen las configuraciones y estadisticas de normalizacion usadas en el entrenamiento en `experiment_cfg/` y `processor/`, con las rutas locales reemplazadas por relativas para que el checkpoint sea reproducible en otros entornos. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de acciones para control robotico: el modelo produce acciones de dimension 32 orientadas a manipulacion diestra con siete manos.
- Ejecucion de tres tareas del benchmark DexJoCo-X, segun la configuracion de entrenamiento declarada.
- Integracion con el ecosistema GR00T: el checkpoint incluye las configuraciones y el procesador de normalizacion necesarios para su uso con el codigo de GR00T.
- Compatibilidad con la receta SaND mediante codigo adicional de cabeza de accion, pendiente de publicacion.
- No se documentan capacidades de generacion de texto, razonamiento conversacional, codigo, matematicas, vision generica, tool calling ni soporte multilingue; el modelo esta orientado al pipeline de robotica y no se declara ninguna de esas funciones.

## Casos de uso

- Reproduccion de experimentos de manipulacion diestra: usar el checkpoint como referencia de la semilla 1 para replicar los resultados de SaND sobre DexJoCo-X con siete manos y tres tareas, comparando frente a la variante base emparejada.
- Comparacion de metodos de ajuste fino: emplear esta variante "sand" y su contraparte "base" con el mismo numero de pasos y lote global para aislar el efecto de SaND en la cabeza de accion.
- Evaluacion de politicas de dimension 32: validar el rendimiento del modelo en entornos con espacios de accion de 32 dimensiones, un caso relevante para manipulacion con multiples dedos y grados de libertad elevados.
- Linea base para nuevos ajustes: partir de este checkpoint o del GR00T-N1.7-3B original para entrenar variantes sobre otras tareas de manipulacion, reutilizando `processor/` y las estadisticas de normalizacion.
- Analisis de estabilidad entre semillas: al fijar la semilla 1 y documentar el numero de pasos, el checkpoint permite medir la varianza del entrenamiento frente a otras semillas de la misma coleccion.
- Docencia e investigacion en robotica: servir como ejemplo reproducible de un pipeline completo de ajuste fino de un modelo de base de 3B para control robotico, con configuraciones y normalizacion incluidas en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito por tarea ni comparaciones numericas frente a otras variantes o frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, pero el autor advierte que el recuento de parametros no esta verificado y no deben inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles; no se documentan requisitos de hardware en la model card.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint esta pensado para cargarse con el codigo de GR00T, ya que incluye `experiment_cfg/` y `processor/`; las variantes SaND requieren ademas el codigo de cabeza de accion de SaND. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-7hand-native-30k-seed1 | 3B (modelo base); no verificado | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| dexjoco-x-gr00t-n17-base-7hand-native-30k | No disponible | No disponible | No disponible | NVIDIA Open Model License (presumible, misma coleccion) | No disponible en la informacion proporcionada |
| nvidia/GR00T-N1.7-3B | 3B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base declarado) |

El autor indica que las variantes "base" deben compararse contra las lineas base emparejadas de la misma coleccion, pero no se aportan datos numericos de esas comparaciones en la informacion disponible.

## Limitaciones y advertencias

- Alcance muy restringido: el ajuste cubre tres tareas de DexJoCo-X con siete manos diestras y acciones de dimension 32; no hay evidencia de generalizacion a otras tareas o morfologias.
- Dependencia de codigo externo: cargar la variante SaND requiere el codigo de la cabeza de accion de SaND, que aun no se ha publicado; sin el, el checkpoint no es utilizable de forma directa.
- Ausencia de metricas: no se publican resultados de evaluacion, por lo que no es posible verificar el rendimiento frente al modelo base ni frente a la variante sin SaND.
- Recuento de parametros no verificado: el tamano del repositorio (12,6 GB) no debe usarse para inferir requisitos de memoria.
- Licencia: se rige por la NVIDIA Open Model License, con condiciones especificas para uso comercial y redistribucion que deben revisarse antes de desplegar en produccion.
- Idioma y sesgos: el modelo no procesa lenguaje natural en el sentido habitual; los sesgos relevantes serian los del dataset DexJoCo-X y de la politica entrenada, sobre los que no hay informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones fuera de distribucion o inestables en entornos distintos a los de entrenamiento; no se documentan pruebas al respecto.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que el checkpoint no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-native-30k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
