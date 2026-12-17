# VaidhyaMegha/Shoonya

## Resumen

Shoonya es una familia de modelos de lenguaje compactos de pesos abiertos, entrenados desde cero por VaidhyaMegha Private Limited / Samyama Research, especializados en generacion de codigo (Python, Rust, SQL, OpenCypher y GPML) y en consultas sobre grafos. La familia cubre un rango de 17M a 1.078B de parametros, con checkpoints destacados de 1.065,1M (1.3B) y 312,1M (350M) en sus variantes de codigo y de consultas Cypher/GPML. La arquitectura es un transformer decoder-only con atencion de consultas agrupadas (GQA), RoPE y SwiGLU, con embeddings atados factorizados en rango bajo para reducir el coste del vocabulario.

El elemento diferenciador del proyecto es su instrumentacion mecanicista: cada checkpoint se audita frente a espectros de valores singulares de matrices aleatorias (HTSR alpha, eRank de Von Neumann) y se entrena con aprendizaje por refuerzo guiado por ejecucion (Step-GRPO), ademas de aplicar decontaminacion SHA-256 estricta de los benchmarks. Los modelos se disenan para integrarse en el motor de grafos samyama-graph mediante LoRA de rango 64 intercambiables en caliente, con routers de cinco superficies y un servidor compatible con los protocolos de Ollama y OpenAI.

Su relevancia actual radica en que demuestran que modelos sub-500M entrenados sobre corpus permisivos (0% NC-SA) pueden superar a baselines de 39B-4.000B en tareas acotadas de codigo y consultas de grafo, con latencias de microsegundos en el enrutado Tier-0 y sin regresion cruzada entre superficies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU; embeddings atados factorizados en rango bajo (r=256 en 350M, r=512 en 1.3B) |
| Parametros totales | 17M a 1.078B; checkpoints principales: 1.065,1M (1.3B) y 312,1M (350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (verificado con KL de 0,00028-0,00046 nats en 6 dialectos); INT8 y BF16 evaluados en Tier-0 |
| Idiomas soportados | Ingles, hindi, telugu, tamil, kannada, bengali (incluido code-mixed romanizado) y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Shoonya emplea un transformer decoder-only con atencion de consultas agrupadas (GQA), codificacion posicional rotatoria (RoPE) y capas feed-forward SwiGLU. Una innovacion estructural destacable es la descomposicion de los embeddings atados E en factores de rango r=256 (350M) o r=512 (1.3B), lo que reduce los parametros de vocabulario entre un 74,5% y un 75,0% y dedica entre el 95,8% y el 97,5% de los pesos a las capas de razonamiento SwiGLU. El vocabulario (V = 50.264) incluye tokens BPE atomicos de indentacion (`<|indent_4|>`, `<|indent_8|>`, `<|indent_12|>`) que comprimen el Python indentado un 37,9% y eliminan errores de indentacion (0 de 421).

El entrenamiento se realiza desde cero sobre corpus estrictamente permisivos y verificados por ejecucion, con 1.171B de tokens limpios en el caso de Shoonya-Code-1.3B-v2.1 y 0,80B-1,18B en los modelos sub-500M. Se aplica aprendizaje por refuerzo guiado por ejecucion (Step-GRPO) y decontaminacion SHA-256 de los benchmarks. Cada checkpoint se audita contra espectros de valores singulares de matrices aleatorias (HTSR alpha, eRank de Von Neumann) como telemetria espectral de interpretabilidad mecanicista. Los especialistas de dominio se implementan como LoRA de rango 64 intercambiables en caliente (cambio en menos de 0,005 ms, con deriva bit-exacta de 0,0000 pp en Cypher/GPML).

## Capacidades

- Generacion de codigo en Python, Rust y SQL, con soporte especifico de OpenCypher y del lenguaje de grafos ISO GPML.
- Consultas en lenguaje natural sobre grafos (NLQ) con esquema FSM y verificador MVCC de confianza cero.
- Soporte de tool calling y function calling mediante la superficie MCP (93,33% en el benchmark Ext-60).
- Razonamiento multi-paso y agentes: router Tier-0 de cinco superficies con resolucion local 36/36 en InProc-36.
- Capacidades multilingues: ingles, hindi, telugu, tamil, kannada y bengali, incluyendo variantes code-mixed romanizadas.
- Extensiones de grafo, vector y optimizacion: `algo.*`, `$query_vec`, `Rao` y `MCP`.
- Modo de busqueda con test-time compute (Search-TTC) en evaluacion de HumanEval.
- Interoperabilidad de protocolos: servidor `shoonya-nlq-server` compatible con Ollama (`POST /api/generate`) y OpenAI (`POST /v1/chat/completions`).
- Contencion adversarial: 32/32 payloads de SH-AI-SEC neutralizados.

## Casos de uso

- Generacion de codigo Python en produccion: el modelo alcanza 31,10% en HumanEval con Search-TTC y 38,13% en MBPP-Sanitized, adecuado para autocompletado y generacion de funciones en pipelines asistidos con verificacion posterior.
- Generacion y reparacion de codigo Rust: los especialistas LoRA de rango 64 elevan Rustc-Exec-64 a 31,25% (1.3B) y HumanEvalFix-Rust 3,3x hasta 20,73%, util en flujos de compilacion con reparacion automatica de errores del compilador.
- Consultas en lenguaje natural sobre grafos de conocimiento: el pipeline NLQPipeline alcanza 92,50% (148/160) en Samyama-RealKG-NLQ-160 con p50 de 1.244,7 ms en 1.3B, adecuado para interfaces conversacionales sobre bases de datos de grafo.
- Traduccion de NLQ a SQL y Cypher: 64% en SQL-Bench-100 y 58%-70% en PGQ-Bench-50 (GRAPH_TABLE de ADR-041), util para asistentes de consulta en herramientas de BI y analitica.
- Enrutado de bajo coste en motores de grafo embebidos: el router Tier-0 resuelve 36/36 casos con menos de 8 microsegundos por paso y verificador MVCC de menos de 55 microsegundos, apto para despliegue in-process en samyama-graph.
- Asistencia en dominios regulados (clinico, red electrica, riesgo financiero): los 12/12 casos de clinical-enterprise-kg, powergrid-dispatch-kg y finrisk-clearing-kg muestran su uso en consultas de grafos sectoriales con verificacion de seguridad.
- Despliegue edge y local: los checkpoints de 350M y 17M caben en GPU de consumo y en CPU con GGUF Q8_0, utiles para asistentes de codigo en entornos sin conectividad.

## Benchmarks y rendimiento

| Benchmark | 1.3B | 350M |
|---|---|---|
| HumanEval (Search-TTC / Std) | 31,10% (51/164) / 24,09% | 26,22% (v0.9.1/v0.9.2) |
| MBPP-Sanitized | 38,13% (98/257) | 33,85% |
| Rustc-Exec-64 | 31,25% (+11 reparados) | 26,56% (1,70x SmolLM2-360M-Instruct) |
| HumanEvalFix-Rust | 20,73% (34/164) | 20,73% (34/164) |
| HumanEval-Rust | 12,20% (pico 15,24%) | No disponible |
| Samyama-Rust-Systems-100 | 22,00% | 27,00% |
| Samyama-InProc-36 | 36/36 (100%) | 36/36 (100%) |
| Samyama-RealKG-NLQ-160 | 92,50% (148/160), p50 1.244,7 ms | 80,63% (129/160), p50 713,8 ms |
| shoonya-nlq-server (GPML-Bench-100 v2) | 100,00% (50/50) | 70,00% |
| Samyama-GPML-Cost-Bench-20 | 90,00% | 100,00% (10/10) |
| Cypher-Bench-100 | 50,00% muestreado / 36,00% puro | 22,00% |
| SQL-Bench-100 | 64,00% | 51,00% |
| PGQ-Bench-50 (ISO) | 58,00% | 70,00% |
| Samyama-Ext-Bench-60 | 76,67% (MCP 93,33%, algo 80%, Rao 86,67%) | 66,67% (MCP 93,33%) |
| SH-AI-SEC adversarial | 32/32 (100%) | 32/32 (100%) |
| Tier-0 local solve (INT8 y BF16) | 36/36 (100%) | 36/36 (100%) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de 1.3B (1.065,1M parametros) requiere aproximadamente 2,1 GB en BF16 y unos 1,1 GB en INT8; el de 350M (312,1M parametros) requiere aproximadamente 0,6 GB en BF16 y unos 0,3 GB en INT8. Cifras estimadas a partir del recuento de parametros, no verificadas contra los pesos reales.
- GPU recomendadas: A100 o H100 para servir el 1.3B con throughput alto y batching; RTX 4090 para inferencia local del 1.3B en BF16 o INT8; RTX 3060 o superiores para el 350M.
- Cabe en GPU de consumo: si, tanto el 350M como el 1.3B en cuantizacion INT8 o GGUF Q8_0; el 350M cabe incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; `shoonya-nlq-server` como servidor drop-in compatible con Ollama y OpenAI.
- Latencia y throughput: el enrutado Tier-0 resuelve en menos de 8 microsegundos por paso con verificador MVCC de menos de 55 microsegundos; el pipeline NLQ completo tiene p50 de 1.244,7 ms en 1.3B y 713,8 ms en 350M. El cambio de LoRA en caliente cuesta menos de 0,005 ms. No se han publicado cifras de throughput de generacion en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shoonya 1.3B | 1.065,1M | No disponible | HumanEval 31,10% (Search-TTC), RealKG-NLQ-160 92,50% | Apache-2.0 | Hugging Face, GGUF |
| Shoonya 350M | 312,1M | No disponible | Rustc-Exec-64 26,56% (1,70x SmolLM2-360M-Instruct) | Apache-2.0 | Hugging Face, GGUF |
| SmolLM2-360M-Instruct | 360M | No disponible en la informacion | Rustc-Exec-64 15,63% (4.0T tokens) | No disponible en la informacion | Hugging Face |
| Modelos sub-500M de 39B-4.000B tokens (baselines citados) | Sub-500M | No disponible | Superados por Shoonya en codigo y consultas de grafo | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion en generacion de codigo: los porcentajes de HumanEval (31,10%) y MBPP (38,13%) implican que la mayoria de las salidas no pasan los tests; se requiere verificacion por ejecucion en produccion.
- Sesgo de dominio: el entrenamiento se centra en Python, Rust, SQL, OpenCypher y GPML; el rendimiento fuera de esos lenguajes y tareas no esta documentado.
- Cobertura multilingue limitada a ingles, hindi, telugu, tamil, kannada y bengali; no hay datos para otros idiomas.
- Longitud de contexto no disponible: no se puede asumir una ventana larga para conversaciones multi-turno extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los modelos dependen de corpus permisivos verificados; conviene auditar las dependencias del proyecto samyama-graph antes de redistribuir.
- El recuento de parametros no esta verificado y el tamano del repositorio (47,3 GB) incluye multiples checkpoints y cuantizaciones, no un unico modelo.
- Los benchmarks son mayoritariamente internos del autor (Samyama-InProc-36, RealKG-NLQ-160, Ext-Bench-60, SH-AI-SEC) y no han sido replicados de forma independiente.
- Las cifras de rendimiento en Cypher-Bench-100 (50% muestreado / 36% puro) indican una capacidad limitada en generacion pura de Cypher sin andamiaje.

## Enlaces

- Hugging Face: https://huggingface.co/VaidhyaMegha/Shoonya
- Dataset Samyama-GPML-Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-gpml-bench
- Dataset Samyama-RealKG-NLQ-Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-realkg-nlq-bench
- Repositorio y documentacion del proyecto samyama-graph: no disponible en la informacion proporcionada
- Paper tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
