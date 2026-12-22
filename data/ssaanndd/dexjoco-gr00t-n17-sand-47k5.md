# ssaanndd/dexjoco-gr00t-n17-sand-47k5

## Resumen

`dexjoco-gr00t-n17-sand-47k5` es un ajuste fino (fine-tune) completo del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo, usando la mano robótica Allegro y seis tareas de un solo brazo con acciones de 22 dimensiones. La receta de entrenamiento combina el método SaND (inverse PCA con beta 0.02 y warp `sine_soft`) junto con un fine-tune completo del backbone y la cabeza de acción en una sola ejecución de 47.500 pasos.

El checkpoint corresponde al paso final del run (`checkpoint-47500`), con un tamaño de batch global de 128, y se distribuye en formato safetensors con un tamaño de repositorio de 12,6 GB. Su relevancia radica en que permite comparar directamente el efecto de la receta SaND frente a un fine-tune convencional del mismo modelo base, ya que el autor publica variantes emparejadas (`base` frente a `sand`) con el mismo presupuesto de pasos. El modelo está pensado para investigación en robótica y manipulación diestra, no para uso general de texto.

Conviene señalar que la información pública disponible es muy limitada: la model card no incluye resultados de benchmarks, idiomas soportados ni detalles de arquitectura más allá de la referencia al modelo base. Esta ficha refleja únicamente lo que consta en la información proporcionada y marca como "no disponible" todo lo que no aparece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de NVIDIA GR00T-N1.7-3B (modelo fundacional de robótica con backbone y cabeza de acción) |
| Parametros totales | No disponible (el ID del modelo base sugiere 3B, pero el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, etiqueta `other`) |
| Formato de pesos | safetensors (backbone + cabeza de acción, modelo completo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del backbone y de la cabeza de acción de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica orientado a control y manipulación. La receta aplicada es SaND (inverse PCA con beta 0.02 y warp `sine_soft`) combinada con fine-tune completo en una única ejecución de 47.500 pasos, con batch global de 128 y el mismo esquema de learning rate que la variante `base-47k5`. El checkpoint publicado es el paso 47.500 del run, es decir, el modelo final.

El ajuste se realizó sobre el benchmark DexJoCo, con la mano Allegro y seis tareas de un solo brazo con espacio de acción de 22 dimensiones. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en entrenamiento (rutas locales sustituidas por relativas). La carga de las variantes SaND requiere el código de la cabeza de acción SaND, que según el autor se publicará junto con el paper. No se dispone de información sobre el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico y manipulación diestra: generación de acciones de 22 dimensiones para la mano Allegro en tareas de un solo brazo del benchmark DexJoCo.
- Fine-tune especializado en seis tareas concretas de DexJoCo, no un modelo de propósito general.
- Integración con el ecosistema GR00T: usa las configuraciones y estadísticas de normalización del modelo base (`experiment_cfg/` y `processor/`).
- Compatibilidad con la receta SaND para la cabeza de acción (requiere código externo aún no publicado).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en manipulación diestra: el modelo sirve como punto de comparación controlado para medir el efecto de la receta SaND frente al fine-tune convencional (`base-47k5`) con el mismo presupuesto de pasos (47.500) y batch (128).
- Reproducción de experimentos en DexJoCo: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, permite reproducir la evaluación sobre las seis tareas de un solo brazo con la mano Allegro.
- Desarrollo de políticas de control para manos diestras: las acciones de 22 dimensiones son directamente utilizables como salida de política en entornos simulados con mano Allegro.
- Línea base para nuevos fine-tunes: al ser un checkpoint completo en safetensors, puede servir de inicialización para experimentos posteriores sobre otros benchmarks de robótica.
- Evaluación de métodos de representación de acciones: el warp `sine_soft` y la inverse PCA con beta 0.02 son componentes que se pueden aislar y estudiar comparando variantes emparejadas.
- Estudio de transferencia desde modelos fundacionales de robótica: permite analizar cuánto del rendimiento proviene del modelo base GR00T-N1.7-3B y cuánto del ajuste específico en DexJoCo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, pero no se especifica el recuento de parámetros ni la cuantización, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el modelo se distribuye como safetensors para el stack GR00T y requiere el código de la cabeza de acción SaND para las variantes SaND.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (16 descargas) |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (mencionado en la model card como baseline emparejado) |
| `nvidia/GR00T-N1.7-3B` | No disponible (el nombre sugiere 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

La comparativa más directa es con `dexjoco-gr00t-n17-base-47k5`, que según el autor usa el mismo presupuesto de pasos (47.500) y batch (128) sin la receta SaND, y con el modelo base `nvidia/GR00T-N1.7-3B`. No se dispone de métricas publicadas para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de control robótico, pero no se documenta su comportamiento fuera de las seis tareas de DexJoCo.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de contexto; el modelo está especializado en un benchmark concreto y no es de propósito general.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; conviene revisar sus términos antes de cualquier uso comercial.
- Dependencia de código externo: cargar las variantes SaND requiere el código de la cabeza de acción SaND, que según el autor se publicará con el paper; sin él, el checkpoint no es directamente utilizable.
- Alcance del recuento de parámetros sin verificar: no se debe inferir tamaño de pesos ni VRAM a partir del ID del modelo.
- Modelo con muy poca tracción pública (16 descargas, 0 likes) y sin resultados de evaluación publicados; no se recomienda su uso en producción sin validación propia.
- El nombre del repositorio y la model card no especifican la composición del dataset de entrenamiento ni posibles sesgos de las trayectorias simuladas.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Baseline emparejado mencionado en la model card: `ssaanndd/dexjoco-gr00t-n17-base-47k5` (no se proporciona URL directa en la información disponible)
