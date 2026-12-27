# oxil-engine/Qwen4-OXIL-Lite

## Resumen

Qwen4-OXIL-Lite es una cuantización de 9,24 GiB (9,92 GB) del modelo MoE Qwen/Qwen4-35B-A3B (113,7 GB en BF16, 60,2 GB en FP8), desarrollada por oxil-engine para su ejecución en Macs Apple Silicon de 16 a 24 GB mediante el runtime OXIL (versión 0.2.12 o superior) sobre Metal 3 Sequoia y Metal 4. El checkpoint reduce el peso en disco un 91 % respecto a BF16 y un 84 % respecto a FP8, y verifica cero swap bajo límites de memoria de 16 GB (m1-16g) y 24 GB (m4-pro-24g).

La relevancia del modelo reside en que permite ejecutar un MoE de 35B de parámetros totales y 3B activos en hardware de consumo Apple, con decodificación de 79,9 a 83,4 tok/s y 51,6 a 53,3 tok/s en contexto de 267,9K tokens, además de un 12/12 (100 %) en Multi-Needle Code NIAH de 64K a 512K tokens. Incluye un cabezal MTP (Multi-Token Prediction) podado con E=64 y técnicas de cuantización propietarias (FITQ 1.0, LDLQ por bloques de 16, PLE E8-256). Es una versión Preview v1; el autor anuncia una v2 (FITQ 2.0) en preparación sobre el mismo repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4 MoE) con QSA Sparse Indexers, GDN, shared experts y cabezal MTP; backbones de 40 capas (36× t2p5 + 4× dn=t3p5 en L36-L39) |
| Parámetros totales | Modelo base Qwen4-35B-A3B (35B nominales; dato de parámetros del checkpoint cuantizado no disponible) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 512K tokens verificados en NIAH; benchmark específico a 267,9K tokens |
| Tipos de cuantización | FITQ 1.0 (~2,53 bpw en capas MoE), 8-bit, LDLQ block-16, PLE E8-256, QSA Q8, shared_expert Q8, GDN Q4, embed/lm_head Q4, MTP en t2 |
| Idiomas soportados | Inglés, francés y chino (pruning dirigido); el resto de idiomas degradados por diseño |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards, 9,24 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 256 expertos enrutados y 35B parámetros totales / 3B activos. OXIL aplica pruning de expertos HOPE+REAP calibrado por el desarrollador, reduciendo de 256 a 136 expertos enrutados (y de 256 a 64 en el cabezal MTP), priorizando código, ingeniería de software, harnesses agénticos, matemáticas e inglés/francés/chino, y eliminando expertos de menor prioridad en otros idiomas. Sobre el modelo podado se aplica una recuperación mediante LoRA (r=32) destilada con Forward-KL desde el modelo sin podar (E=256, Top-32 logprobs), que posteriormente se fusiona en el tronco denominado fast trunk M1-M6, libre de capas Q6.

La cuantización emplea Metal 4 FITQ 1.0 con LDLQ de bloques de 16 y PLE E8-256, sin capas t2 en el backbone de 40 capas (36× t2p5 y 4× dn=t3p5 en L36-L39, con MTP E=64 en t2). Como cirugía post-cuantización en el espacio de pesos, con 0 bytes y 0 ms de sobrecoste, se optimizaron de forma diferenciable los 10 módulos QSA Sparse Indexers (L03 a L39), elevando el recall de agujas Top-128 en held-out del 56,4 % al 93,6 %, y se aplicó una proyección anti-bucle (alpha=0,45 en L26 y L35 shared_expert.down_proj) que reduce un 22 % los bucles de pensamiento en matemáticas difíciles sin regresión en código.

## Capacidades

- Generación de texto, código, razonamiento y matemáticas, con modo de razonamiento configurable (off, low, high).
- Tool calling y function calling en formato JSON, integrable con Claude Code (/v1/messages), OpenCode y Pi.
- Ejecución de harnesses agénticos y multi-paso mediante OXIL (oxil code, oxil launch claude, oxil vibe).
- Contexto largo real de hasta 512K tokens verificado en NIAH de código.
- Multilingüe en inglés, francés y chino.
- Decodificación especulativa integrada mediante cabezal MTP E=64 (MTP+DFlash).
- Capacidades de servidor local con API compatible con OpenAI/Anthropic (endpoint /v1/messages).

## Casos de uso

- Programación asistida en Mac de 16 GB: con 9,24 GiB en disco y ~7,0 GiB de residencia GPU más mmap PLE E8-256, el modelo es apto para desarrollo diario con HumanEval+ del 65,2 % en modo directo y cero truncaciones.
- Agentes de código en local: la integración con Claude Code y OpenCode permite sustituir servicios en la nube por inferencia privada sin conexión a internet.
- Análisis de bases de código largas: el contexto de 512K con 12/12 en NIAH a 64K, 128K, 256K y 512K permite revisión de repositorios completos en una sola pasada.
- Servidor de API compatible con OpenAI/Anthropic en red local: OXIL expone /v1/messages y permite conectar un IDE o harness externo con latencia TTFT de ~205-297 ms.
- Prototipado de pipelines RAG con documentos extensos: el contexto de 267,9K tokens a 51,6-53,3 tok/s permite lecturas largas sin degradación significativa de velocidad.
- Bots de soporte multilingüe EN/FR/ZH: el modelo mantiene fluidez en estos tres idiomas, suficientes para atención al cliente en mercados anglófonos, francófonos y chinos.
- Evaluación de técnicas de cuantización y pruning: el repo documenta FITQ 1.0, LDLQ y calibración de expertos, útil para investigación de compresión de MoE.

## Benchmarks y rendimiento

| Benchmark / perfil | Resultado | Notas |
|---|---|---|
| Metal 4 (por defecto, MTP+DFlash) | 79,9 tok/s decode | TTFT 212,9 ms, swap +0,0 MB |
| Metal 3 Sequoia (OXIL_NO_METAL4=1) | 83,4 tok/s decode, 656 tok/s prefill | TTFT 205,3 ms |
| Límite 16 GB (m1-16g, límite 10,9 GB) | 82,0 tok/s decode, 665 tok/s prefill | TTFT 297,3 ms en frío |
| Límite 24 GB (m4-pro-24g, límite 16,4 GB) | 80,9 tok/s decode, 663 tok/s prefill | Swap +0,0 MB |
| Contexto 267,9K (`oxil bench --long --context 256k`) | 51,6-53,3 tok/s decode, 632 tok/s prefill | TTFT 234,4 ms |
| Multi-Needle Code NIAH (64K→512K) | 12/12 (100 %) | 3 agujas de código por nivel |
| HumanEval+ (164, EvalPlus strict, off) | 65,2 % (107/164) | 0 truncaciones |
| HumanEval+ (164, strict, high, 4096 tok) | 64,0 % (105/164) | 78,4 % en no truncados; 18,3 % truncó en etiquetas think |
| MBPP+ (378, strict, high, 4096 tok) | 67,5 % (255/378) | 83,3 % en no truncados; 19,0 % truncó en etiquetas think |
| MATH-500 (primeros 100, high, 6144 tok) | 52,0 % (52/100) | 75,4 % en no truncados; 31,0 % en bucle/truncado |
| `oxil bench --eval` (4 puertas no-thinking) | 3/4 | Code Exec 5/5 PASS, Tool JSON PASS, Mini-NIAH 2/2 PASS, Finance Decimal FAIL (21,34 vs 22,50) |
| Claude Code /v1/messages y OpenCode/Pi JSON | PASS | Tool calling limpio y salida EN/FR/ZH |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~7,0 GiB de residencia GPU más mmap del PLE E8-256; el conjunto pesa 9,24 GiB en disco.
- GPU recomendadas: Apple Silicon M1 a M6 (Metal 3 Sequoia y Metal 4); probado en M1 16 GB, M1 Max 64 GB y M4 Pro 24 GB.
- No compatible con GPU NVIDIA/AMD en esta build: el checkpoint usa formato OXIL y runtime específico para Metal.
- Cabe en Macs consumer de 16 GB (m1-16g) y 24 GB (m4-pro-24g) con swap +0,0 MB.
- Opciones de despliegue: OXIL `>= 0.2.12` mediante `oxil upgrade`, `oxil models pull oxil-engine/Qwen4-OXIL-Lite` y `oxil start --default-reasoning low`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario de pesos.
- Latencia y throughput: TTFT de 205,3 a 297,3 ms; decode de 79,9 a 83,4 tok/s; prefill de 632 a 665 tok/s; 51,6-53,3 tok/s a 267,9K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Qwen4-OXIL-Lite (FITQ 1.0, 9,24 GiB) | 35B totales / 3B activos | Hasta 512K verificados | Apache 2.0 | OXIL >= 0.2.12 en Apple Silicon 16-24 GB | HumanEval+ 65,2 %; MATH-500 52,0 %; MATH-500 75,4 % en no truncados |
| Qwen4-35B-A3B FP8 (60,2 GB) | 35B totales / 3B activos | Según modelo base | Según modelo base (no verificada aquí) | Requiere >60 GB de memoria | Referencia de calidad; OXIL-Lite declara calidad inferior en matemáticas de competición |
| Qwen4-35B-A3B BF16 (113,7 GB) | 35B totales / 3B activos | Según modelo base | Según modelo base (no verificada aquí) | Requiere >114 GB de memoria | Referencia de calidad completa |

No se dispone de datos verificados de otros modelos cuantizados para Apple Silicon en la información proporcionada.

## Limitaciones y advertencias

- Bucles de pensamiento en `reasoning=high`: entre el 18 % y el 31 % de ejecuciones en matemáticas difíciles consumen el presupuesto de 4096-6144 tokens dentro de etiquetas think. Se recomienda `--default-reasoning low` u `off` y `max_tokens >= 8192` en modo `high`.
- Brecha de calidad frente al modelo FP8/BF16: matemáticas de competición notablemente peores y fallos aritméticos ocasionales (21,34 frente a 22,50 en redondeo decimal).
- Multilingüismo restringido: el pruning sacrifica idiomas fuera de inglés, francés y chino.
- El checkpoint se encuentra en estado Preview v1; el autor anuncia v2 (FITQ 2.0) sobre el mismo repositorio y podría alterar pesos y rendimiento.
- Dependencia exclusiva del runtime OXIL y de Apple Silicon: no hay compatibilidad con ecosistemas CUDA, llama.cpp, vLLM, Ollama ni TGI.
- El recuento de parámetros del checkpoint está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Riesgo de alucinación y errores de tool calling no cuantificado por el autor más allá de los benchmarks listados.
- Licencia Apache 2.0 para el checkpoint cuantizado, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia no verificada en esta información; conviene confirmar su compatibilidad comercial antes de producción.
- 0 descargas y 0 likes en Hugging Face en el momento del análisis: no existe validación comunitaria del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxil-engine/Qwen4-OXIL-Lite
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
