# VaidhyaMegha/Shoonya

## Resumen

Shoonya es una familia de modelos de lenguaje de codigo y consultas sobre grafos de pesos abiertos, desarrollados "from scratch" por VaidhyaMegha Private Limited / Samyama Research. El nombre proviene del sanscrito "shunya" (cero) y alude a que los modelos se entrenan desde cero sobre corpus permisivos y verificados por ejecucion, sin destilacion de modelos propietarios. La familia abarca tamanos exactos desde 17 millones hasta 1.078 mil millones de parametros, con especializaciones en Python, Rust, SQL, OpenCypher/GPML y extensiones propietarias de Samyama.

La relevancia actual de Shoonya radica en su enfoque de instrumentacion mecanicista: cada checkpoint se audita frente a espectros de valores singulares de matrices aleatorias (HTSR alpha, Von Neumann eRank), se entrena con refuerzo guiado por ejecucion (Step-GRPO) y se somete a decontaminacion SHA-256 frente a los benchmarks. Esto permite a modelos de 350M y 1.3B competir con baselines de 4T a 4.000B tokens en tareas acotadas de generacion de codigo y consultas de grafos, con superficies de especializacion intercambiables mediante LoRA de rango 64 y containment adversarial del 100 % en los conjuntos de prueba publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU |
| Parametros totales | Familia de 17M a 1.078B (variantes verificadas de 312,1M y 1.065,1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0; BF16 e INT8 en checkpoints de Tier-0 |
| Idiomas soportados | Ingles, hindi, telugu, tamil, kannada, bengali y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con attention por grupos (GQA), embeddings posicionales rotatorios (RoPE) y capas feedforward SwiGLU. Los modelos se entrenan desde cero sobre corpus estrictamente permisivos (Apache 2.0, MIT, CC-BY-4.0) con 0 % de contenido NC-SA, y cada checkpoint se audita contra metricas de interpretabilidad mecanica: exponente de cola pesada HTSR alpha y rango efectivo Von Neumann (eRank). El entrenamiento combina SFT con refuerzo guiado por ejecucion: Step-GRPO para Cypher y GPML, y Dr. GRPO sin normalizar con recompensa de compilador rustc (edicion 2021) para Rust.

Sobre la base densa se aplican LoRA de rango 64 intercambiables en caliente (conmutacion inferior a 0,005 ms y deriva nula de 0,0000 pp entre superficies) para especializar cada dominio sin interferencia cruzada. Ademas, el sistema se acopla a un parser Schema-FSM (menos de 8 microsegundos por paso) y a un verificador MVCC de confianza cero (menos de 55 microsegundos), lo que permite decodificacion restringida por gramatica y control de fugas del orden del 0,0 % en los benchmarks publicados.

## Capacidades

- Generacion de codigo en Python, Rust y SQL, con soporte especifico para reparacion de errores de compilacion de rustc.
- Generacion de consultas OpenCypher para el motor samyama-graph, con cobertura de la extensiones algo.*, $query_vec, Rao y MCP.
- Lenguaje GPML (ISO) para modelado de grafos de propiedad, verificado contra la semantica de referencia de SIGMOD 2022.
- SQL con extensiones de patrones de grafo (PGQ, clausula GRAPH_TABLE, ADR-041) en modo read-only.
- Consultas en lenguaje natural a grafos de conocimiento (NLQ) con pipelines de ejecucion verificada.
- Soporte multilingue code-mixed en cinco idiomas indicos: telugu, hindi, tamil, kannada y bengali, en escritura nativa y romanizada.
- Capacidades de telemetria e interpretabilidad integradas: registro espectral (HTSR, eRank) por checkpoint.
- Verificacion de seguridad adversarial: 32/32 payloads SH-AI-SEC contenidos segun la model card.
- Generacion de texto general en ingles.

## Casos de uso

- Generacion de consultas Cypher en produccion: el modelo puede traducir preguntas en lenguaje natural a consultas OpenCypher para samyama-graph, con una tasa del 92,50 % en RealKG-NLQ-160 y latencia p50 de 1.244,7 ms en la variante 1.3B, lo que lo hace adecuado para asistentes de analitica sobre grafos de conocimiento.
- Reparacion automatica de codigo Rust en CI/CD: con los especialistas LoRA de Rust, el modelo alcanza un 34,38 % de ejecucion en Rustc-Exec-64 con 22 aciertos y 16 errores reparados por el compilador, por lo que puede integrarse en pipelines de revision que sugieran parches de compilacion.
- Migracion y generacion SQL sobre tablas con extensiones de grafo: con un 64 % en SQL-Bench-100 y el 100 % de sintaxis de solo lectura, puede generar consultas analiticas seguras para entornos de solo lectura.
- Busqueda vectorial y algoritmos de grafo: el modelo cubre las extensiones $query_vec, algo.* y Rao con el 80 % y el 86,67 % de acierto respectivamente en Samyama-Ext-Bench-60, util para prototipado de sistemas RAG sobre grafos.
- Atencion al cliente multilingue en India: el soporte de cinco idiomas indicos en escritura nativa y romanizada permite construir bots que respondan en telugu, hindi, tamil, kannada o bengali sobre una base de conocimiento en grafo.
- Interpretabilidad de modelos en investigacion: el registro espectral (HTSR, eRank) por checkpoint permite que los investigadores analicen la dinamica del entrenamiento y reproduzcan las auditorias de forma independiente.
- Asistentes de consulta sobre grafos de conocimiento clinicos, de red electrica o financieros: en Samyama-InProc-36, el modelo 350M resuelve 36/36 casos encadenados con el parser Schema-FSM, lo que permite desplegarlo como endpoint local de bajo coste.

## Benchmarks y rendimiento

| Benchmark | 1.3B | 350M |
|---|---|---|
| Samyama-InProc-36 | 100,00 % | 100,00 % |
| GPML-v2 NLQ 51..100 | 100,00 % | 70,00 % |
| RealKG-NLQ-160 | 92,50 % (148/160) | 80,63 % (129/160) |
| Cypher-Bench-100 | 50,00 % muestreado / 36,00 % puro | 22,00 % |
| SQL-Bench-100 | 64,00 % | 51,00 % |
| PGQ-Bench-50 | 58,00 % | 70,00 % |
| Samyama-Ext-Bench-60 | 76,67 % | 66,67 % |
| OpenAI HumanEval | 31,10 % (24,09 % std) | 26,22 % (v0.9.1/v0.9.2) |
| MBPP-Sanitized | 38,13 % (98/257) | 33,85 % |
| Rustc-Exec-64 | 34,38 % (22/64) | 32,81 % (21/64) |
| HumanEval-Rust | 12,80 % (21/164) | 12,80 % (21/164) |
| HumanEvalFix-Rust | 20,73 % (34/164) | 20,73 % (34/164) |
| Samyama-Rust-Systems-100 | 22,00 % | 27,00 % |

Referencias de rendimiento adicionales citadas en la model card: 23,32x de aceleracion en TTFT con decodificacion sin copia en TattvaArena (179,31 microsegundos en FLARE), latencia p50 de 713,8 ms en el 350M, conmutacion LoRA inferior a 0,005 ms y KL de cuantizacion Q8_0 de 0,00028 y 0,00046 nats en seis dialectos.

## Requisitos de hardware

- Los pesos exactos por variante no estan confirmados de forma independiente; la model card indica 1.065,1M parametros para el 1.3B y 312,1M para el 350M. Como referencia orientativa, el 1.3B en BF16 ocupa en torno a 2,1 GB y en GGUF Q8_0 en torno a 1,1 GB; el 350M en BF16 en torno a 0,6 GB.
- El repositorio ocupa 49,5 GB, lo que sugiere que contiene multiples checkpoints y cuantizaciones; conviene descargar solo los ficheros de la variante objetivo.
- Caben en GPU de consumo: RTX 3060 de 12 GB o superior, RTX 4090 y similares ejecutan sin problema el 1.3B en BF16 o INT8; el 350M cabe incluso en GPUs de 4 GB.
- Para alto rendimiento con varias superficies LoRA puede usarse vLLM o TGI; para despliegue local, llama.cpp con GGUF Q8_0 u Ollama.
- Latencia del modelo: p50 de 1.244,7 ms en RealKG-NLQ-160 (1.3B) y 713,8 ms (350M); el overhead del router en proceso es inferior a 55 microsegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shoonya 1.3B | 1.065,1M | no disponible | 31,10 % | 38,13 % | Apache 2.0 | Hugging Face |
| Shoonya 350M | 312,1M | no disponible | 26,22 % | 33,85 % | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | ~360M | no disponible | no disponible (15,63 % en Rustc-Exec-64) | no disponible | Apache 2.0 | Hugging Face |
| Baselines de 39B-4.000B tokens | 350M-1.3B | no disponible | superados segun la model card | superados segun la model card | varian | varian |

## Limitaciones y advertencias

- Las cifras de benchmarks provienen exclusivamente de la model card del autor; no hay evaluaciones independientes publicadas.
- La evaluacion en HumanEval y MBPP muestra un rendimiento modesto en terminos absolutos (entre el 26 % y el 38 %), incluso con Search-TTC; el modelo es competitivo en relaciones calidad/tamano, no frente a modelos de frontera.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir ventanas largas.
- El soporte multilingue se limita al code-mixed y al dominio de consultas sobre grafos; la generacion de texto libre en idiomas indicos puede degradarse.
- Los modelos GPML, algo.*, $query_vec y MCP son extensiones propietarias de Samyama; su utilidad fuera de ese ecosistema es limitada.
- La verificacion de seguridad SH-AI-SEC (32/32 payloads contenidos) es una afirmacion del autor y no se ha reproducido de forma independiente.
- El repositorio de 49,5 GB contiene multiples checkpoints; descargar todo puede consumir mas disco y VRAM de la prevista.
- La licencia Apache 2.0 permite uso comercial, pero las auditorias de interpretabilidad y los conjuntos de decontaminacion son propiedad del autor y pueden cambiar con el tiempo.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/VaidhyaMegha/Shoonya
- Datasets de evaluacion:
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-realkg-nlq-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-gpml-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-kg-decision-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-dbplan-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-indic-graph-mcp-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-sql-pgq-bench
  - https://huggingface.co/datasets/VaidhyaMegha/samyama-rust-systems-bench
- Referencia GPML SIGMOD 2022: no disponible en la informacion proporcionada.
