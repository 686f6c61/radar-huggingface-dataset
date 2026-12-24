# rickybrent/NemoChonk-Flash-422B-A24B-Preview-HYPERFLARE-TP4-gb10

## Resumen

NemoChonk-Flash-422B-A24B-Preview HYPERFLARE es un paquete de runtime empaquetado por el usuario rickybrent para el modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revisión `418b84aa`), un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 422B parámetros totales y 24B activos. El paquete está preparado específicamente para Hyperflare 0.7.7 (Orbit) sobre un clúster de cuatro NVIDIA DGX Spark (GB10, `sm_121`) con paralelismo tensorial TP4 sobre un anillo RoCE ConnectX-7. No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue que incluye cuantizaciones y kernels optimizados para esa topología.

El modelo base combina capas Gated DeltaProduct (40), capas Sparse MQA con KV en FP8 block-128 y DSA de 8 cabezas con `topk=2048` (12), y capas MoE Shortcut Latent MXFP4 (36), con visión Pixtral y decodificación especulativa MTP adaptativa. La ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo. Es relevante ahora porque demuestra un despliegue funcional de un modelo de 422B parámetros en hardware de escritorio de gama alta (DGX Spark), con 66,09 GiB de memoria de dispositivo fija por rango y un pool de KV de 4,78 millones de tokens.

El repositorio tiene 304,7 GB y 0 descargas en el momento de la consulta. La licencia es `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas Gated DeltaProduct + 12 capas Sparse MQA con FP8 block-128 KV y DSA (8 cabezas, topk=2048) + 36 capas MoE Shortcut Latent MXFP4; visión Pixtral |
| Parametros totales | 422B (según nombre del modelo) |
| Parametros activos | 24B (según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (páginas lógicas de 64 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones GDP y draft head), FP8 block-128 (KV), BF12+CSR sin pérdida para `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | Paquete de runtime Hyperflare v2 (`gb10-tp4-202612200240`), 249 GiB en 229 archivos núcleo |

## Arquitectura y entrenamiento

La arquitectura combina varios mecanismos: capas Gated DeltaProduct (GDP) para modelado secuencial, capas de atención Sparse MQA con KV cuantizado en FP8 block-128 y un indexador DSA de 8 cabezas con `topk=2048`, y capas MoE de tipo Shortcut Latent con expertos enrutados cuantizados a MXFP4. El módulo de visión es Pixtral, particionado en TP4. El modelo incluye una cabeza MTP (multi-token prediction) para decodificación especulativa adaptativa con anchuras 1, 2, 4 y 8, y un `lm_head` en BF12 con CSR que el autor describe como sin pérdida y bit-exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El paquete fue construido con Hyperflare 0.7.7, FlashInfer con PRs cherry-picked, recetas de `local-inference-lab/hyperflare-recipes` y PyTorch 2.14.1+cu132 con Triton 3.8.0. Se mencionan optimizaciones de decodificación planar-FP8 agrupada, indexador DSA fusionado en prefill y autotune directo de QSA FP8-TC. El modo de razonamiento se controla con `reasoning_effort` (`none`, `minimal`, `medium`) y `enable_thinking`, usando etiquetas think en el formato de chat.

## Capacidades

- Generación de texto y razonamiento matemático (validado con `317*318-49` = 100757).
- Razonamiento con esfuerzo configurable (`none`, `minimal`, `medium`, `low`, `high`) y modo think-off.
- Visión image-text-to-text mediante Pixtral, con hasta 4 slots de imagen simultáneos.
- Contexto largo de hasta 1.048.576 tokens con páginas lógicas de 64 tokens.
- Decodificación especulativa MTP adaptativa (anchuras 1, 2, 4, 8; hasta 7 draft tokens).
- Tool calling y function calling con parsing `DELIMITED_ARGS_JSON` y forwarding nativo de `json_schema` vía Jinja.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de concurrencia de hasta 16 peticiones.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos gracias a su ventana de 1.048.576 tokens y hasta 16 peticiones concurrentes.
- Análisis de documentos largos con imágenes: combina visión Pixtral (4 slots de imagen) con contexto de 1M tokens para procesar informes, contratos o expedientes con figuras.
- Razonamiento matemático con control de coste: el modo `reasoning_effort` permite elegir entre respuestas rápidas (0,12–0,22 s en think-off) y razonamiento profundo (2,63 s con `high`).
- Agentes con tool calling: el soporte de `json_schema` nativo y parsing de argumentos delimitados facilita integrar el modelo en pipelines de agentes multi-paso.
- Generación de código asistida en entornos con hardware DGX Spark: el despliegue TP4 sobre 4 nodos ofrece 66,09 GiB por rango y un pool de KV de 4,78 millones de tokens.
- Procesamiento batch de contexto largo: el tamaño de chunk de prefill de 4.096 tokens y el pool de KV permiten servir cargas de trabajo de análisis masivo.
- Investigación en modelos MoE de gran escala: el paquete documenta kernels, cuantizaciones y configuraciones reproducibles para estudiar despliegues de 422B en hardware consumer de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica comprobaciones funcionales y métricas de despliegue:

| Prueba | Resultado | Latencia | Resumen |
|---|---|---|---|
| Razonamiento (`reasoning_effort="low"`, 317*318-49) | PASS | 1,81 s | 100757, 57,5 tok/s, 60/84 drafts aceptados |
| Razonamiento (`reasoning_effort="high"`, 317*318-49) | PASS | 2,63 s | 100757, 51,3 tok/s, 81/139 drafts aceptados |
| Think-off (`reasoning_effort="none"`) | PASS | 0,22 s | Tokyo, 0 caracteres de razonamiento |
| Think-off (`enable_thinking=false`) | PASS | 0,12 s | Tokyo, 0 caracteres de razonamiento |
| Arranque en frío (ranks 1–3 sin caché → HTTP 200) | PASS | 147 s | Reinicio con caché: 21 s |
| Memoria host residente | — | — | 116–117 GiB usados / 5–7 GiB disponibles de 123 GiB por nodo |

## Requisitos de hardware

- VRAM: 66,09 GiB fijos por rango en el despliegue de referencia (4 rangos TP4), con 196,9 MiB de host mapeado y 0 B de peer views.
- GPU recomendadas: 4× NVIDIA DGX Spark (GB10, `sm_121`) conectadas por anillo RoCEv2 dual-rail con ConnectX-7.
- No cabe en GPU consumer convencional: el paquete está diseñado para el clúster de 4 nodos GB10.
- Opciones de despliegue: Hyperflare 0.7.7 (Orbit) con `flare orbit run --roce-ring --roce-proxy --max-concurrency 16`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,3–57,5 tok/s en pruebas de razonamiento; 0,12–0,22 s en respuestas think-off; arranque en frío de 147 s y con caché de 21 s.
- Pool de KV en vivo: 4.782.080 tokens con `--mtp-draft-tokens 3`; 4.767.744 con 7; 4.813.888 con 0.
- Memoria del paquete exportado: 249 GiB (229 archivos núcleo, 233 con metadatos).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (`mistralai/...`) |
| Este paquete HYPERFLARE | 422B totales / 24B activos | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (`rickybrent/...`) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un paquete de runtime, no un modelo original: no reclama autoría del modelo, la cuantización, el runtime ni los kernels.
- Requiere Hyperflare >= 0.7.6 (validado con 0.7.7) y hardware específico GB10 en clúster TP4; no es portable a otras configuraciones sin reempaquetado.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; deben revisarse sus restricciones de uso comercial en el archivo `LICENSE.md` antes de producción.
- El `temperature` está fijado a 1.0 por contrato del modelo; no se recomienda modificarlo.
- Riesgo de alucinación y sesgos: no disponible (no se documentan evaluaciones de seguridad ni sesgos).
- Idiomas soportados: no disponible; no hay garantía documentada de cobertura multilingüe.
- El arranque en frío tarda 147 s y el consumo de memoria host es elevado (116–117 GiB de 123 GiB por nodo), con solo 5–7 GiB libres.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente (creado el 19 de diciembre de 2026) sin validación comunitaria.
- El paquete ocupa 304,7 GB en total; el espacio en disco y el ancho de banda de red deben planificarse.
- Las pruebas funcionales son limitadas (aritmética simple y una pregunta de conocimiento) y no sustituyen a una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/rickybrent/NemoChonk-Flash-422B-A24B-Preview-HYPERFLARE-TP4-gb10
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hyperflare inference: https://github.com/NVIDIA/hyperflare-inference
- Resultados de benchmarks del autor: carpeta `bench/` del repositorio
- Licencia: `LICENSE.md` en el repositorio
