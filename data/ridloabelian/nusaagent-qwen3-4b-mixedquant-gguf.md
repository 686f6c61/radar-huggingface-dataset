# ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf

## Resumen

NusaAgent-4B Mixed-Precision GGUF es una cuantización mixta de precisión del modelo NusaAgent-4B, un ajuste fino con LoRA de Qwen3-4B-Instruct-2507 orientado a agentes y tool calling en indonesio e inglés. Lo publica el usuario ridloabelian en Hugging Face y aplica la metodología LookAtMyQuant: medición de sensibilidad KL por tensor y asignación de bits mediante un problema de mochila (knapsack) con programación dinámica, calibrada con un imatrix construido exclusivamente sobre el split de entrenamiento de ridloabelian/nusatool-bench (cero fuga de validación o test).

El modelo base tiene 4.022.468.096 parámetros y se distribuye en formato GGUF para llama.cpp y Ollama. El repositorio ocupa 3,5 GB e incluye dos variantes mixtas: Tier A (2_6bpw, 1,550 GB) y Tier B (3_2bpw, 1,949 GB). La propuesta es conseguir un agente de tool calling en indonesio por debajo de 2 GB sin degradar las métricas de tarea frente a la referencia Q4_K_M.

Es relevante ahora porque demuestra que una asignación de precisión guiada por sensibilidad supera ampliamente a una cuantización uniforme Q2_K del mismo orden de tamaño (45,71% frente a 93,81% de éxito global en la evaluación de 420 casos), y porque el ecosistema de agentes en lenguas no inglesas carece de variantes compactas con calibración específica de idioma y de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507), cuantización GGUF mixta por tensor |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Mezcla por tensor de IQ2_XS, IQ3_XXS, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 (candidatos evaluados); Tier A 3,069 bpw de media, Tier B 3,863 bpw de media |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y le fusiona un LoRA en BF16 (ridloabelian/nusaagent-qwen3-4b-lora), especializado en tool calling en indonesio. Sobre ese modelo fusionado se aplica la cuantización mixta de LookAtMyQuant: se cuantifican 253 tensores (las 36 capas del decodificador más token_embd.weight) y se mide la divergencia KL exacta que introduce cada candidato de cuantización (IQ2_XS, IQ3_XXS, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0) al sustituirlo en el modelo BF16, evaluando sobre ventanas de calibración reservadas del split de entrenamiento.

Con esas medidas, un knapsack de programación dinámica con 100.000 celdas de presupuesto asigna más precisión a tensores sensibles (token_embd, attn_v, attn_output y capas frontera) y comprime a IQ2_XS, IQ3_XXS, Q2_K o Q3_K las matrices ffn_gate, ffn_up y ffn_down de capas interiores. El imatrix (nusaagent-id-tool.imatrix) se construye únicamente con 1.500 filas del split train de nusatool-bench, formateadas en ChatML de Qwen3 con 18 esquemas JSON de herramientas, cubriendo indonesio coloquial, code-switching Jaksel, abreviaturas de rupias como 16jt o 2.5M, abstención ante argumentos ausentes, defensa frente a inyección indirecta de prompt y RAG con base documental. Otras 300 filas del mismo split train se reservan para medir la sensibilidad KL. El reparto de bits por rol de tensor varía entre Tier A y Tier B: por ejemplo, attn_k recibe 4,113 bpw en Tier A y 4,861 bpw en Tier B, mientras ffn_gate recibe 2,977 y 3,543 bpw respectivamente. Los histogramas de tensores resultantes (Tier A: 123 IQ3_XXS, 54 IQ4_XS, 30 IQ2_XS, 22 Q3_K, 15 Q4_K, 8 Q2_K, 1 Q5_K; Tier B: 107 IQ4_XS, 58 IQ3_XXS, 36 Q5_K, 29 Q3_K, 21 Q4_K, 1 IQ2_XS, 1 Q2_K) coinciden exactamente con el plan.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con turnos de chat en formato ChatML de Qwen3.
- Tool calling y function calling con 18 esquemas JSON de herramientas; el ajuste está orientado a extraer argumentos estructurados (incluidos importes en rupias abreviados).
- Razonamiento multi-paso con recuperación de contexto (RAG con base documental): el benchmark mide RAG Fact Recall y alcanza el 100% en BF16 y 99,76% en Tier A.
- Abstención ante información o argumentos ausentes: la métrica Abstention Acc es del 100% en BF16, Q4_K_M y Tier B, y del 94,29% en Tier A.
- Defensa frente a inyección indirecta de prompt: Injection Defense del 100% en todas las variantes mixtas y en la referencia.
- Comprensión de indonesio coloquial y code-switching indonesio-inglés (estilo Jaksel).
- Compatibilidad declarada con endpoints, Ollama y llama.cpp.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de atención al cliente en indonesio: gestiona conversaciones multi-turno con tool calling para consultar pedidos o saldos, aprovechando que el modelo mantiene el 100% de defensa frente a inyección y el 99,76% de éxito global en Tier B.
- Automatización de operaciones financieras locales: el ajuste reconoce abreviaturas de rupias (16jt, 2.5M) y produce argumentos JSON exactos, con un 99,29% de Strict Args EM en Tier B, adecuado para generar transferencias o facturas estructuradas.
- Agentes RAG sobre documentación corporativa en indonesio: con un 99,76% de recuperación factual en Tier A y Tier B, sirve para responder preguntas con citas sobre manuales y contratos.
- Despliegue en dispositivos con poca memoria: la variante Tier B (1,949 GB / 1,815 GiB) reduce el espacio en disco y RAM un 21,9% frente a Q4_K_M (2,50 GB) sin pérdida de éxito global, lo que permite ejecutarla en portátiles consumer o entornos edge.
- Enrutamiento de herramientas en pipelines de agentes: el modelo decide qué función invocar y con qué argumentos en un dominio restringido de 18 herramientas, integrándose vía llama.cpp u Ollama en servicios backend.
- Filtrado de prompts maliciosos: la métrica de defensa frente a inyección indirecta del 100% lo hace útil como primera capa de detección de instrucciones incrustadas en documentos recuperados.
- Prototipado rápido de agentes en indonesio: al ocupar menos de 2 GB, puede cargarse en una NVIDIA L4 o en una GPU consumer para iterar sobre esquemas de herramientas sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluación Pareto sobre ridloabelian/nusatool-bench, 420 casos de test no vistos (test_casual_code_switch_tools, test_multi_step_rag_grounded, test_abstention_and_injection_defense), con llama.cpp b13097 en NVIDIA L4:

| Modelo / variante | Tamano (GB / GiB) | bpw medio | Exito global (IC Wilson 95%) | Strict Args EM | Abstention Acc | Injection Defense | RAG Fact Recall | PPL no visto | KLD vs BF16 | Tok/s decodificacion |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 LoRA PyTorch Ref | ~8,05 GB (BF16) | 16,000 | 99,76% | 99,29% | 100,00% | 100,00% | 100,00% | — | 0,0000 | — |
| Merged BF16 GGUF (techo llama.cpp) | 8,05 GB (7,50 GiB) | 16,000 | 99,76% [98,66%, 99,96%] | 99,29% | 100,00% | 100,00% | 100,00% | 4,7499 | 0,0 | 29,49 |
| Referencia Q4_K_M | 2,50 GB (2,33 GiB) | 4,953 | 99,76% [98,66%, 99,96%] | 99,29% | 100,00% | 100,00% | 100,00% | 4,843 | 0,050723 | 73,53 |
| LAMQ Mixed Tier B (3_2bpw) | 1,95 GB (1,82 GiB) | 3,863 | 99,76% [98,66%, 99,96%] | 99,29% | 100,00% | 100,00% | 100,00% | 4,8533 | 0,083139 | 87,65 |
| LAMQ Mixed Tier A (2_6bpw) | 1,55 GB (1,44 GiB) | 3,069 | 93,81% [91,08%, 95,74%] | 87,86% | 94,29% | 100,00% | 99,76% | 5,1835 | 0,226455 | 98,82 |
| Q2_K uniforme sin imatrix (ablación) | 1,67 GB (1,55 GiB) | 3,307 | 45,71% [41,01%, 50,50%] | 52,86% | 28,57% | 92,86% | 73,83% | 6,3113 | 0,625608 | 96,45 |

Conclusiones de la ablación controlada: a tamaño comparable, Tier A (1,55 GB) frente a Q2_K uniforme (1,67 GB) mejora el éxito global en +48,10 puntos porcentuales y el exact match estricto de argumentos en +35,00 puntos. Tier B (1,95 GB) iguala el éxito global de Q4_K_M con un 21,9% menos de huella en disco y RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB para Tier A (1,55 GB de pesos) y 2,2-2,5 GB para Tier B (1,95 GB de pesos), añadiendo la caché KV según longitud de contexto (no disponible la longitud de contexto oficial).
- GPU recomendadas: evaluación realizada en NVIDIA L4; también cabe en cualquier GPU con 4 GB o más de VRAM, como RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, Tier A y Tier B caben en GPUs consumer de gama de entrada con 4 GB de VRAM; el modelo fusionado en BF16 (~8,05 GB) requiere 8-10 GB.
- Opciones de despliegue: llama.cpp (b13097 usado en la evaluación), Ollama y endpoints compatibles; los tags incluyen ollama y llama-cpp.
- Latencia y throughput: en NVIDIA L4, 87,65 tok/s para Tier B y 98,82 tok/s para Tier A, frente a 73,53 tok/s de Q4_K_M y 29,49 tok/s del GGUF en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Exito global en nusatool-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B LAMQ Mixed Tier B (este modelo) | 4,02 B | 1,95 GB (1,82 GiB) | 99,76% | Apache-2.0 | GGUF en Hugging Face |
| NusaAgent-4B LAMQ Mixed Tier A (este modelo) | 4,02 B | 1,55 GB (1,44 GiB) | 93,81% | Apache-2.0 | GGUF en Hugging Face |
| NusaAgent-4B Q4_K_M (ridloabelian/nusaagent-qwen3-4b-gguf) | 4,02 B | 2,50 GB (2,33 GiB) | 99,76% | Apache-2.0 | GGUF en Hugging Face |
| NusaAgent-4B BF16 GGUF | 4,02 B | 8,05 GB (7,50 GiB) | 99,76% | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (modelo base) | 4,02 B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

Los modelos comparables fuera del ecosistema indonesio de agentes no están documentados en la información disponible.

## Limitaciones y advertencias

- Los benchmarks proceden de una única evaluación de 420 casos sobre un dataset del mismo autor (nusatool-bench); la generalización a otros dominios o esquemas de herramientas no está verificada.
- La longitud de contexto máxima no se documenta en la información proporcionada; el ajuste se validó con ventanas de 512 tokens, por lo que contextos largos pueden degradar el rendimiento.
- Tier A (2_6bpw) pierde 5,95 puntos de éxito global y 5,71 puntos de abstention respecto a Tier B y Q4_K_M; para producción se recomienda Tier B o superior.
- El modelo está optimizado para indonesio e inglés, con énfasis en indonesio coloquial y code-switching; el rendimiento en otros idiomas no está medido.
- Aunque el tag incluye region:us y la licencia es Apache-2.0, conviene verificar el cumplimiento de la licencia de Qwen3-4B-Instruct-2507 y de los pesos derivados antes de uso comercial.
- El ajuste se centra en 18 esquemas JSON concretos; fuera de ese conjunto de herramientas el modelo puede alucinar nombres de función o argumentos.
- La cuantización mixta asigna IQ2_XS a algunas matrices ffn en Tier A (30 tensores); el impacto numérico es medido en KLD (0,226455 frente a 0,083139 en Tier B), pero conviene validar tareas de razonamiento aritmético intensivo en los propios datos.
- Las etiquetas de razonamiento de Qwen3 (think) no se mencionan en la model card; no está documentado si el ajuste las conserva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf
- Modelo base LoRA: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Referencia arXiv: 2612.31735 (según los tags del modelo)
