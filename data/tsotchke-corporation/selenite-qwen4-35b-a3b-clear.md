# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Clear es una versión comprimida sin pérdida del modelo Qwen/Qwen4-35B-A3B de Qwen, con arquitectura Mixture-of-Experts (35.000 millones de parámetros totales, 3.000 millones activos), 40 capas, 256 expertos enrutados por capa con top-k = 8, Per-Layer Embeddings y torre de visión. Lo desarrolla Tsotchke-Corporation como un paquete de pesos en formato propietario BCTX v2 que reduce el checkpoint BF16 original de 113,65 GB a 74,55 GB (factor 1,5245x, 10,4952 bits por peso) con verificación bit-exacta de los 1.466 tensores.

El problema que resuelve es de despliegue: el BF16 original (105,85 GiB) no cabe en una única GPU de 96 GB, mientras que esta versión ocupa 69,43 GiB y deja unos 26 GiB libres para caché KV y activaciones. No aplica cuantización ni poda: cada bit de peso se restaura idéntico al checkpoint original (KL = 0,0, 0 bit flips). La relevancia actual radica en que permite servir un modelo MoE multimodal de 35B con contexto declarado de 1M tokens en una sola GPU Blackwell, con decodificación nativa acelerada mediante el códec CUDA BI-GEMM de GeoRefine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), 40 capas, 256 expertos enrutados por capa, top_k = 8, Per-Layer Embeddings, torre de visión y cabezas MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (declarado en tags: 1m-context) |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdida en frames BCTX v2 (10,4952 bpw, bit-exacta respecto al BF16 original) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCTX v2 (formato propietario, no safetensors denso); requiere restauración a BF16 o decodificación con GeoRefine |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb) es un transformer Mixture-of-Experts con 35B parámetros totales y 3B activos, 40 capas, 256 expertos enrutados por capa con top-k = 8 expertos activos, Per-Layer Embeddings, torre de visión para entrada image-text-to-text y cabezas MTP (multi-token prediction). Selenite no reentrena ni modifica los pesos: aplica una compresión sin pérdida sobre los 1.466 tensores del checkpoint BF16 (expertos de lenguaje, Per-Layer Embeddings, torre de visión y cabezas MTP), alcanzando el 99,8 % del techo IID de Shannon medido para BF16 (1,5275x-1,5286x).

La innovación técnica destacable es el códec BI-GEMM de GeoRefine, que decodifica los frames BCTX v2 directamente en GPU con resultados bit-exactos. En una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con caché L2 vaciada (cold-HBM) y M = 1, el códec ejecuta lm_head (248.320 x 2.048) un 1,28x más rápido que cuBLAS BF16 (544,77 us frente a 695,45 us, 1.867,1 GB/s efectivos), el down_proj MoE fusionado de 9 slots (8 enrutados + 1 compartido) un 2,53x más rápido (28,63 us frente a 72,51 us) y el gate_up MoE fusionado un 2,25x más rápido (41,79 us frente a 93,91 us), con 0 bit flips en las 7 clases de matriz verificadas. El empaquetado y verificación roundtrip completos tardan 400,5 s (~264 MiB/s) en un host g4-standard-96.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (reasoning) y etiquetas think.
- Generación de código y razonamiento matemático.
- Capacidades agénticas y multi-paso (agentic).
- Entrada multimodal image-text-to-text mediante torre de visión.
- Contexto largo de hasta 1M tokens.
- Multilingüe con soporte principal de inglés y chino.
- Multi-token prediction (MTP) para decodificación especulativa.
- Compatible con endpoints de Hugging Face (endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens que permiten arrastrar historial completo, documentación de producto y políticas sin truncar; el modelo base está etiquetado como conversational y multilingüe (en/zh).
- Generación de código en producción: con 85 % pass@1 en HumanEval (N=40, ejecución real) y capacidades agentic, puede integrarse en pipelines de CI/CD para generación de parches, tests y revisión automatizada de código.
- Análisis de documentos largos y contratos: la ventana de 1M tokens permite procesar informes completos o expedientes sin chunking agresivo, manteniendo coherencia entre secciones.
- Asistentes de razonamiento matemático: con 95,31 % de exact match en GSM8K (N=64, greedy, 1024 tokens), es adecuado para tutoría y resolución de problemas paso a paso.
- Procesamiento multimodal de capturas y diagramas: la torre de visión permite extraer texto e interpretar imágenes en flujos de digitalización documental o soporte técnico con capturas de pantalla.
- Despliegue en una sola GPU de 96 GB: al ocupar 69,43 GiB, permite servir el modelo con vLLM o el runtime GeoRefine en una única RTX PRO 6000 Blackwell, con ~26 GiB para caché KV y activaciones, evitando infraestructura de dos GPU.
- Agentes autónomos con tool calling y planificación multi-paso: el etiquetado agentic y MTP facilitan bucles de razonamiento con llamadas a herramientas en entornos de automatización.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| AI2 ARC-Challenge | Accuracy | 95,5 | test, N=200 |
| MMLU | Accuracy | 77,0 | test, N=200 estratificado |
| GSM8K | Exact Match | 95,31 | test, N=64, greedy, 1024 tokens |
| HumanEval | pass@1 | 85,0 | test, N=40, ejecución real |

Rendimiento de decodificación nativa medido en NVIDIA RTX PRO 6000 Blackwell 96 GB (cold-HBM, M = 1, BI_TBE2_OPT=1):

| Operacion | Selenite BI-GEMM | cuBLAS BF16 | Aceleracion |
|---|---|---|---|
| lm_head (248.320 x 2.048) | 544,77 us (1.867,1 GB/s) | 695,45 us | 1,28x |
| MoE down_proj 9 slots | 28,63 us | 72,51 us | 2,53x |
| MoE gate_up 9 slots | 41,79 us | 93,91 us | 2,25x |

## Requisitos de hardware

- VRAM para inferencia: 69,43 GiB en BF16 comprimido (frente a 105,85 GiB del checkpoint original), con ~26 GiB libres en una GPU de 96 GB para caché KV y activaciones.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (medida y verificada); cualquier GPU con al menos 96 GB de VRAM para el paquete comprimido. El BF16 original requiere dos GPU de 96 GB o una de mayor capacidad.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en formato BF16; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: runtime GeoRefine (`georefine-context-fast-runtime`, `bi_gemm_sm120_context`) para decodificación directa de frames BCTX v2; los tags mencionan vLLM, MLX y llama.cpp, aunque la model card solo detalla el flujo de restauración a BF16 y el runtime GeoRefine. `transformers.from_pretrained` no puede leer los frames BCTX directamente.
- Almacenamiento: 74,55 GB para el paquete comprimido más 113,65 GB si se restaura el checkpoint BF16.
- Latencia y throughput: tiempos de kernel medidos en la tabla anterior; no se publica throughput end-to-end de generación en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Clear | 35B totales / 3B activos (MoE) | 1M | Apache 2.0 | Hugging Face (formato BCTX v2) | Compresión sin pérdida 1,5245x; requiere GeoRefine o restauración a BF16 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (MoE) | 1M (tags del derivado) | Apache 2.0 | Hugging Face (safetensors BF16) | 105,85 GiB; no cabe en una GPU de 96 GB |
| Alternativas MoE de ~30-40B con 3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks declarados tienen `verified: false` y muestras reducidas (N=200 en ARC y MMLU, N=64 en GSM8K, N=40 en HumanEval), por lo que su fiabilidad estadística es limitada.
- El formato BCTX v2 es propietario: `transformers.from_pretrained` no lo lee directamente; es necesario descargar el paquete, verificar el SHA-256 del manifiesto y restaurar el BF16 o usar el runtime GeoRefine.
- La restauración completa requiere 113,65 GB de disco adicionales al paquete de 74,55 GB.
- Los datos de aceleración (1,28x-2,53x) se midieron exclusivamente en una RTX PRO 6000 Blackwell con M = 1 y caché L2 vaciada; no hay garantía de trasladarlos a otras GPU o lotes mayores.
- No se documenta soporte de cuantizaciones (GGUF, AWQ, GPTQ) ni requisitos para GPU de consumo; el despliegue práctico exige 96 GB de VRAM.
- Idiomas declarados: inglés, chino y multilingüe; el rendimiento en castellano no está evaluado en la información disponible.
- Riesgo de alucinación y sesgos: no se publican evaluaciones de seguridad, sesgo ni tasas de alucinación; son los esperables en un modelo base sin datos específicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La model card no detalla datos de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibos de benchmark Blackwell citados en la model card: `qualification/qwen4_35b_a3b_clear_v3_blackwell_bench.json` (dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
