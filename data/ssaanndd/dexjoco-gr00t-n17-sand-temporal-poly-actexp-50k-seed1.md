# ssaanndd/dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k-seed1` es un checkpoint de robótica derivado de `nvidia/GR00T-N1.7-3B` mediante ajuste fino supervisado sobre el benchmark DexJoCo, orientado a manipulación diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. Lo publica el usuario `ssaanndd` como parte de una colección comparativa de experimentos que contrasta el ajuste fino estándar de GR00T-N1.7 (`base`) frente a variantes con SaND (`sand`), además de métodos de comparación como `faster` y `molmoact2`.

El checkpoint corresponde al paso 30 000 de su propia ejecución (50 000 pasos acumulados desde el modelo base), con tamaño de lote global de 128, y contiene el modelo completo: backbone más cabeza de acción en formato safetensors. Su interés radica en que permite reproducir y comparar recetas de adaptación de un modelo fundacional de robótica (visión-lenguaje-acción) a tareas concretas de manipulación, con estadísticas de normalización y configuración de entrenamiento incluidas en el repositorio.

No es un modelo de propósito general: es un artefacto de investigación para evaluación en robótica, sin datos publicados de rendimiento ni de licencia más allá de la licencia Open Model de NVIDIA heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de NVIDIA GR00T-N1.7 (modelo fundacional visión-lenguaje-acción con backbone y cabeza de acción) |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, sin verificación en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |
| Tamano del repositorio | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Pasos de entrenamiento acumulados | 50 000 (checkpoint 30 000 de su propia ejecución) |
| Tamaño de lote global | 128 |
| Benchmark de ajuste | DexJoCo (mano Allegro, 6 tareas de un brazo, acciones de 22-D) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica de NVIDIA que combina un backbone de visión-lenguaje con una cabeza de acción para generar comandos motores. El repositorio no documenta la arquitectura interna del backbone (número de capas, tipo de atención, dimensión oculta), por lo que esos datos quedan como no disponibles.

El ajuste fino se realizó sobre DexJoCo con mano Allegro, en seis tareas de manipulación de un solo brazo con espacio de acción de 22 dimensiones. La receta es la misma que la del experimento `sand-temporal-poly-actexp-50k`, con semilla 1 para la etapa de experto de acción de 30 000 pasos; el checkpoint publicado es el final de esa ejecución (`checkpoint-30000`), con 50 000 pasos acumulados desde GR00T-N1.7-3B y lote global de 128. La variante `sand` incorpora SaND, cuyo código de cabeza de acción se indica que se publicará junto con el artículo; sin ese código, la carga de esta variante no es directa. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con rutas locales convertidas a relativas.

## Capacidades

- Generación de acciones motoras para manipulación robótica diestra en un espacio de acción de 22 dimensiones (mano Allegro, un brazo).
- Ejecución de seis tareas específicas del benchmark DexJoCo para las que fue ajustado.
- Procesamiento de observaciones visuales y de estado del robot como entrada, heredado del backbone visión-lenguaje-acción de GR00T-N1.7.
- Integración con el pipeline de GR00T mediante los directorios `experiment_cfg/` y `processor/` incluidos (normalización y configuración).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento; el modelo está especializado en control robótico.
- La variante requiere el código de la cabeza de acción SaND para su carga, según indica la model card.

## Casos de uso

- Evaluación comparativa de recetas de ajuste fino: el checkpoint sirve para medir el efecto de SaND frente al ajuste fino estándar de GR00T-N1.7 (`base`) en las mismas seis tareas de DexJoCo, con semilla y pasos controlados.
- Reproducción de experimentos de manipulación diestra: al incluir `experiment_cfg/` y `processor/` con estadísticas de normalización, permite reproducir la configuración de entrenamiento y evaluar el checkpoint en el mismo entorno.
- Investigación en manos articuladas: el espacio de acción de 22-D sobre mano Allegro lo hace adecuado para estudiar políticas de agarre y manipulación fina en simulación.
- Línea base para nuevos ajustes: puede actuar como punto de partida o referencia al adaptar GR00T-N1.7 a otros benchmarks de robótica con espacios de acción similares.
- Análisis de transferencia sim-to-real: los checkpoints de esta colección permiten estudiar qué recetas generalizan mejor antes de desplegar en hardware, aunque no hay datos publicados de transferencia real.
- Docencia y formación en robótica aprendida: útil para ilustrar el flujo completo de ajuste de un modelo fundacional de robótica con configuración y normalización versionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la receta y la nomenclatura de la colección, pero no incluye tasas de éxito ni métricas de las seis tareas de DexJoCo para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, pero no se documenta el desglose de pesos ni el pico de memoria en ejecución; el tamaño del recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. Al derivar de un modelo base de la familia GR00T-N1.7-3B, es razonable esperar requisitos de GPU de centro de datos, pero no hay datos publicados que lo confirmen.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan. La carga requiere el código de la cabeza de acción SaND (pendiente de publicación con el artículo) y las configuraciones incluidas en `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k-seed1 | No disponible (base 3B sin verificar) | No disponible | No publicado | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B según nombre, sin verificar | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Variantes `base` de la misma colección (ajuste fino estándar de GR00T-N1.7 en DexJoCo) | No disponible | No disponible | No publicado | NVIDIA Open Model License | Hugging Face |
| Variantes `faster` / `molmoact2` de la misma colección (métodos de comparación) | No disponible | No disponible | No publicado | No disponible | Hugging Face |

La comparación relevante es interna a la colección: mismo benchmark (DexJoCo), mismo espacio de acción (22-D), misma semilla y mismo presupuesto de pasos, lo que permite aislar el efecto de SaND frente al ajuste fino estándar.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado a seis tareas concretas de DexJoCo con mano Allegro y un solo brazo; no se debe asumir generalización a otras tareas, morfologías o espacios de acción.
- Dependencia de código externo: la carga de la variante `sand` requiere el código de la cabeza de acción SaND, que según la model card se publicará con el artículo; sin él, el checkpoint no es directamente utilizable.
- Sin métricas publicadas: no hay tasas de éxito ni comparativas numéricas en la información disponible, por lo que no se puede evaluar su rendimiento real frente a las líneas base.
- Licencia restrictiva: hereda la NVIDIA Open Model License del modelo base, con condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de cualquier despliegue comercial.
- Sin datos de idiomas ni de capacidades de lenguaje: no hay información sobre soporte multilingüe ni sobre comportamiento conversacional.
- Riesgo de sobreajuste al benchmark: al ser un ajuste fino de 50 000 pasos acumulados sobre un conjunto concreto de tareas, el comportamiento fuera de distribución no está caracterizado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni informes independientes.
- Sin datos de seguridad ni de sesgos: no se documentan evaluaciones de seguridad, sesgos ni comportamiento en condiciones anómalas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
