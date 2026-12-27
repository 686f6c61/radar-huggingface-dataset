# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-3bit es una cuantización de 3 bits en formato MLX (oMLX, `omlx_deepseek_v41` v1) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por Xylolabs. El checkpoint empaqueta 112.073.615.154 parámetros de pesos en 48 shards que suman 381,1 GB de repositorio, con un tamaño efectivo declarado de 240,16 GiB sin las tablas Engram. El modelo base, desarrollado por DeepSeek AI, es la revisión 1214 de la familia V4.1-Flash, que según su model card rinde a nivel de modelos open source varias veces mayores, aunque por detrás de los principales modelos propietarios.

La relevancia de esta ficha es práctica: permite ejecutar en Apple Silicon (vía oMLX 0.8.9) un modelo de más de 110.000 millones de parámetros y pipeline `image-text-to-text` que en su formato original no cabría en memoria unificada de un Mac de gama alta. La cuantización aplica 3 bits afines (`group_size=64`) a los expertos enrutados del backbone, 4 bits afines (`group_size=32`) a las tablas Engram, y mantiene sin pérdida las proyecciones densas, los pesos MTP, el codificador de visión, los embeddings y la cabeza de salida. La licencia es MIT, tanto en los pesos upstream como en el empaquetado.

Los datos disponibles no incluyen la longitud de contexto, el número de parámetros activos, la lista de idiomas ni benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K); sí incluye una evaluación de fidelidad de la cuantización frente al checkpoint upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), tablas Engram y pesos MTP; codificador de visión para entrada de imagen (detalle por capa no disponible) |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines (`group_size=64`) en expertos enrutados; 4 bits afines (`group_size=32`) en tablas Engram; densas, MTP, visión, embeddings y head sin pérdida; formato MLX oMLX (`omlx_deepseek_v41` v1) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y código upstream; empaquetado: (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | safetensors en 48 shards, 381,1 GB, librería `mlx`, layout `omlx_deepseek_v41` v1 (no compatible directamente con `mlx-lm` ni `mlx-vlm`) |

Otros metadatos del Hub: pipeline `image-text-to-text`, 890 descargas, 0 likes, creado el 2026-12-14 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento

El modelo base es la iteración 1214 de DeepSeek-V4.1-Flash, una evolución de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La model card describe un backbone con expertos enrutados (sparse MoE) junto a capas denominadas Engram y pesos MTP (multi-token prediction, decodificación especulativa entrenada). El checkpoint de Xylolabs conserva sin cuantizar las proyecciones densas, los pesos MTP, el codificador de visión, los embeddings y la cabeza de salida, y solo comprime agresivamente los expertos enrutados y las tablas Engram, que son las partes con mayor huella de memoria.

El repo cuantizado sigue un layout propio (`omlx_deepseek_v41` v1) que difiere del stock `mlx-lm` (sin capas Engram) y de `mlx-vlm` (con otro esquema de hiperconexión), por lo que requiere oMLX. La model card advierte de habilitar MTP y reservar espacio en disco para todos los shards. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base usó RLHF o DPO. La evaluación publicada mide fidelidad de la cuantización frente al checkpoint upstream en WikiText-2, chat y texto reservado (8.176 tokens por split, 40 prompts greedy: 33 directos y 7 de razonamiento).

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (`image-text-to-text`): el pipeline declarado implica comprensión visual, aunque no se documentan tareas concretas de visión.
- Razonamiento: la evaluación de cuantización incluye 7 prompts de razonamiento, lo que confirma soporte de modo razonamiento en el modelo base.
- Decodificación especulativa con cabezas MTP cuando se habilita en oMLX.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling y function calling: no documentados en la información disponible.
- Soporte de agentes: la model card ofrece un flujo "Quickstart with agents" para que un agente de código instale y ejecute el modelo, pero no se documentan capacidades nativas de uso de herramientas.
- Modo "thinking" con etiquetas think: no disponible / no documentado en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: mediante oMLX (`omlx serve --model-dir models --port 8000`) el modelo expone una API compatible con `/v1/models`; es adecuado para prototipos de chat privado en Mac Studio con suficiente memoria unificada, sin enviar datos a la nube.
- Investigación de cuantización en MLX: el repo publica KL, agreement top-1 y perplejidad frente al upstream, junto a `BENCHMARKS.md` y `accuracy-by-size.csv`; sirve como referencia reproducible para estudiar el compromiso de la cuantización de 3 bits en modelos MoE con capas Engram.
- Análisis de imagen y texto: al tener pipeline `image-text-to-text` y codificador de visión sin cuantizar, puede usarse para describir o consultar imágenes desde un cliente local; conviene validar la calidad visual antes de producción porque no hay benchmarks de visión.
- Evaluación de agentes de código: el flujo de quickstart orientado a agentes permite que un agente instale oMLX 0.8.9, descargue los 48 shards con `hf download` y levante el servidor, útil para pruebas de integración LLM-herramienta.
- Tareas de razonamiento offline: los prompts de razonamiento de la evaluación greedy muestran que el modo razonamiento funciona a 3 bits; puede emplearse para análisis y síntesis de documentos enriquecidos con imágenes sin conexión.
- Prototipado de pipelines multimodales antes de invertir en GPU: al mantener densas, embeddings y visión sin pérdida, permite validar prompts, formato de conversación y flujos de imagen-texto con fidelidad media del 89,10% en agreement top-1 antes de migrar a GGUF, NVFP4 o el checkpoint original.

## Benchmarks y rendimiento

Única evaluación publicada: fidelidad frente al checkpoint upstream, medida en 2x NVIDIA H200 con la implementación de referencia de DeepSeek-V4.1 (PyTorch 2.15.0+cu132), 8.176 tokens por split y 40 prompts greedy.

| Split | KL vs upstream | Top-1 agreement | Perplexity | Upstream PPL |
|---|---|---|---|---|
| WikiText-2 | 0.127641 | 89.31% | 3.2752 | 3.1291 |
| Chat | 0.055957 | 90.77% | 6.4838 | 6.4227 |
| Held-out | 0.098099 | 87.22% | 8.3429 | 8.1447 |
| Media | 0.093899 | 89.10% | - | - |

Comprobación de respuestas greedy: 40/40 correctas.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card upstream menciona que DeepSeek-V4.1-Flash-1214 alcanza rendimiento a la par de modelos open source varias veces mayores, pero la tabla de benchmarks upstream aparece truncada en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo admite 381,1 GB en disco en 48 shards; el peso efectivo sin las tablas Engram es de 240,16 GiB, de modo que la carga completa en memoria necesita previsiblemente por encima de ~240 GiB, más tensores cuantizados y caché, sin cifra oficial disponible.
- Encaje en GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 con 24 GB, RTX 5090 con 32 GB). Incluso en una pareja de GPUs de 80 GB no entra el checkpoint completo por parámetros totales, ya que 112.000 millones a 3 bits son aproximadamente 42 GB solo en pesos cuantizados, pero el checkpoint empaquetado ocupa 381 GB y el layout oMLX está pensado para MLX, no para CUDA.
- Objetivo de ejecución: Apple Silicon con memoria unificada suficiente y oMLX 0.8.9; el README no especifica el mínimo de memoria unificada recomendado.
- Despliegue: oMLX (`omlx serve --model-dir models --port 8000`, API HTTP con `/v1/models`). No es directamente compatible con `mlx-lm`, `mlx-vlm`, vLLM, llama.cpp, Ollama ni TGI en este layout.
- Otras variantes del autor para otros backends: GGUF (llama.cpp), NVFP4 y MLX-4bit.
- Latencia y throughput: no disponibles; no se publican números de tokens por segundo ni de latencia con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-V4.1-Flash-1214-MLX-3bit | 112.073.615.154 | no disponible | KL medio 0.093899 vs upstream; 89.10% agreement top-1 | MIT | Hugging Face, 890 descargas |
| Xylolabs DeepSeek-V4.1-Flash-1214-MLX-4bit | no disponible en la información | no disponible | disponible en `accuracy-by-size.csv` (no incluido en la información) | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-GGUF | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (upstream) | no disponible (repo original) | no disponible | perplejidad WikiText-2 3.1291, chat 6.4227, held-out 8.1447 | MIT | Hugging Face |

Las cuatro variantes de Xylolabs son el mismo modelo base con distintos esquemas de cuantización y backend; la comparación con modelos de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce pérdida medible: la perplejidad sube de 3.1291 a 3.2752 en WikiText-2, de 6.4227 a 6.4838 en chat y de 8.1447 a 8.3429 en held-out, con un 10,90% de desacuerdo top-1 medio frente al upstream. Riesgo de errores en tareas de precisión (matemáticas, código exacto) no medido en la evaluación.
- El layout `omlx_deepseek_v41` v1 no es compatible con `mlx-lm` ni `mlx-vlm`; cargarlo con esas librerías falla o produce resultados incorrectos (faltan capas Engram o cambia el esquema de hiperconexión). Requiere oMLX 0.8.9 o superior.
- No hay documentación de sesgos, idiomas soportados, contexto máximo ni comportamiento de alucinación en la información disponible.
- La evaluación publicada se hizo en PyTorch sobre H200, no en MLX; no garantiza el mismo récord numérico en Apple Silicon.
- 381,1 GB de disco en 48 shards más espacio adicional para caché; conviene verificar el almacenamiento antes de descargar y habilitar MTP solo si se dispone de memoria suficiente.
- La licencia MIT permite uso comercial, pero el copyright de empaquetado corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.; debe revisarse `LICENSE` y `NOTICE` del repo.
- La model card del autor incluye un aviso de seguridad de modelos (texto truncado en la información recibida) sobre malos usos como generación de contenido dañino o desinformación.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guía de ejecución: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-mlx-3bit/
- oMLX 0.8.9: https://github.com/jundot/omlx/releases/tag/v0.8.9
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Repo de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- DeepSeek: https://www.deepseek.com/ y https://chat.deepseek.com/
- Perfil de Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Documentos de evaluación del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (adjuntos al repositorio del checkpoint)
