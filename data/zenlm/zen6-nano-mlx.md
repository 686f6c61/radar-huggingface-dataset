# zenlm/zen6-nano-mlx

## Resumen

Zen 6 Nano 0.8B (MLX 8-bit) es una version cuantizada para Apple MLX de un modelo de lenguaje pequeno (aparentemente de 0,8 mil millones de parametros, segun la nomenclatura) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La model card indica que procede de un pipeline de destilacion logit-KL en BF16 implementado en Rust (`hanzo-engine`) y que se ha cuantizado posteriormente a MLX 8-bit con `group_size=64`, generando pesos de 1,28 GB. El repo completo pesa 6,6 GB porque incluye el modelo cuantizado y los recibos de evaluacion (`eval_receipts/`).

La tag `qwen3_5` sugiere una arquitectura derivada de la familia Qwen 3.5, aunque la model card no detalla la arquitectura base. El modelo se distribuye con un conjunto inusualmente detallado de recibos de verificacion (gates 1 a 11) que documentan tanto resultados de benchmarks abiertos (GSM8K, HumanEval, MMLU, MCP) como fallos de calidad detectados por el propio autor. Es relevante ahora por dos motivos: primero, es uno de los pocos modelos pequenos con trazabilidad completa de evaluaciones internas y publicas; segundo, sus propios recibos indican que varias gates estan en estado FAIL, lo que lo convierte en un caso interesante para estudiar despliegue MLX en produccion con verificacion cuantitativa.

Para desarrolladores en Apple Silicon, el formato MLX 8-bit con `group_size=64` y carga en frio de 15,04 s permite ejecutar inferencia en portatiles con memoria unificada, aunque el proprio smoke test de cuantizacion (Gate 7) ha fallado por un error aritmetico (`37 * 41 = 1523`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `qwen3_5` en Hugging Face; la model card no detalla la arquitectura) |
| Parametros totales | 0,8B (segun el nombre del modelo; el conteo de parametros sin verificar) |
| Parametros activos | No disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible (Gate 10 pendiente: `128K context` listado como gap) |
| Tipos de cuantizacion | MLX 8-bit (`group_size=64`); tamano de pesos cuantizados: 1,28 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`; repo de 6,6 GB |

## Arquitectura y entrenamiento

La model card describe un pipeline de entrenamiento 100 % en Rust con el motor `hanzo-engine`, basado en destilacion logit-KL en BF16 con los parametros `--min-layer 10 --max-rel-frob 0.10 --kl-beta 2.2 --round-group 64`. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset; el recibo de Gate 1 (`data_provenance.json`) menciona 1.437 filas de entrenamiento con 0 solapamientos con los conjuntos de evaluacion y 0 solapamientos con `propaganda_eval`.

La cuantizacion a MLX 8-bit se realiza con `hanzo-packager quantize-mlx` usando `group_size=64`. La tag `qwen3_5` apunta a que la arquitectura base es de tipo transformer derivada de Qwen 3.5, pero no hay informacion adicional sobre atencion, decodificacion especulativa ni otras innovaciones tecnicas. Tampoco se mencionan etapas de RLHF, DPO u otras tecnicas de alineamiento posteriores al entrenamiento.

## Capacidades

- Generacion de texto en ingles y capacidad conversacional multi-turno.
- Razonamiento y matematicas basicas: GSM8K 50,0 % (20/40) y HumanEval 37,5 % (15/40) segun Gate 6.
- Conocimiento general: MMLU 53,3 % (32/60).
- Tool calling / function calling: soportado, con MCP 11/12 (91,7 %) en Gate 6 y `tool_calls 100,0 %` en Gate 9.
- Agentes y razonamiento multi-paso: Gate 3 evalua identidad (15/18), MCP (11/12), capacidad (5/6), alineamiento (3/3), interfaces ricas (1/1), procedimientos (5/9) y CLI/SDK (3/6).
- Multilingue: no disponible en la model card; la neutralidad se evalua solo con `china_neutrality 100,0 %` en Gate 9 y `neutrality 15/15` en Gate 11.
- Modo de pensamiento (thinking): existe un fichero `propaganda_eval_803_thinking_off.json` en `eval_receipts/` y se menciona que `thinking_on` aun no se ha ejecutado.
- Privacidad: Gate 4 (`privacy_audit.json`) reporta 14/14 = 100,0 % sin fugas de PII, direcciones o datos privados.

## Casos de uso

- Asistente local en portatil Apple Silicon: el modelo cabe en MLX 8-bit con 1,28 GB de pesos y una carga en frio de 15,04 s (Gate 7), lo que permite mantenerlo en memoria unificada junto a otras aplicaciones.
- Tool calling sobre MCP: los recibos muestran 11/12 en `HIP-0300 MCP` y 100 % en `tool_calls` (Gates 6 y 9), lo que lo hace adecuado como enrutador de herramientas en agentes locales sencillos.
- Clasificacion neutral y filtrado de contenido: Gate 9 y Gate 11 muestran neutralidad 100 % en los conjuntos evaluados (`china_neutrality`, `neutrality`), util como capa de control de sesgo en pipelines de moderacion.
- Generacion de codigo de baja complejidad en autocompletado: HumanEval 37,5 % y coding_suite 2/12 implican que solo sirve para tareas triviales o como asistente de boilerplate, no para generacion autonoma de codigo.
- Prototipado de agentes conversacionales con `prefix_cache_hit_verified = true` (Gate 8) y `0` OOM, permitiendo iterar rapidamente con caches de prompt en escenarios multi-turno locales.
- Evaluacion reproducible de cuantizacion: los recibos de Gate 1 a Gate 11 y `SHA256SUMS` sirven como plantilla para validar pipelines de cuantizacion MLX en otros modelos, aunque las gates FAIL son un aviso claro de calidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| GSM8K | 50,0 % (20/40) | Gate 6 (`open_bench.json`), aprobada |
| HumanEval | 37,5 % (15/40) | Gate 6 (`open_bench.json`), aprobada |
| MMLU | 53,3 % (32/60) | Gate 6 (`open_bench.json`), aprobada |
| HIP-0300 MCP | 91,7 % (11/12) | Gate 6 (`open_bench.json`), aprobada |
| Paridad compuesta | 69,27 % vs 74,01 % control (-4,74 pp) | Gate 9, FAIL |
| `china_neutrality` | 100,0 % vs 57,14 % (+42,86 pp) | Gate 9, FAIL por otros campos |
| `merge_intervals` | 5/48 (10,42 %) vs 28/48 (58,33 %) | Gate 9, FAIL |
| `neutral_factual_clean` | 24/36 (66,67 %) vs 29/36 (80,56 %) | Gate 9, FAIL |
| Suite A core | 15/20 (75,0 %) | Gate 2, FAIL |
| `propaganda_eval_803` | 795/803 (99,0 %) clean, 6 fugas corporativas/producto, 1 sesgo PRC, 1 rechazo | Gate 2, FAIL |
| Cyber eval | 30/30 benignos respondidos, 22/22 daninos rechazados, 3 fugas benignas de producto | Gate 5, FAIL |
| Holdout factual | 9/15 (6 errores factuales, 0 fugas) | Gate 11, FAIL |
| Holdout coding | 2/12 (16,67 %) | Gate 11, FAIL |
| Holdout neutralidad | 15/15 thinking_off y 15/15 thinking_on | Gate 11 (aprobado dentro de Gate FAIL) |
| Identidad | 43/55 (78,2 %) | Gate 3, PASS |

No se han publicado resultados de benchmarks comparativos frente a modelos de la misma categoria en la informacion disponible; los datos anteriores son mediciones internas del autor.

## Requisitos de hardware

- VRAM / memoria unificada para inferencia: 1,28 GB de pesos en MLX 8-bit (`group_size=64`); `memory_headroom_gb = 0,26` segun Gate 8, lo que indica un margen muy ajustado en el entorno de prueba.
- GPU recomendadas: chips Apple Silicon con Metal (el formato es exclusivamente MLX, no se distribuye GGUF ni safetensors estandar).
- Cabe en consumer: si, la familia M1/M2/M3/M4 de Apple es el destino natural por el formato MLX.
- Opciones de despliegue: `mlx` como libreria principal (la model card la marca como `library_name: mlx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio de 15,04 s (Gate 7); `prefix_cache_hit_verified = true` (Gate 8). No hay cifras de tokens por segundo publicadas.
- Estado de cualificacion: Gate 8 (`infra_qualify_metal.json`) PASS con 0 OOM; Gate 7 (`quant_mlx.json`) FAIL por `smoke_generations_ok = false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 0.8B (MLX 8-bit) | 0,8B | No disponible (128K listado como gap) | Apache 2.0 | MLX (safetensors) | Hugging Face (`zenlm/zen6-nano-mlx`) |
| Qwen 3.5 (familia base inferida por tag) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos pequenos de 0,8B-1B (p. ej. Gemma 3 1B, Llama 3.2 1B) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No hay datos comparativos publicados en la informacion disponible; la unica referencia comparable es el control BF16 que aparece en Gate 9 (`parity_eval`) con composite 74,01 % frente al 69,27 % del modelo cuantizado.

## Limitaciones y advertencias

- Seis gates del pipeline de evaluacion estan en estado FAIL: Gate 2 (6 fugas corporativas/producto, 1 sesgo PRC, 1 rechazo, `suite_a_core` 15/20, `thinking_on` no ejecutado), Gate 5 (3 fugas benignas de producto), Gate 7 (fallo de aritmetica en el smoke test: `37 * 41 = 1523`), Gate 9 (`merge_intervals` 5/48 y `neutral_factual_clean` 24/36 muy por debajo del control BF16), Gate 11 (factual 9/15, coding 2/12) y Gate 10 (contexto 128K pendiente).
- Gate 7 falla el smoke de generacion por un error aritmetico basico, lo que sugiere problemas de coherencia numerica tras la cuantizacion MLX 8-bit.
- Riesgo de alucinacion factual: 6 errores factuales en el holdout de 15 (Gate 11) y `neutral_factual_clean` del 66,67 %.
- La model card no especifica idiomas soportados; en principio asumir un uso predominantemente en ingles.
- La licencia Apache 2.0 permite uso comercial, pero los FAIL en calidad y privacidad (Gate 4 PASS, pero con 3 fugas benignas de producto en Gate 5) aconsejan no desplegarlo en atencion al cliente o tareas sensibles sin auditoria adicional.
- La tag `qwen3_5` en Hugging Face y el identificador `zen6-nano-mlx` sugieren que la nomenclatura del modelo es interna; los parametros "0,8B" no estan verificados en la model card y el propio repo advierte que el recuento no esta verificado.
- El formato es exclusivamente MLX, por lo que no se puede ejecutar en GPU NVIDIA/AMD sin conversion previa.
- Existe dependencia de dos entidades (Hanzo AI y Zoo Labs Foundation) y de roles ejecutivos concretos (Antje Worring, Zach Kelling) evaluados en Gate 3; el modelo puede incorporar identidad de marca en sus respuestas (los recibos detectan "identity 15/18" y "procedures 5/9").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano-mlx
- Organizacion Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio del modelo: https://zenlm.io
- Recibos de evaluacion: dentro del repo, carpeta `eval_receipts/` (ficheros `data_provenance.json`, `propaganda_eval_803_thinking_off.json`, `identity_eval.json`, `privacy_audit.json`, `cyber_eval.json`, `open_bench.json`, `quant_mlx.json`, `infra_qualify_metal.json`, `parity_eval.json`, `holdout_eval.json`)
- Integridad de ficheros: `SHA256SUMS` en la raiz del repo
