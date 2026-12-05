# OmniDimen/OmniDimen-e-6bit-MLX

## Resumen

OmniDimen-e-6bit-MLX es una conversión a MLX, cuantizada a 6 bits, del modelo OmniDimen-e, un modelo multimodal (imagen-texto a texto) ajustado por el equipo OmniDimen a partir de Qwen3.8-27B. La cuantización ha sido realizada por Omnitopia sin ajuste fino adicional, y el modelo está orientado a su ejecución en hardware Apple Silicon mediante el framework MLX.

El modelo se centra en capacidades conversacionales y de comprensión visual, incluyendo OCR sobre imágenes, y hereda la arquitectura `qwen3_5` del modelo base. Con unos 27.356 millones de parámetros y un tamaño en disco de 22,78 GB repartidos en 5 shards de safetensors, está dirigido a usuarios de Mac que desean ejecutar un modelo multimodal de tamaño medio de forma local.

Su relevancia actual radica en la escasez de modelos multimodales cuantizados optimizados para MLX: esta variante permite probar las capacidades de OmniDimen-e (generación de texto en chino, OCR de una imagen) en equipos Apple sin necesidad de GPUs de NVIDIA. La propia model card advierte, no obstante, que las verificaciones locales no establecen paridad con el modelo en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (multimodal, vision tower + modelo de lenguaje) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine RTN (grupo de 64 pesos) en el modelo de lenguaje; vision tower y proyeccion en BF16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT (se incluye la licencia Apache 2.0 de Qwen como LICENSE-Qwen) |
| Formato de pesos | safetensors (5 shards, 22,78 GB en disco) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX de OmniDimen-e, un ajuste de Qwen3.8-27B con foco en emociones ("emotion-focused"). La arquitectura es de tipo `qwen3_5` multimodal, con una torre de visión y su proyección cuyos pesos provienen de Qwen/Qwen3.8-27B (los ficheros sidecar de imagen y vídeo se toman del repositorio original de Qwen). El modelo de lenguaje se ha cuantizado con el método RTN (round-to-nearest) afín a 6 bits con grupos de 64 pesos, siguiendo la ruta de cuantización de MLX-VLM (`--quantize --quant-method rtn --q-bits 6 --q-group-size 64 --q-mode affine`).

Sobre el entrenamiento del modelo base OmniDimen-e, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. Tampoco se especifica la longitud de contexto ni si existen pesos MTP (multi-token prediction): la model card indica explícitamente que este checkpoint no contiene pesos MTP draft. La cuantización se realizó sin ningún ajuste fino adicional posterior (post-training quantization).

## Capacidades

- Generación de texto conversacional, verificada localmente en chino (smoke test de generación de texto en chino).
- Comprensión de imagen y texto (pipeline image-text-to-text), con soporte de entrada de imagen mediante MLX-VLM.
- OCR sobre una única imagen, probado localmente (lectura de texto contenido en una imagen).
- Hereda las capacidades del modelo base Qwen3.8-27B ajustado por OmniDimen, aunque el detalle de esas capacidades no está disponible en la información proporcionada.
- Los ficheros sidecar de vídeo sugieren soporte de entrada de vídeo heredado del modelo base, pero la inferencia con vídeo no formó parte de las verificaciones locales.
- No hay información disponible sobre tool calling, agentes ni capacidades de razonamiento extendido para esta variante.

## Casos de uso

- OCR local en Mac: dado un documento escaneado o una captura con texto, se puede pedir al modelo que lea el texto de la imagen mediante `mlx_vlm.generate --image`, sin enviar datos a la nube; adecuado para flujos de privacidad estricta.
- Chat multimodal en Apple Silicon: ejecutar conversaciones con entrada de imagen en un MacBook con chip M-series usando MLX-VLM o el cliente oMLX chat, aprovechando que la cuantización a 6 bits reduce la memoria necesaria.
- Descripción y análisis de imágenes en chino o inglés: el modelo soporta ambos idiomas, útil para generar pies de foto, etiquetado de imágenes o respuestas sobre contenido visual en chino.
- Prototipado de aplicaciones multimodales en local: integración con la librería `mlx-vlm` (versión 0.8.2 verificada) para construir demos de visión y lenguaje sin infraestructura de GPU en la nube.
- Evaluación de OmniDimen-e antes de desplegar la versión completa: al ser una conversión directa sin ajuste adicional, sirve como banco de pruebas de bajo coste para estimar si el modelo base encaja en un proyecto.
- Experimentación con modelos ajustados con foco emocional: investigadores interesados en el ajuste "emotion-focused" de OmniDimen pueden ejecutar el modelo en hardware de consumo Apple para pruebas cualitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card señala que el contexto largo y el tool calling de extremo a extremo no han sido evaluados para esta variante, y que las verificaciones locales no establecen paridad con el modelo en precisión completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 22,78 GB en disco; al añadir la memoria para el contexto y las activaciones, se recomienda un equipo con al menos 32 GB de memoria unificada (el consumo crece con la longitud de contexto y con entradas de imagen, según la model card).
- Hardware verificado: Apple M1 Max con MLX 0.32.5 y MLX-VLM 0.8.2. No hay datos para GPUs NVIDIA; este formato MLX está pensado para Apple Silicon.
- Cabe en equipos Apple de gama alta con memoria unificada suficiente (32 GB o más); no es adecuado para GPUs de consumo NVIDIA en este formato (para ello existirían conversiones GGUF, no disponibles en este repo).
- Despliegue: MLX-VLM (línea de comandos `python -m mlx_vlm.generate`) y oMLX chat (probado por el autor). No hay información sobre vLLM, TGI, llama.cpp u Ollama para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Multimodal |
|---|---|---|---|---|---|
| OmniDimen-e-6bit-MLX | 27.356 millones | 6-bit RTN (LLM), BF16 (vision) | safetensors MLX | MIT | Si (imagen-texto) |
| Qwen3.8-27B (base) | no disponible | BF16 (original) | safetensors | Apache 2.0 | Si (imagen y video) |
| OmniDimen-e (precisión completa) | no disponible | no disponible | safetensors | MIT | Si |

No hay datos de rendimiento comparables publicados para ninguna de las variantes, por lo que la comparación se limita a parámetros, formato y licencia. Otras alternativas multimodales cuantizadas para MLX de tamaño similar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits se realizó sin ajuste fino posterior; las verificaciones locales (generación de texto en chino y OCR de una imagen única) no establecen paridad con el modelo en precisión completa.
- El contexto largo y el tool calling de extremo a extremo no han sido evaluados para esta variante.
- La inferencia con vídeo no ha sido probada, aunque se incluyen los ficheros sidecar de vídeo del modelo base.
- Idiomas limitados según la model card: chino e inglés; no hay información sobre soporte de otros idiomas, incluido el castellano.
- Sin datos de benchmarks ni de sesgos o tasas de alucinación; no se puede evaluar la fiabilidad del modelo para producción a partir de la información disponible.
- La licencia del checkpoint es MIT, pero el modelo base Qwen está bajo Apache 2.0, cuya licencia se incluye como `LICENSE-Qwen`; conviene revisar ambas para uso comercial.
- El consumo de memoria crece con la longitud de contexto y con las entradas de imagen, lo que puede limitar su uso en equipos con 24-32 GB de memoria unificada.
- Repositorio recién publicado (0 descargas y 0 likes en el momento de la ficha), sin historial de adopción ni reportes de la comunidad.

## Enlaces

- Modelo cuantizado: https://huggingface.co/OmniDimen/OmniDimen-e-6bit-MLX
- Modelo base OmniDimen-e: https://huggingface.co/OmniDimen/OmniDimen-e
- Commit de origen referenciado: https://huggingface.co/OmniDimen/OmniDimen-e/tree/3f0a4d7ac7279723e89ecfab20bf2225f1f11579
- Modelo base Qwen3.8-27B (pesos de visión): https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
