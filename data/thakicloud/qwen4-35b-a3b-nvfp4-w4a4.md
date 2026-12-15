# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4

## Resumen

Qwen4-35B-A3B-NVFP4-W4A4 es una cuantización NVFP4 (4 bits en pesos y activaciones) del modelo Qwen/Qwen4-35B-A3B, publicada por ThakiCloud como vista previa de investigación (v0.1). Se trata de una reproducción de métodos existentes mediante el recetario NVFP4 de `llmcompressor`, no de un algoritmo nuevo: únicamente los pesos de los expertos enrutados (routed experts) se cuantizan a FP4 E2M1 con escalas FP8 por grupo de 16, mientras que atención, expertos compartidos, router, embeddings, `lm_head`, la tabla PLE, la cabeza MTP y la torre de visión permanecen en BF16.

El modelo base es un Mixture-of-Experts (MoE) multimodal de Qwen con 35B parámetros totales y 3B activos, orientado a generación de texto e image-text-to-text. La cuantización reduce la memoria de pesos en GPU de 66,29 GiB (BF16) a 23,21 GiB medidos al cargar, con una caída de precisión de solo 0,73 puntos porcentuales en un conjunto de desarrollo interno de 965 ítems (84,56 % BF16 frente a 83,83 % W4A4).

Es relevante porque demuestra una ruta nativa FP4 de tensor cores (kernel `TrtLlmNvFp4ExpertsMonolithic`) en vLLM con decodificación especulativa MTP integrada, alcanzando hasta 7.303 tokens/s a concurrencia 64 en una B200. No obstante, el autor advierte explícitamente de que no hay evaluación independiente a gran escala ni prueba estadística de no inferioridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer multimodal; 40 capas MoE × 256 expertos enrutados |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible en la model card; en el ejemplo de despliegue se usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (pesos FP4 E2M1, grupo 16, escala FP8; activaciones de entrada 4 bits con `input_scale` calibrada); resto en BF16 |
| Idiomas soportados | en, ko, ja, zh, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, esquema `nvfp4-pack-quantized`) |
| Tamaño del repo | 67,4 GB (la tabla PLE en BF16 ocupa ~41 GB) |
| Memoria de pesos en GPU (medida al cargar) | 23,21 GiB (BF16: 66,29 GiB) |
| Tensores cuantizados | 30.720 lineales (40 capas × 256 expertos × gate/up/down) |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas de mezcla de expertos, 256 expertos enrutados por capa, expertos compartidos, router, tabla de embeddings N-gram (PLE), cabeza MTP para decodificación especulativa y torre de visión. En esta cuantización solo los pesos y activaciones de los expertos enrutados pasan a NVFP4; el resto de componentes se mantiene en BF16 para preservar calidad, incluida la tabla PLE que domina el tamaño del checkpoint.

La cuantización se realizó con el preset NVFP4 de `QuantizationModifier` de `llmcompressor`, con escalas de entrada estáticas calibradas sobre 489 muestras: texto público (FineWeb-2, FineWeb-Edu, FineMath, Dolly-15k, GSM8K) más muestras generadas por un Qwen3.8-27B interno a partir de semillas de Dolly y GSM8K. No se usaron datos restringidos (AI-Hub ni similares) y los datos de calibración no se redistribuyen. La variante W4A16 no requiere calibración. La innovación técnica destacable es la ruta nativa FP4 en tensor cores para los expertos MoE, combinada con la cabeza MTP en BF16 que permite decodificación especulativa sin pesos adicionales.

## Capacidades

- Generación de texto y razonamiento multi-turno (pipeline `text-generation`).
- Procesamiento multimodal image-text-to-text mediante la torre de visión en BF16.
- Soporte de tool calling y function calling nativo en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4`).
- Decodificación especulativa MTP integrada en el checkpoint (1 token recomendado; 3 tokens también carga).
- Capacidades multilingües en inglés, coreano, japonés, chino y árabe.
- Compatible con endpoints (tag `endpoints_compatible`).
- Uso de agentes y razonamiento multi-paso mediante tool calling y contexto largo (hasta 16.384 tokens en la configuración verificada).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias) gracias al soporte nativo de function calling en vLLM y a la ventana de contexto configurable hasta 16.384 tokens.
- Generación de código en producción: puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, aprovechando el parser de razonamiento y el tool calling para invocar herramientas de test y lint.
- Despliegue de agentes autónomos sobre GPU única: con 23,21 GiB de pesos en GPU cabe en una B200 o H100 y permite servir agentes con razonamiento multi-paso y decodificación especulativa MTP para reducir latencia.
- Procesamiento de documentos con imágenes: al ser image-text-to-text con torre de visión en BF16, sirve para extracción de información de capturas, formularios o diagramas combinada con generación de texto estructurado.
- Servicio multilingüe para mercados asiáticos y árabe: cubre inglés, coreano, japonés, chino y árabe, útil para plataformas de soporte o moderación en esas regiones.
- Evaluación e investigación de cuantización FP4: el checkpoint sirve como referencia reproducible para estudiar el impacto de NVFP4 W4A4 en modelos MoE, con métricas de throughput y precisión publicadas por el autor.
- Inferencia de alto throughput en producción: con hasta 7.303 tokens/s a concurrencia 64 en B200 (W4A4 + MTP1), es adecuado para cargas de generación masiva donde el coste por token es crítico.

## Benchmarks y rendimiento

Precisión en conjunto de desarrollo interno del autor (965 ítems, orientado a knowledge-choice y tool-call, multilingüe; no es un benchmark público):

| Configuración | Precisión | Δ vs BF16 | Nota |
|---|---|---|---|
| BF16 | 84,56 % | — | Referencia |
| W4A4 | 83,83 % | -0,73 pp | IC 95 % [-2,31, +0,92] pp; potencia insuficiente, no inferioridad no establecida |

Throughput en una NVIDIA B200 (driver 580.65.06), prompts DEV, prefix caching desactivado, mediana de 3 ejecuciones (dispersión ≤ 3 %), en tokens de salida por segundo:

| Configuración | c=1 | c=8 | c=64 |
|---|---|---|---|
| BF16 | 352 | 1.507 | 4.162 |
| W4A4 | 354 | 1.796 | 5.274 |
| BF16 + MTP1 | 471 | 1.972 | 5.552 |
| W4A4 + MTP1 | 481 | 2.408 | 7.303 |

Advertencias de medición del autor: las ramas BF16 y W4A4 se ejecutaron seguidas en el mismo pod, pero MTP-off y MTP-on fueron trabajos separados (mismo modelo de GPU, nodo físico no registrado); las ratios observadas no son un experimento emparejado estricto. La preservación de calidad con MTP solo se comprobó a concurrencia ≤ 13. No se midió calidad con caché KV en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,21 GiB de pesos en GPU medidos al cargar (frente a 66,29 GiB en BF16). La tabla PLE en BF16 (~41 GB del checkpoint) no reside en GPU en la configuración del autor; el uso de memoria host no se midió.
- GPU recomendadas: NVIDIA B200 (única GPU donde se verificó y midió). Requiere soporte de tensor cores FP4 nativos para la ruta NVFP4.
- Cabe en GPU consumer: no disponible; no se ha verificado en RTX 4090 ni similares, y la ruta NVFP4 depende de hardware con soporte FP4.
- Opciones de despliegue: vLLM OpenAI, verificado solo con la imagen `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286` (reporta `0.1.dev26393+gf247de72b`). No se probaron otras builds; si la build carece de soporte Qwen4 NVFP4 MoE puede fallar al cargar. Flags verificados: `--trust-remote-code --tensor-parallel-size 1 --max-model-len 16384 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --reasoning-parser qwen4 --enable-auto-tool-choice --tool-call-parser qwen4`.
- Decodificación especulativa: `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'` (1 token recomendado; 3 tokens carga pero reduce la capacidad de KV).
- Latencia y throughput: ver tabla de benchmarks (hasta 7.303 tokens/s a c=64 con W4A4 + MTP1 en B200).
- Capacidad de KV cache: 4,62 M tokens en BF16 con 1 token MTP frente a 3,67 M tokens (según la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (dev interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4 | 35B totales / 3B activos | 16.384 (config verificada) | 83,83 % W4A4; 84,56 % BF16 | Apache-2.0 | Hugging Face, vLLM (build específica) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 84,56 % (referencia del autor) | Apache-2.0 | Hugging Face |
| Variantes FP8/NVFP4-PLE de terceros | 35B totales / 3B activos | no disponible | no disponible | no disponible | mencionadas por el autor como existentes, sin datos |

No se dispone de datos de benchmarks públicos ni de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación: sin evaluación independiente a gran escala y sin prueba estadística de no inferioridad; no debe describirse como sin pérdida (lossless).
- La caída de precisión de 0,73 pp tiene un intervalo de confianza del 95 % de [-2,31, +0,92] pp, lo que indica potencia insuficiente para establecer no inferioridad.
- El truncado a 8.192 tokens afectó la comparación (47 ítems truncados en BF16, 51 en W4A4); las diferencias por idioma están dentro del ruido de muestra pequeña.
- Rendimiento medido en una única B200 con salidas cortas; el comportamiento en contexto largo y con presión de KV no está probado.
- MTP reduce la capacidad de KV cache (de 4,62 a 3,67 M tokens con 1 token MTP) y su preservación de calidad solo se comprobó a concurrencia ≤ 13.
- La tabla PLE se mantiene en BF16, por lo que el checkpoint (67,4 GB) es mayor que variantes con PLE en FP8/NVFP4 publicadas por otros.
- Verificado con una sola build de vLLM; otras builds pueden fallar al cargar si no soportan Qwen4 NVFP4 MoE.
- Calidad por idioma no validada por separado más allá del desglose del conjunto de desarrollo.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni tasas de alucinación en la información disponible; aplican los del modelo base Qwen4-35B-A3B.
- Uso comercial: la licencia Apache-2.0 del modelo base lo permite, pero el autor no ofrece garantía alguna y recomienda evaluar en la carga de trabajo propia antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4/blob/main/MODEL_CARD.ko.md
- Imagen de vLLM verificada: `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`
