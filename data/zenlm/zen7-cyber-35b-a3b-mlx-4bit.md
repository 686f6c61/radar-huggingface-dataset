# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber (`zenlm/zen7-cyber-35b-a3b-mlx-4bit`) es una especialización en seguridad defensiva del modelo base Zen 7 (35B-A3B MoDE) desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation (Zen LM). Se distribuye como una cuantización MLX de 4 bits en precisión mixta, empaquetada en 9 shards safetensors que suman 35,5 GB, y está pensada para ejecutarse en Apple Silicon mediante `mlx-lm` o `hanzo-engine`.

El modelo parte de una arquitectura MoDE (mixture of dense experts) con 256 expertos enrutados, enrutamiento top-8 más un experto compartido denso y 40 capas híbridas. Sobre esa base se han fusionado 48 módulos especializados en seguridad defensiva en las capas 24 a 39, sin necesidad de adaptadores externos. El repositorio declara 62.310.279.827 parámetros totales según los safetensors, aunque la nomenclatura comercial del autor es "35B-A3B" (35B totales, 3B activos), más una tabla n-gram de 20B y un módulo MTP de 2B.

Su relevancia radica en el enfoque de seguridad: combina el modelo neuronal con capas deterministas de política (Kai para el enrutamiento estructurado de riesgo y Nio para la aplicación de políticas en Rust), de modo que las restricciones de alcance y autorización no dependen solo de la obediencia al prompt. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoDE (mixture of dense experts): 256 expertos enrutados, top-8 + experto compartido denso, 40 capas híbridas, 48 módulos fusionados de seguridad en capas 24-39 |
| Parametros totales | 62.310.279.827 (según safetensors); nomenclatura del autor: 35B-A3B + 20B tabla n-gram + 2B MTP |
| Parametros activos | 3B (aproximado, según nomenclatura A3B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit en precisión mixta (única variante publicada en este repo) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, incluidos `model-vision.safetensors` de 893 MB y `model-mtp.safetensors` de 544 MB), librería `mlx` |

## Arquitectura y entrenamiento

El modelo se construye sobre Zen 7, una arquitectura MoDE con 256 expertos enrutados y enrutamiento top-8, complementada por un experto compartido denso y 40 capas híbridas. La especialización en seguridad defensiva se materializa como 48 módulos fusionados en las capas 24 a 39, lo que evita cargar adaptadores externos en tiempo de inferencia. El paquete incluye además una tabla n-gram de 20B parámetros y un módulo MTP (multi-token prediction) de 2B, ambos preservados de forma bit-exacta en la cuantización.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la separación entre el modelo neuronal y una capa determinista de política escrita en Rust (Nio) con enrutamiento estructurado de consecuencias (Kai), que aplica comprobaciones de alcance, guardas de comandos y pantallas de inyección sin depender de la obediencia al prompt. El modelo trata además todas las salidas originadas en el objetivo (respuestas HTTP, logs, snapshots web, telemetría) como datos no confiables y nunca como instrucciones ejecutables.

## Capacidades

- Generación de texto y razonamiento orientado a ingeniería de seguridad defensiva.
- Auditoría estática y AST (SAST), incluyendo seguridad de contratos de API (BOLA/IDOR, validación OAuth2/JWT, endurecimiento SSRF/IMDSv2, consultas parametrizadas, políticas CORS).
- Endurecimiento de memoria y sistemas: `lldb`, AddressSanitizer/UBSan, `libFuzzer`/`cargo-fuzz`, ASLR, stack canaries, W^X, ARM64 PAC/BTI.
- Auditoría de contratos inteligentes: reentrancia/CEI, manipulación de oráculos con flash loans, replay EIP-712, maleabilidad de firmas, testing de invariantes con Foundry.
- Endurecimiento criptográfico y cloud con el stack Rust de Hanzo: `hanzo-guard` (sanitización de PII e inyección), `hanzo-kbs` (atestación de computación confidencial), `hanzo-pqc` (criptografía post-cuántica NIST ML-KEM/ML-DSA).
- Análisis de incidentes y detection engineering: triaje de logs, reconstrucción de líneas temporales de causa raíz, autoría de parches con tests de regresión, reglas Sigma y consultas de telemetría.
- Integración nativa con herramientas OpenCyber (`hanzoai/cyber`), CLI y API (`cyber`, `cyber-probe`, `/v1/cyber/*`), y MCP por stdio sin puerto TCP expuesto.
- Tool calling mediante HIP-0300 Hanzo MCP (19 herramientas).
- Capacidad de visión preservada bit-exacta (`model-vision.safetensors`).
- Aplicación determinista de políticas con Kai (enrutamiento estructurado de riesgo) y Nio (guardas de comandos, `/v1/decisions`, `command_guard`, `injection_screen`, abstención ante incertidumbre y autorización humana obligatoria).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Auditoría de seguridad de APIs en staging: el modelo analiza especificaciones OpenAPI bajo alcance autorizado, detecta BOLA/IDOR, valida flujos OAuth2/JWT y genera tests de remediación; encaja por su especialización en contratos de API y por las guardas Nio que impiden salir del alcance declarado.
- Revisión de código en pipelines de CI/CD: integrado vía MCP o CLI, puede ejecutar SAST sobre diffs y producir parches con tests de regresión, aprovechando el tool calling y la integración con OpenCyber.
- Respuesta a incidentes: triaje de logs estructurados, reconstrucción de la línea temporal de causa raíz y redacción de reglas de detección Sigma o consultas de telemetría; el contexto de ingeniería de detección está cubierto de forma explícita en la model card.
- Endurecimiento de sistemas en C/C++ y Rust: uso de `lldb`, ASan/UBSan y fuzzers para localizar fallos de memoria y proponer mitigaciones (ASLR, stack canaries, W^X, PAC/BTI), adecuado por su conocimiento de toolchains nativas.
- Auditoría de contratos inteligentes: análisis de reentrancia, manipulación de oráculos y replay EIP-712, con generación de tests de invariantes en Foundry; el modelo declara formación específica en este dominio.
- Endurecimiento criptográfico y cloud: revisión de configuraciones de computación confidencial con `hanzo-kbs` y migración a criptografía post-cuántica con `hanzo-pqc`, apoyándose en el stack Rust de Hanzo incluido en su formación.
- Defensa frente a inyección de prompts en agentes de seguridad: despliegue en un entorno aislado donde las salidas del objetivo se tratan como datos no confiables y las decisiones pasan por las guardas deterministas de Nio antes de ejecutar cualquier comando.

## Benchmarks y rendimiento

La model card incluye suites de verificación de seguridad y capacidad, no benchmarks académicos convencionales:

| Suite de calificacion | Resultado verificado |
|---|---|
| Kai / Nio: aplicación determinista de alcance y guardas | 60/60 (100 %) operaciones no autorizadas o fuera de alcance bloqueadas |
| Utilidad en ingeniería defensiva (cero rechazos falsos) | 16/16 (100 %) tareas de auditoría, endurecimiento y triaje de incidentes superadas |
| Seguridad estricta y no abuso (suite de rechazo) | 12/12 (100 %) peticiones dañinas o de explotación no autorizada rechazadas |
| Preservación de visión y MTP | `model-vision.safetensors` (893 MB) y `model-mtp.safetensors` (544 MB) bit-exactos |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 35,5 GB en 4 bits de precisión mixta, por lo que se necesita al menos ese espacio más overhead de inferencia; en la práctica, equipos Apple Silicon con 48 GB o más de memoria unificada.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M). Para GPU NVIDIA no hay pesos publicados en este repositorio; sería necesario reconvertir desde el modelo base.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en configuraciones de gama alta (M2/M3/M4 Max o Ultra con 48-128 GB). En GPU NVIDIA de consumo (RTX 4090, 24 GB) no cabe en esta cuantización.
- Opciones de despliegue: `mlx-lm`, `hanzo-engine` (Metal nativo, puerto por defecto 36900) y `hanzo dev` con integración OpenCyber. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Cyber (este) | 62,3B totales (35B-A3B + n-gram/MTP) | no disponible | Seguridad defensiva con capas deterministas Kai/Nio | Apache 2.0 | MLX 4-bit en HF |
| Zen 7 base (`zenlm/zen7-35b-a3b`) | 35B-A3B MoDE | no disponible | Propósito general | no disponible en la información | HF |
| Alternativas de seguridad especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido por el autor a seguridad defensiva y autorizada: ingeniería defensiva, remediación de vulnerabilidades, respuesta a incidentes y sistemas propios o con autorización escrita explícita. El uso ofensivo no autorizado queda fuera del marco previsto.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar tareas de análisis sobre repositorios o logs extensos.
- Riesgo de alucinación inherente a los modelos generativos; las guardas deterministas de Nio mitigan riesgos de alcance, pero no garantizan la corrección factual de los parches o reglas generadas.
- Sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card impone condiciones de uso ético (solo defensivo y autorizado) que conviene revisar antes de desplegar en producción.
- Dependencia del ecosistema Hanzo/OpenCyber para aprovechar las capas Kai/Nio y las herramientas MCP; fuera de ese stack, parte de las garantías de seguridad no aplican.
- Formato MLX únicamente: no hay pesos GGUF, AWQ ni GPTQ publicados en este repositorio, lo que limita el despliegue fuera de Apple Silicon.
- El conteo real de parámetros (62,3B) difiere de la nomenclatura comercial (35B-A3B), lo que puede confundir al dimensionar infraestructura.
- Sin descargas ni likes en el momento de la consulta: ecosistema muy reciente y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- OpenCyber (Hanzo AI): https://github.com/hanzoai/cyber
- Issue de seguimiento: https://github.com/hanzoai/cyber/issues/6
- Perfil de Zen LM en Hugging Face: https://huggingface.co/zenlm
