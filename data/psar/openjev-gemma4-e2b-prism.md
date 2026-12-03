# psar/openjev-gemma4-e2b-prism

## Resumen

openjev-gemma4-e2b-prism es un modelo especializado en toma de decisiones desarrollado por el usuario psar, construido sobre google/gemma-4-E2B-it mediante fine-tuning supervisado (SFT) con adaptadores LoRA que se han fusionado en los pesos finales. El modelo no genera texto libre: responde preguntas de decisión estructuradas sobre un estado dado en un único paso hacia delante, devolviendo probabilidades calibradas en un formato JSON tipado denominado Jev. Resuelve el problema de forzar a un LLM generativo a emitir decisiones discretas con confianza cuantificable, algo relevante para sistemas de agentes que necesitan elegir entre llamar a una herramienta, pedir información o responder directamente.

Técnicamente emplea el decodificador de texto de Gemma 4 con una máscara de atención de estilo Prism (inspirada en Sarvam Prism): el bloque de estado y pregunta se lee de forma bidireccional, cada opción ve ese bloque y a sí misma pero nunca a las demás, y todas las opciones arrancan en la misma posición. Un token flag tras cada opción actúa como token de respuesta y una cabeza lineal produce un logit por opción, cuya softmax da las probabilidades. El checkpoint liberado corresponde a la ejecución `sft-d2-01` (paso 3000), con 3.000 pasos de SFT sobre datos v2 partiendo de `sft-d1-03`.

El modelo tiene 4.628.655.140 parámetros totales, de los cuales 2,35B corresponden a la tabla de embeddings por capa de Gemma 4 (una búsqueda, no cómputo denso). El repo ocupa 12,6 GB y los pesos en bf16 pesan 9,3 GB. Su licencia es restrictiva (solo investigación y uso no comercial), lo que limita su adopción en producción pese a su interés técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con máscara de atención Prism y cabeza lineal de flags |
| Parametros totales | 4.628.655.140 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos liberados en bf16; fp32 para filas de plantilla y flag head) |
| Idiomas soportados | no disponible |
| Licencia | other (solo investigación y uso no comercial) |
| Formato de pesos | safetensors (3 shards, bf16) + JSON de release con SHA-256 |

## Arquitectura y entrenamiento

El modelo parte del decodificador de texto de google/gemma-4-E2B-it y le aplica una máscara de atención Prism: el estado más el bloque de pregunta se procesan bidireccionalmente, cada opción atiende a ese bloque y a sí misma (nunca a las opciones hermanas) y todas las opciones comparten posición de inicio. Tras cada opción se inserta un token `<|flag|>` que funciona como token de respuesta y que además ve los flags hermanos de su misma pregunta. Una cabeza lineal sobre esos flags produce un logit por opción; la softmax sobre los flags de una pregunta da las probabilidades y la confianza se calcula como `(n * p_max - 1) / (n - 1)`, siguiendo la convención de Jev. El modelo soporta tres tipos de pregunta: `noul` (verdadero/falso), `choice` (entre 2 y 255 opciones) y `score` (escala ordinal de 2 o más niveles).

El entrenamiento consistió en 3.000 pasos de SFT con LoRA de rango 16 sobre datos v2, ejecutado en DDP con 2×T4, partiendo del checkpoint `sft-d1-03`. Los adaptadores LoRA se fusionaron en los pesos de Gemma 4, de modo que el modelo es autónomo y no requiere peft ni checkout de OpenJev. El código de modelado (`modeling_openjev.py`, `configuration_openjev.py`) vive en el propio repo, por lo que se necesita `trust_remote_code=True` y `transformers>=5.17` (probado con 5.17.0). Los datos de entrenamiento incluyen una fuente CC-BY-NC-4.0 (tickets de soporte al cliente) y filas de DecisionBench con licencias por fila.

## Capacidades

- Respuesta a preguntas de decisión estructuradas en un solo paso hacia delante, con probabilidades calibradas.
- Tres tipos de pregunta: binaria (`noul`), elección múltiple (`choice`, de 2 a 255 opciones) y puntuación ordinal (`score`).
- Respuesta por lotes: `m.ask([r1, r2, ...])` responde varias peticiones.
- Varias preguntas dentro de una misma petición se responden conjuntamente.
- Invariancia al orden de las opciones: barajar las opciones cambia las probabilidades como máximo 1e-7 (garantizado por la máscara Prism).
- Cálculo de confianza por pregunta mediante la fórmula de Jev.
- Soporte de tool calling implícito: la categoría `call_tool` modela la decisión de invocar una herramienta disponible.
- No genera texto libre ni razonamiento multi-paso; es un clasificador de decisiones, no un chatbot.

## Casos de uso

- Enrutamiento de agentes: decidir si el asistente debe llamar a una herramienta, pedir información faltante, responder directamente o rechazar la petición, usando la categoría `call_tool` y las probabilidades asociadas para umbralizar la acción.
- Atención al cliente automatizada: clasificar tickets entrantes en intenciones de Banking77 (la fuente de datos incluida) y decidir la siguiente acción con confianza cuantificable.
- Calibración de decisiones en pipelines: usar las probabilidades y la confianza para derivar casos ambiguos a revisión humana cuando `confidence` cae por debajo de un umbral.
- Evaluación de políticas de decisión: comparar la distribución de probabilidades del modelo frente a etiquetas de referencia en conjuntos como DecisionBench o When2Call.
- Clasificación ordinal: usar el tipo `score` para asignar niveles (por ejemplo, severidad de incidencia o prioridad de ticket) con leyenda y probabilidades por nivel.
- Investigación en calibración: estudiar la equivalencia entre el checkpoint fusionado y el original (diferencias máximas de 0,011 en When2Call y 0,005 en DecisionBench) para validar técnicas de fusión de LoRA.
- Selección de herramienta en asistentes con catálogo: elegir entre múltiples herramientas cuando los argumentos requeridos están presentes, mediante preguntas `choice` con descripciones por opción.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| val-mix (data v2) | acc 0,804; nll 0,487 |
| DecisionBench held-out (7.172 filas, 43 tareas; in-family) | acc 0,764 |
| When2Call test (MCQ) | acc 0,568 |

No se han publicado resultados comparativos con otros modelos en la información disponible. La evaluación de DecisionBench es in-family (se usó el split de entrenamiento de DecisionBench), por lo que el 0,764 puede sobreestimar el rendimiento fuera de distribución.

## Requisitos de hardware

- Pesos en bf16: 9,3 GB; en fp32 se necesitan aproximadamente 19 GB de RAM en CPU.
- GPU: `dtype=torch.float16` en una T4 (el dtype de entrenamiento); `torch.bfloat16` en Ampere o superior, con `device_map="cuda"`.
- Cabe en GPU de consumo: una RTX 3090 o 4090 (24 GB) aloja los pesos en bf16 con margen; una T4 (16 GB) funciona en fp16.
- CPU: el bf16 por defecto funciona; fp32 requiere unos 19 GB de RAM.
- Despliegue: vía `transformers>=5.17` con `trust_remote_code=True`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openjev-gemma4-e2b-prism | 4,63B (2,35B en embeddings) | no disponible | Decisión estructurada con probabilidades | other (no comercial) | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Generación de texto instruct | Apache-2.0 según su card | Hugging Face |
| Alternativas de clasificación de decisiones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: solo investigación y uso no comercial; el uso comercial está prohibido por los términos del autor.
- Los datos de entrenamiento incluyen una fuente CC-BY-NC-4.0 (tickets de soporte) y filas de DecisionBench con licencias por fila, lo que condiciona la redistribución.
- El modelo no genera texto libre: no sirve como chatbot ni para razonamiento multi-paso; solo responde preguntas de decisión predefinidas.
- La evaluación en DecisionBench es in-family, por lo que el rendimiento real fuera de distribución puede ser inferior.
- When2Call test arroja un 0,568, sustancialmente por debajo de val-mix, lo que sugiere degradación en dominios distintos al de entrenamiento.
- Las probabilidades pueden diferir hasta 0,011 (When2Call) y 0,005 (DecisionBench) respecto al checkpoint original por el redondeo de los pesos LoRA fusionados a bf16.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada; no se garantiza el manejo de estados largos.
- Riesgo de alucinación en las descripciones de opciones y en la interpretación de estados ambiguos.
- Requiere `trust_remote_code=True` y `transformers>=5.17`, lo que añade dependencia de código remoto no auditado.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psar/openjev-gemma4-e2b-prism
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Notebook Colab: https://colab.research.google.com/#fileId=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/main/notebook.ipynb
- Notebook Kaggle: https://kaggle.com/kernels/welcome?src=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/main/notebook.ipynb
- Dataset Banking77 (PolyAI): https://huggingface.co/datasets/PolyAI/banking77
- Copia MTEB de Banking77: https://huggingface.co/datasets/mteb/banking77
- Repo task-specific-datasets (PolyAI): https://github.com/PolyAI-LDN/task-specific-datasets
- Paper referenciado arXiv:2409.00920: https://arxiv.org/abs/2409.00920
- Paper referenciado arXiv:2003.04807: https://arxiv.org/abs/2003.04807
- Paper referenciado arXiv:2505.11475: https://arxiv.org/abs/2505.11475
- Paper referenciado arXiv:2209.00840: https://arxiv.org/abs/2209.00840
- Paper referenciado arXiv:2607.02770: https://arxiv.org/abs/2607.02770
- Paper referenciado arXiv:2305.20050: https://arxiv.org/abs/2305.20050
- Paper referenciado arXiv:2501.08328: https://arxiv.org/abs/2501.08328
