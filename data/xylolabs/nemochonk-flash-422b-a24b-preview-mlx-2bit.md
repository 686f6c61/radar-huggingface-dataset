# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo Mistral 5 Flash Preview (NemoChonk), desarrollada por Xylolabs para ejecutarse en Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos, entrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Esta versión cuantizada ocupa 125,39 GB y cabe en 128 GB de memoria unificada de Apple Silicon.

La cuantización aplica 2 bits afines (group_size=128) a los expertos enrutados, 4 bits a la atención y a la FFN compartida, y 8 bits a embeddings, cabeza de salida y capas latentes, omitiendo la torre de visión. El resultado es una versión solo de texto que mantiene una fidelidad razonable frente al modelo original (KL medio de 0,30885 en WikiText-2, Mistral v15 chat y texto retenido).

Es relevante porque permite ejecutar localmente en Mac un modelo de frontera de 422B con ventana de contexto de 1M tokens, algo imposible con las cuantizaciones convencionales. El repositorio incluye un cargador Metal propio (`mlx_mistral_large5.py`) porque `mlx-lm` todavía no soporta la arquitectura `mistral_large5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits afines (group_size=128) en expertos enrutados; 4 bits en atención y FFN compartida; 8 bits en embeddings, cabeza y capas latentes |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX), tokenizador `tekken.json` |
| Tamano del repositorio | 125,4 GB (125,39 GB según la model card) |
| Bits por peso (bpw) | 2,38 |
| Tokenizador | n4-v6 (~262k de vocabulario) |
| Modalidades | Solo texto en esta cuantización (la versión original acepta texto e imagen) |
| Hardware objetivo | Apple Silicon, hasta 128 GB de memoria unificada (116,78 GiB) |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Fue preentrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La model card del modelo base no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos figuran como no disponibles.

La innovación principal de esta versión es la estrategia de cuantización mixta de Xylolabs: los expertos enrutados (la mayor parte del peso) bajan a 2 bits, mientras que las capas más sensibles a la degradación (atención, FFN compartida, embeddings, cabeza y latentes) se mantienen a 4 y 8 bits. La torre de visión se elimina por completo. El modelo base incorpora además un mecanismo de esfuerzo de razonamiento configurable (low, high, max) y un tokenizador Tekken de ~262k entradas. El cargador incluido (`mlx_mistral_large5.py`) implementa la carga en Metal de forma independiente ante la falta de soporte en `mlx-lm`.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables: low (respuestas rápidas), high (equilibrio, por defecto) y max (razonamiento exhaustivo para tareas complejas).
- Codificación y tareas agénticas: la model card del base destaca fuerza particular en cargas de trabajo de código y agentes, incluyendo uso de herramientas multi-paso y tareas de horizonte largo.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones agénticas prolongadas.
- Uso de herramientas y function calling en flujos multi-paso.
- Razonamiento matemático y de múltiples pasos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el modelo base acepta texto e imagen, pero esta cuantización omite la torre de visión y es solo texto.
- Etiquetas think para razonamiento explícito, controladas mediante `reasoning_effort`.

## Casos de uso

- Copiloto de código local en Mac: con 24,1B parámetros activos y soporte de tool calling, el modelo puede integrarse en flujos de edición de código, generación de tests y refactorización sin salir del portátil, siempre que se disponga de 128 GB de memoria unificada.
- Agentes autónomos de larga duración: la ventana de 1M tokens permite mantener el estado de sesiones agénticas extensas con múltiples llamadas a herramientas sin truncar el historial.
- Análisis de documentos extensos: informes, contratos o bases de código completas que caben en un millón de tokens, con resúmenes y preguntas y respuestas sobre el contenido.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo, ajustando el esfuerzo de razonamiento a low para llamadas sensibles a latencia y a max para consultas complejas.
- Investigación y prototipado en Apple Silicon: permite a investigadores ejecutar un modelo de frontera de 422B en hardware de consumo de gama alta (Mac Studio con 128 GB) para experimentos sin infraestructura de GPU.
- Evaluación de cuantizaciones: el repositorio incluye métricas KL y comprobaciones de respuestas, útil como referencia para estudiar el impacto de la cuantización a 2 bits en modelos MoE grandes.
- Pipelines de razonamiento por lotes: el nivel max de esfuerzo de razonamiento resulta adecuado para tareas de análisis complejo donde la latencia no es crítica.

## Benchmarks y rendimiento

La model card de esta cuantización publica métricas de calidad frente a la referencia nativa MXFP4 + BF16 (WikiText-2, Mistral v15 chat y texto retenido, 160×512 tokens):

| Variante | Tamaño | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,30885 | 0,43403 | 0,14865 | 0,34386 | 81,60% | 7/7 |

La model card del modelo base incluye una tabla del Artificial Analysis Intelligence Index v5.0.2 comparando Mistral 5 Flash Preview (Max) con DeepSeek V4.1 Flash 1214, GLM-5.3 y Amazon Ergo, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 116,78 GiB de memoria unificada; el repositorio ocupa 125,39 GB en disco.
- Hardware objetivo: Apple Silicon con 128 GB de memoria unificada (por ejemplo, Mac Studio de gama alta). No cabe en equipos con 64 GB o menos.
- GPU: no aplica; esta cuantización está pensada para Metal en Apple Silicon. El modelo base sin cuantizar requiere 8xH100, 4xH200, 2xB200 o 2xB300 según la model card.
- Despliegue: cargador propio `mlx_mistral_large5.py` incluido en el repositorio, con `mlx`, `mistral-common` y `huggingface-hub`. No hay soporte en `mlx-lm` todavía; tampoco está disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Muestreo recomendado por el autor del modelo base: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-2bit (esta ficha) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX safetensors, solo Apple Silicon |
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Pesos completos; requiere 8xH100, 4xH200, 2xB200 o 2xB300 |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | no disponible | no disponible |

Los tres modelos comparables aparecen en la tabla del Artificial Analysis Intelligence Index de la model card del base, pero sus resultados numéricos y detalles de licencia no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación medible: KL medio de 0,30885 y KL de 0,43403 en WikiText-2 frente a la referencia MXFP4 + BF16. La fidelidad es menor que en cuantizaciones de 4 u 8 bits.
- Es una versión solo de texto: la torre de visión se ha eliminado, por lo que no puede procesar imágenes aunque el modelo base sí pueda.
- El soporte de `mlx-lm` para `mistral_large5` está pendiente; el repositorio depende de un cargador Metal propio no oficial, lo que implica riesgo de mantenimiento y compatibilidad con futuras versiones de MLX.
- La licencia Mistral 5 Ecosystem Open-Weight License (`license: other`) no es una licencia estándar de código abierto; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- La model card del base advierte de que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- El recuento de parámetros del repositorio no está verificado por el autor; los datos de tamaño provienen de la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/LICENSE.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
