# qwegnai/NemoChonk-Nano-95B-A7B-Preview-QWP_4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-QWP_4 es un empaquetado cuantizado en formato nativo QWP1 del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (aproximadamente 95.12B de parámetros totales, con arquitectura MoE y 7B de parámetros activos según se deduce del sufijo A7B). Lo publica qwegnai para su motor de inferencia Qwegn, como alternativa cuantizada de interés para usuarios de Apple Silicon.

El pack reformula la cuantización anterior: mantiene los expertos enrutados (99,25B de parámetros) en MXFP4_G32 sin pérdida y traslada los 4,21B de parámetros no-expertos y la cabeza de salida a contenedores Tile16 INT8-NAX (HQ8A8_G64 para capas sensibles y HQ4A8_G64 para densos y lm_head), logrando 53,35 GiB en disco y reduciendo la KL media frente a BF16 en un 52,9% en comparación con el pack anterior.

Es relevante porque muestra el avance de las cuantizaciones específicas para accelerators Metal/NAX de Apple Silicon y porque multiplica por más de dos la fidelidad frente a BF16 respecto a la cuantización previa, aunque con la restricción de ser exclusivo del motor Qwegn v0.57.0 o superior y no un checkpoint safetensors, GGUF o MLX convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con wide-residual, atención DSA (indexada), MTP (multi-token prediction) y componentes multimodales (image-text-to-text) |
| Parámetros totales | 95,12B según la model card (repo de 114,9 GB; pack cuantizado de 57.287.329.815 B ≈ 53,35 GiB) |
| Parámetros activos | 7B (según sufijo A7B del nombre; no se detalla oficialmente en la model card) |
| Longitud de contexto | No se indica máximo explícito; evaluado con NIAH a 17,3K tokens y KV cache q4 para 1M tokens (57,60 GiB) |
| Tipos de cuantización | Tile16 HQ4A8_G64 (4,5 bpw, 129 tensores), Tile16 HQ8A8_G64 (88 tensores sensibles) y MXFP4_G32 (expertos enrutados, 95,12% lossless) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como other) |
| Formato de pesos | QWP1 nativo para motor Qwegn v0.57.0+ (no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, que según los tags combina una arquitectura MoE con wide-residual, capas de atención DSA (Dual State Attention o similar, con indexer), MTP (multi-token prediction) para decodificación especulativa, expertos compartidos y densos, además de componentes multimodales de tipo image-text-to-text. Cuenta con 217 tensores no-expertos cuantizados que suman 4,211B de parámetros, repartidos entre `mtp` (77,1M), `smqa` (226,5M), `routed_latent` (132,1M), `gdp` (1.962,9M), `shared_expert` (704,6M), `dense_ffn` (302,0M) y `lm_head` (805,3M).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal del pack es la cuantización Tile16 INT8-NAX rotada: los tensores sensibles (`mtp`, `smqa`, `routed_latent`) se mantienen en HQ8A8_G64 con SQNR en torno a 45,6-45,8 dB y coseno 0,99999, mientras que los densos y la cabeza pasan a HQ4A8_G64 con SQNR ≈20,95-20,97 dB. Los expertos enrutados permanecen en MXFP4_G32 sin pérdida. El decodificador usa verificación W4A16_m2 y troceado de prefill adaptativo c8192 en memoria unificada; también incorpora decodificación especulativa vía MTP con profundidades d=0, d=1 y d=3.

## Capacidades

- Generación de texto y diálogo conversacional multi-turno con streaming.
- Razonamiento y modelos de lenguaje generales, con evaluaciones de capability al 97,3% en suite propia.
- Generación de código: evaluada con 78/100 en Code-100 (44/50 HumanEval, 34/50 MBPP).
- Razonamiento agéntico de múltiples pasos: 74/88 en bench agentic propio.
- Soporte de tool calling y función calling, con API de compatibilidad OpenAI, Anthropic y Ollama (272/272 en suite de conformidad).
- Multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Capacidad de contexto largo: PASS en NIAH a 17,3K tokens, con KV cache q4 dimensionable hasta 1M tokens.
- Decodificación especulativa MTP (hasta 3 tokens de borrador).
- Multi-proveedor de servidor HTTP (OpenAI/Anthropic/Ollama compatible) con cache de prefijo (aceleración 339,5×).

## Casos de uso

- Asistente conversacional local en Apple Silicon: el pack carga en Mac con memoria unificada grande (medido en M5 Max 128 GB) y sirve HTTP compatible OpenAI/Anthropic/Ollama con 113,3 tok/s en decode d=3 y 111,9 tok/s con 16,5K de contexto, lo que permite desplegar un asistente de uso personal sin salida a la nube.
- Generación de código en pipelines de CI/CD o IDE: el modelo obtiene 44/50 en HumanEval y 34/50 en MBPP, y su soporte de tool calling permite integrarlo como asistente de revisión, completado o corrección de código en flujos automatizados.
- Agentes autónomos multi-paso: con MTP-3 y suite agentic al 84,1%, es adecuado para agentes que iteran sobre herramientas, planifican y ejecutan acciones mediante function calling en entornos locales.
- Análisis de documentos largos con imágenes: al ser multimodal y soportar contexto largo con KV cache q4 escalable, permite resumir informes extensos, extraer información de facturas o analizar capturas junto a texto en una sola pasada.
- Atención al cliente con contexto largo: la ventana extensa y la cache de prefijo (339,5× de aceleración, 5,1 s a 15 ms) permiten mantener conversaciones multiturno con historial y base de conocimiento precalentadas.
- Investigación sobre cuantización y eficiencia: el pack y sus métricas (KL frente a BF16, SQNR, fidelidad) sirven como referencia reproducible para estudiar cuantización de MoE en Apple Metal a 4,5 bpw sin pérdida en expertos.
- Evaluación de motores de inferencia alternativos: al requerir Qwegn v0.57.0+, es un vehículo para benchmarkear Metal/NAX frente a MLX, llama.cpp o vLLM en SoC Apple.

## Benchmarks y rendimiento

Métricas reportadas por el autor en Apple M5 Max (40-core Apple10 NAX GPU, 128 GB):

| Métrica | Valor |
|---|---|
| KL media frente a BF16 dense (24 prompts) | 0,0594 nats (mediana 0,0040, máx 0,5074) |
| Top-1 / Top-5 agreement | 95,83% / 82,50% |
| Fidelidad global | 93,9% (100% determinismo greedy, 31/31 logprob consistency) |
| Code-100 | 78/100 (44/50 HumanEval, 34/50 MBPP) |
| Capability suite | 97,3% |
| Agentic | 74/88 (84,1%) |
| Conformidad API | 272/272 (100%) |
| NIAH | PASS a 17,3K tokens |
| Prefill 4K q4 | 2.682,9 tok/s |
| Prefill 16K q4 (auto-c8192) | 2.670,2 tok/s |
| Decode d=0 (code) | 85,06 tok/s |
| Decode d=1 (code) | 104,85 tok/s |
| Decode d=3 (code) | 105,55 tok/s |
| Decode d=3 (reason) | 87,62 tok/s |
| HTTP 4,1K / 16,5K (d=3, q4 KV) | 113,3 / 111,9 tok/s |
| Aceleración de cache de prefijo | 339,5× (5,1 s → 15 ms) |

Estos benchmarks son internos del motor Qwegn (suite propia, Code-100, capability, agentic) y no comparables con MMLU, GSM8K u otros estándar aquí porque no se han publicado en la model card.

## Requisitos de hardware

- Repo de 114,9 GB; el pack QWP1 ocupa 57.287.329.815 B (53,35 GiB) en disco.
- Medido en Apple M5 Max (Mac17,6) con 128 GB de memoria unificada, GPU Apple10 NAX de 40 núcleos y macOS 26.2+.
- KV cache q4 a 1M de contexto: 57,60 GiB adicionales de memoria.
- No se proporcionan requisitos para GPUs NVIDIA o AMD; no hay estimación de VRAM en ese escenario.
- No es compatible con safetensors, GGUF, MLX ni con vLLM, llama.cpp, Ollama o TGI; requiere Qwegn v0.57.0+ exclusivamente.
- Despliegue mediante `qwg pull` y `qwg serve` (servidor compatible OpenAI/Anthropic/Ollama) con opciones `--context-tokens` y decodificación MTP (d=3).
- Throughput típico: ~2.670 tok/s en prefill y ~85-113 tok/s en decode según profundidad MTP y transporte (CLI o HTTP).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-QWP_4 (este) | ~95,12B totales (7B activos) | Largo (PASS NIAH 17,3K; KV hasta 1M) | mistral-5-ecosystem-open-weight-license | QWP1 exclusivo para Qwegn v0.57.0+ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~95,12B totales (7B activos) | No detallado en la ficha | Mistral 5 ecosystem | Pesos originales del modelo base |
| Pack anterior HQ4_G32 / HQ8_G32 (referido en la model card) | Misma base | Igual | Misma | Qwegn anterior; KL 0,1260 nats (2,12× peor que este pack) |

No se dispone en la información proporcionada de comparativas con modelos de terceros (por ejemplo, otros MoE abiertos multilingües o multimodales de rango 90-100B). Los únicos puntos de comparación son el modelo base sin cuantizar y la versión cuantizada anterior del propio autor.

## Limitaciones y advertencias

- Restricción de licencia: la licencia mistral-5-ecosystem-open-weight-license (etiquetada como other) no se detalla en la ficha; conviene revisar `LICENSE.md` antes de cualquier uso comercial.
- Exclusividad de motor: el formato QWP1 solo se carga en Qwegn v0.57.0 o superior; no es portable a vLLM, llama.cpp, Ollama, MLX ni TGI.
- Requisitos de memoria elevados: el pack en disco son 53,35 GiB y la KV cache q4 de 1M tokens añade 57,60 GiB; el entorno medido precisa 128 GB de memoria unificada.
- Idiomas no declarados: no se publica la lista de idiomas soportados, por lo que no debe asumirse cobertura multilingüe.
- Riesgo de alucinación: aunque la KL frente a BF16 es baja (0,0594 nats), la cuantización introduce SQNR en torno a 20,95 dB en densos y lm_head; los expertos enrutados son lossless, pero el desplazamiento residual frente a BF16 puede afectar tareas de precisión.
- Evaluaciones internas: los benchmarks (Code-100, capability, agentic) son propios del autor y no publicaciones estándar como MMLU o GSM8K; no permiten comparación directa con otros modelos.
- Sesgos conocidos: no se han publicado análisis de sesgo ni filtros de seguridad específicos en la model card.
- Base en preview: el modelo base es una versión Preview; pueden cambiar la calidad y los resultados en versión estable.
- Advertencia sobre la licencia y la relación con el modelo base: la license_name y el enlace a `LICENSE.md` proceden de la model card y el uso de la cuantización hereda los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/NemoChonk-Nano-95B-A7B-Preview-QWP_4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Imagen de benchmark (referida en la model card): `media/nemochonk_nano_95b_qwp4_bench.png` dentro del repo de Hugging Face
- Licencia: `LICENSE.md` dentro del repo de Hugging Face
