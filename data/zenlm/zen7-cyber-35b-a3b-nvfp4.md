# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber (35B-A3B) NVFP4 es un checkpoint cuantizado en 4 bits nativo para NVIDIA Blackwell del modelo Zen 7 Cyber, un modelo de pesos abiertos especializado en ingenieria de seguridad defensiva y autorizada. Lo desarrollan Hanzo AI, Inc. y Zoo Labs Foundation Inc. bajo la marca Zen LM, y se construye sobre el modelo base Zen 7 (35B-A3B), una arquitectura MoE dispersa con mezcla de expertos y modulos adicionales de embedding n-gram por capa (PLE) y prediccion multi-token (MTP).

El modelo resuelve un nicho concreto: tareas de seguridad ofensiva-defensiva autorizada, como auditoria estatica de codigo (SAST), hardening de contratos de API (BOLA/IDOR, OAuth2/JWT, SSRF), diagnostico de seguridad de memoria, auditoria de contratos inteligentes y hardening cloud/PQC. Integra controles deterministas de politica (Kai para enrutamiento de riesgo y Nio para enforcement en Rust) y es compatible con el tooling OpenCyber (`hanzoai/cyber`), lo que lo hace relevante para equipos que necesitan un modelo con salvaguardas de alcance y autorizacion explicitas.

La cuantizacion NVFP4 (ModelOpt 0.48.0) reduce el checkpoint a 44 GiB (46,88 GB) en 11 shards de safetensors, permitiendo ejecutar GEMMs FP4 de bloque en Tensor Cores de Blackwell mediante `hanzo-engine`. La licencia es Apache 2.0 y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (MoDE) tipo transformer con PLE n-gram y MTP; base `qwen4_moe` |
| Parametros totales | 72.983.623.827 (segun safetensors); 35B total declarados en model card (35B total / ~3B activos + 20B PLE + 2B MTP) |
| Parametros activos | ~3B (expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, group_size=16) para expertos enrutados; FP8 para tabla PLE; BF16 para densas, vision y MTP |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 44 GiB / 46,88 GB) + `hf_quant_config.json` + `zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

Zen 7 es un modelo MoE disperso (MoDE) con 40 capas (L0..39). Combina expertos enrutados con una tabla de embedding n-gram por capa (PLE, 20B parametros) y un modulo de prediccion multi-token (MTP, 2B). En el checkpoint NVFP4, los 48 modulos SwitchLinear de seguridad defensiva (12.288 matrices de expertos enrutados en L24..39, rank 4, escala 4.0) estan fusionados y cuantizados en NVFP4; los expertos enrutados de L0..23 se preservan bit-exact. Las capas densas, el `shared_expert` (incluidos los 76 tensores densos del flagship en L24..39), los 333 tensores de vision y los `mtp*` se mantienen en BF16.

El modelo soporta un mecanismo de "loop" recurrente: puede re-ejecutar su tramo central (capas 12–27) hasta 3 veces por token en Hanzo Engine, con mixers entre pasadas (antes de las capas 15, 19, 23 y 27) y un sesgo de router por pasada. Cada pasada mantiene su propio estado KV, QSA y GDN. Las mediciones iniciales (NVFP4, 16 muestras de merge-intervals y 20 tareas HumanEval+, una semilla) no muestran diferencias entre 1, 2 y 3 pasadas mas alla del ruido de muestreo, por lo que las pasadas extra deben tratarse como experimentales. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Capacidades multimodales: pipeline `image-text-to-text` y 333 tensores de vision (`model.visual*`).
- Auditoria estatica de seguridad (SAST) y analisis AST.
- Hardening de contratos de API: BOLA/IDOR, OAuth2/JWT, SSRF/IMDSv2, consultas parametrizadas, CORS.
- Diagnostico de seguridad de memoria: `lldb`, ASan/UBSan, `cargo-fuzz`.
- Auditoria de contratos inteligentes: CEI, EIP-712, invariantes de Foundry.
- Hardening cloud y post-cuantico: `hanzo-guard`, `hanzo-kbs`, `hanzo-pqc`.
- Analisis de incidentes: triaje de logs, reconstruccion de linea temporal de causa raiz, parches de remediacion con tests de regresion y reglas de deteccion Sigma.
- Tool calling nativo con el tooling OpenCyber (`cyber`, `cyber-probe`, `/v1/cyber/*`, MCP por stdio) y soporte MCP.
- Separacion determinista de politica: Kai (enrutamiento de consecuencias/riesgo) y Nio (enforcement en Rust, guardas de comandos, aislamiento de inyeccion de prompts y puertas de autorizacion del operador).
- Modo de razonamiento recurrente ("loop") configurable por peticion (`passes`: 1, 2 o 3).

## Casos de uso

- Auditoria de seguridad de codigo en CI/CD: el modelo puede analizar diffs y repositorios con SAST y AST, generar parches de remediacion con tests de regresion y ejecutarse en pipelines internos con alcance autorizado definido por OpenCyber.
- Revisions de contratos de API: revision de especificaciones OpenAPI para detectar BOLA/IDOR, fallos de OAuth2/JWT, SSRF/IMDSv2 y CORS mal configurados, generando recomendaciones de hardening concretas.
- Respuesta a incidentes: triaje estructurado de logs, reconstruccion de la linea temporal de causa raiz y redaccion de reglas de deteccion Sigma para el equipo de deteccion.
- Auditoria de contratos inteligentes: revision de patrones CEI, firmas EIP-712 e invariantes de Foundry antes de despliegues en produccion.
- Hardening cloud y post-cuantico: uso de las herramientas `hanzo-guard`, `hanzo-kbs` y `hanzo-pqc` para revisar configuraciones y preparar la migracion a criptografia post-cuantica.
- Asistente de ingenieria de seguridad con agentes: integracion via MCP y tool calling para orquestar flujos multi-paso con puertas de autorizacion deterministas (Kai/Nio) en entornos aislados o VPC privadas.
- Diagnostico de seguridad de memoria: analisis de crashes con `lldb`, ASan/UBSan y fuzzing con `cargo-fuzz` para identificar vulnerabilidades en codigo nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona mediciones internas del mecanismo de loop (16 muestras de merge-intervals y 20 tareas HumanEval+, una semilla) que no muestran diferencias significativas entre 1, 2 y 3 pasadas; no se aportan cifras absolutas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 44 GiB (46,88 GB), por lo que la inferencia requiere al menos esa cantidad de memoria, mas overhead de estado KV, QSA y GDN.
- GPU recomendadas: NVIDIA Blackwell (requerido para GEMMs W4A4 FP4 nativos en Tensor Cores). No se garantiza funcionamiento en arquitecturas anteriores sin conversion de precision.
- No cabe en GPU de consumo convencionales; requiere GPUs de datacenter Blackwell.
- Despliegue: `hanzo-engine serve -m zenlm/zen7-cyber-35b-a3b-nvfp4 --port 36900`; integracion con `hanzo dev` y OpenCyber. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se indica que cada pasada extra del loop re-ejecuta 16 de 40 capas (passes=3 equivale a aproximadamente +80% de trabajo de capas por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 | 35B total / ~3B activos (+20B PLE +2B MTP) | no disponible | Apache 2.0 | Hugging Face (zenlm) | Especializado en seguridad defensiva, NVFP4 Blackwell |
| Zen 7 35B-A3B (base) | 35B total / ~3B activos | no disponible | Apache 2.0 | Hugging Face (zenlm) | Modelo base sin especializacion de seguridad |
| Zen 7 35B-A3B NVFP4 | 35B total / ~3B activos | no disponible | Apache 2.0 | Hugging Face (zenlm) | Misma base, cuantizacion NVFP4 sin especializacion cyber |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Restriccion de uso: la model card declara uso exclusivamente defensivo y autorizado; no debe emplearse para actividades ofensivas sin autorizacion escrita.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a modelos generativos; las recomendaciones de seguridad deben validarse por un ingeniero humano.
- El mecanismo de loop es experimental: las pasadas 2 y 3 no muestran mejoras medibles y desactivan las CUDA decode graphs.
- Requiere hardware Blackwell para aprovechar NVFP4; en otras arquitecturas el rendimiento puede degradarse o requerir conversion.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con documentos extensos.
- Los controles Kai/Nio y OpenCyber son parte del ecosistema Hanzo; su uso fuera de ese stack puede reducir las garantias de autorizacion y aislamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo base NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- OpenCyber: https://github.com/hanzoai/cyber
- Issue de seguimiento: https://github.com/hanzoai/cyber/issues/6
- Hanzo Engine: https://github.com/hanzoai/engine
- Zen LM: https://huggingface.co/zenlm
