# prolix-oc/d3-nano-W8A8-INT8

## Resumen

d3-nano-W8A8-INT8 es una cuantización comunitaria en INT8 (pesos y activaciones, W8A8) del modelo vllm-sr/d3-nano, publicado por el usuario prolix-oc. El modelo base pertenece a la familia Decision 3.0 del vLLM Semantic Router Team y está diseñado como un "decision model" de tipo system-one: no genera texto libre, sino que responde preguntas estructuradas de tipo Choice, Yes/No y Score sobre un estado de entrada en texto o JSON, con soporte opcional de imágenes y vídeo. Las preguntas de tipo Choice admiten hasta 255 opciones.

El backbone tiene 2.213.241.664 parámetros (aproximadamente 2,21B) y una ventana de contexto de hasta 32.000 tokens según la configuración de servicio recomendada. La cuantización reduce los shards del backbone a 2,85 GiB en formato compressed-tensors `int-quantized`, manteniendo en precisión original la torre de visión, los embeddings, las puertas a/b de Gated DeltaNet y la cabeza de lectura de decisión (decision readout), que es idéntica byte a byte a la del modelo base.

Su relevancia radica en que permite desplegar un modelo de decisión multimodal en GPU de consumo (probado en una RTX 3090 con vLLM 0.35.0 y el kernel CUTLASS INT8) con latencias de decenas de milisegundos, lo que lo hace útil como enrutador semántico o clasificador zero-shot dentro de pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas Gated DeltaNet y cabeza de lectura de decisión (decision model, system-one); backbone derivado de Qwen (tag `qwen3_5`) |
| Parametros totales | 2.213.241.664 (aproximadamente 2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.000 tokens (configuración de servicio recomendada: `--max-model-len 32000`) |
| Tipos de cuantizacion | W8A8 INT8: pesos simétricos per-channel INT8 en 150 proyecciones del decodificador de texto (1,37B parámetros); activaciones cuantizadas dinámicamente a INT8 por token en inferencia; formato compressed-tensors `int-quantized` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors `int-quantized`), con configuración en `config.json`; shards del backbone: 2,85 GiB; tamaño del repo: 3,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint BF16 de vllm-sr/d3-nano (commit `8198c9f763b046605b2f4827b4999971fa2c92c4`). La conversión aplicó cuantización round-to-nearest con pesos INT8 simétricos per-channel a 150 proyecciones del decodificador de texto, que suman 1,37B parámetros, y cuantiza las activaciones de entrada dinámicamente a INT8 por token en tiempo de inferencia. No se utilizó ningún dato de calibración ni fine-tuning posterior. La torre de visión, los embeddings, las puertas a/b de Gated DeltaNet y la cabeza de lectura de decisión conservan su precisión original; el decision readout es byte a byte idéntico al del modelo base.

La arquitectura del backbone combina capas transformer con capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente), lo que explica la presencia de puertas a/b que se mantienen en precisión original. El modelo no es un generador de texto: su salida es una respuesta estructurada a preguntas de decisión (Choice, Yes/No, Score) sobre un estado de entrada que puede ser texto, JSON o contenido multimodal (imágenes y vídeo). La configuración de tokenizer, processor y modelo orientada a vLLM se adaptó del checkpoint OpenTensorLab/d3-nano-W4A16-AutoRound (commit `454a3170`), mientras que los pesos W8A8 se calcularon directamente desde los pesos BF16 originales. Los hashes de origen y de los pesos publicados están documentados en `int8_build.json` y `SHA256SUMS`.

## Capacidades

- Clasificación zero-shot mediante preguntas estructuradas de tipo Choice con hasta 255 opciones por pregunta.
- Preguntas de tipo Yes/No y Score sobre el mismo estado de entrada.
- Procesamiento de estado de entrada en texto plano o JSON.
- Soporte multimodal: acepta imágenes y vídeo como parte del estado de entrada.
- Respuesta a múltiples preguntas en una misma petición (por ejemplo, una petición mixta con Choice, Yes/No y Score sobre un JSON).
- Integración nativa con el runtime D3 de vLLM a través del endpoint `/v1/systemone`.
- Carga con `trust_remote_code=False` por defecto, sin código remoto personalizado.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.

## Casos de uso

- Enrutamiento semántico de peticiones en un gateway de inferencia: el modelo recibe el texto de la consulta del usuario y responde una pregunta Choice con las rutas o modelos disponibles como opciones (hasta 255), permitiendo decidir a qué modelo o herramienta derivar cada petición con latencias de decenas de milisegundos.
- Clasificación de tickets de soporte: sobre el texto o JSON del ticket, se lanzan preguntas Choice para categoría y prioridad y una pregunta Score para urgencia, todo en una sola petición al endpoint `/v1/systemone`.
- Moderación de contenido multimodal: con imágenes o vídeo como estado de entrada, se formulan preguntas Yes/No y Score para detectar contenido no permitido o estimar un nivel de riesgo, aprovechando la torre de visión que se mantiene en precisión original.
- Control de calidad de catálogos de producto: dado un JSON con metadatos y una imagen del producto, se evalúan preguntas Choice (categoría, color, tipo) y Yes/No (coincidencia imagen-descripción) para validar fichas automáticamente.
- Extracción de decisiones en agentes: dentro de un bucle de agente, el modelo actúa como "system-one" que decide la siguiente acción entre un conjunto acotado de opciones (herramientas o estados), con el estado del agente serializado en JSON.
- Filtrado previo en pipelines RAG: antes de invocar un modelo generativo grande, se usa d3-nano para decidir si una consulta requiere recuperación, qué índice consultar (Choice) y si la respuesta recuperada es suficiente (Yes/No), reduciendo coste y latencia.
- Análisis de vídeo para eventos concretos: con un clip de vídeo como estado, se lanzan preguntas Yes/No o Score para detectar la presencia de eventos definidos, con latencias p95 de 25 ms medidas en una petición de imagen de 30 opciones en RTX 3090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo base para las puntuaciones de benchmark upstream.

Los únicos datos de rendimiento publicados son pruebas de humo de servicio en una RTX 3090 con vLLM 0.35.0 y el kernel CUTLASS INT8, con 20 peticiones secuenciales tras warm-up y una caché KV de 1,0 GiB:

| Medición | Resultado |
|---|---:|
| Petición de texto con 255 opciones, p95 | 132,9 ms |
| Petición de imagen con 30 opciones, p95 | 25,0 ms |
| Memoria GPU atribuida al proceso del motor vLLM | 5.186 MiB |

Las pruebas de `/v1/systemone` pasaron para peticiones de texto e imagen con 255 opciones, una petición de vídeo y una petición mixta Choice, Yes/No y Score sobre JSON. Una petición con 256 opciones devolvió HTTP 400. La ruta estilo OpenAI `/v1/decisions` devolvió HTTP 501 para este checkpoint en vLLM 0.35.0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GiB de memoria GPU atribuida al motor vLLM en la configuración de prueba (caché KV de 1,0 GiB, `--max-model-len 32000`, `--max-num-seqs 32`), con shards del backbone de 2,85 GiB y repo de 3,1 GB.
- GPU recomendadas: RTX 3090 (Ampere) es la GPU de referencia de las pruebas; el kernel CUTLASS INT8 requiere arquitectura Ampere o superior, por lo que se esperan compatibles A100, H100, RTX 4090 y L40S, aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: sí, en RTX 3090 con margen amplio; el requisito de INT8 CUTLASS descarta GPUs anteriores a Ampere (por ejemplo, RTX 2080 Ti) para este kernel.
- Opciones de despliegue: vLLM 0.35.0 con el runtime nativo D3 y el backend lineal CUTLASS (`--linear-backend cutlass`, `--dtype bfloat16`, `VLLM_STRICT_QUANT_SCHEME=1`). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p95 de 132,9 ms para una petición de texto con 255 opciones y 25,0 ms para una petición de imagen con 30 opciones en RTX 3090; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| prolix-oc/d3-nano-W8A8-INT8 | 2,21B | Hasta 32.000 tokens | W8A8 INT8 | Apache-2.0 | Este checkpoint; decision model multimodal |
| vllm-sr/d3-nano | 2,21B | No disponible | BF16 | Apache-2.0 | Modelo base; misma arquitectura y capacidades, mayor huella de memoria |
| OpenTensorLab/d3-nano-W4A16-AutoRound | 2,21B | No disponible | W4A16 AutoRound | No disponible | Cuantización alternativa de 4 bits; fuente de la configuración de tokenizer y processor |
| prolix-oc/d3-mini-W8A8-INT8 | No disponible | No disponible | W8A8 INT8 | No disponible | Checkpoint hermano de la misma familia, de mayor tamaño |

No se dispone de datos de benchmarks comparativos entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde preguntas estructuradas de Choice, Yes/No y Score. No es adecuado para tareas generativas, diálogo abierto ni razonamiento multi-paso expresado en lenguaje natural.
- Límite duro de 255 opciones por pregunta Choice: una petición con 256 opciones devuelve HTTP 400.
- La ruta `/v1/decisions` estilo OpenAI devuelve HTTP 501 para este checkpoint en vLLM 0.35.0; debe usarse `/v1/systemone`.
- La cuantización W8A8 se aplicó sin datos de calibración ni fine-tuning, por lo que puede introducir degradación en tareas sensibles a la precisión numérica; no se han publicado evaluaciones de calidad tras la cuantización.
- El kernel CUTLASS INT8 requiere GPU Ampere o superior; el despliegue en GPUs más antiguas no está documentado.
- La torre de visión, los embeddings, las puertas a/b de Gated DeltaNet y el decision readout permanecen en BF16, de modo que el ahorro de memoria es parcial respecto al modelo base.
- No se dispone de información sobre idiomas soportados; el comportamiento multilingüe no está verificado.
- No se han publicado análisis de sesgos ni tasas de alucinación específicas para este checkpoint.
- Licencia Apache-2.0 con LICENSE y NOTICE heredados de la release original del vLLM Semantic Router Team; se deben conservar en redistribuciones.
- Es un checkpoint comunitario con 0 descargas y 0 likes en el momento de la consulta; el soporte y mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/prolix-oc/d3-nano-W8A8-INT8
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Checkpoint fuente de configuración: https://huggingface.co/OpenTensorLab/d3-nano-W4A16-AutoRound
- Commit del modelo base usado en la cuantización: https://huggingface.co/vllm-sr/d3-nano/tree/8198c9f763b046605b2f4827b4999971fa2c92c4
- Commit de OpenTensorLab usado para tokenizer y processor: https://huggingface.co/OpenTensorLab/d3-nano-W4A16-AutoRound/tree/454a3170c617f19c0ebc7f0ba5cf1b49aecb6c33
- Documentación del runtime D3 en vLLM 0.35.0: https://docs.vllm.ai/en/v0.35.0/models/structured_decisions_models/
- Checkpoint hermano: https://huggingface.co/prolix-oc/d3-mini-W8A8-INT8
