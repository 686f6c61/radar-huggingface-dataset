# Outlier-Ai/Outlier-40B-V3.2

## Resumen

Outlier-40B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai bajo el identificador `Outlier-Ai/Outlier-40B-V3.2`. Se trata de un modelo de mezcla de expertos (MoE) construido como adaptador (overlay) sobre el modelo base Qwen/Qwen2.5-14B-Instruct, con pesos cuantizados de forma ternaria (1-bit) y orientado a inferencia local en dispositivos Apple Silicon. El modelo resuelve el problema de ejecutar un modelo de gran capacidad nominal (40B parámetros totales) en hardware de consumo mediante una representación de pesos extremadamente comprimida y una arquitectura dispersa.

La relevancia de esta ficha es fundamentalmente documental: el propio autor marca el repositorio como "superseded" y "archival", es decir, un artefacto de investigación de una línea de producto anterior (previa a la lineup v1.8 de Outlier) que ya no se recomienda para descarga ni uso en producción. Aun así, resulta interesante como ejemplo técnico de overlay MoE ternario sobre un transformer denso de 14B y de las estrategias de cuantización extrema para inferencia on-device.

La información pública disponible es escasa: la model card original ha sido sustituida por un aviso de deprecación y no se publican detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks verificables. Cualquier afirmación técnica más allá de lo indicado debe tratarse como provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) ternaria sobre transformer denso Qwen2.5-14B-Instruct (overlay / adaptador) |
| Parametros totales | 40B (nominal, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-14B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | Ternaria / 1-bit (pesos ternarios); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`); tamano del repo 44.2 GB |

## Arquitectura y entrenamiento

El modelo se describe como un MoE ternario construido como overlay sobre Qwen2.5-14B-Instruct. Esto implica que conserva la estructura del transformer denso de 14B del modelo base y añade capas o expertos adicionales con pesos ternarios (valores en {-1, 0, +1} o equivalentes de 1 bit), lo que permite alcanzar un recuento nominal de 40B parámetros manteniendo un coste de memoria muy bajo por parámetro. La etiqueta `custom_code` indica que la carga requiere código personalizado del repositorio, no solo la clase estándar de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni sobre innovaciones específicas de atención o decodificación. La model card original ha sido reemplazada por un aviso de deprecación que califica las afirmaciones técnicas de revisiones anteriores como "provisional". Por tanto, los detalles de arquitectura y entrenamiento deben considerarse no disponibles más allá de lo inferido de las etiquetas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-14B-Instruct.
- Soporte multilingüe para 15 idiomas (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Razonamiento y generación de código presumiblemente heredados del base, aunque no verificados en este checkpoint.
- Inferencia local en Apple Silicon (etiquetas `apple-silicon`, `mac`, `on-device`, `local-llm`).
- Arquitectura dispersa (MoE) con pesos ternarios para reducir huella de memoria.
- Tool calling y function calling: no disponible (no confirmado en la información).
- Modo thinking o vision/audio: no disponible.

## Casos de uso

- Investigación sobre cuantización ternaria: el checkpoint sirve como referencia para estudiar cómo se comporta un overlay MoE de 1 bit sobre un transformer denso de 14B, comparando perplejidad y calidad frente al base sin cuantizar.
- Reproducibilidad de experimentos: al estar archivado, permite replicar resultados de la línea Outlier anterior a v1.8 en entornos de laboratorio.
- Inferencia local en Mac para pruebas de concepto: las etiquetas `apple-silicon` y `on-device` sugieren su uso en prototipos sobre hardware Apple, aunque el autor no lo recomienda para producción.
- Estudio de arquitecturas MoE dispersas: útil para analizar el equilibrio entre parámetros totales (40B) y coste de memoria en escenarios de recursos limitados.
- Docencia y formación técnica: ejemplo práctico de overlay y cuantización extrema en cursos de eficiencia de modelos.
- Benchmarking de pipelines de carga con `custom_code`: permite validar flujos de `transformers` con código personalizado y safetensors de gran tamaño (44.2 GB).
- No se recomienda su uso en atención al cliente, generación de código en producción ni agentes autónomos, dado su estado archivado y la ausencia de benchmarks verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de revisiones anteriores eran de experimentos internos y no de pruebas de release, por lo que no deben citarse.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repo pesa 44.2 GB en safetensors; los pesos ternarios reducen la huella teórica, pero el tamaño real de carga depende del `custom_code`.
- GPU recomendadas: no disponible. Las etiquetas apuntan a Apple Silicon (Mac) como plataforma objetivo, no a GPU NVIDIA.
- ¿Cabe en GPU de consumo? No confirmado. El enfoque ternario y on-device sugiere que podría caber en equipos con memoria unificada amplia (Mac con 32-64 GB), pero no hay datos oficiales.
- Opciones de despliegue: `transformers` con `custom_code` (librería declarada). vLLM, llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-40B-V3.2 | 40B (MoE ternario) | no disponible | Apache 2.0 | Archivado / superseded |
| Qwen2.5-14B-Instruct (base) | 14B denso | 32K (estándar Qwen2.5) | Apache 2.0 | Activo |
| Outlier Core 27B (sucesor) | 27B | no disponible | no disponible | Activo (recomendado por el autor) |
| Outlier Nano 4B (sucesor) | 4B | no disponible | no disponible | Activo (recomendado por el autor) |

La comparación de rendimiento no está disponible por ausencia de benchmarks publicados para el modelo analizado.

## Limitaciones y advertencias

- Modelo marcado como "superseded" y "archival": el autor no lo recomienda para descarga ni producción.
- Las afirmaciones técnicas de revisiones anteriores de la model card se califican de provisionales.
- No hay benchmarks verificados; el rendimiento real es desconocido.
- Riesgo de alucinación y sesgos heredados del base Qwen2.5-14B-Instruct, no evaluados en este checkpoint.
- La cuantización ternaria puede degradar la calidad frente al base en tareas sensibles (matemáticas, código, razonamiento largo).
- Requiere `custom_code` para cargar; puede romper con versiones futuras de `transformers`.
- Licencia Apache 2.0 permite uso comercial, pero el estado archivado y la falta de garantías desaconsejan su uso en producción.
- Los enlaces de búsqueda web encontrados (outlier.ai, app.outlier.ai) corresponden a una plataforma de expertos no relacionada con el modelo; no aportan información técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-40B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Sucesor Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Sucesor Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Sucesor Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Sucesor Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Sucesor Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Sitio del autor: https://outlier.host/
