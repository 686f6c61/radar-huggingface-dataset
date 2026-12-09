# VaidhyaMegha/Shoonya

## Resumen

Shoonya es una familia de modelos de lenguaje compactos especializados en generación de código y consultas sobre grafos, desarrollada desde cero por VaidhyaMegha Private Limited / Samyama Research. El checkpoint identificado en Hugging Face como `VaidhyaMegha/Shoonya` corresponde a un modelo de 403.972.096 parámetros totales (aproximadamente 404M) según los pesos en safetensors, entrenado con licencia Apache 2.0 y orientado a lenguajes como Python, Rust, SQL, OpenCypher y GPML. La familia completa abarca variantes desde 17M hasta 1.065B parámetros, aunque el repositorio concreto consultado aloja el modelo base de ~404M.

El modelo se presenta como un transformer decoder-only con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y activación SwiGLU, entrenado íntegramente desde cero sobre corpus permisivos verificados por ejecución. Su propuesta diferencial es el "instrumentado mecanicistamente": cada checkpoint se audita contra espectros de valores singulares de matrices aleatorias (HTSR α, eRank de Von Neumann) y se somete a decontaminación SHA-256 estricta frente a los benchmarks, además de incorporar aprendizaje por refuerzo guiado por ejecución (Step-GRPO).

La relevancia actual reside en su enfoque de especialización extrema en dominios concretos (código y lenguajes de consulta de grafos) con un tamaño reducido que permite despliegue en hardware modesto, junto con mecanismos de telemetría espectral pensados para interpretabilidad mecanicista. El repositorio tiene 3.747 descargas y 3 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU |
| Parámetros totales | 403.972.096 (checkpoint del repo); familia de 17M a 1.065B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (incluye Q8_0 según la model card); otras no disponibles |
| Idiomas soportados | inglés y código (Python, Rust, SQL, OpenCypher, GPML) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con atención de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE) y función de activación SwiGLU. Una innovación destacada es la descomposición de los embeddings atados E ∈ R^(V×d) en factores de rango r=256 (en la variante 350M) o r=512 (en la 1.3B), lo que reduce los parámetros del vocabulario entre un 74,5% y un 75,0% y dedica entre el 95,8% y el 97,5% de los pesos a las capas de razonamiento SwiGLU. El vocabulario es de 50.264 tokens e incluye tokens BPE atómicos de indentación (`<|indent_4|>`, `<|indent_8|>`, `<|indent_12|>`) que comprimen código Python indentado un 37,9% y eliminan los errores de indentación fuera de distribución (0 de 421).

El entrenamiento se realizó desde cero sobre corpus estrictamente permisivos y verificados por ejecución. La variante Code-1.3B se entrenó con 1.171B tokens limpios (0% NC-SA). Se aplicó aprendizaje por refuerzo guiado por ejecución (Step-GRPO) y decontaminación SHA-256 frente a los benchmarks. Cada checkpoint se audita contra espectros de valores singulares de matrices aleatorias (HTSR α, eRank de Von Neumann) como certificado de ausencia de colapso de representación. La model card menciona además overlays LoRA de rango 64 intercambiables en caliente (O(1), conmutación inferior a 0,005 ms) para especialización por superficies (Cypher, SQL, Rust) sin interferencia cruzada.

## Capacidades

- Generación de código en Python y Rust, con soporte de reparación de errores de compilación (compiler-repaired).
- Generación de consultas SQL (incluye sintaxis `GRAPH_TABLE` de ISO PGQ).
- Generación de consultas OpenCypher y GPML para el motor Samyama Graph.
- Soporte de extensiones de grafo/vector/optimización (`algo.*`, `$query_vec`, `Rao`, `MCP`).
- Razonamiento multi-paso y resolución de tareas de código con búsqueda (Search-TTC).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente: soporte de pipelines NLQ (lenguaje natural a consulta) y servidor `shoonya-nlq-server` con protocolos Ollama y OpenAI.
- Capacidades multilingües: limitadas a inglés y lenguajes de código/consulta; no se documentan otros idiomas naturales.
- Modo thinking: no disponible.
- Capacidades de visión o audio: no disponibles.
- Interpretabilidad mecanicista integrada mediante telemetría espectral (HTSR α, eRank).

## Casos de uso

- Generación de consultas Cypher para bases de datos de grafos: el modelo traduce lenguaje natural a OpenCypher sobre esquemas definidos, con validación mediante Schema-FSM y verificación MVCC, adecuado para pipelines de NLQ en producción (92,50% en RealKG-NLQ-160 según la model card).
- Generación de SQL en aplicaciones de análisis: produce consultas SQL y sintaxis ISO PGQ `GRAPH_TABLE`, integrable en herramientas de BI o asistentes de datos (64,00% en SQL-Bench-100 para la variante 1.3B).
- Asistente de código Python en editores: completa funciones y repara errores de indentación gracias a los tokens BPE atómicos y al entrenamiento en HumanEval/MBPP.
- Reparación de código Rust en CI/CD: detecta y corrige errores de compilación (HumanEvalFix-Rust con mejora de 3,3x), útil como paso de auto-reparación en pipelines.
- Servidor de consultas en lenguaje natural autoalojado: despliegue mediante `shoonya-nlq-server` con endpoints compatibles con Ollama y OpenAI, para equipos que necesitan privacidad y bajo coste.
- Enrutamiento de consultas sobre múltiples superficies (grafo, SQL, GPML): el router Tier-0 en proceso resuelve 36/36 tareas InProc-36 con 0% de fuga, útil en plataformas de datos que combinan varios motores.
- Investigación en interpretabilidad mecanicista: los certificados espectrales y la telemetría permiten estudiar la dinámica de representaciones en modelos pequeños.
- Despliegue en hardware de consumo: con ~404M parámetros y cuantización GGUF Q8_0, cabe en GPUs de gama media para prototipos y demos.

## Benchmarks y rendimiento

| Benchmark | Shoonya-Code-1.3B-v2.1 | Shoonya-Code-350M | Referencia |
|---|---|---|---|
| HumanEval (Search-TTC) | 31,10% (51/164) | 26,22% | no disponible |
| MBPP-Sanitized v2.0 | 38,13% (98/257) | 33,85% | no disponible |
| Rustc-Exec-64 (LoRA Rank-64) | 31,25% | 26,56% | SmolLM2-360M-Instruct: 15,63% |
| HumanEvalFix-Rust | 20,73% (34/164) | 20,73% | no disponible |
| HumanEval-Rust | 12,20% | no disponible | no disponible |
| Samyama-Rust-Systems-100 | 22,00% | 27,00% | no disponible |
| SQL-Bench-100 | 64,00% | 51,00% | no disponible |
| PGQ-Bench-50 | 58,00% | 70,00% | no disponible |
| RealKG-NLQ-160 | 92,50% (148/160) | 80,63% (129/160) | no disponible |
| GPML-Bench-100 v2 (NLQ 51..100) | 100,00% (50/50) | 70,00% | no disponible |
| Cypher-Bench-100 | 50,00% muestreado / 36,00% puro | 22,00% | no disponible |
| Samyama-Ext-Bench-60 | 76,67% | 66,67% | no disponible |
| Samyama-InProc-36 | 100,00% | 100,00% | no disponible |

Los datos corresponden a las variantes Code/Cypher de la familia, no necesariamente al checkpoint de ~404M del repositorio consultado. No se han publicado resultados específicos para el checkpoint `VaidhyaMegha/Shoonya` de 403.972.096 parámetros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,8 GB para los pesos de un modelo de ~404M; en cuantización Q8_0, en torno a 0,4-0,5 GB; en Q4, alrededor de 0,25 GB (estimaciones basadas en el recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas para este tamaño.
- Cabe holgadamente en GPUs de consumo (GTX 1650, RTX 3050, etc.) y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (compatible vía `shoonya-nlq-server` con `POST /api/generate`), servidor compatible con OpenAI (`POST /v1/chat/completions`), PyTorch nativo, GGUF Q8_0 disponible.
- Latencia y throughput: la model card reporta TTFT de 179,31 µs en el benchmark TattvaArena (23,32x de aceleración zero-copy) para variantes mayores; para el checkpoint de ~404M no se especifican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Shoonya (~404M) | 403,97M | no disponible | Apache 2.0 | Código + grafos (Cypher, SQL, GPML) | Hugging Face, GGUF |
| SmolLM2-360M-Instruct | 360M | no disponible | Apache 2.0 | Propósito general | Hugging Face |
| Qwen2.5-Coder-0.5B | ~494M | 32K (típico) | Apache 2.0 | Código | Hugging Face |
| CodeGemma-2B | 2B | 8K | Gemma license | Código | Hugging Face |

La comparación directa con SmolLM2-360M-Instruct aparece en la model card para Rustc-Exec-64 (26,56% frente a 15,63%). Para el resto de alternativas no se dispone de comparaciones publicadas en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint del repositorio (~404M) no cuenta con benchmarks publicados propios en la información disponible; los resultados citados corresponden a otras variantes de la familia.
- Idiomas naturales limitados a inglés; no se documenta soporte de castellano ni de otros idiomas.
- Especialización muy estrecha: el rendimiento en tareas generales de lenguaje natural fuera de código y grafos no está caracterizado.
- Riesgo de alucinación en la generación de consultas Cypher/SQL/GPML cuando el esquema no está bien definido; la model card mitiga esto con Schema-FSM y verificación MVCC, pero requiere integrar esos componentes.
- La longitud de contexto no se especifica, lo que impide planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el ecosistema de herramientas asociado (Samyama Graph, `shoonya-nlq-server`) puede tener condiciones propias no detalladas.
- El tamaño del repositorio (46,7 GB) sugiere que incluye múltiples checkpoints y artefactos, no solo el modelo de ~404M; conviene verificar qué ficheros se descargan.
- La instrumentación espectral y las afirmaciones de la model card (porcentajes, certificados) no han sido verificadas de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaidhyaMegha/Shoonya
- Dataset Samyama GPML Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-gpml-bench
- Dataset Samyama RealKG NLQ Bench: https://huggingface.co/datasets/VaidhyaMegha/samyama-realkg-nlq-bench
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
