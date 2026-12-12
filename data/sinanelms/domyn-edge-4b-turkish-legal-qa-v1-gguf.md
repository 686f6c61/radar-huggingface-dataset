# sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF

## Resumen

Domyn-Edge-4B-Turkish-Legal-QA-v1 es un modelo de lenguaje especializado en derecho turco, publicado por el usuario sinanelms en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base domyn/Domyn-Edge-Teacher-IF-delooped, de 3.930 millones de parametros, sobre el que se aplico un entrenamiento LoRA de segunda etapa (Stage 2) con 24.000 registros juridicos turcos procedentes del dataset sinanelms/hukukisorularV2. El resultado se distribuye en formato GGUF, listo para su uso con llama.cpp y Ollama.

El modelo aborda un nicho concreto: la respuesta a preguntas juridicas en turco, incluyendo legislacion, articulos de ley y razonamiento sobre casos. Su relevancia radica en que demuestra que un modelo de ~4B parametros, ajustado con un dataset curado y sin filtraciones, puede superar a su modelo base en pruebas especificas de derecho turco (de 25/97 a 34/97 en TRLawBench) y competir con alternativas como Qwen3-4B en benchmarks de QA juridica, manteniendo un tamano reducido que cabe en GPUs de consumo.

La ficha se centra en la version GGUF, aunque el autor mantiene un repositorio separado con los pesos completos en BF16. El modelo esta licenciado bajo Apache 2.0 y soporta unicamente el idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de domyn/Domyn-Edge-Teacher-IF-delooped); detalles internos no disponibles |
| Parametros totales | 3.928.787.968 (~3,93B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio BF16 completo en sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1 |

## Arquitectura y entrenamiento

El modelo parte de domyn/Domyn-Edge-Teacher-IF-delooped, un modelo de 3,93B parametros. Sobre el se aplico un ajuste fino LoRA de Stage 2 con r=64 y alpha=128, utilizando 24.000 registros de entrenamiento extraidos del dataset hukukisorularV2 con un muestreo estratificado y sin filtraciones. La composicion del set de entrenamiento es: 21.500 ejemplos de 10 leyes turcas fundamentales, 1.570 ejemplos de QA limpio y 930 ejemplos de razonamiento y prevencion de alucinaciones.

El dataset original hukukisorularV2 contiene aproximadamente 282.000 registros, pero para esta version v1 se utilizo unicamente el subconjunto equilibrado de 24K, el mismo empleado en los modelos Gemma4-E2B-v4 y Qwen3-4B-2507-v4. Tras el entrenamiento, los pesos se convirtieron a formato GGUF mediante llama.cpp. No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de atencion, positional encoding, etc.) ni sobre el numero total de tokens de entrenamiento del modelo original.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco sobre materia juridica.
- Razonamiento sobre articulos de ley y legislacion turca (10 leyes fundamentales en el set de entrenamiento).
- Respuesta a preguntas de opcion multiple (MCQ) y de si/no en el ambito legal.
- Generacion de respuestas abiertas con citas de articulos (aunque con riesgo de alucinacion en numeros de decision).
- Capacidad de generacion con fuentes (RAFT), con Token F1 de 0,2914 y Exact Art F1 de 0,6329 en la evaluacion Stage 2.
- Soporte de conversacion multi-turno (tag conversational).
- Compatible con endpoints (endpoints_compatible).
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al turco.

## Casos de uso

- Asistencia juridica en turco para consultas sobre legislacion: el modelo puede responder preguntas sobre articulos de las 10 leyes turcas incluidas en su entrenamiento, con un rendimiento medido de 34/97 en TRLawBench (Q5_K_M y Q4_K_M) y 32/97 en Q8_0, lo que lo hace util como primera linea de orientacion.
- Generacion de respuestas con recuperacion aumentada (RAG): en configuracion Hybrid RAG v2 alcanza un 81,26% en el benchmark de QA juridica abierta de 200 preguntas, lo que lo hace adecuado para integrarse en sistemas que recuperan fragmentos legales y generan respuestas citadas.
- Clasificacion y respuesta a preguntas de opcion multiple en entornos educativos o de evaluacion: obtuvo 23/26 (88,46%) en MCQ y 18/24 (75,00%) en preguntas de si/no en la evaluacion Stage 2.
- Despliegue en entornos con recursos limitados: con cuantizacion Q4_K_M ocupa 2,42 GB y alcanza 105,99 tok/s en una RTX 5070, lo que permite ejecutarlo en portatiles o CPUs para prototipos de asistentes legales.
- Filtrado y preanalisis de consultas juridicas: el modelo puede clasificar y responder preguntas frecuentes en un bufete o departamento legal, reduciendo la carga de triaje antes de derivar a un profesional.
- Investigacion academica sobre modelos especializados: sirve como referencia para estudiar el efecto del fine-tuning LoRA en dominios juridicos de bajos recursos, con metricas publicadas de perdida, PPL y BPB antes y despues del entrenamiento.
- Evaluacion comparativa de modelos legales en turco: el autor publica benchmarks abiertos (TRLawBench, Master-1000, Non-OSYM 649) que permiten reproducir y comparar el modelo con alternativas como Qwen3-4B.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| TRLawBench (97 preguntas OSYM, NO-RAG) | Aciertos | 32/97 (32,99%) Q8_0; 34/97 (35,05%) Q5_K_M y Q4_K_M |
| TRLawBench (modelo base) | Aciertos | 25/97 (25,77%) |
| Stage 2 Arena (120 tareas, BF16) | Perdida de validacion | 1,64224 → 1,02289 |
| Stage 2 Arena | PPL | 5,17 → 2,78 |
| Stage 2 Arena | BPB | 0,91077 → 0,56728 |
| Stage 2 Arena | MCQ | 23/26 (88,46%) |
| Stage 2 Arena | Si/No | 18/24 (75,00%) |
| Stage 2 Arena | QA abierta Token F1 | 0,2608 |
| Stage 2 Arena | QA abierta Law F1 | 0,7778 |
| Stage 2 Arena | QA abierta Exact Art F1 | 0,5542 |
| Stage 2 Arena | RAFT Token F1 | 0,2914 |
| Stage 2 Arena | RAFT Exact Art F1 | 0,6329 |
| QA juridica abierta (200 held-out, Hybrid RAG v2) | Score | 81,26% |
| QA juridica abierta (200 held-out, No-RAG) | Score | 70,54% |
| Master-1000 (1000 preguntas, no-rag) | Score general | 71,04% |
| Master-1000 | BGE-M3 coseno | 0,8142 |
| Master-1000 | Recall de articulo | 45,10% |
| Master-1000 | Captura adversarial (39) | 30,77% (12/39) |
| Master-1000 | Velocidad | 74,0 tok/s |
| Non-OSYM 649 (no-rag) | Score general | no disponible en el extracto (tabla truncada) |

En la comparativa Master-1000, el modelo ocupa la tercera posicion (71,04%) por detras de Qwen3-4B-2507 v4 hybrid-rag (77,76%) y v6 hybrid-rag (74,79%), y por delante de Qwen3-4B-2507 v4 no-rag (70,99%).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,42 GB; Q5_K_M ~2,81 GB; Q8_0 ~4,18 GB (mas overhead de contexto).
- GPU recomendadas: RTX 5070 (medida por el autor: 86,86 tok/s en Q8_0, 100,01 tok/s en Q5_K_M, 105,99 tok/s en Q4_K_M). Cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5; Q8_0 requiere 6 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 5070, etc.).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (endpoints_compatible).
- Latencia y throughput: 74,0 tok/s en la prueba Master-1000 (Q5_K_M, no-rag); 86,86-105,99 tok/s en RTX 5070 segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Master-1000 (no-rag) | QA abierta 200 (no-rag) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Domyn-Edge-4B-Turkish-Legal-QA-v1 (Q5_K_M) | 3,93B | no disponible | 71,04% | 70,54% | Apache 2.0 | GGUF + BF16 |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 (Q5_K_M) | ~4B | no disponible | 70,99% | 69,39% | no disponible | GGUF |
| Qwen3-4B-2507-Turkish-Legal-QA-v6 (Q5_K_M) | ~4B | no disponible | 68,53% | 68,77% | no disponible | GGUF |
| Gemma4-E2B-v4 (Q8_0, think) | no disponible | no disponible | no disponible | 70,62% | no disponible | GGUF |

En configuracion Hybrid RAG v2 sobre las 200 preguntas abiertas, el modelo (81,26%) queda ligeramente por detras de Qwen3-4B-2507 v4 (81,89%) y por delante de v6 (80,18%) y Gemma4-E2B-v4 (79,11%).

## Limitaciones y advertencias

- El modelo solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinacion en numeros de decision y referencias: el contador de citas E./K. alucinadas en generacion sin fuentes es de 24, por lo que se recomienda RAG o verificacion externa para numeros de decision reales.
- El rendimiento en TRLawBench sin RAG es de 34/97 (35,05%), lo que indica que el modelo falla en aproximadamente dos tercios de las preguntas de ese benchmark; no es adecuado como unica fuente de asesoramiento juridico.
- La cobertura legislativa se limita a las 10 leyes turcas presentes en el set de entrenamiento; otras normas pueden no estar cubiertas.
- El dataset de entrenamiento es un subconjunto de 24K registros, no el total de 282K, lo que puede limitar la cobertura frente a versiones futuras.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud juridica; el uso en produccion requiere supervision humana.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar conversaciones o documentos largos con precision.
- El modelo base es un "Teacher-IF-delooped", lo que sugiere un proceso de destilacion o ajuste previo no documentado en detalle en la informacion disponible.
- El repositorio tiene 0 likes y 1.587 descargas, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo GGUF: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo BF16 completo: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Benchmark QA juridica abierta: https://huggingface.co/datasets/sinanelms/turkish-legal-tum-hukuk-bench
- Benchmark Master-1000: https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000
- Benchmark Non-OSYM 649: https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649
- Modelo comparable Qwen3-4B-2507 v4: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Verificacion de integridad: SHA256SUMS.txt en el repositorio GGUF
