# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba, especializado en preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario de Hugging Face sinanelms y se distribuye exclusivamente en formato GGUF, con tres cuantizaciones listas para su uso con llama.cpp y Ollama. El modelo parte de una arquitectura transformer densa de aproximadamente 4.022 millones de parámetros y está entrenado en dos etapas: un ajuste supervisado (SFT) sobre 10.000 ejemplos y un posterior entrenamiento con DPO (Direct Preference Optimization) sobre 1.200 pares de preferencias.

El objetivo del modelo es responder consultas legales en turco y resolver casos prácticos (vaka) del ordenamiento jurídico turco, un nicho poco cubierto por los modelos generalistas. Según la model card, en el benchmark de casos "Enes Vaka" (100 ejemplos) alcanza un 94,00 %, por encima del modelo base (87,00 %) y de la versión anterior v4 (92,00 %), aunque en el cómputo global del benchmark de 649 preguntas queda en 58,71 % frente al 60,82 % de v4.

Es relevante ahora porque demuestra que un modelo pequeño (4B) cuantizado a Q5_K_M (2,89 GB) puede desplegarse en hardware de consumo y ofrecer respuestas legales en turco con velocidades de generación de aproximadamente 122,92 tokens por segundo en la configuración de referencia, lo que lo hace viable para asistentes jurídicos locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de llama-server se usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe version BF16 en el repo hermano v5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022 millones de parámetros. El ajuste fino se realizó en tres etapas según la model card: la etapa 3 (la que corresponde a esta versión v5) combina 10.000 ejemplos de SFT con 1.200 pares de DPO mediante la librería TRL. Los datasets empleados son sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark, todos ellos orientados a derecho turco y a derecho laboral de extranjeros.

No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del corpus más allá de los identificadores de dataset. La innovación principal es el uso de DPO tras el SFT para alinear las respuestas con preferencias legales, y la publicación de cuantizaciones verificadas con SHA-256 junto con un Modelfile para Ollama y un flag `--jinja` documentado para llama-server, lo que facilita el despliegue reproducible.

## Capacidades

- Generación de texto y respuesta a preguntas sobre derecho turco (hukuk).
- Resolución de casos prácticos legales (vaka), con un rendimiento destacado en el benchmark Enes Vaka.
- Razonamiento sobre preguntas de opción múltiple de temática jurídica (MMLU Hukuk).
- Integración con pipelines RAG: la model card recomienda combinar el modelo con recuperación híbrida (vectorial + BM25) y el reranker sinanelms/bge-reranker-v2-m3-turkish-legal para tareas que exijan citar números de artículo exactos.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama.
- Soporte del template Instruct de Qwen3 mediante el flag `--jinja`.
- Capacidades multilingües: limitadas al turco según la metadata (`language: tr`).

## Casos de uso

- Asistente jurídico local para despachos: desplegado con Ollama o llama-server en una estación de trabajo, el modelo responde consultas sobre HMK y otras normas turcas sin enviar datos a la nube, gracias a su tamaño de 2,89 GB en Q5_K_M.
- Resolución de casos prácticos: útil para estudiantes de derecho o abogados que necesitan un primer borrador de análisis de un supuesto (vaka), donde el modelo alcanza un 94,00 % en el benchmark específico.
- Generación de preguntas de test para oposiciones: el modelo puede producir preguntas de opción múltiple de temática legal, apoyándose en su rendimiento en MMLU Hukuk (63,00 %).
- Componente de un sistema RAG legal: combinado con una base de artículos (por ejemplo `kanun_maddeleri.db`) y el reranker turco, el modelo genera respuestas fundamentadas y reduce la tasa de alucinación en la citación de artículos.
- Atención al ciudadano en materia laboral: para consultas sobre derechos de trabajadores extranjeros, apoyándose en el dataset turkish-foreigners-labor-law-benchmark.
- Prototipado rápido en CPU o portátil: la cuantización Q4_K_M (2,50 GB) permite ejecutar el modelo en equipos sin GPU dedicada para demos y pruebas de concepto.
- Filtrado y clasificación de consultas legales: el modelo puede emplearse para etiquetar o enrutar consultas entrantes hacia el área jurídica correspondiente antes de derivarlas a un especialista.

## Benchmarks y rendimiento

Resultados publicados en la model card para el benchmark "ÖSYM Dışı 649 Türk Hukuku" (versión Q5_K_M):

| Modelo | Tipo | LawChatAI (sin RAG) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU Hukuk (227) | Puntuación global | Velocidad (tok/s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-2507 v4 (Q5_K_M) | Etapa 2 (24K) | 6,48 % | 80,00 % | 92,00 % | 58,67 % | 66,96 % | 60,82 % | 53,94 |
| Qwen3-4B-2507 v5 (Q5_K_M) | Etapa 3 (10K SFT + DPO) | 3,89 % | 76,00 % | 94,00 % | 56,67 % | 63,00 % | 58,71 % | 122,92 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Base | 4,05 % | 79,00 % | 87,00 % | 35,33 % | 65,64 % | 54,20 % | 15,30 |

Resultados adicionales de RAG publicados: en el test LawChatAI HMK (72 casos, con `kanun_maddeleri.db` y el reranker bge-reranker-v2-m3-turkish-legal), el recall de artículos obligatorios pasa del 2,20 % sin RAG al 6,48 % con RAG, con `parse_ok` de 72/72, velocidad de 159,60 tok/s y una tasa de alucinación del 96,03 %.

## Requisitos de hardware

- VRAM/RAM estimada: Q8_0 requiere 6 GB o más (4,28 GB de archivo); Q5_K_M requiere unos 2,89 GB; Q4_K_M requiere unos 2,50 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; para Q5_K_M y Q4_K_M basta con GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (mediante el Modelfile incluido). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: la model card reporta 122,92 tok/s para v5 Q5_K_M y 159,60 tok/s en el escenario RAG, frente a 15,30 tok/s del modelo base; las condiciones de medición (hardware) no se detallan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación global (649) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v5 (este) | 4,02 B | no disponible | 58,71 % | Apache 2.0 | GGUF + BF16 |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02 B | no disponible | 60,82 % | Apache 2.0 | GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 54,20 % | Apache 2.0 | safetensors y múltiples formatos |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 4 B (aprox.) | no disponible | no disponible | no disponible | GGUF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks para Domyn-Edge-4B ni para otras alternativas legales en turco.

## Limitaciones y advertencias

- El modelo está especializado únicamente en turco; no se garantiza un rendimiento correcto en otros idiomas.
- Riesgo de alucinación elevado en la citación de artículos concretos: la propia model card reporta una tasa de alucinación del 96,03 % en el test RAG sin recuperación y recomienda usar RAG híbrido (vectorial + BM25) con el reranker para tareas que exijan números de artículo exactos.
- En el benchmark global de 649 preguntas, la versión v5 obtiene 58,71 %, por debajo de v4 (60,82 %); el autor recomienda v4 para preguntas de conocimiento general y v5 para resolución de casos.
- No es un asesoramiento jurídico profesional: las respuestas deben ser revisadas por un jurista cualificado antes de cualquier uso real.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan las licencias de los datasets de entrenamiento, lo que puede introducir restricciones adicionales no declaradas.
- La longitud de contexto no se especifica en la información disponible; en el ejemplo de llama-server se configura `-c 8192`, pero no se confirma como máximo del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.
- Las condiciones de medición de velocidad (hardware, batch, cuantización) no se detallan, lo que limita la comparabilidad de los tok/s reportados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Modelo BF16 v5: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5
- Versión anterior v4 GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Reranker turco legal: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-legal
- Modelo relacionado Domyn-Edge-4B: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo relacionado Gemma4-E2B: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Dataset NLI legal: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset derecho laboral de extranjeros: https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark
