# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v5 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sinanelms, orientado a preguntas y respuestas sobre derecho turco. El modelo parte de la arquitectura transformer densa de Qwen3 (4.022 millones de parametros) y se especializa en terminologia juridica turca, analisis de casos y derecho laboral y de extranjeria. Resuelve el problema de la falta de asistencia juridica especializada en turco con modelos abiertos de tamano contenido.

El entrenamiento combina una fase de SFT (supervised fine-tuning) de etapa 3 sobre 10.000 ejemplos de legislacion, NLI juridico y QA de derecho laboral y de extranjeria, seguida de una fase de DPO (Direct Preference Optimization) con 1.200 pares de preferencia orientados a reducir alucinaciones y mejorar la coherencia en NLI. Los pesos finales se fusionan en BF16 y se distribuyen tambien en formato GGUF cuantizado.

Es relevante ahora porque demuestra que un modelo de 4B puede alcanzar resultados competitivos en tareas juridicas turcas especificas (94% en analisis de casos) frente a modelos base, y porque el autor publica una evaluacion comparativa sobre 649 preguntas de derecho turco ajeno al examen OSYM, ademas de un conjunto de pruebas RAG con 72 casos de la HMK (Ley de Enjuiciamiento Civil turca). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, decoder-only) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo; el autor menciona entrenamiento con 24K en la version v4, pero no se especifica para v5) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q8_0, Q5_K_M, Q4_K_M en el repositorio GGUF asociado |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507, con atencion por causalidad estandar y sin componentes MoE. Sobre esa base se aplico un pipeline de dos fases: primero un SFT de etapa 3 con 625 pasos sobre un dataset de 10.000 ejemplos que combina legislacion turca, pares NLI juridicos y QA de derecho laboral y de extranjeria, con perdida que descendio de 2,2756 a 1,0687; despues un DPO con TRL de 75 pasos sobre 1.200 pares de preferencia centrados en prevencion de alucinaciones y NLI, con perdida final de 0,305196. El entrenamiento se ejecuto en NVIDIA A100 y los pesos se fusionaron en BF16.

El autor declara que el conjunto de datos de la etapa 3 tiene "cero fuga de test" (sıfır test sızıntılı), es decir, que los ejemplos de evaluacion no se solapan con los de entrenamiento. Los datasets empleados son sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark. No se documentan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal; el valor diferencial esta en el ajuste de dominio y en el DPO orientado a reducir alucinaciones en citas normativas.

## Capacidades

- Generacion de texto y respuesta conversacional en turco con plantilla de chat (system/user/assistant).
- Razonamiento juridico sobre legislacion turca: identificacion de figuras juridicas, plazos y regimenes legales.
- Analisis de casos y supuestos practicos (el autor reporta 94/100 en el benchmark Enes Vaka).
- Inferencia de relacion semantica juridica (NLI) entre premisas y hipotesis legales.
- QA sobre derecho laboral y derecho de extranjeria en Turquia.
- Prevencion de alucinaciones en citas normativas mediante entrenamiento DPO especifico (aunque persisten limitaciones, ver seccion correspondiente).
- Integracion con pipelines RAG (hibrido vectorial + BM25) y reranking con el modelo bge-reranker-v2-m3-turkish-legal del mismo autor.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo thinking explicito: no documentado para esta variante.

## Casos de uso

- Asistencia juridica de primer nivel en turco: el modelo gestiona conversaciones multi-turno con contexto suficiente para explicar instituciones del derecho turco (por ejemplo, causas de extincion inmediata del contrato de trabajo segun la Ley Laboral) y ofrecer respuestas razonadas que un profesional puede revisar.
- Analisis de supuestos practicos y casos: dado un enunciado factico, el modelo identifica las normas aplicables y propone una calificacion juridica; su rendimiento del 94% en el benchmark de casos lo hace adecuado como primera pasada en despachos y clinicas juridicas.
- Sistemas RAG sobre legislacion turca: combinado con una base vectorial de articulos (kanun_maddeleri.db) y un reranker juridico, el modelo responde consultas que requieren citar articulos concretos de la HMK u otras leyes, mitigando la tendencia a inventar numeros de articulo.
- Clasificacion y emparejamiento NLI juridico: util para tareas de entailment/contradiction entre textos legales, deteccion de clausulas contradictorias o verificacion de consistencia en contratos.
- Formacion y divulgacion juridica: generacion de explicaciones divulgativas sobre derecho laboral y de extranjeria para orientar a trabajadores y personas migrantes, con la advertencia de que no sustituye asesoramiento profesional.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 4B con versiones GGUF Q4_K_M y Q5_K_M, puede desplegarse en una sola GPU de consumo o incluso en CPU para demos y pruebas internas de productos juridicos en turco.
- Preprocesamiento en pipelines documentales: resumen y extraccion de informacion de sentencias, contratos o expedientes en turco antes de un analisis humano.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 649 preguntas de derecho turco ajeno al examen OSYM, ejecutada en A100/GPU local con errors = 0. Resultados (porcentajes de acierto):

| Modelo | Tipo | LawChatAI (sin RAG) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU Derecho (227) | Puntuacion global | Velocidad (tok/s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-2507 v4 (Q5_K_M) | Etapa 2 (24K) | 6,48 | 80,00 | 92,00 | 58,67 | 66,96 | 60,82 | 53,94 |
| Qwen3-4B-2507 v5 (Q5_K_M, este modelo) | Etapa 3 (10K SFT+DPO) | 3,89 | 76,00 | 94,00 | 56,67 | 63,00 | 58,71 | 122,92 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Base | 4,05 | 79,00 | 87,00 | 35,33 | 65,64 | 54,20 | 15,30 |
| Domyn-Edge-4B v1 (Q5_K_M) | Etapa 2 (24K) | 7,48 | 82,00 | 88,00 | 33,33 | 59,47 | 54,06 | 100,06 |
| Qwen2.5-7B-DoRA | Fine-tuning 7B antiguo | 4,75 | 77,00 | 74,00 | 36,67 | 56,83 | 49,85 | 109,71 |
| Gemma4-E2B v4 (Think, Q8_0) | Etapa 2 (24K) | 13,75 | 74,00 | 70,00 | 29,33 | 59,47 | 49,31 | 132,34 |

En el conjunto RAG de la HMK (72 casos, con kanun_maddeleri.db y bge-reranker-v2-m3-turkish-legal), el recall de articulos obligatorios pasa de 2,20% sin RAG a 6,48% con RAG (+4,28 puntos), con parse_ok 70/72 → 72/72 y velocidad de 159,60 tok/s; la tasa de alucinacion reportada es del 96,03%. El autor recomienda v5 para analisis de casos y v4 para uso general equilibrado, ya que v4 lidera en Bilgi, Legal-NLI, MMLU Derecho y media global.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB para contexto moderado.
- VRAM estimada en GGUF: Q8_0 en torno a 4,5-5 GB; Q5_K_M en torno a 3-3,5 GB; Q4_K_M en torno a 2,5-3 GB (estimaciones a partir de los 4.022 millones de parametros; el autor no publica cifras exactas de VRAM).
- GPU recomendadas: A100 (usada por el autor para entrenamiento y evaluacion), H100 para despliegues de alta concurrencia, RTX 4090 / RTX 3090 para inferencia en BF16 o GGUF.
- GPU de consumo: si cabe en tarjetas con 8 GB o mas usando GGUF Q4_K_M o Q5_K_M; en 6 GB es ajustado con contexto corto.
- Opciones de despliegue: transformers (BF16), llama.cpp / Ollama con los GGUF, text-generation-inference (el modelo esta etiquetado como text-generation-inference y endpoints_compatible), vLLM para servir en BF16.
- Latencia y throughput: el autor reporta 122,92 tok/s para v5 en Q5_K_M y 159,60 tok/s en el pipeline RAG, medidos en A100/GPU local; el modelo base sin ajustar rinde 15,30 tok/s en la misma configuracion segun la tabla publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion global (649 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v5 (este) | 4,02B | no disponible | 58,71 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02B (base Qwen3-4B) | 24K segun autor | 60,82 | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 54,20 | Apache 2.0 | Hugging Face |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 4B | no disponible | 54,06 | no disponible | Hugging Face (GGUF) |
| Gemma4-E2B-Turkish-Legal-QA-v4 | no disponible | no disponible | 49,31 | no disponible | Hugging Face (GGUF) |

La comparativa se limita a los modelos incluidos por el autor en su propia evaluacion; no se dispone de resultados independientes de terceros.

## Limitaciones y advertencias

- Alucinacion en citas normativas: sin RAG, el modelo puede inventar numeros de articulo o referencias legislativas; el propio autor reporta una tasa de alucinacion del 96,03% en el conjunto RAG de la HMK cuando no se usa recuperacion. Se recomienda RAG hibrido (vectorial + BM25) y reranker juridico para cualquier uso que exija citas exactas.
- Ambito limitado al derecho turco y al idioma turco: no esta entrenado para otros ordenamientos ni para responder con fiabilidad en castellano u otros idiomas, pese a heredar capacidades multilingues del modelo base.
- No es asesoramiento juridico: el autor lo declara explicitamente como modelo para investigacion y desarrollo academicos; no sustituye a un profesional del derecho.
- Rendimiento desigual por tarea: v5 mejora en analisis de casos (94,00) pero empeora frente a v4 en Bilgi (76,00 vs 80,00), Legal-NLI (56,67 vs 58,67) y MMLU Derecho (63,00 vs 66,96); conviene elegir la version segun el caso de uso.
- Contexto: no se especifica la longitud de contexto efectiva de esta variante; la version v4 se entreno con 24K, pero no hay confirmacion para v5, por lo que conviene validar el comportamiento en contextos largos antes de produccion.
- Sesgos: no se documentan evaluaciones de sesgo de genero, origen o ideologia; al entrenarse sobre legislacion y datasets juridicos turcos puede reproducir sesgos presentes en esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y recomienda validacion humana en cualquier aplicacion juridica real.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5
- Version GGUF (Q8_0, Q5_K_M, Q4_K_M): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Version anterior v4 (lider de la serie, 24K): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Reranker juridico turco: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-legal
- Modelo comparado Domyn-Edge-4B v1: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo comparado Qwen2.5-7B-DoRA: https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF
- Modelo comparado Gemma4-E2B v4: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Dataset sinanelms/hukukisorularV2: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Dataset Turkish-NLI/legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset enes1863/turkish-foreigners-labor-law-benchmark: https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark
