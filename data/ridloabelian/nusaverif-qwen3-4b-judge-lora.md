# ridloabelian/nusaverif-qwen3-4b-judge-lora

## Resumen

NusaVerif-Qwen3-4B-Judge-LoRA es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre Qwen/Qwen3-4B-Instruct-2507 por el autor ridloabelian. Su funcion es actuar como juez de fidelidad (groundedness judge) y reescritor de respuestas en pipelines RAG en indonesio: recibe un contexto de referencia y una respuesta generada, y emite un objeto JSON estricto con veredicto de alucinacion, puntuacion de fidelidad, fragmentos alucinados con tipologia de error y una respuesta corregida.

El modelo forma parte de la denominada NusaStack Trilogy (TamengNusa, NusaRAG y NusaVerif) y corresponde a la etapa 2 del pipeline de verificacion NusaVerif. Resuelve un problema concreto: la deteccion y atribucion de alucinaciones a nivel de claim en respuestas RAG en lenguas indonesias (indonesio, javanes y sundanés), con salida estructurada tipada que facilita su integracion en sistemas de control de calidad automatico.

Se distribuye como adaptador PEFT (0,1 GB) sobre el modelo base Qwen3-4B-Instruct-2507, con licencia Apache 2.0 y soporte para indonesio, javanes, sundanés e ingles. Su relevancia actual radica en que ofrece una capa de auditoria JSON estricta y atribucion de errores por tipo, algo que el modelo base sin ajustar no proporciona (F1 de taxonomia de 4 clases de 0,0000 frente a 0,9498 tras el ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit NF4) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento uso ejemplos de hasta 3.052 tokens y la evaluacion fijo prompt max_length=2800 y max_new_tokens=400 |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors. Otras cuantizaciones del modelo fusionado: no disponible |
| Idiomas soportados | id (indonesio), jv (javanes), su (sundanés), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El ajuste emplea QLoRA en 4 bits NF4 con rango r=16, lora_alpha=32, lora_dropout=0,05 y aplicacion a todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Se entrena con enable_thinking=False y enmascaramiento de perdida solo en el turno del asistente (assistant-only loss masking).

El conjunto de entrenamiento cubre el 100% de llm_sft_train.jsonl, con 2.400 filas: 1.600 de contexto estandar y 800 de contexto largo de hasta 3.052 tokens, sin descartes por longitud (skipped_too_long = 0). El entrenamiento se ejecuto en una GPU NVIDIA L4 durante 5.282,7 segundos, con 150 pasos de optimizador y una perdida media final (avg_loss) de 0,1404. El dataset asociado es ridloabelian/nusaverif-bench.

## Capacidades

- Generacion de salida JSON estricta conforme a un contrato tipado con campos verdict, faithfulness_score, hallucinated_spans y corrected_answer.
- Clasificacion de veredicto en cuatro clases: faithful, numeric_or_temporal_hallucination, contradiction_negation y unsupported_fabrication.
- Atribucion de errores en seis tipos: numeric_distortion, temporal_error, legal_citation_fabrication, negation_inversion, entity_swap y unsupported_extrinsic.
- Deteccion de alucinaciones a nivel de claim con extraccion de fragmentos literales (hallucinated_spans) y justificacion breve en indonesio.
- Reescritura de respuestas corregidas (grounded answer rewriting) estrictamente apoyadas en el contexto de referencia.
- Puntuacion de fidelidad continua (faithfulness_score) con error absoluto medio bajo en la evaluacion del autor.
- Capacidades multilingues en indonesio, javanes, sundanés e ingles.
- Soporte de conversacion multi-turno y text-generation segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita; el modelo se entrena con enable_thinking=False.

## Casos de uso

- Auditoria automatica de respuestas RAG en indonesio: el modelo recibe el contexto recuperado y la respuesta generada, y emite un veredicto tipado con fragmentos alucinados, lo que permite filtrar respuestas antes de mostrarlas al usuario.
- Control de calidad en produccion con salida estructurada: al generar JSON estricto (99,67% de cumplimiento de esquema en la evaluacion del autor), puede integrarse como paso de validacion en pipelines que exigen contratos de datos tipados.
- Correccion automatica de respuestas infieles: el campo corrected_answer permite reescribir la respuesta para que solo contenga afirmaciones apoyadas en el contexto, reduciendo el riesgo de desinformacion.
- Analitica de errores por tipologia: la atribucion en seis tipos (numerico, temporal, cita legal, negacion, entidad, no soportado) permite agregar metricas y detectar patrones de fallo por dominio.
- Verificacion en lenguas regionales de Indonesia: al cubrir javanes y sundanés ademas de indonesio, sirve para sistemas RAG en mercados locales donde el modelo base no esta especializado en la tarea de auditoria.
- Deteccion de citas legales fabricadas: el tipo legal_citation_fabrication es util en dominios normativos o administrativos donde las alucinaciones de referencias legales son especialmente sensibles.
- Monitorizacion de fidelidad en evaluacion continua: la puntuacion faithfulness_score y el MAE bajo (0,0160 en la evaluacion del autor) permiten usar el modelo como metrica automatica en suites de evaluacion de sistemas RAG.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 300 clusters no vistos (NusaVerif-Bench LLM SFT Eval; 100 de contexto largo y 200 estandar), con enable_thinking=False, decodificacion greedy, prompt max_length=2800 y max_new_tokens=400. Comparativa frente al modelo base sin ajustar:

| Metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaVerif-Qwen3-4B-Judge-LoRA | Delta |
|---|---:|---:|---:|
| Validez de objeto JSON crudo (raw_json_valid_rate) | 1,0000 | 0,9967 | -0,0033 |
| Taxonomia estricta + esquema tipado (strict_raw_json_rate) | 0,0000 | 0,9967 | +0,9967 |
| Macro-F1 de veredicto binario | 0,9095 | 0,9950 | +0,0855 |
| Macro-F1 de veredicto de 4 clases | 0,0000 | 0,9498 | +0,9498 |
| Recall de alucinacion | 0,8503 | 1,0000 | +0,1497 |
| Especificidad en respuestas fieles | 0,9673 | 0,9869 | +0,0196 |
| Token-F1 de frases alucinadas | 0,7870 | 0,9819 | +0,1949 |
| Macro-F1 de atribucion de errores de 6 tipos | 0,0000 | 0,9452 | +0,9452 |
| MAE de faithfulness_score (menor es mejor) | 0,1348 | 0,0160 | -0,1188 (8,4x) |

Las metricas figuran como no verificadas (verified: false) en el model-index; son cifras declaradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0,1 GB, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507; en precision completa (fp16/bf16) el modelo base ronda los 8 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM considerando cache KV y contexto.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L4; para inferencia son adecuadas GPU con 16 GB o mas (L4, RTX 4090, A10, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando cuantizacion o carga en 4/8 bits del modelo base.
- Opciones de despliegue: PEFT + transformers (flujo documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp tras fusionar el adaptador y cuantizar, aunque estas opciones no se documentan explicitamente en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo indica el tiempo de entrenamiento (5.282,7 s en L4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaVerif-Qwen3-4B-Judge-LoRA | Adaptador sobre 4B | no disponible (entrenado hasta 3.052 tokens) | Juez de groundedness RAG en indonesio con salida JSON tipada | Apache 2.0 | Hugging Face (26 descargas) |
| Qwen3-4B-Instruct-2507 (base sin ajustar) | 4B | no disponible en la informacion | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Otros jueces de alucinacion especializados en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la unica comparacion cuantitativa disponible es frente al modelo base sin ajustar (ver seccion de benchmarks).

## Limitaciones y advertencias

- Las metricas de la model card son declaradas por el autor y figuran como no verificadas (verified: false); conviene reproducirlas antes de usarlas en produccion.
- El modelo esta especializado en una unica tarea (juez de groundedness y reescritura para RAG en indonesio); su uso generalista de generacion de texto no esta validado.
- El ambito linguistico se limita a indonesio, javanes, sundanés e ingles; el rendimiento en otras lenguas no esta documentado.
- El entrenamiento desactiva el modo de razonamiento (enable_thinking=False); no se espera un modo de pensamiento explicito, y las etiquetas think no forman parte del flujo documentado.
- Riesgo de alucinacion del propio juez: aunque el recall declarado es 1,0000 en el conjunto de evaluacion del autor, no hay garantia fuera de esa distribucion (300 clusters no vistos del mismo benchmark).
- Dependencia del modelo base Qwen3-4B-Instruct-2507: hay que cargarlo ademas del adaptador, lo que incrementa los requisitos de memoria respecto al tamano del repositorio (0,1 GB).
- El contrato JSON es estricto; el 0,33% de fallos de esquema en la evaluacion implica que el pipeline consumidor debe manejar respuestas malformadas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base (Qwen3-4B-Instruct-2507, Apache 2.0).
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del benchmark NusaVerif-Bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-qwen3-4b-judge-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion y entrenamiento: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset relacionado NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
