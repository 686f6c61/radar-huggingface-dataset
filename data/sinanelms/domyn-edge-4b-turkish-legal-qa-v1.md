# sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1

## Resumen

Domyn-Edge-4B-Turkish-Legal-QA-v1 es un ajuste fino (fine-tuning) del modelo base `domyn/Domyn-Edge-Teacher-IF-delooped` (3.930 millones de parametros, licencia Apache-2.0), orientado a la respuesta de preguntas sobre derecho turco. Lo desarrolla el usuario de Hugging Face `sinanelms` y se distribuye bajo licencia Apache-2.0 con pesos en safetensors y versiones GGUF cuantizadas.

El modelo parte de un transformer denso de aproximadamente 3,93B de parametros y aplica un ajuste LoRA de Stage 2 (`r=64`, `lora_alpha=128`) sobre 24.000 registros de un corpus juridico turco, posteriormente fusionado en pesos BF16. El entrenamiento se realizo sobre un subconjunto equilibrado y sin fuga de datos (zero-leakage) del dataset `sinanelms/hukukisorularV2`, que combina ejemplos de diez leyes turcas fundamentales, pares de pregunta-respuesta limpios y ejemplos de razonamiento para mitigar alucinaciones.

Su relevancia actual radica en que ofrece un modelo de ~4B especializado en dominio juridico turco, con un rendimiento competitivo frente a alternativas como Qwen3-4B-2507 en pruebas de derecho turco (TRLawBench, benchmarks de QA juridico), y con versiones cuantizadas ligeras (Q4_K_M, Q5_K_M, Q8_0) que permiten su despliegue en hardware modesto. El contexto maximo no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de `domyn/Domyn-Edge-Teacher-IF-delooped`); detalles internos no disponibles |
| Parametros totales | 3.928.787.968 (~3,93B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M (repo separado); pesos BF16 en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~3,93B de parametros construido sobre el checkpoint `domyn/Domyn-Edge-Teacher-IF-delooped`. Sobre esa base se aplico un ajuste fino LoRA de Stage 2 con rango `r=64` y `lora_alpha=128`, que posteriormente se fusiono en los pesos BF16 finales. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre su composicion de dataset original.

El ajuste especifico se realizo sobre 24.000 registros extraidos del dataset `sinanelms/hukukisorularV2` (un pool bruto de ~282K registros), seleccionados de forma estratificada y sin fuga de datos. La composicion reportada es: 21.500 ejemplos procedentes de diez leyes turcas fundamentales, 1.570 pares de QA limpios y 930 ejemplos de razonamiento/anti-alucinacion. No se documenta el uso de RLHF o DPO en esta version (a diferencia de otras variantes del mismo autor). La model card no detalla innovaciones arquitectonicas adicionales del modelo base.

## Capacidades

- Generacion de texto conversacional en turco, orientada a preguntas y respuestas.
- Respuesta a preguntas de derecho turco: identificacion de articulos legales, conceptos juridicos y procedimientos.
- Razonamiento juridico multi-paso sobre supuestos y casos practicos.
- Recuperacion aumentada (RAG): el modelo se ha evaluado tanto en modo No-RAG como en configuracion Hybrid RAG v2, lo que indica compatibilidad con pipelines de recuperacion.
- Capacidad de responder con y sin etiquetas think (se evalua explicitamente la variante Not-Think del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Capacidades multilingues: limitadas al turco segun la model card.
- Capacidad de agente y razonamiento multi-paso: no documentada de forma explicita.

## Casos de uso

- Asistencia juridica a ciudadanos: responder consultas sobre derechos y obligaciones conforme a la legislacion turca, citando articulos concretos de las diez leyes cubiertas en el entrenamiento.
- Atencion al cliente en despachos de abogados: gestionar conversaciones multi-turno de clasificacion inicial de casos y derivacion al especialista adecuado.
- Generacion de borradores de documentos juridicos: redactar resumenes, escritos y explicaciones de conceptos legales en turco a partir de indicaciones breves.
- Integracion en pipelines RAG juridicos: combinado con un recuperador (por ejemplo, BGE-M3, usado en las evaluaciones del autor), el modelo alcanza un 81,26% en QA juridico abierto con Hybrid RAG v2, lo que lo hace apto como generador final en sistemas de consulta sobre corpus legales.
- Formacion y docencia juridica: generar preguntas tipo test (MCQ) y explicaciones razonadas para estudiantes de derecho, con un 88,46% de acierto en el conjunto de 26 preguntas MCQ del arena del autor.
- Preprocesamiento y triaje documental: clasificar y resumir consultas legales entrantes en un bufete o departamento juridico interno, aprovechando su velocidad (74 tok/s en Q5_K_M segun las pruebas del autor).
- Despliegue en entornos con hardware limitado: las versiones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo o incluso CPU, lo que facilita prototipos y demos locales.

## Benchmarks y rendimiento

Resultados reportados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Domyn-Edge-4B-v1 | Gemma4-E2B-v4 | Qwen3-4B-2507-v4 |
|---|---|---:|---:|---:|
| Small-Model Arena Stage 2 | Val PPL (FT) | 2,7812 | 3,7438 | 3,4647 |
| Small-Model Arena Stage 2 | MCQ (26) | 23/26 (88,46%) | 21/26 (80,77%) | 22/26 (84,62%) |
| Small-Model Arena Stage 2 | Si/No (24) | 18/24 (75,00%) | 19/24 (79,17%) | 17/24 (70,83%) |
| Small-Model Arena Stage 2 | QA Exact Art F1 | 0,5542 | 0,5116 | 0,5116 |
| Small-Model Arena Stage 2 | RAFT Art F1 | 0,6329 | 0,6265 | 0,6133 |
| TRLawBench Stage 1 (97 preguntas, No-RAG) | Aciertos | 34/97 (35,05%) Q5_K_M / Q4_K_M; 32/97 (32,99%) Q8_0 | no disponible | no disponible |
| QA juridico abierto (200 test) | Score % (Hybrid RAG v2) | 81,26% | 79,11% (Q8_0-think) | 81,89% (v4) |
| QA juridico abierto (200 test) | Score % (No-RAG) | 70,54% | 70,62% (Q8_0-think) | 69,39% (v4) |
| Master-1000 (1000 preguntas) | Score general (No-RAG) | 71,04% | no disponible | 70,99% (v4) |
| Master-1000 | Velocidad (tok/s) | 74,0 | no disponible | 79,1 (v4) |
| Non-OSYM 649 (No-RAG) | Score general | 54,06% | no disponible | 60,82% (v4) |

Nota: el modelo base sin ajustar obtiene 25/97 (25,77%) en TRLawBench Stage 1, por lo que el ajuste aporta entre +7,22 y +9,28 puntos segun la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,9 GB de pesos, por lo que se necesitan ~8-10 GB de VRAM (incluyendo overhead de activaciones y cache KV).
- VRAM estimada en Q8_0: ~4,2 GB; en Q5_K_M: ~2,8 GB; en Q4_K_M: ~2,4 GB (estimaciones a partir del tamano del repo y de la relacion de cuantizacion estandar).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para BF16 en un solo usuario; RTX 3060 (12 GB) o incluso GPUs de 8 GB para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, en RTX 3060/4060 Ti (8-16 GB) con Q4_K_M o Q5_K_M; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp / Ollama (GGUF), vLLM (safetensors, si el modelo base es compatible), TGI. El autor publica un repo GGUF separado con Q8_0, Q5_K_M y Q4_K_M.
- Latencia y throughput estimados: 74,0 tok/s en Q5_K_M segun las pruebas del autor (entorno no especificado); el modelo comparable Qwen3-4B-2507-v4 alcanza 79,1 tok/s en el mismo benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Rendimiento juridico turco (No-RAG) |
|---|---:|---|---|---|---:|
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 3,93B | no disponible | Apache-2.0 | Derecho turco | 71,04% (Master-1000) / 54,06% (Non-OSYM 649) |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | ~4B | no disponible | Apache-2.0 (base Qwen) | Derecho turco | 70,99% (Master-1000) / 60,82% (Non-OSYM 649) |
| Gemma4-E2B-v4 (variante juridica turca) | ~2B (efectivos) | no disponible | no disponible | Derecho turco | 70,62% (QA abierto No-RAG) |
| Qwen3-4B-Instruct-2507 (base sin ajustar) | ~4B | no disponible | Apache-2.0 | Generalista | 54,20% (Non-OSYM 649) |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- Entrenado sobre un subconjunto de 24.000 registros de diez leyes turcas; puede no cubrir normativa fuera de ese corpus o reformas legales posteriores a la fecha de creacion de los datos.
- Riesgo de alucinacion en citas de articulos o jurisprudencia; el autor incluye ejemplos anti-alucinacion en el entrenamiento, pero no elimina el riesgo. En el benchmark Non-OSYM 649 el modelo obtiene un 33,33% en Legal-NLI, inferior al 58,67% de Qwen3-4B-2507-v4.
- No debe usarse como sustituto del asesoramiento juridico profesional; las respuestas requieren validacion humana.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en documentos largos.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; los conjuntos de evaluacion son propiedad del mismo autor, lo que puede introducir sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`domyn/Domyn-Edge-Teacher-IF-delooped`) debe verificarse por separado para confirmar compatibilidad.
- El modelo tiene 0 likes y 717 descargas en el momento de la consulta; es un proyecto de autor individual, sin soporte corporativo ni garantias de mantenimiento.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1
- Version GGUF: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Benchmark QA juridico abierto: https://huggingface.co/datasets/sinanelms/turkish-legal-tum-hukuk-bench
- Benchmark Master-1000: https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000
- Benchmark Non-OSYM 649: https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649
- Modelo comparable Qwen3-4B-2507-Turkish-Legal-QA-v4: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
