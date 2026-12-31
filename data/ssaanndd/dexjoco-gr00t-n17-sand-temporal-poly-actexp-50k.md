# ssaanndd/dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k

## Resumen

`dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd`. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo, con mano Allegro y seis tareas de brazo único con acciones de 22 dimensiones (22-D action). El repositorio contiene el modelo completo (backbone congelado más cabeza de acción entrenada) en formato safetensors, con un tamaño de 12,6 GB.

La receta parte de un checkpoint intermedio (`base-ddp-20k`) y entrena únicamente el action expert durante 30.000 pasos adicionales (50.000 pasos acumulados desde GR00T-N1.7-3B) aplicando SaND (inverse PCA con beta 0,02) y un calendario temporal sobre grupos de chunks de 4 pasos. La variante `poly` sustituye el warp senoidal acotado de la variante `sand-temporal-actexp-50k` por un warp polinómico de quinto orden acotado (límite conjunto 0,5, límite temporal 0,3).

Es relevante porque documenta una ablación reproducible sobre métodos de ajuste de cabezas de acción en robótica, con nomenclatura y baselines emparejados dentro de la misma colección, lo que permite comparar directamente variantes `base` frente a `sand` y distintos warps temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica GR00T-N1.7 (backbone congelado + action expert entrenado); detalles internos de la arquitectura no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license (etiqueta `other`, enlazada a NVIDIA Open Model License) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica con pipeline `robotics`. En este ajuste fino el backbone permanece congelado y se entrena exclusivamente el action expert, partiendo del checkpoint `base-ddp-20k`. El entrenamiento añade 30.000 pasos (50.000 acumulados desde el modelo base) con tamaño de batch global de 128, sobre el benchmark DexJoCo con mano Allegro y seis tareas de brazo único con espacio de acción de 22 dimensiones.

La innovación técnica destacable es el uso de SaND (inverse PCA con beta 0,02) combinado con un calendario temporal sobre grupos de chunks de 4 pasos. Esta variante concreta emplea un warp polinómico de quinto orden acotado (límite conjunto 0,5 y límite temporal 0,3) en lugar del warp senoidal acotado de la variante `sand-temporal-actexp-50k`. No se dispone de datos sobre el número de tokens o episodios de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 22 dimensiones para mano Allegro en tareas de brazo único.
- Ejecución de políticas sobre el benchmark DexJoCo (seis tareas).
- Salida de acciones por chunks de 4 pasos con calendario temporal (warp polinómico acotado de quinto orden).
- Integración con el ecosistema GR00T: incluye `experiment_cfg/` y `processor/` con las configuraciones y estadísticas de normalización usadas en entrenamiento.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades multilingües o modo de pensamiento. Es un modelo de política robótica, no un modelo de lenguaje conversacional.

## Casos de uso

- Evaluación de ablaciones en robótica: comparar esta variante (`poly`) frente a `sand-temporal-actexp-50k` (warp senoidal) y frente a los baselines `base` de la misma colección, manteniendo constantes backbone, datos y pasos acumulados.
- Investigación en manipulación diestra con mano Allegro: usar la política entrenada para ejecutar las seis tareas de DexJoCo en simulación y medir tasas de éxito por tarea.
- Desarrollo de métodos de ajuste de action heads: servir como referencia reproducible de entrenamiento con backbone congelado y batch global de 128 durante 30.000 pasos adicionales.
- Estudio de warps temporales en políticas por chunks: analizar el efecto de sustituir un warp senoidal por un polinomio de quinto orden acotado sobre la coordinación de grupos de 4 pasos.
- Integración en pipelines de simulación robótica: cargar el modelo completo (backbone + action head) en safetensors junto con `experiment_cfg/` y `processor/` para reproducir la normalización de observaciones y acciones.
- Base para fine-tuning posterior en tareas de manipulación propias: al estar el backbone congelado y el action expert ya adaptado a DexJoCo, el checkpoint puede servir de punto de partida para nuevas tareas con espacio de acción de 22 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, pero no se especifica la precisión de los pesos ni el desglose backbone/action head, por lo que no se puede derivar una cifra fiable de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). La carga requiere el código del action head de SaND, que según la model card se publicará junto con el paper. El repositorio incluye `experiment_cfg/` y `processor/` con rutas relativas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Método | Pasos acumulados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k (este) | GR00T-N1.7-3B | SaND + warp polinómico de 5.º orden acotado | 50k | nvidia-open-model-license | Hugging Face (ssaanndd) |
| dexjoco-gr00t-n17-sand-temporal-actexp-50k | GR00T-N1.7-3B | SaND + warp senoidal acotado | 50k | nvidia-open-model-license | Hugging Face (misma colección) |
| dexjoco-gr00t-n17-base-* | GR00T-N1.7-3B | Fine-tuning plano de GR00T-N1.7 | Según variante | nvidia-open-model-license | Hugging Face (misma colección) |
| nvidia/GR00T-N1.7-3B | — | Modelo fundacional original | — | nvidia-open-model-license | Hugging Face (NVIDIA) |

La model card indica que las variantes `faster` y `molmoact2` corresponden a métodos de comparación dentro de la misma colección, pero no se proporcionan sus métricas ni detalles adicionales. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las seis tareas de DexJoCo con mano Allegro y acciones de 22 dimensiones; no es un modelo de propósito general.
- La carga de las variantes SaND requiere el código del action head de SaND, que aún no está publicado (pendiente de la publicación del paper). Sin ese código el checkpoint no es utilizable directamente.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.
- No se dispone de información sobre sesgos, tasas de alucinación (en el sentido de fallos de política), robustez fuera de distribución ni comportamiento en tareas no vistas.
- El recuento de parámetros del repositorio no está verificado; el sufijo `3B` proviene del nombre del modelo base y no debe usarse para inferir VRAM.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de reproducibilidad por terceros.
- No se documentan idiomas soportados ni capacidades de texto, por lo que no debe emplearse en tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-poly-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
