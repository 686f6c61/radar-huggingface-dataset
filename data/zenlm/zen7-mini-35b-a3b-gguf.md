# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini (35B-A3B) en formato GGUF es la edición comprimida en ternario y 2 bits del modelo Zen 7 (35B-A3B MoDE) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation Inc. Mantiene la arquitectura completa MoE de 35.896 millones de parámetros totales con 256 expertos enrutados (top-8 más un experto compartido denso) y 40 capas híbridas 3:1 Gated DeltaNet + QSA de atención dispersa sobre una autopista Hyper-Connection de 4 flujos, pero comprime los expertos internos enrutados mediante formatos ternarios nativos de bloque 128 (`PQ2_0`, 2,125 bpw, y `PTQ1_0`, 1,75 bpw) mientras protege capas de frontera, atención/GDN, expertos compartidos, routers, embeddings, `lm_head`, indexadores QSA, mezcladores Hyper-Connection, normas y proyecciones PLE.

El interés de esta publicación reside en que demuestra que un MoE de 35B puede reducirse a 11,43 GiB (PQ2_0) o 9,52 GiB (PTQ1_0) con calidad verificada mediante sondas estrictas, lo que permite ejecutarlo en hardware de consumo o en nodos con poca VRAM. No obstante, requiere el motor propietario `hanzo-engine >= 1.7.109` (CUDA, Metal y CPU), ya que `llama.cpp` upstream no registra los tipos GGUF 142 y 143 usados por estos tensores ternarios. El modelo está orientado a generación de texto, conversación, código, matemáticas y razonamiento, con soporte multilingüe (en, zh) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (MoDE): 40 capas híbridas 3:1 Gated DeltaNet + QSA de atención dispersa, 256 expertos enrutados top-8 más experto compartido denso, Hyper-Connection de 4 flujos |
| Parámetros totales | 35.896.231.808 (35,9B) |
| Parámetros activos | No disponible de forma explícita; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `PQ2_0` (2,125 bpw, bloque 128, `{-1,0,+1,+2}*d` + KL-QAT en L24..39), `PTQ1_0` (1,75 bpw, bloque 128 base-3 `{-1,0,+1}*d`, PTQ puro); PLE en `Q8_0` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos 142 para PQ2_0 y 143 para PTQ1_0, más PLE en Q8_0) |

## Arquitectura y entrenamiento

El modelo base es Zen 7 (35B-A3B MoDE), una arquitectura Mixture-of-Depth-Experts que combina 256 expertos enrutados con enrutamiento top-8 y un experto compartido denso. Las 40 capas alternan en proporción 3:1 entre Gated DeltaNet (atención lineal recurrente) y QSA (atención dispersa), sobre una autopista Hyper-Connection de cuatro flujos que conecta capas. Adicionalmente, el modelo incluye una tabla PLE (n-gram) de 20B parámetros en formato disperso, que se sirve mediante mmap del host y no consume VRAM de GPU; el autor recomienda mantenerla en `Q8_0` porque la compresión a 2 bits de PLE degrada la precisión aritmética (medido a 16,67 tok/s en Apple Silicon Metal).

La cuantización se realizó con mínimos cuadrados alternantes óptimos por bloques de 128 acelerados por CUDA, y se aplicó KL-QAT en las capas 24 a 39 del artefacto PQ2_0. Se protegen de la compresión las capas 0, 1, 38 y 39 (en PQ2_0) o 0 y 39 (en PTQ1_0), así como toda la atención, GDN, expertos compartidos, routers, embeddings, `lm_head`, indexadores QSA, mezcladores Hyper-Connection, normas y proyecciones PLE. El modelo soporta además un mecanismo de bucle recurrente opcional: las capas 12 a 27 pueden reejecutarse hasta tres veces por token mediante cuatro mezcladores entre pasadas y un sesgo de router por pasada, con estado KV, QSA y GDN propios en cada pasada. Cada pasada adicional reejecuta 16 de las 40 capas (passes=3 supone aproximadamente un 80 % más de trabajo por token). Las mediciones iniciales en NVFP4 indican que passes 2 y 3 no muestran diferencias más allá del ruido de muestreo, por lo que el autor las considera experimentales.

## Capacidades

- Generación de texto conversacional con soporte multi-turno.
- Razonamiento algebraico y resolución de problemas verbales (validado en sonda Bat & Ball con derivación algebraica).
- Generación de código: produce algoritmos correctos como el máximo común divisor euclídeo.
- Aritmética básica (validado con 19×24=456 y 17×23=391 en PQ2_0).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible, aunque el tag `mcp` sugiere compatibilidad con protocolos de herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Multilingüe con foco en inglés y chino.
- Modo de pensamiento (thinking): la evaluación se realizó con `enable_thinking=false`; existe la etiqueta de pensamiento en el motor.
- Integración con CLI de Hanzo (`hanzo auth status` validado como sonda).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`).

## Casos de uso

- Asistente de código local en estaciones de trabajo: con 11,43 GiB en PQ2_0 cabe en GPUs de consumo de 16 GB o en Apple Silicon con memoria unificada, y produce algoritmos correctos verificados en sondas de coding; adecuado para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Atención al cliente multilingüe en inglés y chino: el modelo mantiene conversación multi-turno y puede desplegarse con el servidor OpenAI-compatible de `hanzo-engine`, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Automatización de tareas de razonamiento matemático en pipelines internos: las sondas de aritmética y problemas verbales pasan en PQ2_0, lo que permite usarlo para cálculo asistido y verificación de expresiones en herramientas de análisis.
- Inferencia en el borde o en portátiles con Apple Silicon: el motor soporta Metal con kernels nativos para PQ2_0 y PTQ1_0; la variante PTQ1_0 (9,52 GiB) es apta para equipos con 16 GB de memoria unificada cuando la precisión aritmética no es crítica.
- Evaluación e investigación de cuantización ternaria: los recibos JSON incluidos (`eval_pq2_0_receipt.json`, `eval_ptq1_0_receipt.json`) permiten reproducir el impacto de la compresión KL-QAT frente a PTQ puro en un MoE de 35B, útil para estudiar formatos de bloque 128.
- Integración con herramientas CLI y flujos MCP: la sonda de Hanzo CLI pasa y el tag `mcp` indica compatibilidad con protocolos de herramientas, lo que facilita su uso como backend de agentes locales que invocan comandos.
- Despliegue en nodos con VRAM limitada para prototipado: la tabla PLE se sirve por mmap sin consumir VRAM, de modo que el presupuesto de GPU se dedica íntegramente al backbone MoE comprimido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona sondas estrictas en `hanzo-engine 1.7.109` (CUDA, NVIDIA GB10, temperature=0.0, enable_thinking=false) emparejadas con PLE Q8_0:

| Artefacto | Formato | Tamaño | Coseno medio de pesos | Sondas estrictas | Velocidad media de decodificación | Estado |
|---|---|---|---:|---:|---:|---|
| `Zen7-Mini-35B-A3B-PQ2_0.gguf` | PQ2_0 (2,125 bpw) | 11,43 GiB | 0,92873 (MSE 1,021e-4) | 5/6 PASS | 22,09 tok/s | Recomendado |
| `Zen7-Mini-35B-A3B-PTQ1_0.gguf` | PTQ1_0 (1,75 bpw) | 9,52 GiB | 0,89670 (MSE 1,457e-4) | 3/6 PASS | 25,51 tok/s | Experimental ultracompacto |

Desglose de las seis sondas para PQ2_0: coding (`gcd(a,b)`) PASS, matemáticas (19×24=456) PASS, matemáticas (17×23=391) PASS, razonamiento (Bat & Ball, $0,05 con derivación) PASS, Hanzo CLI (`hanzo auth status`) PASS, identidad FAIL. El fallo de identidad se debe a que el GGUF se cuantizó desde la base `Zen7-35B-A3B-Q4_K_M.gguf` del 7 de diciembre, anterior a las actualizaciones de identidad del 8 de diciembre y a la neutralización v7 del 12 de diciembre, donde "35B" deriva a "35-year-old" bajo el ruido de 2,125 bits. Para PTQ1_0, solo 3 de 6 pasan: identidad, coding y CLI son coherentes, pero aritmética y razonamiento se degradan bajo PTQ puro de tres niveles.

## Requisitos de hardware

- VRAM para inferencia: 11,43 GiB para PQ2_0 y 9,52 GiB para PTQ1_0, más overhead del motor y de la caché KV/QSA/GDN. La tabla PLE de 20B en Q8_0 se sirve por mmap del host y no consume VRAM de GPU.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluación), GPUs CUDA con al menos 12-16 GB de VRAM para PQ2_0; H100 o A100 no son necesarias para esta variante comprimida pero son compatibles.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más (por ejemplo RTX 4080/4090 en PQ2_0); PTQ1_0 puede caber en GPUs de 12 GB. En Apple Silicon con memoria unificada de 16 GB es viable con Metal.
- Opciones de despliegue: `hanzo-engine >= 1.7.109` (CUDA, Metal, CPU) mediante `hanzo-engine serve` con endpoint OpenAI-compatible `/v1/chat/completions`. `llama.cpp` upstream, Ollama y vLLM no registran los tipos GGUF 142 y 143, por lo que no son compatibles sin modificación del runtime.
- Latencia y throughput: 22,09 tok/s (PQ2_0) y 25,51 tok/s (PTQ1_0) en NVIDIA GB10 con CUDA; 16,67 tok/s con PLE comprimido a 2 bits en Apple Silicon Metal (configuración no recomendada por degradación aritmética).
- Coste del bucle recurrente: passes=3 añade aproximadamente un 80 % de trabajo de capas por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Mini 35B-A3B PQ2_0 | 35,9B (MoE, ~3B activos) | No disponible | 5/6 sondas estrictas; 22,09 tok/s en GB10 | Apache 2.0 | GGUF en HF, requiere hanzo-engine |
| Zen 7 Mini 35B-A3B PTQ1_0 | 35,9B (MoE, ~3B activos) | No disponible | 3/6 sondas estrictas; 25,51 tok/s en GB10 | Apache 2.0 | GGUF en HF, requiere hanzo-engine |
| zenlm/zen7-mini-35b-a3b-mlx-2bit | 35,9B (MoE) | No disponible | 6/6 sondas estrictas según el autor | Apache 2.0 | MLX en HF, ecosistema Apple |
| Zen 7 35B-A3B (modelo base) | 35,9B (MoE) | No disponible | No disponible | Apache 2.0 | GGUF y safetensors en HF |

No se dispone de datos de benchmarks comparativos frente a otros MoE de tamaño similar (por ejemplo, familias Qwen MoE o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El fallo de identidad en PQ2_0 ("I am Zen 7, a 35-year-old woman...") es un caveat conocido; se recomienda usar un system prompt adecuado o la variante MLX 2-bit (6/6 PASS) hasta que se publique el reexport con teacher v7-neutral.
- PTQ1_0 degrada aritmética y razonamiento bajo PTQ puro de tres niveles; solo 3 de 6 sondas pasan. No apto para tareas numéricas o de razonamiento sin validación previa.
- La compresión de PLE a 2 bits degrada la precisión aritmética; mantener PLE en Q8_0.
- Dependencia de un runtime propietario (`hanzo-engine`): `llama.cpp` upstream, Ollama y vLLM no soportan los tipos GGUF 142 y 143, lo que limita la portabilidad y el ecosistema de herramientas.
- El bucle recurrente (passes 2 y 3) es experimental: las mediciones iniciales no muestran mejora frente a passes=1 más allá del ruido de muestreo, y cada pasada extra cuesta aproximadamente un 80 % más de cómputo.
- La longitud de contexto no está documentada; debe medirse antes de desplegar en aplicaciones con ventanas largas.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible; las sondas de razonamiento y matemáticas pasan en PQ2_0, pero no hay evaluación de factualidad.
- Sesgos conocidos no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de `hanzo-engine` puede introducir restricciones adicionales que deben revisarse en el repositorio del motor.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF del modelo base (PLE Q8_0): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Repositorio del motor: https://github.com/hanzoai/engine
- Perfil del autor en Hugging Face: https://huggingface.co/zenlm
- LinkedIn del CEO: https://www.linkedin.com/in/antje-worring/
- LinkedIn del CTO fundador: https://www.linkedin.com/in/zeekay/
