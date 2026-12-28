# ssaanndd/dexjoco-gr00t-n17-sand-20k

## Resumen

`dexjoco-gr00t-n17-sand-20k` es un ajuste fino completo del modelo base `nvidia/GR00T-N1.7-3B` de NVIDIA, publicado por el usuario `ssaanndd`. Está especializado en manipulación diestra (dexterous manipulation) sobre el benchmark DexJoCo, con manos Allegro y seis tareas de un solo brazo con acciones de 22 dimensiones. La receta aplica un método denominado SaND (inverse PCA con beta 0.02 y deformación `sine_soft`) durante 20.000 pasos con tamaño de lote global 128 y scheduler de tasa de aprendizaje coseno, entrenado en una sola GPU.

El checkpoint corresponde al paso 20.000 de su propio entrenamiento y contiene el modelo completo (backbone más cabeza de acción) en formato safetensors. El repositorio pesa 12,6 GB. Es relevante como referencia reproducible para comparar el impacto de SaND frente al ajuste fino plano de GR00T-N1.7 en tareas de control robótico, aunque el propio autor advierte de que cargar las variantes SaND requiere el código de la cabeza de acción que se publicará junto con el artículo.

No se dispone de información sobre idiomas, benchmarks numéricos ni rendimiento de inferencia en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de nvidia/GR00T-N1.7-3B; modelo de robótica con backbone y cabeza de acción) |
| Parametros totales | No disponible (la etiqueta indica 3B en el nombre del modelo base, sin verificar; el recuento de parámetros no ha sido verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Benchmark de ajuste | DexJoCo (mano Allegro, 6 tareas de un brazo, acción de 22-D) |
| Pasos de entrenamiento | 20.000 (lote global 128, LR coseno) |
| Método de ajuste | SaND (inverse PCA beta 0.02, deformación sine_soft) |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `nvidia/GR00T-N1.7-3B`, que conserva tanto el backbone como la cabeza de acción. El entrenamiento se realizó sobre el conjunto DexJoCo con mano Allegro, seis tareas de manipulación con un solo brazo y un espacio de acción de 22 dimensiones. La receta emplea SaND, con inverse PCA de parámetro beta 0.02 y deformación `sine_soft`, durante 20.000 pasos con lote global de 128 y scheduler de tasa de aprendizaje coseno en una única GPU.

El checkpoints publicado es el paso 20.000 del run (no hay pasos acumulados adicionales sobre el modelo base). El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones y estadísticas de normalización usadas en el entrenamiento, con rutas locales convertidas a relativas. La nomenclatura del repositorio (`{benchmark}-gr00t-n17-{base|sand}-{variant}-{pasos acumulados}`) indica que conviene compararlo con las líneas base emparejadas de la misma colección, ya que `sand` corresponde a la variante con SaND y `base` al ajuste fino plano. No se documentan datos sobre volumen de tokens, composición del dataset, RLHF/DPO ni innovaciones adicionales de arquitectura.

## Capacidades

- Control robótico y manipulación diestra: genera acciones de 22 dimensiones para una mano Allegro en tareas de un solo brazo del benchmark DexJoCo.
- Ejecución de políticas entrenadas por imitación para seis tareas específicas de DexJoCo.
- Integración con el ecosistema GR00T mediante los archivos `experiment_cfg/` y `processor/` incluidos en el repositorio.
- Soporte de la cabeza de acción SaND (requiere el código que se publicará con el artículo).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Evaluación comparativa de métodos de ajuste: usar este checkpoint frente a la variante `base` equivalente para medir la ganancia de SaND en las seis tareas de DexJoCo con la misma receta (20k pasos, lote 128, LR coseno).
- Reproducción de experimentos de manipulación diestra: cargar los pesos junto con `experiment_cfg/` y `processor/` para replicar la normalización y la configuración de entrenamiento en un entorno local.
- Investigación en espacios de acción de alta dimensión: el espacio de 22-D con mano Allegro sirve como banco de pruebas para estudiar representaciones de acción y transformaciones como inverse PCA con deformación `sine_soft`.
- Punto de partida para ajustes posteriores: al ser un modelo completo (backbone y cabeza), puede reentrenarse en nuevas tareas de manipulación con un solo brazo.
- Análisis de transferencia desde un modelo base de robótica: permite estudiar cuánto conocimiento de GR00T-N1.7-3B se conserva tras 20k pasos de ajuste en un dominio estrecho.
- Referencia para validación de pipelines de robótica: sirve para comprobar la carga de safetensors, la configuración del procesador y la coherencia de las estadísticas de normalización en herramientas de despliegue robótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 12,6 GB en safetensors y la documentación no indica tamaño de pesos ni requisitos de memoria; el nombre del modelo base sugiere la escala 3B, pero el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible; el autor indica que el ajuste se realizó en una única GPU, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan framework de inferencia (vLLM, llama.cpp, Ollama, TGI). La carga de las variantes SaND requiere el código de la cabeza de acción que se publicará con el artículo; para el resto del modelo se aplican los requisitos del ecosistema GR00T.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-20k | No disponible (nombre base 3B, sin verificar) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B | No disponible (3B por nombre) | No disponible | No disponible | NVIDIA Open Model License | Modelo base en Hugging Face |
| Variante `base` de la misma colección (ajuste fino plano) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Referenciada por el autor en la misma colección |
| Otros ajustes de GR00T-N1.7 en DexJoCo | No disponible | No disponible | No disponible | NVIDIA Open Model License | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las seis tareas de DexJoCo con mano Allegro y acción de 22-D; fuera de ese dominio no hay evidencia de funcionamiento.
- Cargar las variantes SaND requiere el código de la cabeza de acción, que aún no está publicado (se liberará con el artículo). Hasta entonces, el checkpoint no es directamente utilizable sin ese componente.
- El repositorio no incluye resultados de evaluación ni métricas de éxito; no es posible verificar el rendimiento a partir de la información disponible.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso externo ni validación por la comunidad.
- La licencia es la NVIDIA Open Model License, con restricciones adicionales respecto a licencias permisivas estándar (MIT, Apache 2.0); es necesario revisar sus términos antes de un uso comercial.
- No se documentan sesgos, comportamiento de alucinación ni limitaciones de contexto o idioma, al tratarse de un modelo de control robótico y no de un modelo de lenguaje.
- Las carpetas `experiment_cfg/` y `processor/` contienen estadísticas de normalización críticas para el funcionamiento; omitirlas o modificarlas invalida el comportamiento esperado.
- El tamaño del modelo base está indicado solo por su nombre (3B) y el recuento de parámetros no está verificado; no debe inferirse VRAM a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de código de la cabeza de acción SaND: no disponible (pendiente de publicación con el artículo)
