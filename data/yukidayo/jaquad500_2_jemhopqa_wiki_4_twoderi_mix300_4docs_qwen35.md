# Yukidayo/jaquad500_2_JEMHopQA_wiki_4_twoderi_mix300_4docs_qwen35

## Resumen

El modelo `jaquad500_2_JEMHopQA_wiki_4_twoderi_mix300_4docs_qwen35` es un ajuste fino (fine-tuning) de tipo LoRA fusionado sobre la base Qwen3.5-0.8B, desarrollado por el usuario Yukidayo. Se trata de un modelo especializado en tareas de respuesta a preguntas (QA) en japonés, entrenado específicamente sobre el conjunto de datos JEMHopQA, un benchmark de preguntas que requieren razonamiento multi-salto y comparación de entidades. El modelo parte de un ajuste previo del mismo autor (`jaquad500_2_JEMHopQA_wiki_4_twoderi_2_qwen35`) y constituye una iteración adicional del pipeline de entrenamiento.

Con 852.985.920 parámetros totales (aproximadamente 853 millones), este modelo se sitúa en la categoría de modelos pequeños, lo que lo hace adecuado para despliegues con recursos limitados. Su contexto de entrenamiento está orientado a tareas de QA con documentos de soporte (2 documentos de evidencia y 2 documentos señuelo por pregunta), y el formato de salida es JSON estructurado con las respuestas y sus justificaciones.

La relevancia de este modelo radica en su carácter experimental y de nicho: es un ejemplo de ajuste fino de bajo coste sobre una base pequeña para una tarea concreta de razonamiento en japonés, y su licencia Apache-2.0 permite su reutilización. No obstante, su adopción es muy limitada (12 descargas, 0 likes) y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles de atención no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer de aproximadamente 853 millones de parámetros. El ajuste se realizó mediante LoRA en precisión FP16 durante 3 épocas, y posteriormente se fusionó (merge) con el modelo de partida, que era a su vez un ajuste previo del mismo autor sobre la misma base. No se especifican en la información disponible detalles sobre la arquitectura interna de Qwen3.5 (tipo de atención, activaciones, etc.), el número de tokens de entrenamiento totales ni la composición completa del dataset más allá de la derivada de JEMHopQA.

El conjunto de datos de entrenamiento se construyó a partir de JEMHopQA (Ishii et al., licencia CC BY-SA 4.0). Concretamente, se extrajeron mecánicamente 100 preguntas de tipo composición y 200 de tipo comparación del conjunto oficial de entrenamiento, se concatenaron las derivaciones de cada pregunta con comas, y se añadieron 2 documentos de evidencia y 2 documentos señuelo (dummy) por pregunta, todo formateado como JSON de profesor. No se menciona el uso de RLHF o DPO; el entrenamiento es supervisado (SFT) vía LoRA.

## Capacidades

- Generación de respuestas a preguntas en japonés, con formato JSON estructurado que incluye respuesta y justificación.
- Razonamiento multi-salto y comparación de entidades, orientado al benchmark JEMHopQA.
- Manejo de documentos de contexto con evidencia y señuelos (2+2 documentos por pregunta).
- Capacidad de seguir instrucciones de formato (salida JSON de profesor).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas al japonés según la model card.

## Casos de uso

- Respuesta a preguntas multi-salto en japonés: el modelo puede recibir una pregunta y varios documentos de contexto para producir una respuesta razonada en JSON, adecuado para sistemas de QA sobre corpus documentales japoneses.
- Evaluación de pipelines de QA: sirve como modelo de referencia pequeño para comparar estrategias de recuperación y selección de evidencia en tareas JEMHopQA.
- Extracción de justificaciones: al generar JSON con la respuesta y su fundamento, puede integrarse en sistemas que requieran trazabilidad de la respuesta.
- Prototipado de asistentes documentales en japonés: su tamaño reducido permite desplegarlo en entornos con GPU de gama media para pruebas de concepto.
- Investigación en ajuste fino de bajo coste: es un ejemplo reproducible de LoRA + merge sobre una base pequeña para una tarea concreta.
- Filtrado y comparación de entidades: las preguntas de tipo comparación del dataset lo hacen útil para tareas de comparación estructurada en dominios japoneses.
- Generación de datos sintéticos de QA: puede emplearse para producir pares pregunta-respuesta-justificación en japonés en pipelines de aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos (853 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB.
- En cuantización de 8 bits: aproximadamente 0,9 GB de pesos; en 4 bits: aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente en FP16; para cuantizaciones 4/8 bits basta con 2 GB.
- Cabe en GPU consumer sin problema, incluidas integradas con memoria compartida en cuantización 4 bits.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/Ollama (si se generan GGUF, no publicados), vLLM (soporte para Qwen3.5 no confirmado en la información disponible), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jaquad500_2_JEMHopQA_wiki_4_twoderi_mix300_4docs_qwen35 | 853 M | no disponible | Apache-2.0 | Hugging Face (12 descargas) | Ajuste específico JEMHopQA en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~853 M | no disponible | Apache-2.0 | Hugging Face | Modelo base generalista multilingüe |
| Yukidayo/jaquad500_2_JEMHopQA_wiki_4_twoderi_2_qwen35 | ~853 M | no disponible | Apache-2.0 | Hugging Face | Iteración previa del mismo autor |
| Modelos QA japoneses pequeños (p. ej. basados en Llama/BERT) | variable | variable | variable | variable | No se dispone de comparación directa en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en japonés; no se garantiza un comportamiento correcto en otros idiomas.
- Especializado en el formato y dominio de JEMHopQA; puede degradarse fuera de ese tipo de preguntas y estructura de documentos.
- Riesgo de alucinación inherente a modelos pequeños y a la generación de JSON estructurado; las justificaciones pueden no ser fieles a la evidencia.
- No se han publicado evaluaciones formales, por lo que su calidad real en producción es desconocida.
- El dataset de entrenamiento deriva de JEMHopQA con licencia CC BY-SA 4.0; aunque el modelo se distribuye como Apache-2.0, conviene revisar las obligaciones de atribución y compartir-igual de los datos subyacentes.
- Uso comercial permitido por la licencia Apache-2.0, pero sin garantías del autor ni soporte.
- Adopción muy baja (12 descargas, 0 likes) y sin mantenimiento documentado; no recomendable como dependencia crítica en producción sin validación propia.
- No se dispone de información sobre sesgos específicos, longitud de contexto efectiva ni robustez ante entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yukidayo/jaquad500_2_JEMHopQA_wiki_4_twoderi_mix300_4docs_qwen35
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Iteración previa del autor: https://huggingface.co/Yukidayo/jaquad500_2_JEMHopQA_wiki_4_twoderi_2_qwen35/tree/b039a8c8136f6630e943d183dae1aac44b507784
- Repositorio JEMHopQA: https://github.com/aiishii/JEMHopQA/tree/fed5024f4f39f02727e699cb7ccb67935a779a5a
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
