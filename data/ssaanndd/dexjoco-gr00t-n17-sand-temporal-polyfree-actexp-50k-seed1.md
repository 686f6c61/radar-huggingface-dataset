# ssaanndd/dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k-seed1` es un ajuste fino del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo, concretamente en seis tareas de un solo brazo con la mano Allegro y acciones de 22 dimensiones. Se trata de un checkpoint de investigación, no de un modelo de propósito general.

La relevancia de esta ficha es acotada: el modelo pertenece a una colección experimental que compara recetas de ajuste fino (variantes `base`, `sand`, `faster` y `molmoact2`) sobre GR00T-N1.7-3B, y este checkpoint concreto corresponde a la variante `sand` (con el método SaND) entrenada durante 50 000 pasos acumulados, con semilla 1 y un tamaño de lote global de 128. El repositorio ocupa 12,6 GB e incluye el modelo completo (backbone más cabeza de acción) en formato safetensors, junto con los directorios `experiment_cfg/` y `processor/` con configuraciones y estadísticas de normalización.

No se dispone de información sobre arquitectura interna detallada, número de parámetros verificados, benchmarks publicados ni resultados de evaluación en la model card. La ficha refleja únicamente los datos disponibles y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: NVIDIA GR00T-N1.7-3B, robótica) |
| Parametros totales | No disponible (el nombre del modelo base sugiere 3B, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamaño del repositorio | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pasos de entrenamiento acumulados | 50 000 (checkpoint-30000 de su propia ejecución) |
| Tamaño de lote global | 128 |
| Benchmark de entrenamiento | DexJoCo (mano Allegro, 6 tareas de un brazo, acción de 22-D) |
| Semilla | 1 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B. La model card no describe la arquitectura interna del backbone ni de la cabeza de acción; únicamente indica que el checkpoint contiene el modelo completo (backbone más cabeza de acción) y que la variante `sand` requiere el código de la cabeza de acción SaND, que se publicará junto con el artículo correspondiente.

El entrenamiento se realizó sobre el benchmark DexJoCo, con la mano Allegro y seis tareas de manipulación de un solo brazo con espacio de acción de 22 dimensiones. La receta es idéntica a la de `sand-temporal-polyfree-actexp-50k`, cambiando únicamente la semilla a 1 en la etapa de 30 000 pasos del experto de acción. El total de pasos acumulados desde GR00T-N1.7-3B es de 50 000, con un tamaño de lote global de 128. Este checkpoint corresponde al paso 30 000 de su propia ejecución. No se especifican datos sobre composición del dataset, número de tokens, técnicas de RLHF/DPO ni innovaciones de decodificación o atención.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 22 dimensiones para la mano Allegro en tareas de un solo brazo del benchmark DexJoCo.
- Ajuste fino sobre un modelo fundacional de robótica (GR00T-N1.7-3B), lo que implica capacidad de partir de representaciones preentrenadas para robótica.
- Variante `sand`: incorpora el método SaND en la cabeza de acción, que requiere código específico no incluido en el repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta soporte de modo thinking, audio ni otras modalidades.

## Casos de uso

- Investigación en manipulación diestra: el modelo sirve como checkpoint de referencia para reproducir experimentos de la colección y comparar la variante `sand` frente a las variantes `base`, `faster` y `molmoact2` en las seis tareas de DexJoCo con la mano Allegro.
- Evaluación de recetas de ajuste fino: al compartir receta con `sand-temporal-polyfree-actexp-50k` y diferir solo en la semilla, permite medir la varianza entre semillas del entrenamiento del experto de acción.
- Reproducción de experimentos con estadísticas de normalización: los directorios `experiment_cfg/` y `processor/` incluidos permiten reproducir la normalización de observaciones y acciones usada durante el entrenamiento.
- Punto de partida para nuevos ajustes finos: al ser un modelo completo (backbone más cabeza de acción) en safetensors, puede utilizarse como inicialización para experimentos posteriores en tareas de manipulación con espacio de acción de 22-D.
- Análisis de políticas de acción en robótica: útil para estudiar el comportamiento de la cabeza de acción SaND en tareas de un solo brazo con la mano Allegro.
- Comparación entre métodos de cabeza de acción: junto con las variantes `faster` y `molmoact2` de la misma colección, permite comparar métodos alternativos bajo la misma configuración de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, pero no se confirma el número de parámetros ni el régimen de precisión.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La model card no menciona vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime; el pipeline declarado es `robotics`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k-seed1` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | No disponible (el nombre sugiere 3B, sin verificar) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Variantes `base`, `faster` y `molmoact2` de la misma colección | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciadas en la model card) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La variante `sand` requiere el código de la cabeza de acción SaND, que no está incluido en el repositorio y se publicará con el artículo; sin ese código el modelo no es cargable de forma estándar.
- El modelo está especializado exclusivamente en las seis tareas de DexJoCo con mano Allegro y acción de 22-D; no se documenta generalización a otras tareas, morfologías o espacios de acción.
- No se han publicado benchmarks ni métricas de éxito en la model card; no es posible evaluar su rendimiento frente a las variantes comparadas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial; es necesario revisar el texto completo del acuerdo antes de cualquier uso en producción.
- Las rutas locales de las configuraciones se han sustituido por rutas relativas, lo que puede requerir ajustes para cargar `experiment_cfg/` y `processor/` en un entorno distinto al de entrenamiento.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-polyfree-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
