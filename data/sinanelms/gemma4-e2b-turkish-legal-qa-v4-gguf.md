# sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF

## Resumen

Gemma4-E2B-Turkish-Legal-QA-v4 es un ajuste fino del modelo base `google/gemma-4-E2B-it` orientado a preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario independiente `sinanelms` y se distribuye exclusivamente en formato GGUF, pensado para su uso con llama.cpp y Ollama. El modelo resuelve un problema concreto: ofrecer un asistente legal en turco que pueda ejecutarse de forma local sobre hardware de consumo, sirviendo como motor principal de un pipeline RAG juridico.

El ajuste se realizo mediante LoRA (`r=64`, `alpha=128`, `dropout=0.05`) sobre las capas de lenguaje del modelo base, con 24.000 registros de entrenamiento muestreados de forma estratificada y con control de fuga de datos (cero solapamiento con 3.222 preguntas reservadas de test, validacion y benchmarks). El resultado se convirtio a GGUF en dos cuantizaciones: Q8_0 (4,95 GB) y Q5_K_M (3,62 GB).

Con 4.628.569.635 parametros totales, el modelo esta disenado para inferencia local: en una RTX 5070 con Q8_0 reporta una latencia media de 2,36 segundos por respuesta en el pipeline RAG, y en CPU (Ryzen 7 5700X) alcanza 15,57 tok/s con Q5_K_M y 11,61 tok/s con Q8_0. La licencia es Apache 2.0 y el unico idioma declarado es el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-E2B-it); no se detalla en la model card |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en los ejemplos de uso se configura `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (4,95 GB) y Q5_K_M (3,62 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `SHA256SUMS.txt` para verificacion de integridad |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer decoder-only de aproximadamente 4.600 millones de parametros. El ajuste fino se aplico mediante LoRA (`r=64`, `lora_alpha=128`, `lora_dropout=0.05`) restringido a las capas de lenguaje, con 750 pasos, batch efectivo de 32, longitud maxima de secuencia de 1536 y learning rate de 1e-4. El entrenamiento se ejecuto en una NVIDIA A100 durante 3.051,98 segundos, con un pico de VRAM de 34,76 GB.

El dataset de entrenamiento (`sinanelms/hukukisorularV2`) consta de 24.000 registros con un control de fuga explicito (`leaks = 0`, excluyendo 3.222 preguntas prohibidas de test, validacion y benchmarks). Su composicion es: 21.500 ejemplos de repeticion balanceada por capas, extraidos de 10 leyes turcas fundamentales (TBK 6098, TMK 4721, TCK 5237, HMK 6100, CMK 5271, IIK 2004, TTK 6102, IYUK 2577, IsK 4857 y Anayasa 2709), con aproximadamente 1.791 pares pregunta-respuesta por ley mas un pool general; 1.570 ejemplos de QA juridico limpio con ponderacion x2 (785 registros duplicados); y 930 ejemplos sinteticos de razonamiento y prevencion de alucinaciones, con pares de polaridad si/no y explicaciones justificadas. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en turco, orientada a consultas juridicas.
- Respuesta a preguntas de derecho turco sobre 10 codigos y leyes fundamentales.
- Razonamiento juridico multi-paso mediante un modo "think" (etiquetas think) que mejora los resultados en analisis de casos y articulos.
- Modo "NoThink" para respuestas mas rapidas, con menor rendimiento en tareas de caso.
- Generacion con citas de fuente en el marco del pipeline RAG (evaluacion tipo RAFT).
- Respuesta a preguntas de opcion multiple (MCQ) y de polaridad si/no.
- Integracion con pipelines RAG locales mediante recuperacion de articulos y reranking.
- Soporte de plantilla de chat embebida de Gemma 4 (requiere `--jinja` en llama.cpp).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con Ollama mediante Modelfile incluido.
- No se declaran capacidades de vision, audio ni tool calling.

## Casos de uso

- Asistente legal RAG local: el modelo actua como motor principal de un asistente juridico en turco que recupera articulos de una base de datos (`kanun_maddeleri.db`) y rerankea con `bge-reranker-v2-m3-turkish-legal`; en esta configuracion alcanza un 50,52% en TRLawBench con Q8_0 y responde en 2,36 segundos de media en GPU.
- Consulta de articulado concreto: permite responder preguntas del tipo "que condiciones exige el articulo 100 del CMK para dictar una orden de detencion", apoyandose en el entrenamiento balanceado sobre los 10 codigos turcos.
- Analisis de casos juridicos: con el modo think activado, obtiene un 70,00% en el benchmark Enes Vaka (100 casos), por lo que es adecuado para desglosar supuestos practicos y razonar sobre la normativa aplicable.
- Despliegue en portatil o CPU sin GPU: la cuantizacion Q5_K_M (3,62 GB) permite ejecutar el modelo en CPU a 15,57 tok/s, valido para prototipos, demos y entornos sin acelerador.
- Generacion aumentada con citas: en tareas RAFT obtiene un Exact Art F1 de 0,627, lo que lo hace util para producir respuestas que referencien articulos concretos dentro de un flujo con recuperacion.
- Filtrado y clasificacion de consultas juridicas: el modo NoThink logra un 78,00% en el benchmark Enes Bilgi (100 preguntas) y un 66,08% en MMLU Derecho (227 preguntas), adecuado para triaje rapido de consultas antes de derivarlas a un analisis profundo.
- Evaluacion academica y docente: responde a preguntas de opcion multiple de derecho turco (80,77% en el conjunto MCQ de Stage 2, 21/26), util para generar cuestionarios o material de estudio.
- Base para ajustes posteriores: su licencia Apache 2.0 y su formato GGUF permiten reutilizarlo como punto de partida en proyectos de IA juridica en turco.

## Benchmarks y rendimiento

Evaluacion Stage 2 (120 tareas y 500 ejemplos de validacion):

| Metrica | Antes | Despues |
|---|---:|---:|
| Validation loss | 3,3333 | 1,3201 |
| Perplejidad (PPL) | 28,03 | 3,74 |
| BPB | 1,3831 | 0,5478 |
| Loss in-domain | no disponible | 1,3137 |
| Loss unseen statute | no disponible | 1,3263 |

Otras metricas de Stage 2:

| Tarea | Resultado |
|---|---|
| MCQ | 21/26 (80,77%) |
| Si/No | 19/24 (79,17%) |
| QA abierta: Token F1 | 0,270 |
| QA abierta: Law F1 | 0,773 |
| QA abierta: Exact Art F1 | 0,512 |
| RAFT: Token F1 | 0,290 |
| RAFT: Exact Art F1 | 0,627 |

RAG local (217 preguntas abiertas + 26 MCQ, Q8_0):

| Metrica | Valor |
|---|---:|
| Cobertura de elementos esperados | 0,769 |
| Token F1 abierto | 0,412 |
| Tasa de captura de articulo | 0,729 |
| Si/No | 33/41 |
| Tiempo medio de respuesta en GPU | 2,36 s |

TRLawBench (97 preguntas MCQ, Q8_0):

| Configuracion | Aciertos |
|---|---:|
| Sin fuentes, analisis profundo desactivado | 30/97 |
| Sin fuentes, analisis profundo activado | 37/97 |
| RAG activo + analisis profundo (parser estandar) | 49/97 (50,52%) |
| RAG activo + analisis profundo (parser flexible) | 51/97 |

Benchmark de 649 preguntas de derecho turco no-OSYM:

| Modelo | Tipo | LawChatAI (No-RAG) | LC Recall / Hal% | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU Derecho (227) | Puntuacion general | Velocidad (tok/s) |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| google/gemma-4-E2B-it (base, Q8_0) | Base | 8,29% | 5,60% / 34,85% | 73,00% | 71,00% | 30,00% | 60,79% | 48,62% | 111,62 |
| Gemma4-E2B v4 (Think, Q8_0) | Stage 2 (24K) | 13,75% | 13,40% / 76,19% | 74,00% | 70,00% | 29,33% | 59,47% | 49,31% | 132,34 |
| Gemma4-E2B v4 (NoThink, Q8_0) | Stage 2 (24K) | 9,05% | 7,80% / 84,14% | 78,00% | 41,00% | 30,67% | 66,08% | 44,96% | 104,00 |

RAG LawChatAI HMK (72 casos, base de articulos + reranker turco legal, modo Think): recall de articulo obligatorio 7,94% (primero entre los modelos evaluados con RAG), tasa de alucinacion 87,84%, `parse_ok: 68/72`, velocidad 157,47 tok/s.

Rendimiento en CPU (AMD Ryzen 7 5700X, `-cram 0 --ctx 8192`): Q5_K_M 15,57 tok/s y Q8_0 11,61 tok/s en generacion; pico de RSS del arbol completo del asistente RAG de 7,453 GiB (Q5_K_M) y 8,059 GiB (Q8_0).

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB o mas para Q8_0 (4,61 GiB de pesos mas overhead de contexto); Q5_K_M cabe en torno a 4-5 GB.
- GPU probada por el autor: RTX 5070 (Q8_0 en GPU, 2,36 s de respuesta media).
- GPU recomendadas por rango: cualquier GPU consumer con 8 GB o mas para Q8_0 (RTX 3060 Ti/4060 Ti en adelante); Q5_K_M permite GPUs de 6 GB. Para entrenamiento se uso una A100 (pico de 34,76 GB).
- CPU: funciona sin GPU; medido a 11,61 tok/s (Q8_0) y 15,57 tok/s (Q5_K_M) en Ryzen 7 5700X. El pipeline RAG completo consume hasta 8,06 GiB de RAM con Q8_0.
- Despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 8192`) y Ollama (Modelfile incluido). No se mencionan vLLM ni TGI.
- Throughput: 132,34 tok/s (Think) y 104,00 tok/s (NoThink) medidos en el benchmark de 649 preguntas con Q8_0; 157,47 tok/s en el pipeline RAG LawChatAI.
- Latencia: 2,36 s de media por respuesta en GPU con Q8_0 dentro del asistente RAG local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento juridico turco | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma4-E2B-Turkish-Legal-QA-v4 (este) | 4,63 B | no disponible | 49,31% general (Think); 50,52% TRLawBench con RAG | Apache 2.0 | GGUF |
| google/gemma-4-E2B-it (base) | 4,63 B | no disponible | 48,62% general | Apache 2.0 (segun modelo base) | safetensors, GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara el modelo con su base `google/gemma-4-E2B-it`; no se aportan datos de otros ajustes legales turcos comparables.

## Limitaciones y advertencias

- Alucinacion de jurisprudencia: sin RAG, el modelo tiende a inventar numeros de sentencia y referencias; la model card lo advierte explicitamente. En el benchmark RAG LawChatAI la tasa de alucinacion reportada es del 87,84%.
- Dependencia del RAG: gran parte de los buenos resultados (50,52% en TRLawBench, 0,769 de cobertura) se obtienen solo con recuperacion activa; sin ella el rendimiento cae de forma notable.
- Modo think obligatorio para analisis de casos: en modo NoThink la puntuacion en Enes Vaka baja al 41,00% frente al 70,00% con think.
- Idioma unico: solo turco; no se declara soporte de castellano ni de otros idiomas.
- Ambito limitado a 10 leyes turcas; puede fallar en normativa no cubierta (aunque se reporta una loss en `unseen_statute` de 1,3263, similar a la in-domain).
- No es asesoramiento legal: no se indica validacion por juristas ni garantias de exactitud; no debe usarse como sustituto de consulta profesional.
- Contexto no documentado: la model card no especifica la longitud de contexto nativa; los ejemplos usan 8192 tokens, pero no se garantiza ese limite.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it`, cuyos terminos propios pueden anadir restricciones.
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Archivo de verificacion de integridad: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF/blob/main/SHA256SUMS.txt
- Cuantizacion Q8_0: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF/blob/main/Gemma4-E2B-Turkish-Legal-QA-v4-Q8_0.gguf
- Cuantizacion Q5_K_M: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF/blob/main/Gemma4-E2B-Turkish-Legal-QA-v4-Q5_K_M.gguf
