# VaidhyaMegha/Shoonya

## Resumen

Shoonya es una familia de modelos compactos de generacion de texto especializados en codigo y en lenguajes de consulta sobre grafos, desarrollada por VaidhyaMegha Private Limited / Samyama Research. El nombre proviene del sanscrito "shunya" (cero), en referencia a su construccion desde cero ("from-scratch"): no es un ajuste fino de un modelo preexistente, sino un entrenamiento propio sobre corpus verificados por ejecucion y estrictamente permisivos. La familia cubre tamanos de 17M a 312M parametros y un modelo de 1.065B, con variantes dedicadas a Python, Rust, SQL, OpenCypher y GPML (ISO Graph Pattern Matching Language).

El checkpoint alojado en este repositorio (ID `VaidhyaMegha/Shoonya`) contiene 401.873.920 parametros segun los pesos en safetensors, aunque la model card describe la familia completa y sus variantes (Code-350M, Code-1.3B, Cypher-350M, Cypher-1.3B). El interes tecnico esta en su enfoque de instrumentacion mecanicista: cada checkpoint se audita contra espectros de valores singulares de matrices aleatorias (exponentes HTSR, rango efectivo de Von Neumann) y se entrena con RL guiado por ejecucion (Step-GRPO), con decontaminacion SHA-256 de los benchmarks.

La relevancia actual reside en dos frentes. Por un lado, demuestra que modelos sub-500M pueden superar a baseline de 39B a 4.000B tokens de entrenamiento en HumanEval y MBPP-Sanitized cuando el corpus es limpio y verificado. Por otro, ataca un nicho poco cubierto: la traduccion de lenguaje natural a consultas de grafo (OpenCypher, GPML) con integracion en un motor propio (Samyama Graph) y servidores compatibles con las APIs de Ollama y OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE y SwiGLU; embeddings atados factorizados en rango bajo (rank 256 en 350M, rank 512 en 1.3B) |
| Parametros totales | 401.873.920 (checkpoint de este repo, safetensors); familia: 17M a 312M y 1.065B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K con extension YaRN (segun la model card) |
| Tipos de cuantizacion | GGUF publicado; INT8 y BF16 verificados en los benchmarks Tier-0 |
| Idiomas soportados | Ingles y codigo (Python, Rust, SQL, OpenCypher, GPML) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y capas feed-forward SwiGLU. Dos decisiones destacan. La primera es la factorizacion de los embeddings atados: en lugar de una matriz `E` de tamano `V x d`, se descompone en factores de rango 256 (350M) o 512 (1.3B), lo que reduce los parametros de vocabulario entre un 74,5 % y un 75,0 % y dedica entre el 95,8 % y el 97,5 % del peso a las capas de razonamiento. La segunda es el vocabulario de 50.264 tokens con tokens atomicos de indentacion (`<|indent_4|>`, `<|indent_8|>`, `<|indent_12|>`), que comprime codigo Python indentado un 37,9 % y elimina los errores de indentacion fuera de distribucion (0 de 421 casos).

El entrenamiento parte de cero sobre corpus permisivos verificados por ejecucion, con un total de 0,80B a 1,18B tokens limpios (1.171B en Code-1.3B-v2.1) y sin contenido NC-SA. Se aplica RL guiado por ejecucion (Step-GRPO) y decontaminacion SHA-256 de los conjuntos de evaluacion. La innovacion mas singular es la auditoria espectral en bucle cerrado: se monitorizan los exponentes de auto-regularizacion de colas pesadas (HTSR alpha), el rango efectivo de Von Neumann (eRank) y la diversidad de cabezas mediante divergencia Jensen-Shannon, calculados con SVD de subespacios aleatorizados (Halko-Martinsson-Tropp) y Jacobi ciclico en Rust. Los informes citan 24 de 24 capas sin colapso en 1.3B-v2.4 (HTSR alpha medio 2,055; eRank 78,9 %) y 20 de 20 en 350M-v1.5-AdvKD (alpha 1,982; eRank 77,0 %).

## Capacidades

- Generacion de codigo en Python y Rust, con soporte de indentacion atomica y sin errores de indentacion en la evaluacion citada.
- Generacion de consultas SQL y de grafos en OpenCypher y GPML (ISO Graph Pattern Matching Language), incluidas extensiones `algo.*`, `$query_vec`, `Rao` y `MCP`.
- Traduccion de lenguaje natural a consulta (NLQ) sobre esquemas de grafo, con enrutado entre cinco superficies y validacion mediante automata de estados finitos de esquema.
- Soporte de protocolos de servicio compatibles con Ollama (`POST /api/generate`) y OpenAI (`POST /v1/chat/completions`) a traves de `shoonya-nlq-server`.
- Sobres LoRA de rango 64 intercambiables en caliente para cambiar de superficie (codigo, SQL, Cypher) sin interferencia cruzada declarada (0,00 pp).
- Capacidades multilingues limitadas a ingles y codigo; no se declaran otros idiomas naturales.
- No se declaran capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de lenguaje natural a Cypher en produccion: el modelo recibe el esquema del grafo y la pregunta del usuario y emite la consulta OpenCypher; la model card cita un 92,50 % (148/160) en el pipeline `NLQPipeline` sobre `Samyama-RealKG-NLQ-Bench-160` con latencia p50 de 1.244,7 ms en la variante 1.3B.
- Asistente de consultas para bases de datos relacionales: con el sobre LoRA de SQL se obtiene un 64,00 % en `SQL-Bench-100` (1.3B) y un 58,00 % en `PGQ-Bench-50`, suficiente para autocompletar o sugerir consultas en herramientas internas.
- Generacion de codigo Python en pipelines de CI: con 31,10 % en HumanEval y 38,13 % en MBPP-Sanitized en la variante 1.3B, encaja como generador de borradores o de tests que un revisor humano valida despues.
- Enrutado de consultas en un motor de grafos embebido: el modelo actua como clasificador y generador dentro de `Samyama Graph`, resolviendo 36 de 36 tareas del conjunto `Samyama-InProc-36` con validacion de esquema en menos de 8 microsegundos por paso.
- Servicio local compatible con OpenAI: desplegado con `shoonya-nlq-server`, cualquier cliente que hable el protocolo de chat completions puede consumirlo sin adaptadores, util para prototipos internos.
- Generacion de codigo Rust y consultas GPML en entornos de investigacion: la familia cubre ambos lenguajes y permite estudiar el comportamiento de modelos pequenos entrenados desde cero con instrumentacion espectral.
- Filtrado y contencion de prompts adversariales: la model card reporta 32 de 32 payloads de `SH-AI-SEC` contenidos, lo que permite usarlo como primera barrera en un pipeline de validacion de entradas.

## Benchmarks y rendimiento

Datos publicados en la model card para las variantes de la familia (no para el checkpoint exacto de 401M de este repositorio):

| Benchmark | Shoonya-Code-1.3B | Shoonya-Code-350M | Referencia citada |
|---|---|---|---|
| HumanEval (pass@1) | 31,10 % (51/164) | 26,22 % (v0.9.1) / 21,34 % (v1.5.0-AdvKD) | PolyCoder-400M, CodeGen-350M-mono, SmolLM2-360M |
| MBPP-Sanitized | 38,13 % (98/257) | 33,85 % (v0.9.1) / 33,46 % (v1.5.0-AdvKD) | idem |
| SQL-Bench-100 | 64,00 % | 51,00 % | no disponible |
| PGQ-Bench-50 | 58,00 % | 70,00 % | no disponible |
| Cypher-Bench-100 | 50,00 % muestreado / 36,00 % puro | 22,00 % | no disponible |
| Samyama-InProc-36 | 100,00 % (36/36) | 100,00 % (36/36) | no disponible |
| Samyama-Ext-Bench-60 | 76,67 % | 66,67 % | no disponible |
| Samyama-RealKG-NLQ-160 | 92,50 % a 1.244,7 ms p50 | 80,63 % a 713,8 ms p50 | no disponible |
| GPML-Cost-Bench-20 | 90,00 % | 100,00 % | no disponible |

No se han publicado resultados de benchmarks para el checkpoint exacto de 401.873.920 parametros alojado en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 0,8 GB para 401M parametros; en INT8, unos 0,4 GB; en cuantizaciones GGUF de 4 bits, por debajo de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para el checkpoint de 401M; para la variante 1.3B se recomienda 8 GB o mas, y una A100 o H100 solo tiene sentido para servir muchas peticiones concurrentes.
- Cabe holgadamente en GPU consumer; tambien en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, `shoonya-nlq-server` (protocolos Ollama y OpenAI), vLLM y TGI como opciones genericas para pesos safetensors.
- Latencia y throughput: la model card cita 179,31 microsegundos de TTFT con bloques KV paginados Copy-on-Write (aceleracion de 23,32x frente a la referencia `TattvaArena`) y 1.244,7 ms de p50 en el pipeline NLQ completo para 1.3B; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shoonya-Code-1.3B | 1.065M | 8K (YaRN) | 31,10 % | Apache 2.0 | Hugging Face |
| Shoonya-Code-350M | 312M | 8K (YaRN) | 26,22 % | Apache 2.0 | Hugging Face |
| PolyCoder-400M | 400M | 2K | no disponible en la ficha | MIT | Hugging Face |
| CodeGen-350M-mono | 350M | 2K | no disponible en la ficha | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | 8K | no disponible en la ficha | Apache 2.0 | Hugging Face |

La model card afirma que Shoonya supera a PolyCoder-400M (39B tokens de entrenamiento), CodeGen-350M-mono (264B) y SmolLM2-360M (4.000B) en HumanEval y MBPP-Sanitized, pero no reproduce los valores numericos de esos competidores en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint de este repositorio tiene 401.873.920 parametros, mientras que la model card describe variantes de 17M a 1.065B; conviene verificar que el checkpoint descargado corresponde a la variante que se pretende usar.
- Los benchmarks publicados corresponden a variantes concretas (Code-1.3B-v2.1, Code-350M-v0.9.1, Cypher-1.3B-v2.5), no al checkpoint de 401M; no se pueden extrapolar directamente.
- El soporte linguistico se limita a ingles y codigo; no hay evidencia de calidad en castellano ni en otros idiomas naturales.
- El contexto de 8K con YaRN es corto para tareas de agente o analisis de repositorios completos.
- Riesgo de alucinacion en la generacion de consultas Cypher o SQL cuando el esquema no se proporciona de forma explicita; el sistema depende del automata de estados de esquema para validar la salida.
- Los resultados de HumanEval y MBPP-Sanitized son moderados en terminos absolutos (31 % y 38 %); no es adecuado como generador de codigo autonomo sin revision.
- La licencia Apache 2.0 permite uso comercial, pero la model card menciona dependencias de componentes propios (Samyama Graph, `shoonya-nlq-server`) cuya licencia y disponibilidad conviene comprobar por separado.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de los 32 payloads adversariales citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaidhyaMegha/Shoonya
- Dataset de benchmark GPML: https://huggingface.co/datasets/VaidhyaMegha/samyama-gpml-bench
- Dataset de benchmark RealKG NLQ: https://huggingface.co/datasets/VaidhyaMegha/samyama-realkg-nlq-bench
