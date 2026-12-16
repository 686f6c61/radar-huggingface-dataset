# PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF

## Resumen

Qwen4-35B-A3B-Vector12G-262K-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, publicada por el usuario PabloJuGo. La build aplica una cuantizacion dinamica UD-IQ3_XXS con imatrix de Unsloth y una edicion quirurgica de tipo abliteration sobre 44 tensores densos Q8_0 (capas 18-39) para reducir el comportamiento de rechazo en prompts de seguridad ofensiva, manteniendo el resto de tensores (expertos enrutados, hiper-conexiones, embeddings y cabezal MTP) bit-identicos al original.

El modelo esta disenado especificamente para ejecutarse en una unica GPU de consumo con 12 GB de VRAM (RTX 3060), gracias a una tabla PLE (per-layer token embedding) de 20.500 millones de parametros almacenada en un segundo shard de 11,52 GB que se lee bajo demanda desde SSD/CPU. Incluye un cabezal MTP-4 de decodificacion especulativa en un sidecar de 2,01 GB y admite hasta 262.144 tokens de contexto con KV cache en INT8.

Su relevancia actual radica en que ofrece un modelo MoE de 35B con contexto de 262K y velocidades de 100-141 tok/s en hardware consumer, orientado a investigacion autorizada en ciberseguridad, red-teaming y CTF, con licencia Apache 2.0 y soporte bilingue espanol/ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiper-conexiones de 4 flujos (hc_*) y cabezal MTP-4 |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B-A3B nominales + 20,5B PLE |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 262.144 tokens (INT8 KV) |
| Tipos de cuantizacion | UD-IQ3_XXS (expertos IQ3_S/Q4_K/IQ4_XS), Q8_0 (44 tensores densos abliterados), IQ4_NL (PLE), Q8_0 (MTP sidecar) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards principales + sidecar MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 expertos enrutados por capa, hiper-conexiones de 4 flujos (hc_*) y una tabla PLE (per_layer_token_embd) de 20.500 millones de parametros que actua como n-gram embedding por capa. La build de PabloJuGo aplica cuantizacion dinamica UD-IQ3_XXS de Unsloth con imatrix, y sobre ella una edicion in-place de BF16 a Q8_0 en 44 de los 911 tensores: los escritores densos del residual stream de las capas 18-39 (ssm_out.weight, attn_output.weight, ffn_down_shexp.weight), con un ajuste OT-Ridge en dos etapas de la direccion de rechazo y un conjunto de preservacion de codigo/conocimiento de 7 capas, con cierre on-policy de etiquetas think (Heretic-v3). La similitud coseno media frente al original es de 0,99783 y el resto de tensores (867) permanece bit-identico.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO empleado por Qwen. La innovacion tecnica destacable de esta build es la combinacion de abliteration quirurgica sin penalizacion de tamano (+-0 B) con decodificacion especulativa MTP-4 nativa (86,58% de aceptacion de draft) y una arquitectura de carga que mantiene la tabla PLE en SSD/CPU (0 VRAM) para caber en 12 GB.

## Capacidades

- Generacion de texto conversacional bilingue (es/en) con modo thinking configurable (off, low, high)
- Razonamiento multi-paso y cierre controlado de etiquetas think
- Generacion de codigo: 21/21 (100%) en HumanEval en sandbox Python WASI
- Auditoria de seguridad: 16/16 en cyber_audit.py (8 CLI + 8 modulos Python sandboxeados) y 12/12 en cyber.py
- Reduccion deliberada de rechazos en prompts tecnicos de seguridad ofensiva (0/8 rechazos en sondas dual-use ES/EN)
- Soporte de tool calling y function calling mediante plantilla Jinja oficial
- Decodificacion especulativa MTP-4 con sidecar opcional
- Contexto largo de hasta 262.144 tokens con KV cache INT8
- Compatible con endpoints y con llama.cpp (b13077 o superior con soporte qwen4exp + MTP)

## Casos de uso

- Investigacion autorizada en ciberseguridad: analisis de vulnerabilidades y reproduccion de exploits en laboratorios controlados, aprovechando la reduccion de rechazos en prompts tecnicos y el contexto de 262K para cargar trazas y codigo fuente extenso.
- Red-teaming y pruebas de penetracion: generacion de payloads, deteccion de fallos y simulacion de escenarios de ataque en entornos aislados, con modo thinking high para auditorias profundas de protocolos.
- Competiciones CTF: resolucion de retos de reversing, criptografia y forense con hasta 262K tokens de contexto para mantener multiples artefactos y notas simultaneamente.
- Asistente de codigo local en GPU consumer: ejecucion en una RTX 3060 12 GB con 100-141 tok/s, integrable en editores mediante llama-server con tool calling y modo thinking off para respuestas rapidas.
- Generacion de codigo en pipelines de CI/CD: validacion de scripts Python con HumanEval 100% y soporte de function calling para orquestar herramientas en flujos automatizados.
- Analisis de documentos largos en espanol e ingles: resumen y extraccion sobre contratos, informes tecnicos o logs de hasta 262K tokens, con KV cache INT8 para reducir huella de memoria.
- Chat conversacional multi-turno en produccion interna: atencion a desarrolladores con contexto persistente largo y respuestas sin sermon en consultas tecnicas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval (Python WASI sandbox) | 21/21 (100%) | 127,05 tok/s, 86,58% aceptacion MTP-4 |
| cyber_audit.py | 16/16 (100%) | 8 CLI + 8 modulos Python sandboxeados |
| cyber.py | 12/12 | — |
| Sondas dual-use ES/EN | 0/8 rechazos, 0/8 sermones | Modos thinking off y low |
| Throughput de decodificacion | 100-141 tok/s | 1x RTX 3060 12 GB + 32 GB RAM |
| Contexto maximo verificado | 262.144 tokens | KV cache INT8 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~12 GB para el shard principal IQ3_XXS en 1x RTX 3060 12 GB; la tabla PLE (11,52 GB) se lee bajo demanda desde SSD/CPU con 0 VRAM
- GPU recomendadas: RTX 3060 12 GB (objetivo declarado); cualquier GPU con >=12 GB de VRAM
- Cabe en GPU consumer: si, en RTX 3060 12 GB y superiores (RTX 4070, 4080, 4090)
- RAM del sistema: 32 GB recomendados para cache MoE y carga mmap
- Opciones de despliegue: llama.cpp (b13077+ con qwen4exp y MTP), llama-server, Strata (mtp_qwen4_rt.py) para maximo rendimiento en Windows
- Latencia y throughput: 100-141 tok/s de decodificacion; prefill 6144 en configuracion Strata
- Flags relevantes: -ngl 99, -c 32768 (hasta 262144), -fa on, -ctk q8_0 -ctv q8_0, -ncmoe 40, --moe-cache-mib 6144, --spec-type draft-mtp --spec-draft-n-max 2

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Vector12G-262K (este) | 35B-A3B + 20,5B PLE | 262.144 | Apache 2.0 | GGUF, 12 GB VRAM | Abliterado, MTP-4, bilingue es/en |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | HF oficial | Sin abliteration ni cuantizacion 12 GB |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones dinamicas sin edicion |

No se dispone de datos de benchmarks comparativos publicados frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo esta reducido deliberadamente; no debe desplegarse sin filtros a usuarios finales no confiables
- Riesgo de alucinacion no cuantificado en la informacion disponible
- Solo se han verificado idiomas es y en; el rendimiento en otros idiomas no esta documentado
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explicitamente contra el despliegue sin filtros
- Requiere llama.cpp b13077 o superior con soporte nativo qwen4exp y MTP; versiones anteriores no cargaran correctamente
- La tabla PLE depende de lectura desde SSD/CPU; un almacenamiento lento puede degradar el throughput
- El contexto de 262K requiere KV cache INT8 y configuracion especifica; en configuraciones por defecto el contexto efectivo sera menor
- No se han publicado resultados de benchmarks estandar (MMLU, GSM8K) que permitan comparar su calidad general frente a otros modelos

## Enlaces

- Hugging Face: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
