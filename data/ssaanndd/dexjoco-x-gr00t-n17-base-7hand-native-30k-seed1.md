# ssaanndd/dexjoco-x-gr00t-n17-base-7hand-native-30k-seed1

## Resumen

`dexjoco-x-gr00t-n17-base-7hand-native-30k-seed1` es un modelo de robótica publicado por el usuario `ssaanndd` en Hugging Face, consistente en un ajuste fino (fine-tuning) de NVIDIA GR00T-N1.7-3B sobre el conjunto de datos DexJoCo-X, orientado a manipulación diestra con siete manos robóticas y tres tareas con acciones de 32 dimensiones. El modelo se distribuye en formato safetensors e incluye tanto el backbone como la cabeza de acción, junto con los ficheros de configuración y estadísticas de normalización (`experiment_cfg/` y `processor/`) empleados durante el entrenamiento.

El checkpoint corresponde al paso 30 000 de su propia ejecución, con un tamaño de lote global de 128, y sigue la misma receta que la variante `base-7hand-native-30k` con semilla 1. El nombre indica que se trata de una variante `base` (ajuste fino directo de GR00T-N1.7, sin el componente SaND), pensada para compararse con las líneas base emparejadas de la misma colección.

Su relevancia es acotada pero específica: se trata de un artefacto de investigación reproducible para evaluar políticas de manipulación diestra sobre GR00T-N1.7, con trazabilidad explícita de pasos, semilla y receta. No hay métricas de rendimiento publicadas en la información disponible, y el modelo hereda la licencia NVIDIA Open Model License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de NVIDIA GR00T-N1.7-3B; vision-language-action con cabeza de acción) |
| Parametros totales | 3 144 016 000 (aprox. 3,14 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (tamaño del repo: 12,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `nvidia/GR00T-N1.7-3B`, un modelo de robótica de NVIDIA con pipeline `robotics` y aproximadamente 3,14 mil millones de parámetros. La información disponible no detalla la arquitectura interna más allá de que el checkpoint incluye el backbone completo y la cabeza de acción, y de que se emplea una representación de acción de 32 dimensiones para las tres tareas de DexJoCo-X con siete manos diestras.

El entrenamiento consistió en 30 000 pasos acumulados desde GR00T-N1.7-3B, con tamaño de lote global de 128 y semilla 1, replicando la receta de la variante `base-7hand-native-30k`. La variante `base` implica ajuste fino plano de GR00T-N1.7, sin el componente SaND (las variantes `sand` requieren código de cabeza de acción SaND que se publicará con el artículo). No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas para manipulación diestra con siete manos, en un espacio de acción de 32 dimensiones.
- Ejecución de tres tareas del benchmark DexJoCo-X (no se detallan cuáles).
- Integración con el pipeline de robótica de GR00T-N1.7, incluyendo configuraciones y estadísticas de normalización listas para usar (`experiment_cfg/`, `processor/`).
- Capacidad de servir como línea base (`base`) para comparación con variantes `sand` y otras líneas base de la misma colección.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación reproducible de políticas de manipulación diestra: el checkpoint fija semilla, pasos (30 000) y receta, lo que permite reproducir experimentos y comparar frente a las líneas base emparejadas de la colección.
- Investigación en control de siete manos robóticas: el modelo produce acciones de 32 dimensiones adecuadas para entornos con múltiples efectores diestros, sirviendo como punto de partida para estudiar coordinación multi-mano.
- Línea base para experimentos con SaND: al ser la variante `base` (sin SaND), permite medir la ganancia atribuible al componente SaND cuando se publique su código de cabeza de acción.
- Ajuste fino posterior sobre dominios específicos: al incluir backbone y cabeza de acción en safetensors, puede reentrenarse sobre nuevos conjuntos de manipulación partiendo de un checkpoint ya adaptado a DexJoCo-X.
- Reproducción de pipelines GR00T-N1.7: los ficheros `experiment_cfg/` y `processor/` con rutas relativas facilitan montar el entorno de inferencia y normalización sin reconfigurar estadísticas desde cero.
- Estudio de escalado de pasos de entrenamiento: al estar etiquetado con pasos acumulados (30k) y semilla, encaja en barridos experimentales que comparen checkpoints intermedios y finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de ~3,14 mil millones de parámetros en safetensors (repo de 12,6 GB) requiere del orden de 6-7 GB en FP16/BF16 solo para pesos, más memoria para el entorno de simulación y la cabeza de acción, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de pesos sería plausible en GPUs de consumo con suficiente VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline es `robotics` y requiere el entorno GR00T).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-base-7hand-native-30k-seed1 | ~3,14 mil millones | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3 mil millones | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (nvidia) |
| Variante `base-7hand-native-30k` (misma colección) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| Variantes `sand` (misma colección) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (ssaanndd); requieren código SaND |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo ni del conjunto DexJoCo-X.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero no hay evaluación de fiabilidad de las políticas de acción publicada.
- Limitaciones de contexto o idioma: no disponible; el modelo no es de texto y no se documentan idiomas.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, que impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- Caveat importante: las variantes `sand` requieren código de cabeza de acción SaND aún no publicado; esta variante `base` no lo necesita, pero la comparabilidad con las variantes `sand` queda condicionada a dicha publicación.
- El modelo está especializado en tres tareas de DexJoCo-X con siete manos; su generalización fuera de ese dominio no está documentada.
- No se han publicado métricas de éxito, latencia ni requisitos de hardware; cualquier uso en producción exigiría una evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-7hand-native-30k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
