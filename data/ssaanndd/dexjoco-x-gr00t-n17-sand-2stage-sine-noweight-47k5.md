# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-noweight-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-sine-noweight-47k5` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B mediante ajuste fino supervisado sobre el conjunto de datos DexJoCo-X, con mano Inspire y tres tareas de manipulación diestra con acciones de 12 dimensiones. Lo publica el usuario `ssaanndd` en Hugging Face como parte de una colección de experimentos comparativos que contrastan el ajuste fino convencional (`base`) frente a una variante con SaND (`sand`).

El modelo no es un modelo de lenguaje de propósito general: es una política de control (visión-lenguaje-acción) que recibe observaciones y produce comandos motores de 12 grados de libertad para una mano robótica. Su interés radica en que documenta una receta reproducible de entrenamiento en dos fases con ponderación por densidad desactivada y una penalización lambda de 1,0, acumulando 47 000 pasos de entrenamiento desde el modelo base, de los cuales este checkpoint corresponde al paso 20 000 de su propia ejecución.

La relevancia es acotada pero útil para la comunidad de robótica: permite comparar directamente variantes con y sin SaND sobre el mismo presupuesto de cómputo y el mismo dataset, siempre que se disponga del código del cabezal de acción SaND, que el autor indica que se publicará junto con el artículo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (visión-lenguaje-acción) con cabezal de acción SaND; detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de los pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabezal de acción) |

Datos adicionales del repositorio: tamaño total de 6,9 GB, 15 descargas, 0 likes, creado el 21 de diciembre de 2026, `pipeline_tag: robotics`.

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de robótica de NVIDIA orientado a manipulación, y se ajusta de forma supervisada sobre DexJoCo-X con la mano Inspire y tres tareas que producen acciones de 12 dimensiones. El checkpoint contiene el modelo completo (backbone más cabezal de acción), no solo el cabezal.

La receta de entrenamiento se denomina `sand-2stage-sine-47k5`: dos fases, con ponderación por densidad desactivada (`noweight`) y una penalización lambda de 1,0. El tamaño de lote global es 128. El total acumulado de pasos desde GR00T-N1.7-3B es de 47 000 (47k5), y este archivo corresponde al paso 20 000 de su propia ejecución (`checkpoint-20000`). El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales sustituidas por rutas relativas.

La innovación técnica declarada es la variante SaND del cabezal de acción, cuya carga requiere el código específico que el autor indica que se publicará junto con el artículo. No se detallan en la información disponible la composición del dataset, el número de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de robótica y no de lenguaje.

## Capacidades

- Generación de acciones motores de 12 dimensiones para manipulación diestra con mano Inspire.
- Control de políticas visión-lenguaje-acción heredadas de GR00T-N1.7-3B.
- Ejecución de tres tareas específicas del benchmark DexJoCo-X.
- Carga como modelo completo (backbone + cabezal de acción) en formato safetensors.
- Reproducibilidad mediante las configuraciones y estadísticas de normalización incluidas en el repositorio.
- Comparación controlada frente a las variantes `base` de la misma colección.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación comparativa de métodos de ajuste fino en robótica: sirve como punto de referencia frente a `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` para medir el efecto de SaND con el mismo presupuesto de pasos y el mismo lote global de 128.
- Reproducción de experimentos de manipulación diestra: el repositorio incluye `experiment_cfg/` y `processor/` con las estadísticas de normalización, lo que permite reconstruir el pipeline de inferencia sobre DexJoCo-X con la mano Inspire.
- Investigación sobre políticas de control con acciones de 12-D: el checkpoint es útil para estudiar cómo se comporta un cabezal de acción de alta dimensión en tareas de destreza fina.
- Desarrollo de código de cabezal de acción: al requerir el código SaND para su carga, funciona como caso de prueba para validar esa implementación cuando se publique con el artículo.
- Integración en pipelines de simulación robótica: el formato safetensors y el modelo completo facilitan su carga en entornos de evaluación simulada de DexJoCo-X.
- Análisis de recetas de entrenamiento en dos fases: la combinación `2stage-sine-noweight` con penalización lambda 1,0 permite estudiar el impacto de desactivar la ponderación por densidad en el rendimiento final.
- Base para ajuste fino posterior en tareas adicionales de manipulación con la misma morfología de mano, partiendo de un checkpoint ya adaptado al dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 6,9 GB en safetensors, pero la información advierte explícitamente de que no se debe inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; se trata de un modelo de robótica con `pipeline_tag: robotics`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-noweight-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (15 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado de GR00T-N1.7-3B) | Hugging Face, misma colección |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado de GR00T-N1.7-3B) | Hugging Face, misma colección |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre del modelo base) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

Las tres variantes de la colección comparten modelo base, dataset y presupuesto acumulado de 47 000 pasos, por lo que la comparación entre ellas es directa en términos de receta de entrenamiento (`base` frente a `sand`, y dentro de `sand` las distintas variantes como `2stage-sine-noweight`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no hay evaluación de fiabilidad de las políticas generadas.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: el uso está sujeto a la NVIDIA Open Model License, que no es una licencia permisiva estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- Dependencia de código externo: cargar las variantes SaND requiere el código del cabezal de acción SaND, que el autor indica que se publicará con el artículo; hasta entonces el checkpoint no es directamente utilizable.
- Ámbito muy restringido: entrenado solo para DexJoCo-X con mano Inspire y tres tareas de 12-D; no se documenta generalización a otras morfologías ni tareas.
- Advertencia explícita del repositorio: el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento de este checkpoint frente a las variantes `base` o `sand` de la colección.
- Repositorio con muy poca adopción (15 descargas, 0 likes) y sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-noweight-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante base de la colección: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante sand de la colección: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
