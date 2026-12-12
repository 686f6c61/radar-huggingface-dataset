# sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF

## Resumen

Gemma4-E2B-Turkish-Legal-QA-v4 es un ajuste fino del modelo base `google/gemma-4-E2B-it` de Google, especializado en derecho turco y distribuido en formato GGUF por el usuario sinanelms. El modelo se ha entrenado mediante LoRA sobre 24.000 registros del dataset `sinanelms/hukukisorularV2`, que cubre diez códigos legales turcos fundamentales (TBK, TMK, TCK, HMK, CMK, İİK, TTK, İYUK, İşK y la Constitución de 2709), y está pensado como el modelo principal de un asistente RAG jurídico local en turco.

El modelo parte de una arquitectura transformer con aproximadamente 4.628 millones de parámetros totales, aunque no se especifica en la información disponible si se trata de una arquitectura MoE ni el número de parámetros activos. Se distribuye únicamente en cuantizaciones Q8_0 y Q5_K_M, con tamaños de 4,95 GB y 3,62 GB respectivamente, lo que permite su ejecución tanto en GPU de consumo como en CPU.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable localmente para tareas de question answering jurídico en turco, con resultados medidos en benchmarks propios (RAG local, TRLawBench y un conjunto de evaluación de 1.000 preguntas) que lo sitúan en un rango competitivo frente a modelos de 4B como Qwen3-4B o Domyn-Edge-4B en configuraciones con y sin RAG. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E2B-it); no se especifica si es MoE o denso |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó max_seq_len=1536; la inferencia documentada usa --ctx 8192) |
| Tipos de cuantizacion | Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `google/gemma-4-E2B-it` mediante LoRA con rango 64, alpha 128 y dropout 0,05, aplicado únicamente a las capas de lenguaje. El entrenamiento se realizó durante 750 pasos con batch efectivo de 32, longitud máxima de secuencia de 1536 tokens y tasa de aprendizaje 1e-4, sobre una NVIDIA A100 con un pico de VRAM de 34,76 GB y una duración total de 3.051,98 segundos.

El conjunto de entrenamiento consta de 24.000 registros con un control de fugas declarado de cero (se excluyeron 3.222 preguntas prohibidas de test, validación y benchmarks). Se compone de 21.500 ejemplos de repetición equilibrada y estratificada (aproximadamente 1.791 preguntas-respuesta por cada uno de los diez códigos legales turcos), 1.570 ejemplos de QA jurídico limpio con ponderación 2x sobre 785 registros y 930 ejemplos sintéticos de razonamiento y prevención de alucinaciones con pares de polaridad sí/no y explicaciones justificadas. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas de derecho turco sobre diez códigos legales fundamentales.
- Razonamiento jurídico multi-paso, incluyendo modo de análisis profundo (deep analysis) documentado en las evaluaciones.
- Preguntas de opción múltiple (MCQ) y preguntas de polaridad sí/no con justificación.
- Generación con citas de fuente (RAFT), con métricas de exactitud de artículo legal.
- Integración en pipelines RAG (retrieval-augmented generation) como modelo generador principal.
- Capacidad de prevención de alucinaciones mediante ejemplos sintéticos de entrenamiento.
- Soporte de etiquetas think para modos de razonamiento (según los resultados `-think` reportados).
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades multilingües más allá del turco.

## Casos de uso

- Asistente RAG jurídico local: el modelo actúa como generador principal en un pipeline de recuperación sobre corpus legales turcos, con un tiempo medio de respuesta en GPU de 2,36 segundos con cuantización Q8_0, adecuado para consultas interactivas.
- Consulta de artículos legales concretos: dado que el modelo logra un Exact Art F1 de 0,512 en QA abierto y 0,627 en generación con fuente, puede emplearse para localizar y citar artículos específicos de códigos como TBK o TCK.
- Preguntas de opción múltiple para formación jurídica: con un 80,77 % de acierto en MCQ en el conjunto de validación interno, sirve para generar y evaluar preguntas tipo test en entornos de estudio del derecho turco.
- Verificación de polaridad normativa: el 79,17 % de acierto en preguntas sí/no permite usarlo para comprobar si una afirmación jurídica es correcta o incorrecta, con justificación.
- Despliegue en CPU para portátiles: con Q5_K_M alcanza 15,57 tok/s en un Ryzen 7 5700X, lo que lo hace viable para asistentes jurídicos offline en equipos sin GPU dedicada.
- Integración en Ollama o llama.cpp: al distribuirse en GGUF, puede desplegarse directamente en entornos locales con `llama.cpp` u Ollama para prototipos de asistentes legales sin conexión.
- Filtrado y pre-análisis de consultas jurídicas: con la versión sin RAG alcanza un 70,62 % en el benchmark de 200 preguntas, por lo que puede emplearse como primera capa de clasificación o triaje antes de derivar a un sistema con recuperación.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark abierto de 200 preguntas held-out (`sinanelms/turkish-legal-tum-hukuk-bench`):

| Modelo y modo | Puntuación % | BGE-M3 coseno | Recall artículo % | Alucinación artículo % | Cobertura de elementos % | Higiene % |
|---|---:|---:|---:|---:|---:|---:|
| qwen3-4b-2507-v4-q5_k_m (Hybrid RAG v2) | 81,89 | 0,8308 | 71,92 | 27,17 | 73,09 | 99,65 |
| domyn-edge-4b-v1-q5_k_m (Hybrid RAG v2) | 81,26 | 0,8293 | 73,75 | 25,42 | 68,05 | 99,40 |
| qwen3-4b-2507-v6-q5_k_m (Hybrid RAG v2) | 80,18 | 0,8206 | 71,83 | 29,50 | 68,89 | 99,85 |
| gemma4-e2b-v4-q8_0-think (Hybrid RAG v2) | 79,11 | 0,8202 | 70,29 | 33,65 | 67,40 | 99,70 |
| qwen3-4b-2507-v5-q5_k_m (Hybrid RAG v2) | 78,33 | 0,8131 | 68,00 | 25,75 | 64,66 | 99,25 |
| gemma4-e2b-v4-q8_0-think (No-RAG) | 70,62 | 0,7945 | 50,08 | 45,25 | 54,80 | 98,65 |
| domyn-edge-4b-v1-q5_k_m (No-RAG) | 70,54 | 0,7994 | 49,29 | 45,50 | 53,85 | 98,45 |
| qwen3-4b-2507-v4-q5_k_m (No-RAG) | 69,39 | 0,7906 | 48,29 | 44,33 | 52,69 | 97,65 |

Resultados en el benchmark Master-1000 (`sinanelms/turkish-legal-eval-master-1000`, 1.000 preguntas):

| Puesto | Modelo y modo | Puntuación general | BGE-M3 coseno | Recall artículo | Captura adversarial (39) | Velocidad (tok/s) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | qwen3-4b-2507-v4-q5_k_m (hybrid-rag) | 77,76 | 0,8319 | 51,89 | 35,90 (14/39) | 70,6 |
| 2 | qwen3-4b-2507-v6-q5_k_m (hybrid-rag) | 74,79 | 0,8185 | 50,28 | 20,51 (8/39) | 67,7 |
| 3 | domyn-edge-4b-v1-q5_k_m (no-rag) | 71,04 | 0,8142 | 45,10 | 30,77 (12/39) | 74,0 |
| 4 | qwen3-4b-2507-v4-q5_k_m (no-rag) | 70,99 | 0,8109 | 44,95 | 30,77 (12/39) | 79,1 |
| 5 | qwen3-4b-2507-v6-q5_k_m (no-rag) | 68,53 | 0,7996 | 43,06 | 25,64 (10/39) | no disponible |

Resultados adicionales reportados por el autor:

| Prueba | Resultado |
|---|---|
| Pérdida de validación / PPL / BPB (Stage 2) | 3,3333 → 1,3201 (PPL 28,03 → 3,74; BPB 1,3831 → 0,5478) |
| MCQ Stage 2 (26 preguntas) | 21/26 (80,77 %) |
| Sí/No Stage 2 (24 preguntas) | 19/24 (79,17 %) |
| QA abierto Stage 2 | Token F1 0,270; Law F1 0,773; Exact Art F1 0,512 |
| Generación con fuente (RAFT) | Token F1 0,290; Exact Art F1 0,627 |
| RAG local (217 abiertas + 26 MCQ, Q8_0) | Cobertura 0,769; Token F1 0,412; captura de artículo 0,729; Sí/No 33/41; tiempo medio GPU 2,36 s |
| TRLawBench (97 MCQ, Q8_0) | Sin fuente y sin análisis profundo 30/97; sin fuente con análisis 37/97; con RAG y análisis 49/97 (50,52 %) o 51/97 con parser flexible |

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 6 GB o más de VRAM para uso como asistente RAG por defecto; Q5_K_M está orientado a entornos con poca VRAM, portátiles y CPU.
- GPU recomendadas: el autor documenta pruebas en RTX 5070; por tamaño, cabe en GPUs de consumo con 6-8 GB o más (RTX 3060, 4060, 4070, 5070). El entrenamiento se realizó en A100, pero la inferencia no requiere GPU de datacenter.
- CPU: funciona en CPU; con un AMD Ryzen 7 5700X alcanza 15,57 tok/s con Q5_K_M y 11,61 tok/s con Q8_0 usando `-cram 0 --ctx 8192`.
- Consumo de memoria del asistente RAG completo: pico de RSS de árbol de 7,453 GiB con Q5_K_M y 8,059 GiB con Q8_0.
- Opciones de despliegue: llama.cpp y Ollama (etiquetas del repositorio); también es compatible con endpoints según los tags.
- Latencia: tiempo medio de respuesta en GPU de 2,36 s para el asistente RAG con Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación Master-1000 (con RAG) | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma4-E2B-Turkish-Legal-QA-v4 | 4,63 B | no disponible | no disponible (79,11 % en bench de 200) | Apache 2.0 | GGUF |
| qwen3-4b-2507-v4 | ~4 B | no disponible | 77,76 % | no disponible en la información | GGUF (q5_k_m) |
| domyn-edge-4b-v1 | ~4 B | no disponible | 71,04 % (no-rag) | no disponible en la información | GGUF (q5_k_m) |
| qwen3-4b-2507-v6 | ~4 B | no disponible | 74,79 % | no disponible en la información | GGUF (q5_k_m) |

En el benchmark de 200 preguntas con Hybrid RAG v2, el modelo de esta ficha obtiene 79,11 %, por debajo de qwen3-4b-2507-v4 (81,89 %) y domyn-edge-4b-v1 (81,26 %), pero por encima de qwen3-4b-2507-v5 (78,33 %). En modo sin RAG, con 70,62 %, supera ligeramente a domyn-edge-4b-v1 (70,54 %) y a qwen3-4b-2507-v4 (69,39 %). Su ventaja principal es el tamaño reducido (4,63 B) y la licencia Apache 2.0.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en turco; no se documenta soporte de otros idiomas.
- La tasa de alucinación de artículo legal es elevada: 33,65 % con RAG y 45,25 % sin RAG en el benchmark de 200 preguntas; las citas deben verificarse siempre contra la fuente.
- El Exact Art F1 en QA abierto es de 0,512 y el Token F1 de 0,270, lo que indica margen de mejora en la precisión literal de las respuestas.
- El contexto máximo no está especificado; el entrenamiento usó 1536 tokens y las pruebas de inferencia 8192, por lo que no hay garantía de calidad más allá de ese rango.
- El rendimiento en TRLawBench con RAG es del 50,52 %, lo que refleja dificultad en preguntas de opción múltiple complejas.
- No se documentan sesgos específicos más allá de los inherentes al corpus legal turco y al modelo base.
- Aunque la licencia es Apache 2.0, el uso en producción jurídica requiere supervisión humana y validación contra textos legales oficiales.
- El repositorio solo ofrece dos cuantizaciones (Q8_0 y Q5_K_M); no hay versiones de menor precisión para entornos muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Benchmark de 200 preguntas: `sinanelms/turkish-legal-tum-hukuk-bench` (referenciado en la model card)
- Benchmark Master-1000: `sinanelms/turkish-legal-eval-master-1000` (referenciado en la model card)
- Verificación de integridad: `SHA256SUMS.txt` en el repositorio del modelo
