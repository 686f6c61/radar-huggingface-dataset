# TieuDaoChanNhan/egolabel-robocerebra

## Resumen

EgoLabel: RoboCerebra policies es un conjunto de checkpoints de políticas VLA (Vision-Language-Action) para robótica, publicados por el usuario TieuDaoChanNhan. Se trata de modelos derivados de VLA-Adapter, entrenados sobre demostraciones del benchmark RoboCerebra cuyas descripciones por paso ("step sentences") fueron generadas con la herramienta EgoLabel. El objetivo es evaluar si el etiquetado automático de instrucciones mejora el rendimiento de políticas robóticas frente a entrenar con las anotaciones originales del dataset.

El repositorio contiene dos variantes: `rc-ours-s0`, entrenada durante 30.000 pasos y con un 9,0 % de éxito medio reportado en el artículo, y `rc-ours-90k-s0`, entrenada durante 90.000 pasos. La línea base entrenada con las frases propias del dataset (13,6 %) no está subida todavía. El tamaño del repositorio es de 6,8 GB en formato safetensors, lo que sugiere pesos de un modelo de escala moderada, aunque no se especifican parámetros ni arquitectura exacta. Es relevante ahora como material de investigación reproducible para la comunidad de manipulación robótica basada en modelos fundacionales, aunque su uso es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA-Adapter (vision-language-action), según la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other (research use only, según la model card; se aplican los términos de VLA-Adapter y RoboCerebra) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,8 GB |
| Variantes incluidas | `rc-ours-s0` (30k pasos), `rc-ours-90k-s0` (90k pasos) |

## Arquitectura y entrenamiento

La model card indica que las políticas están construidas sobre VLA-Adapter, un adaptador de visión-lenguaje-acción para control robótico. No se detallan el backbone visual, el modelo de lenguaje subyacente, el número de parámetros ni la composición del dataset de entrenamiento. Lo que sí se documenta es el procedimiento: las demostraciones provienen del benchmark RoboCerebra y sus frases por paso fueron escritas automáticamente con EgoLabel, en lugar de usar las anotaciones originales del dataset.

Se publican dos checkpoints con distinto número de pasos de entrenamiento: 30.000 (`rc-ours-s0`) y 90.000 (`rc-ours-90k-s0`). El artículo asociado reporta un 9,0 % de éxito medio para la variante de 30k pasos, frente al 13,6 % de la línea base entrenada con las frases originales del dataset (checkpoint no publicado). No se especifican detalles sobre optimizador, precisión de entrenamiento, aumentación de datos ni técnicas de regularización.

## Capacidades

- Control robótico guiado por lenguaje e imagen: políticas VLA que mapean observaciones visuales e instrucciones textuales a acciones del robot.
- Ejecución de tareas de manipulación del benchmark RoboCerebra, con instrucciones descompuestas en pasos (step sentences) generadas por EgoLabel.
- Aprendizaje por imitación a partir de demostraciones etiquetadas automáticamente.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, generación de código ni multilingüismo; el modelo está orientado a acción robótica, no a diálogo.
- No se menciona modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación robótico: usar `rc-ours-s0` o `rc-ours-90k-s0` como políticas de referencia para comparar el efecto de etiquetado automático (EgoLabel) frente a anotaciones humanas en RoboCerebra.
- Reproducción de resultados del artículo: cargar los checkpoints para replicar la evaluación del 9,0 % de éxito medio reportado y contrastarla con la línea base del 13,6 %.
- Estudio de escalado de pasos de entrenamiento: comparar `rc-ours-s0` (30k pasos) con `rc-ours-90k-s0` (90k pasos) para analizar si más pasos compensan la calidad de las etiquetas.
- Generación de datos sintéticos de instrucciones: integrar el pipeline EgoLabel (rama `paper` del repositorio de GitHub) para etiquetar nuevas demostraciones robóticas y entrenar políticas propias.
- Benchmarking de adaptadores VLA: emplear estos checkpoints como punto de partida para evaluar variantes de VLA-Adapter sobre el mismo conjunto de tareas.
- Docencia y prototipado en robótica: demostrar el flujo completo de un benchmark VLA (demostraciones, etiquetado, entrenamiento y evaluación) en entornos de laboratorio.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y del artículo asociado:

| Modelo | Pasos de entrenamiento | Éxito medio reportado |
|---|---|---|
| `rc-ours-s0` | 30.000 | 9,0 % |
| `rc-ours-90k-s0` | 90.000 | no disponible |
| Línea base con frases del dataset (no subida) | no disponible | 13,6 % |

No se han publicado en la información disponible resultados desglosados por tarea, ni métricas de MMLU, HumanEval, GSM8K u otros benchmarks estándar de lenguaje, que no aplican a este tipo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,8 GB en safetensors, lo que da una cota inferior aproximada del espacio de pesos en precisión de almacenamiento, pero no se especifica el modelo base ni el consumo real en ejecución.
- GPU recomendadas: no disponible. Al tratarse de un modelo VLA para robótica, se requiere una GPU con soporte para el backbone visual y de lenguaje de VLA-Adapter, pero no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI). El repositorio de código asociado es https://github.com/HashBrake/egolabel (rama `paper`), que presumiblemente contiene el pipeline de evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EgoLabel RoboCerebra (`rc-ours-s0`) | VLA-Adapter | no disponible | no disponible | 9,0 % éxito medio | other (research only) | Hugging Face |
| EgoLabel RoboCerebra (`rc-ours-90k-s0`) | VLA-Adapter | no disponible | no disponible | no disponible | other (research only) | Hugging Face |
| Línea base RoboCerebra (frases originales) | VLA-Adapter | no disponible | no disponible | 13,6 % éxito medio | no disponible | No subida |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica "Research use only" y remite a los términos de VLA-Adapter y RoboCerebra, que deben consultarse antes de cualquier uso.
- Rendimiento inferior a la línea base: el checkpoint de 30k pasos obtiene un 9,0 % frente al 13,6 % de la línea base con frases originales, por lo que no debe asumirse mejora por el etiquetado automático.
- La línea base no está publicada, lo que dificulta la comparación directa y la reproducibilidad completa.
- No se documentan parámetros, contexto, idiomas ni cuantizaciones, lo que limita la planificación de despliegue.
- No se especifican sesgos, tasas de alucinación ni comportamiento fuera de las tareas de RoboCerebra.
- El modelo está orientado a acción robótica; no es un modelo de propósito general para texto o código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TieuDaoChanNhan/egolabel-robocerebra
- Código y resultados: https://github.com/HashBrake/egolabel (rama `paper`)
- Benchmark RoboCerebra: no disponible en la información proporcionada
- VLA-Adapter: no disponible en la información proporcionada
