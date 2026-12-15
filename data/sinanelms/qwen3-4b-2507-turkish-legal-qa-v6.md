# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v6 es un modelo de lenguaje de 4.022 millones de parametros especializado en derecho turco, desarrollado por el usuario sinanelms como un fine-tuning del modelo base Qwen/Qwen3-4B-Instruct-2507. Resuelve el problema de la baja calidad de respuestas juridicas en turco de los modelos generalistas, ofreciendo respuestas fundamentadas en legislacion turca, razonamiento juridico y capacidad de citar articulos legales concretos. Es relevante porque demuestra que un modelo de tamano medio (4B) puede superar a alternativas mas grandes en una tarea de dominio vertical cuando se entrena con datos curados y tecnicas de alineacion como DPO.

El modelo ha sido entrenado con aproximadamente 29.000 ejemplos de SFT (24K de Stage 2, 2.4K de Legal-NLI, SFT de Enes, 800 de Open-QA y 1K de RAG-Distractor) seguido de un ajuste DPO con TRL (lr=2e-6, beta=0.15, 1.500 pares) en precision BF16. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, y esta disponible en formato safetensors en Hugging Face, ademas de una version GGUF con cuantizaciones Q8_0, Q5_K_M y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (original), Q8_0, Q5_K_M, Q4_K_M (via GGUF) |
| Idiomas soportados | Turco (tr); el modelo base soporta multiples idiomas pero el fine-tuning esta orientado a turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.022 millones de parametros. El entrenamiento se realizo en dos fases: primero un SFT (supervised fine-tuning) con aproximadamente 29.000 ejemplos, y posteriormente un ajuste DPO (Direct Preference Optimization) con TRL usando una tasa de aprendizaje baja (2e-6), beta de 0.15 y 1.500 pares de preferencia. Los datos de entrenamiento provienen de los datasets sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark, lo que indica una mezcla de preguntas juridicas generales, inferencia de lenguaje natural legal y derecho laboral de extranjeros en Turquia.

La innovacion principal no reside en cambios arquitectonicos, sino en la metodologia de entrenamiento: el autor reporta un entrenamiento con "sifir test sizintili" (sin fuga de test) y una seleccion cuidadosa de datos que prioriza el razonamiento juridico (Legal-NLI) y la capacidad de citar articulos concretos. El ajuste DPO busca mejorar la alineacion con respuestas preferidas por expertos, reduciendo alucinaciones y mejorando la precision en la cita de normativa.

## Capacidades

- Generacion de texto en turco con registro juridico formal.
- Razonamiento juridico y respuesta a preguntas de derecho turco (derecho civil, laboral, penal, etc.).
- Inferencia de lenguaje natural legal (Legal-NLI): el modelo destaca especialmente en esta tarea, con un 74% de acierto en el benchmark correspondiente, superando al modelo base en mas de 15 puntos.
- Capacidad de citar articulos y leyes concretas (recall de articulos del 50,28% en el benchmark Master-1000 con Hybrid RAG).
- Soporte de conversacion multi-turno (etiqueta "conversational" en los metadatos).
- Integracion con pipelines de RAG (Retrieval-Augmented Generation): el modelo se ha evaluado tanto en modo No-RAG como en modo Hybrid RAG v2, mostrando mejoras significativas cuando se le proporciona contexto documental.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se menciona soporte explicito de tool calling, function calling, agentes o vision en la informacion proporcionada.

## Casos de uso

- **Asistencia juridica automatizada para ciudadanos**: el modelo puede responder preguntas frecuentes sobre derecho turco (por ejemplo, derechos laborales de extranjeros, procedimientos civiles) con citas de articulos concretos, gracias a su entrenamiento en datasets legales turcos y su capacidad de razonamiento juridico.
- **Sistemas de RAG para despachos de abogados**: integrar el modelo en un pipeline de recuperacion documental (BM25 + BGE-M3 + reranker) para consultar legislacion y jurisprudencia. El modelo ha sido evaluado especificamente en configuracion Hybrid RAG v2, alcanzando un 80,18% de puntuacion en el benchmark de 200 preguntas abiertas.
- **Clasificacion y analisis de documentos legales**: usar el modelo para tareas de inferencia de lenguaje natural legal (Legal-NLI), como determinar si una clausula contractual implica una obligacion o identificar relaciones juridicas entre entidades, tarea en la que el modelo logra un 74% de precision.
- **Generacion de borradores de contratos y escritos**: el modelo puede redactar textos juridicos en turco con estilo formal, aunque se recomienda supervision humana debido al riesgo de alucinacion en citas normativas.
- **Chatbot de atencion al cliente para servicios legales**: con su capacidad conversacional y su entrenamiento en preguntas y respuestas legales, puede gestionar consultas multi-turno en un portal de servicios juridicos, derivando a abogados cuando sea necesario.
- **Evaluacion y formacion juridica**: el modelo puede generar explicaciones de conceptos legales y casos practicos para estudiantes de derecho, aprovechando su capacidad de razonamiento y su conocimiento de la legislacion turca.
- **Analisis de cumplimiento normativo en empresas**: para revisar politicas internas o contratos frente a la legislacion laboral turca (especialmente en lo relativo a trabajadores extranjeros, dado el dataset de benchmark utilizado).

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes (todos en turco juridico, con el modelo cuantizado en Q5_K_M salvo indicacion):

**Benchmark de preguntas abiertas (200 preguntas held-out, sinanelms/turkish-legal-tum-hukuk-bench):**

| Modelo y modo | Puntuacion % | BGE-M3 coseno | Recall articulos % | Hal articulos % | Cobertura elementos % | Higiene % |
|---|---:|---:|---:|---:|---:|---:|
| qwen3-4b-2507-v4-q5_k_m (Hybrid RAG v2) | 81,89 | 0,8308 | 71,92 | 27,17 | 73,09 | 99,65 |
| domyn-edge-4b-v1-q5_k_m (Hybrid RAG v2) | 81,26 | 0,8293 | 73,75 | 25,42 | 68,05 | 99,40 |
| **qwen3-4b-2507-v6-q5_k_m (Hybrid RAG v2) (este modelo)** | **80,18** | 0,8206 | 71,83 | 29,50 | 68,89 | 99,85 |
| gemma4-e2b-v4-q8_0-think (Hybrid RAG v2) | 79,11 | 0,8202 | 70,29 | 33,65 | 67,40 | 99,70 |
| qwen3-4b-2507-v5-q5_k_m (Hybrid RAG v2) | 78,33 | 0,8131 | 68,00 | 25,75 | 64,66 | 99,25 |
| gemma4-e2b-v4-q8_0-think (No-RAG) | 70,62 | 0,7945 | 50,08 | 45,25 | 54,80 | 98,65 |
| domyn-edge-4b-v1-q5_k_m (No-RAG) | 70,54 | 0,7994 | 49,29 | 45,50 | 53,85 | 98,45 |
| qwen3-4b-2507-v4-q5_k_m (No-RAG) | 69,39 | 0,7906 | 48,29 | 44,33 | 52,69 | 97,65 |
| **qwen3-4b-2507-v6-q5_k_m (No-RAG) (este modelo)** | **68,77** | 0,7908 | 47,92 | 43,50 | 50,85 | 96,25 |
| qwen3-4b-2507-v5-q5_k_m (No-RAG) | 65,94 | 0,7790 | 43,58 | 41,00 | 47,24 | 94,60 |

**Benchmark Master-1000 (1.000 preguntas):**

| Rango | Modelo y modo | Puntuacion general | BGE-M3 coseno | Recall articulos | Captura adversarial (39) | Velocidad (tok/s) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | qwen3-4b-2507-v4-q5_k_m (hybrid-rag) | 77,76 | 0,8319 | 51,89 | 35,90 (14/39) | 70,6 |
| 2 | **qwen3-4b-2507-v6-q5_k_m (hybrid-rag) (este modelo)** | **74,79** | 0,8185 | 50,28 | 20,51 (8/39) | 67,7 |
| 3 | domyn-edge-4b-v1-q5_k_m (no-rag) | 71,04 | 0,8142 | 45,10 | 30,77 (12/39) | 74,0 |
| 4 | qwen3-4b-2507-v4-q5_k_m (no-rag) | 70,99 | 0,8109 | 44,95 | 30,77 (12/39) | 79,1 |
| 5 | **qwen3-4b-2507-v6-q5_k_m (no-rag) (este modelo)** | **68,53** | 0,7996 | 43,06 | 25,64 (10/39) | 76,0 |
| 6 | qwen3-4b-2507-v5-q5_k_m (no-rag) | 65,52 | 0,7872 | 40,05 | 15,38 (6/39) | 79,9 |

**Benchmark Non-OSYM 649 (No-RAG):**

| Modelo | Tipo | LawChatAI (72) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU (227) | 649 General |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-2507 v4 (Q5_K_M) | Stage 2 (24K) | 6,48 | 80,00 | 92,00 | 58,67 | 66,96 | 60,82 |
| Qwen3-4B-2507 v5 (Q5_K_M) | Stage 3 (10K+DPO) | 3,89 | 76,00 | 94,00 | 56,67 | 63,00 | 58,71 |
| **Qwen3-4B-2507 v6 (Q5_K_M) (este modelo)** | Stage 3 (29K+DPO) | **3,94** | **61,00** | **88,00** | **74,00** | **59,47** | **57,28** |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Base | 4,05 | 79,00 | 87,00 | 35,33 | 65,64 | 54,20 |
| Domyn-Edge-4B v1 (Q5_K_M) | Stage 2 (24K) | 7,48 | 82,00 | 88,00 | 33,33 | 59,47 | 54,06 |
| Qwen2.5-7B-DoRA | Fine-tuning antiguo 7B | 4,75 | 77,00 | 74,00 | 36,67 | 56,83 | 49,85 |
| Gemma4-E2B v4 (Think) (Q8_0) | Stage 2 (24K) | 13,75 | 74,00 | 70,00 | 29,33 | 59,47 | 49,31 |
| domyn/Domyn-Edge-Teacher-IF-delooped (base) | Base | 0,00 | 39,00 | 45,00 | 12,00 | 33,04 | 25,81 |

**Benchmark LawChatAI 72 con Hybrid RAG v2 (15 leyes BM25 + BGE-M3 + reranker):**

| Modelo | LawChatAI No-RAG | LawChatAI Hybrid RAG v2 | Recall articulos obligatorios | Cero alucinacion % |
|---|---:|---:|---:|---:|
| qwen3-4b-2507-v4-q5_k_m | 6,48 | 22,46 | 19,77 | 8,33 |
| qwen3-4b-2507-v5-q5_k_m | 3,89 | 22,80 | 19,37 | 15,28 |
| **qwen3-4b-2507-v6-q5_k_m (este modelo)** | **3,94** | **20,13** | **19,31** | **1,39** |
| domyn-edge-4b-v1-q5_k_m | 7,48 | 21,14 | 18,45 | 6,94 |
| gemma4-e2b-v4-q8_0-think | 13,75 | 29,15 | 22,43 | 19,44 |

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - BF16 (pesos originales): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM.
  - Q8_0: aproximadamente 4,3 GB de pesos; cabe en GPU de 8 GB.
  - Q5_K_M: aproximadamente 3,0 GB de pesos; cabe en GPU de 6-8 GB.
  - Q4_K_M: aproximadamente 2,5 GB de pesos; cabe en GPU de 4-6 GB.
- **GPU recomendadas**:
  - Para BF16 y mayor precision: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB).
  - Para cuantizaciones GGUF: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, o incluso GTX 1660 Super (6 GB) con Q4_K_M.
- **Cabe en GPU de consumo**: si, en configuraciones cuantizadas (Q4_K_M, Q5_K_M) cabe en GPUs de 6-8 GB como RTX 3060, RTX 4060 o incluso modelos con 4 GB usando Q4.
- **Opciones de despliegue**: transformers (Python), llama.cpp (para GGUF), Ollama (si se convierte a formato Ollama), text-generation-inference (TGI), vLLM (compatible con transformers), y endpoints de Hugging Face.
- **Latencia y throughput estimados**: el autor reporta velocidades de 67,7 a 76,0 tok/s para el modelo v6 en Q5_K_M en el benchmark Master-1000, dependiendo de si se usa Hybrid RAG o No-RAG. No se especifica el hardware utilizado para estas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (649 General) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| **Qwen3-4B-2507-Turkish-Legal-QA-v6** | 4,02B | No disponible | 57,28% (No-RAG) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02B | No disponible | 60,82% (No-RAG) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | 4,02B | No disponible | 58,71% (No-RAG) | Apache 2.0 | Hugging Face (GGUF) |
| Domyn-Edge-4B v1 | ~4B | No disponible | 54,06% (No-RAG) | No disponible | Hugging Face (GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | 54,20% (No-RAG) | Apache 2.0 | Hugging Face |
| Gemma4-E2B v4 (Think) | ~2B (E2B) | No disponible | 49,31% (No-RAG) | No disponible | Hugging Face (GGUF) |

Nota: el modelo v6 no es el de mayor puntuacion general en el benchmark 649 (v4 obtiene 60,82%), pero destaca en Legal-NLI (74,00% frente a 58,67% de v4 y 35,33% del base), lo que lo hace mas adecuado para tareas de inferencia juridica que para recuperacion directa de informacion. La comparativa con modelos de otros tamanos (como Gemma4-E2B) muestra que el v6 supera en tareas de razonamiento legal a modelos mas pequenos, aunque queda por detras en tareas de conocimiento factual directo.

## Limitaciones y advertencias

- **Sesgo y dominio**: el modelo esta entrenado exclusivamente con datos de derecho turco, por lo que su conocimiento de otras jurisdicciones es limitado y puede producir respuestas incorrectas si se le consulta sobre legislacion no turca.
- **Riesgo de alucinacion**: aunque el ajuste DPO y el entrenamiento con RAG-Distractor buscan reducir las alucinaciones, el modelo puede inventar articulos, leyes o jurisprudencia. En el benchmark LawChatAI 72 con Hybrid RAG v2, el porcentaje de "cero alucinacion" es solo del 1,39%, lo que indica que la mayoria de las respuestas contienen algun error o cita no verificable. Se recomienda verificacion humana en contextos profesionales.
- **Limitaciones de contexto**: no se ha proporcionado la longitud de contexto del modelo; se desconoce si soporta ventanas largas (por ejemplo, 32K o mas) o si esta limitado a 4K/8K, lo que afecta a su uso en documentos extensos.
- **Idioma**: el modelo esta optimizado para turco; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de modelos multilingues generalistas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificacion y distribucion, pero se debe incluir el aviso de licencia y la atribucion correspondiente. No hay restricciones adicionales conocidas.
- **Caveats para produccion**: el modelo se ha evaluado principalmente en benchmarks academicos y con cuantizacion Q5_K_M; el rendimiento en BF16 puede variar. La velocidad reportada (67-76 tok/s) depende del hardware y del modo (RAG vs No-RAG). No se han publicado datos sobre estabilidad en conversaciones largas ni sobre sesgos demograficos o politicos.
- **Dependencia del modelo base**: al ser un fine-tuning de Qwen3-4B-Instruct-2507, hereda las limitaciones de este, como posibles sesgos de entrenamiento y comportamiento en tareas fuera del dominio juridico.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6
- Hugging Face (version GGUF): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Dataset de evaluacion Master-1000: https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000
- Dataset de evaluacion Non-OSYM 649: https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de modelos relacionados (v4): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Repositorio de modelos relacionados (v5): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Repositorio de modelos relacionados (Domyn-Edge-4B v1): https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Repositorio de modelos relacionados (Gemma4-E2B v4): https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Repositorio de modelos relacionados (Qwen2.5-7B-DoRA): https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF
