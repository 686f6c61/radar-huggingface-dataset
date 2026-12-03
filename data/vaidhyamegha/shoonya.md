# VaidhyaMegha/Shoonya

## Resumen

Shoonya es una familia de modelos de lenguaje compactos entrenados desde cero por VaidhyaMegha Private Limited / Samyama Research, orientados a generacion de codigo y a la traduccion de lenguaje natural a consultas de grafo (OpenCypher e ISO/IEC 39075 GPML). La familia cubre tamanos de 17M, 312M y 1.065B parametros exactos, con variantes especializadas: Shoonya-Code (Python, Rust, SQL) y Shoonya-Cypher (OpenCypher y GPML para el motor samyama-graph). El checkpoint publicado bajo el ID VaidhyaMegha/Shoonya corresponde a la variante de codigo de 1.3B (1.065B parametros exactos), con pesos en safetensors y licencia Apache 2.0.

El rasgo diferencial del proyecto es su instrumentacion mecanicista: cada checkpoint se audita contra espectros de valores singulares de matrices aleatorias (HTSR alpha, eRank de Von Neumann) y se entrena con RL guiado por ejecucion (Step-GRPO), ademas de aplicar decontaminacion SHA-256 estricta sobre los benchmarks. Tambien incorpora innovaciones de eficiencia como embeddings atados factorizados en rango bajo, tokens BPE atomicos de indentacion y comparticion de KV entre capas con extension de contexto YaRN a 8K.

La relevancia actual reside en que demuestra que modelos sub-500M entrenados con corpus estrictamente permisivos (0% NC-SA) y menos de 1.2B de tokens limpios pueden superar a baseline como CodeGen-350M o PolyCoder-400M en HumanEval y MBPP, y que un especialista de 1.3B puede alcanzar el 100% en tareas de traduccion NLQ a OpenCypher dentro de un motor de grafos embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE (YaRN a 8K), SwiGLU y embeddings atados factorizados en rango bajo |
| Parametros totales | 1.065B (variante Code 1.3B); familia completa: 17M, 312M y 1.065B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens con YaRN (mscale) y comparticion de KV entre capas 2:1 |
| Tipos de cuantizacion | INT8 y BF16 documentados en la model card; GGUF no mencionado |
| Idiomas soportados | Ingles y codigo (Python, Rust, SQL, OpenCypher, GPML) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Shoonya es un transformer decoder-only con atencion por grupos de consultas (GQA), embeddings rotatorios posicionales (RoPE) extendidos mediante YaRN a 8.192 tokens y activacion SwiGLU. Una innovacion destacable es la descomposicion de los embeddings atados en factores de rango r=512 (para el 1.3B) y r=256 (para el 350M), lo que reduce los parametros del vocabulario entre un 74,5% y un 75,0% y dedica entre el 95,8% y el 97,5% de los pesos a las capas de razonamiento SwiGLU. El vocabulario es de 50.264 tokens BPE e incluye tokens atomicos de indentacion (`<|indent_4|>`, `<|indent_8|>`, `<|indent_12|>`) que comprimen el Python indentado un 37,9% y eliminan los errores de indentacion fuera de distribucion (0 de 421 casos).

El entrenamiento parte de cero sobre corpus estrictamente permisivos y verificados por ejecucion: la variante Code 1.3B-v2.1 usa 1.171B de tokens limpios con 0% de contenido NC-SA. Se emplea RL guiado por ejecucion (Step-GRPO) y una auditoria continua contra espectros de matrices aleatorias: HTSR alpha, eRank de Von Neumann y diversidad de cabezas mediante divergencia Jensen-Shannon, calculados con SVD de Jacobi ciclico en Rust y subespacios aleatorizados de Halko-Martinsson-Tropp. Para el 1.3B-v2.4 se reportan 24 de 24 capas sin colapso, HTSR alpha medio de 2,055 y eRank del 78,9%; para el 350M-v1.5-AdvKD, 20 de 20 capas sin colapso, alpha medio de 1,982 y eRank del 77,0%. Ademas, se aplica decontaminacion SHA-256 estricta sobre los conjuntos de evaluacion.

## Capacidades

- Generacion de codigo en Python, Rust y SQL, con soporte especifico para Python indentado mediante tokens BPE atomicos.
- Traduccion de lenguaje natural a OpenCypher e ISO/IEC 39075 GPML para el motor samyama-graph, incluyendo consultas con `reduce(...)`, `all(...)` y coste ponderado.
- Razonamiento multi-paso en tareas de agente: resolucion de 36 de 36 tareas Tier-0 en el benchmark Samyama-InProc-36 con 0% de fuga.
- Soporte de protocolos de servicio compatibles con Ollama (`POST /api/generate`) y OpenAI (`POST /v1/chat/completions`) a traves de shoonya-nlq-server.
- Capacidades de consulta vectorial y de optimizacion dentro del ecosistema Samyama (extensiones `algo.*`, `$query_vec`, `Rao`, MCP).
- Capacidades multilingues limitadas a ingles y lenguajes de programacion; no se documenta soporte de otros idiomas naturales.
- Modo de instrumentacion mecanicista: certificados espectrales por capa consultables como telemetria del modelo.

## Casos de uso

- Traduccion NLQ a Cypher en produccion: el modelo 1.3B-v2.5 alcanza 72,50% (116/160) en Samyama-RealKG-NLQ-Bench-160 con esquema muestreado, lo que permite construir interfaces de consulta en lenguaje natural sobre bases de datos de grafo sin escribir Cypher a mano.
- Asistente de codigo Python en IDE o CI: con 31,10% en HumanEval y 38,13% en MBPP-Sanitized, es adecuado para autocompletado, generacion de tests y parches en pipelines de integracion continua donde el coste por token importa.
- Generacion de codigo Rust y SQL en herramientas internas: el modelo cubre ambos lenguajes y puede integrarse en linters o generadores de migraciones con validacion por ejecucion.
- Enrutador de consultas en motores de grafo embebidos: el par modelo + Schema-FSM v5.8 resuelve 36 de 36 tareas Tier-0 en menos de 8 microsegundos por paso, util para clasificar y validar consultas antes de ejecutarlas.
- Servicio drop-in compatible con OpenAI y Ollama: shoonya-nlq-server permite sustituir endpoints existentes sin cambiar clientes, con 154,4 ms de TTFT en INT8 sobre AVX2+FMA.
- Despliegue en hardware modesto: el 350M ocupa 390,4 MiB de RSS en INT8 y genera entre 63,4 y 73,8 tok/s, adecuado para entornos edge o contenedores con poca memoria.
- Investigacion en interpretabilidad mecanicista: los certificados HTSR y eRank por capa permiten estudiar el colapso de representaciones y la estabilidad del entrenamiento en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Shoonya-Code-1.3B-v2.1 | Shoonya-Code-350M | Referencia citada |
|---|---|---|---|
| HumanEval (Search-TTC) | 31,10% (51/164) | 26,22% (v0.9.1) / 21,34% (v1.5.0-AdvKD) | PolyCoder-400M, CodeGen-350M-mono, SmolLM2-360M (superados) |
| MBPP-Sanitized | 38,13% (98/257) | 33,85% (v0.9.1) / 33,46% (v1.5.0-AdvKD) | Idem |
| Samyama-InProc-36 (Cypher) | 100% (36/36) en 350M-v1.5 | 100% (36/36) | — |
| shoonya-nlq-server GPML-v2 | 100% (50/50) en 1.3B-v2.5 | 70,00%–72,00% en 350M-v1.6 | — |
| Samyama-GPML-Cost-Bench-20 | 80,00% en 1.3B-v2.5 | 100,00% (10/10) en 350M-v1.6 | — |
| RealKG-NLQ-160 (muestreado) | 72,50% (116/160) en 1.3B-v2.5 | 61,25% en 350M-v1.6 | — |
| RealKG-NLQ-160 (solo esquema) | 67,50% (108/160) en 1.3B-v2.5 | 53,12% en 350M-v1.6 | — |
| Cypher-Bench-100 | 30,00% muestreado / 28,00% puro en 1.3B-v2.5 | 14,00% en 350M-v1.6 | — |
| Samyama-Ext-Bench-60 | 41,67% (53,33% en mcp_sgqueries) | — | — |

## Requisitos de hardware

- VRAM estimada: el 350M en INT8 ocupa 390,4 MiB de RSS y el 1.3B en INT8, 1.163,4 MiB; en BF16 se multiplica aproximadamente por dos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB para el 350M en BF16 y 8 GB para el 1.3B; A100 o H100 no son necesarias para inferencia, solo para entrenamiento o despliegues de alta concurrencia.
- Cabe en GPU consumer: si, tanto el 350M como el 1.3B en cuantizacion INT8 en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch nativo, shoonya-nlq-server (compatible con Ollama y OpenAI), y en principio vLLM o llama.cpp si se generan pesos en formato compatible (no confirmado en la model card).
- Latencia y throughput: 154,4 ms de TTFT en INT8 con AVX2+FMA; 63,4–73,8 tok/s en el 350M y 26,1 tok/s en el 1.3B, ambos en CPU con INT8.
- Ahorro de memoria: YaRN a 8K con comparticion de KV 2:1 reduce la RAM de KV un 87,5% en BF16 y un 93,75% en INT8 frente a MHA estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP-Sanitized | Licencia |
|---|---|---|---|---|---|
| Shoonya-Code-1.3B-v2.1 | 1.065B | 8K (YaRN) | 31,10% | 38,13% | Apache 2.0 |
| Shoonya-Code-350M | 312M | 8K (YaRN) | 26,22% | 33,85% | Apache 2.0 |
| PolyCoder-400M | 400M | 2K | no disponible | no disponible | MIT |
| CodeGen-350M-mono | 350M | 2K | no disponible | no disponible | Apache 2.0 |
| SmolLM2-360M | 360M | 8K | no disponible | no disponible | Apache 2.0 |

La model card afirma que Shoonya supera a PolyCoder-400M (39B tokens de entrenamiento), CodeGen-350M-mono (264B) y SmolLM2-360M (4.000B) con solo 0,80B–1,18B de tokens limpios, aunque no se aportan las cifras exactas de los competidores en la informacion disponible.

## Limitaciones y advertencias

- El soporte de idiomas naturales se limita al ingles; no se documenta castellano ni otros idiomas.
- El rendimiento en HumanEval es moderado (31,10% en el 1.3B) y muy inferior al de modelos de codigo de mayor tamano; no es adecuado para generacion de codigo complejo sin revision humana.
- Los benchmarks de Cypher y GPML estan disenados por el propio autor y miden el ecosistema samyama-graph; la generalizacion a otros motores de grafo (Neo4j, etc.) no esta validada.
- Riesgo de alucinacion en consultas Cypher/GPML: aunque se reporta 0% de fuga en los benchmarks internos, no hay evaluacion independiente.
- El modelo esta entrenado sobre corpus permisivos y verificados por ejecucion, pero no se detalla la composicion exacta del dataset ni los sesgos presentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- La familia incluye checkpoints con nombres y versiones multiples (v0.9.1, v1.2.0, v1.5.0-AdvKD, v2.1, v2.4, v2.5), lo que puede generar confusion al seleccionar el artefacto adecuado.
- El repo pesa 35,5 GB, lo que implica un coste de almacenamiento considerable para un modelo de 1.3B.

## Enlaces

- Hugging Face: https://huggingface.co/VaidhyaMegha/Shoonya
- Dataset Samyama GPML Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-gpml-bench
- Dataset Samyama RealKG NLQ Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-realkg-nlq-bench
- Repositorio y papers: no disponibles en la informacion proporcionada.
