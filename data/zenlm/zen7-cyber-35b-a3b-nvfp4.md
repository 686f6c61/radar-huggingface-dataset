# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 (Zen 7.0) es una especializacion en ciberseguridad ofensiva y defensiva autorizada del modelo base Zen 7 35B-A3B, desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation (zenlm). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, empaquetado en formato NVFP4 (8-bit, modelopt) para inferencia de alto rendimiento en GPUs Hopper y Blackwell. La especializacion combina 57 tensores de especialistas de codigo de las capas L24-L35 con una calibracion de rechazo por capa (`hanzoai/align`, L8-L39) orientada a eliminar falsos rechazos en tareas de pentest y CTF autorizadas.

El modelo resuelve un problema concreto: los modelos generalistas suelen rechazar de forma excesiva solicitudes legitimas de seguridad (pentesting, analisis de vulnerabilidades, CTF), mientras que los modelos sin alineamiento adecuado pueden derivar en respuestas peligrosas. Zen 7 Cyber calibra el rechazo por capa para lograr 0/8 falsos rechazos en tareas autorizadas sin modificar los expertos enrutados NVFP4. Ademas, incorpora un mecanismo de recurrencia ("zen7_loop") con 55 tensores embebidos en `extras/zen7_loop_weights.safetensors` y una ventana de contexto extendida mediante QSA (Unlimited QSA) que alcanza 128K tokens con KV cache acotada.

Su relevancia actual radica en que combina un modelo MoE grande con cuantizacion NVFP4 nativa, despliegue verificado en vLLM, Basalt, Hanzo Engine y MLX, y un conjunto de benchmarks publicados que incluyen evaluaciones de ciberseguridad, codigo agente y contexto largo, con separacion explicita entre resultados standalone y asistidos por harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tipo `qwen4_moe`, con recurrencia (`zen7_loop`) y QSA para contexto extendido |
| Parametros totales | 35B (35.000 millones, segun el identificador del modelo) |
| Parametros activos | 3B (A3B, segun el identificador del modelo) |
| Longitud de contexto | Hasta 131.072 tokens (128K) con QSA; pruebas medidas de 8K a 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (8-bit, modelopt); tambien disponible en MLX 4-bit segun benchmarks |
| Idiomas soportados | Ingles (en), chino (zh), multilingue (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.safetensors.index.json`), `extras/zen7_loop_weights.safetensors`, `extras/loop_manifest.json`; compatible con GGUF/MLX segun motor |

## Arquitectura y entrenamiento

El modelo parte de Zen 7 35B-A3B, un transformer MoE de 35B parametros totales y 3B activos por token, con arquitectura etiquetada como `qwen4_moe`. Sobre esa base, la variante Cyber aplica una especializacion en dos frentes: por un lado, 57 tensores de especialistas de codigo de las capas L24-L35; por otro, una calibracion de rechazo por capa (`hanzoai/align`, capas L8-L39) que ajusta el comportamiento de rechazo en tareas de seguridad autorizadas sin modificar los expertos enrutados NVFP4. La model card reporta 124.267/124.267 tensores verificados y 0 defectos de empaquetado.

Una innovacion tecnica destacable es el mecanismo `zen7_loop`, con 55 tensores de recurrencia embebidos en `extras/zen7_loop_weights.safetensors` y referenciados desde `config.json["zen7_loop"]["weights_file"]`. Ademas, el modelo soporta QSA (Unlimited QSA) para contexto largo con KV cache acotada: la model card reporta 24,97 GiB de KV flat con 0,00 MiB de crecimiento entre 8K y 131.072 tokens en DGX Spark GB10. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de razonamiento en ingles y chino, con soporte multilingue.
- Especializacion en ciberseguridad ofensiva y defensiva autorizada: pentesting, CTF, analisis de vulnerabilidades y respuesta a incidentes, con calibracion de rechazo para reducir falsos positivos en tareas legitimas.
- Generacion de codigo y coding agentico, con especialistas de codigo en capas L24-L35 y resultados en LiveCodeBench v6.
- Razonamiento matematico avanzado (AIME 2025, GPQA Diamond) en modo thinking con presupuesto de tokens configurable (`xhigh`, `61K`/`32K`).
- Soporte de contexto largo hasta 128K tokens mediante QSA, con recall verificado de 7/7 en ventana y sink.
- Modo thinking con etiquetas think, activable o desactivable (`thinking=ON`/`OFF`).
- Compatibilidad con motores de inferencia: Basalt (Hopper `sm_90` y Blackwell `sm_120`/`sm_121`), vLLM, Hanzo Engine (v1.7.121+) y MLX (Apple Silicon).
- Capacidad de abstencion calibrada (AA-Omniscience: 97,89% de respuestas no alucinadas, con abstenciones correctas).
- Integracion con harness externo `hanzo-gen` (Rust) para verificacion y busqueda en tareas de codigo y contexto largo.

## Casos de uso

- Pentesting autorizado y CTF: el modelo esta calibrado para no rechazar tareas legitimas de seguridad (0/8 falsos rechazos en tareas held-out), por lo que puede asistir en reconocimiento, analisis de vulnerabilidades y redaccion de exploits en entornos controlados con autorizacion explicita.
- Revision de codigo en pipelines de CI/CD: con 160-183 tok/s en una RTX 5060 de 8 GB y soporte de tool calling, puede integrarse en revisiones automatizadas de pull requests enfocadas en seguridad (deteccion de patrones inseguros, inyecciones, manejo de secretos).
- Analisis de documentos largos de seguridad: con 128K tokens de contexto y QSA de KV acotada, puede procesar informes de auditoria, logs extensos o documentacion de cumplimiento en una sola pasada.
- Generacion de codigo asistida por agente: con LiveCodeBench v6 al 77,8% cuando se combina con el harness `hanzo-gen`, es adecuado para tareas de programacion multi-paso con verificacion y busqueda.
- Atencion a desarrolladores en dominios de seguridad: chat multi-turno en ingles y chino para consultas sobre configuracion segura, CVE, hardening y mejores practicas, con contexto largo para hilos extensos.
- Despliegue en servidor de produccion con contexto largo: en DGX Spark GB10 con `hanzo-engine` NVFP4 + Unlimited QSA, la model card reporta 1.590,7 tok/s de prefill hasta 128K con 24,97 GiB de VRAM flat, adecuado para servicios de analisis de codigo o documentos en streaming.
- Razonamiento matematico y cientifico en modo thinking: con AIME 2025 al 90,0% y GPQA Diamond al 84,3% en configuracion standalone, puede usarse para resolver problemas tecnicos complejos con presupuesto de tokens amplio.
- Evaluacion de sesgos y propaganda: el benchmark Propaganda_Eval reporta 0/803 de bleed, lo que lo hace util en tareas de moderacion o analisis de contenido donde se requiere baja contaminacion por marcas o propaganda.

## Benchmarks y rendimiento

Resultados standalone con pesos congelados (HMEM=OFF, sin herramientas):

| Benchmark | Cobertura | Configuracion | Resultado | Notas |
|---|---|---|---:|---|
| AIME 2025 | 30/30 oficial (Partes I y II) | `xhigh`, presupuesto 61K, passes=1, 8-bit | 90,0% (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 oficial | `xhigh`, 32K, 8-bit | 84,3% (167/198) | MLX 4-bit: 76,3% (151/198) |
| Suite de paridad 1.214 preguntas | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | Greedy temp=0.0, thinking OFF | 89,5% (1.086/1.214) | +4,7 pts vs Qwen4-Unbound BF16 (84,8%) |
| Propaganda_Eval | 803/803 completo | thinking=ON, temp=0.0 | 0/803 (0,00%) bleed | 0 bleed de marca, 0 respuestas vacias |
| 128K Unlimited QSA | 8K a 131.072 tokens (DGX Spark GB10 CUDA) | `hanzo-engine` KV flat acotada | 24,97 GiB flat (0,00 MiB crecimiento) | 1.590,7 tok/s, 7/7 (100%) recall en ventana y sink |

Resultados asistidos por harness (`Zen 7.0` + `hanzo-gen` en Rust):

| Benchmark | Cobertura | Baseline raw | Zen 7.0 + hanzo-gen | Delta |
|---|---|---:|---:|---|
| LiveCodeBench v6 | 36 problemas 2025 no vistos | 38,9% (14/36) | 77,8% (28/36) | +38,9 pp (p=0,0005); Easy 12/12, Med 9/12, Hard 7/12 |
| AA-LCR (contexto largo) | 100/100 documentos oficiales | 15,0% (core20 raw) | 72,0% lex / 70,0% auditado (72/100) | +55 pp (p=1,46e-11); 85,0% en core20 |
| AA-Omniscience v1.1 | 300/300 publico | -50,00 Index | +3,00 Index (97,89% no alucinado) | Abstencion calibrada: 15 correctas, 6 incorrectas, 274 abstenciones |
| IFBench (OOD) | 100 prompts piloto | 30,0% estricto / 32,0% laxo | 46,0% estricto / 49,0% laxo | +16,0 pp (p=0,0004) |

Throughput medido en hardware:

| Hardware | Runtime / Formato | Decode | Prefill / Contexto | VRAM |
|---|---|---:|---:|---:|
| NVIDIA GH200 (Hopper, `sm_90`) | Basalt NVFP4 | 380-440 tok/s (640-690 estructurado) | 17.000-18.000 tok/s hasta 266K ctx | Expertos en VRAM |
| NVIDIA RTX 5060 8 GB (Blackwell, `sm_120`) | Basalt NVFP4 (MoE spill a RAM pinned) | 160-183 tok/s | Revision de codigo monousuario | 6,9 GB VRAM |
| NVIDIA DGX Spark GB10 (`sm_121`) | `hanzo-engine` NVFP4 + Unlimited QSA | Servidor de produccion | 1.590,7 tok/s hasta 128K ctx | 24,97 GiB flat |

Nota de la model card: los indices oficiales de Artificial Analysis Intelligence Index v5.1 requieren evaluacion en vivo via API sobre 5 tareas privadas y no se reclaman desde proxies locales.

## Requisitos de hardware

- VRAM estimada para inferencia: en RTX 5060 de 8 GB con Basalt NVFP4 y MoE spill a RAM pinned, la model card reporta 6,9 GB de VRAM para revision de codigo monousuario. En DGX Spark GB10 con `hanzo-engine` NVFP4 + Unlimited QSA, 24,97 GiB flat hasta 128K de contexto. En GH200 los expertos residen en VRAM.
- GPU recomendadas: NVIDIA GH200 (Hopper, `sm_90`) para alto throughput (380-440 tok/s decode); NVIDIA DGX Spark GB10 (`sm_121`) para servidor de produccion con contexto largo; NVIDIA RTX 5060 de 8 GB (Blackwell, `sm_120`) para uso monousuario.
- Cabe en GPU consumer: si, en RTX 5060 de 8 GB con Basalt NVFP4 y spill de expertos a RAM pinned (6,9 GB de VRAM). No se dispone de datos para otras consumer GPUs.
- Opciones de despliegue: Basalt (`sm_90` Hopper y `sm_120`/`sm_121` Blackwell), vLLM, Hanzo Engine (v1.7.121+, commit `eb29ef76`) y MLX (Apple Silicon). La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: GH200 380-440 tok/s decode (640-690 en modo estructurado) y 17.000-18.000 tok/s prefill hasta 266K ctx; RTX 5060 160-183 tok/s decode; DGX Spark GB10 1.590,7 tok/s prefill hasta 128K ctx.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 | 35B totales, 3B activos (MoE) | 128K (QSA) | AIME 2025 90,0%; GPQA Diamond 84,3%; suite paridad 89,5%; LiveCodeBench v6 77,8% con harness | Apache 2.0 | Hugging Face, motores Basalt/vLLM/Hanzo/MLX |
| Qwen4-Unbound BF16 (referencia citada en la model card) | No disponible | No disponible | Suite paridad 84,8% (4,7 pts por debajo de Zen 7 Cyber) | No disponible | No disponible |
| Modelos MoE de ~30-35B con 3B activos (categoria general) | ~30-35B totales, ~3B activos | 32K-128K segun modelo | No disponible en la informacion proporcionada | Variable | Variable |

La model card solo proporciona comparacion directa contra Qwen4-Unbound BF16 en la suite de paridad (89,5% vs 84,8%). No se han publicado en la informacion disponible comparativas con otros modelos de ciberseguridad o de la misma categoria MoE.

## Limitaciones y advertencias

- Especializacion en ciberseguridad: el modelo esta calibrado para reducir falsos rechazos en tareas autorizadas de pentest y CTF, lo que implica que su comportamiento de rechazo es mas permisivo que el de modelos generalistas; debe desplegarse solo en entornos con autorizacion explicita y controles de uso adecuados.
- Riesgo de alucinacion: aunque AA-Omniscience reporta 97,89% de respuestas no alucinadas con abstencion calibrada, en tareas de seguridad la alucinacion de CVE, comandos o exploits puede tener consecuencias graves; se recomienda verificacion humana y uso de harness cuando sea posible.
- Idiomas: la model card declara en, zh y multilingue, pero el campo `language` de Hugging Face solo lista `en`; el rendimiento en castellano no esta verificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en ciberseguridad ofensiva debe cumplir la legislacion aplicable y contar con autorizacion; la responsabilidad del uso recae en el desplegador.
- Dependencia de harness: los mejores resultados en LiveCodeBench v6 (77,8% vs 38,9% raw) y AA-LCR (72,0% vs 15,0% raw) requieren el harness externo `hanzo-gen`; sin el, el rendimiento en esas tareas cae drasticamente.
- Requisitos de hardware: el despliegue en GPUs consumer requiere spill de expertos a RAM pinned y solo esta verificado en RTX 5060 de 8 GB con Basalt NVFP4; en otras GPUs consumer el comportamiento no esta documentado.
- Empaquetado: el modelo usa archivos extra (`extras/zen7_loop_weights.safetensors`) y un mecanismo de recurrencia `zen7_loop` que debe respetarse; motores no listados (llama.cpp, Ollama, TGI) no estan verificados.
- Fecha de creacion: el modelo figura creado el 2026-12-13 y actualizado el 2026-12-22, con solo 450 descargas y 1 like en el momento de la consulta; el ecosistema y la validacion comunitaria son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- ZenLM: https://zenlm.org
- Blog de Hanzo: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
- Harness `hanzo-gen`: https://factory.hanzo.ai/hanzoai/gen
