# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-coef-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-coef-47k5` es un checkpoint de robótica publicado por el usuario `ssaanndd`, consistente en un ajuste fino del modelo base `nvidia/GR00T-N1.7-3B` sobre el conjunto de datos DexJoCo-X. El modelo está orientado a manipulación diestra con la mano Inspire y cubre tres tareas con acciones de 12 dimensiones, según indica la model card del autor.

El checkpoint forma parte de una colección experimental que compara ajuste fino estándar (`base`) frente a ajuste fino con la receta SaND (`sand`). En concreto, este modelo corresponde a una variante SaND de dos etapas en la que la red inversa lee los coeficientes warp con un ruido de 0,0111 durante 20 000 pasos, y acumula 47 500 pasos de entrenamiento desde el modelo base. Se distribuye en formato safetensors con el backbone y la cabeza de acción completos.

Su relevancia es acotada: se trata de un artefacto de investigación con 13 descargas y sin métricas publicadas en la información disponible, cuyo interés principal es la reproducibilidad de la receta SaND sobre GR00T-N1.7-3B. La carga de las variantes SaND requiere el código de la cabeza de acción SaND, que el autor indica que se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA GR00T-N1.7-3B, pipeline de robótica) |
| Parametros totales | no disponible (el identificador del modelo base sugiere 3B, dato no verificado en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |

Otros datos relevantes: tamaño del repositorio 6,9 GB; batch global 128; pasos acumulados 47 500 desde GR00T-N1.7-3B; este checkpoint corresponde al paso 20 000 de su propia ejecución; creado y actualizado el 21 de diciembre de 2026.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de `nvidia/GR00T-N1.7-3B`, un modelo de la familia GR00T para robótica, y que el checkpoint incluye tanto el backbone como la cabeza de acción. El ajuste fino se realizó sobre DexJoCo-X con la mano Inspire, en tres tareas con espacio de acción de 12 dimensiones.

El entrenamiento sigue la receta SaND en dos etapas. La etapa 2 de esta variante se describe como equivalente a `sand-2stage-sine-47k5`, salvo que la red inversa lee los coeficientes warp con un ruido de 0,0111, y se ejecutó durante 20 000 pasos con batch global de 128. El autor indica que la carga de las variantes SaND necesita el código de la cabeza de acción SaND, pendiente de publicación con el artículo. No se documentan en la información proporcionada el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico para manipulación diestra con la mano Inspire.
- Ejecución de tres tareas del benchmark DexJoCo-X con salidas de acción de 12 dimensiones.
- Ajuste fino específico sobre el modelo base NVIDIA GR00T-N1.7-3B, con backbone y cabeza de acción incluidos en los pesos.
- Integración con las configuraciones y estadísticas de normalización de GR00T incluidas en el repositorio (`experiment_cfg/` y `processor/`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o multilingüismo.

## Casos de uso

- Investigación en manipulación diestra: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de la receta SaND de dos etapas frente al ajuste fino estándar, comparándolo con los baselines de la misma colección (`dexjoco-x-gr00t-n17-base-47k5` y `dexjoco-x-gr00t-n17-sand-47k5`).
- Evaluación comparativa de políticas: al compartir el mismo presupuesto de pasos acumulados (47 500) que los baselines, permite aislar el efecto de la variante SaND en las tres tareas de DexJoCo-X.
- Reproducción de experimentos: las configuraciones y estadísticas de normalización incluidas en `experiment_cfg/` y `processor/` facilitan reejecutar el entrenamiento o la inferencia en el mismo entorno de datos.
- Desarrollo de la cabeza de acción SaND: el checkpoint es un caso de prueba útil para validar la implementación del código de la cabeza de acción SaND cuando se publique con el artículo.
- Transferencia a tareas de agarre con mano Inspire: el espacio de acción de 12 dimensiones y el ajuste sobre DexJoCo-X lo hacen adecuado como inicialización para tareas similares de manipulación diestra.
- Análisis de sensibilidad al ruido en la red inversa: la variante con ruido 0,0111 en la lectura de coeficientes warp permite estudiar la robustez del esquema de dos etapas frente a perturbaciones en la representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,9 GB en safetensors, pero no se documentan requisitos de memoria ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la información proporcionada; el autor indica que la carga de las variantes SaND requiere el código de la cabeza de acción SaND.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-coef-47k5` | no disponible | no disponible | no disponible | nvidia-open-model-license | Hugging Face (13 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible | no disponible | no disponible | nvidia-open-model-license (derivado) | Hugging Face, misma colección |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible | no disponible | no disponible | nvidia-open-model-license (derivado) | Hugging Face, misma colección |
| `nvidia/GR00T-N1.7-3B` | no disponible (el nombre sugiere 3B) | no disponible | no disponible | nvidia-open-model-license | Hugging Face, modelo base |

Los tres primeros comparten el mismo modelo base y el mismo presupuesto acumulado de 47 500 pasos, por lo que constituyen la comparación directa prevista por el autor. No hay datos de rendimiento publicados para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento, por lo que no es posible verificar la calidad de las políticas entrenadas.
- El modelo está restringido a tres tareas de DexJoCo-X con la mano Inspire y un espacio de acción de 12 dimensiones; no hay evidencia de generalización fuera de ese dominio.
- La carga de las variantes SaND depende de código de cabeza de acción SaND aún no publicado, lo que limita su uso inmediato.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; deben revisarse antes de cualquier despliegue en producción.
- Al derivar de un modelo base de NVIDIA, se heredan las limitaciones y condiciones de uso de `nvidia/GR00T-N1.7-3B`, no detalladas en la información proporcionada.
- El repositorio tiene un uso muy bajo (13 descargas, 0 likes) y no consta validación externa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- Las rutas locales de las configuraciones se han sustituido por rutas relativas, lo que puede requerir ajustes al reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-coef-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline sin SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
