# s-ds-hiro/qwen35-08b-matsuoken2-evsel

## Resumen

`s-ds-hiro/qwen35-08b-matsuoken2-evsel` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-0.8B` desarrollado por el usuario s-ds-hiro en el marco del curso de LLM del laboratorio Matsuo (Universidad de Tokio, edición 2026). No se trata de un modelo generativo de propósito general, sino de un reranker binario especializado: dado un par formado por una pregunta y un único fragmento de documentación, el modelo decide si ese fragmento contiene la respuesta o una pista suficiente para llegar a ella, respondiendo "sí" o "no". Se integra, por tanto, en la fase de recuperación de un pipeline RAG, no en la fase de generación.

El modelo conserva la arquitectura y el tokenizador de Qwen3.5-0.8B (transformers, safetensors, pipeline `image-text-to-text`), con 852.985.920 parámetros reales según los pesos publicados y un repositorio de 3,4 GB. El ajuste se realizó con LoRA (r=16, alpha=32, dropout=0.05, learning rate 1e-4, 2 épocas) y posterior fusión de pesos en la arquitectura original, de modo que la inferencia no requiere adaptadores adicionales.

Su relevancia es acotada pero clara: demuestra un flujo completo de especialización de un modelo pequeño (sub-1000 M de parámetros) para una tarea de clasificación de relevancia en japonés, con licencia Apache 2.0 y pesos abiertos. Es útil como referencia metodológica y como componente ligero de filtrado en sistemas RAG en japonés, pero no debe emplearse como generador de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste LoRA fusionado sobre la arquitectura original |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en metadatos; el entrenamiento y los datos de evaluación son en japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` (revisión `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de la familia Qwen3.5. Sobre él se aplicó un ajuste supervisado con LoRA de rango 16, alpha 32, dropout 0.05, learning rate 1e-4 y 2 épocas, tras el cual los adaptadores se fusionaron en los pesos base, preservando la arquitectura original sin cambios estructurales. No se documenta uso de RLHF ni DPO; el entrenamiento es de tipo supervisado sobre etiquetas binarias generadas automáticamente.

Los datos de entrenamiento se construyeron de forma mecánica a partir de tres corpus japoneses: JEMHopQA (split `train`), NIILC QA (splits dev y test, excluyendo las preguntas reservadas para validación cruzada) y JSQuAD/JGLUE (split `train`), todos con licencia CC BY-SA 4.0. Los fragmentos de documentación provienen del conjunto `bumbuboon/llm-course-final-2026`, derivado de Wikipedia en japonés (CC BY-SA 4.0). A partir de las preguntas, respuestas y títulos de artículo se generaron pares pregunta-fragmento con etiqueta sí/no. El conjunto de datos de entrenamiento se identifica como `evsel_data_20261123_190830`, con hash de prompt `evsel_prompt_sha16=067386e5301e4de4`. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación binaria de relevancia: dado un par pregunta + fragmento, emite una decisión "sí/no" sobre si el fragmento contiene la respuesta o una pista hacia ella.
- Reranking en pipelines RAG: pensado para la etapa de recuperación, filtrando candidatos antes de la generación.
- Comprensión lectora en japonés: entrenado con corpus de QA extractivo y multi-hop en japonés (JEMHopQA, NIILC QA, JSQuAD).
- Manejo de preguntas multi-hop: JEMHopQA incluye preguntas que requieren razonamiento sobre varias entidades, lo que aporta cierta robustez en la detección de pistas indirectas.
- Inferencia ligera: 853 M de parámetros permiten ejecución en CPU o GPU de gama baja.
- No soporta generación de respuestas: la model card indica explícitamente que no debe usarse para generar la contestación.
- No se documentan capacidades de tool calling, agentes, visión operativa ni modo de razonamiento explícito, pese a que el pipeline declarado sea `image-text-to-text`.

## Casos de uso

- Filtrado de candidatos en RAG documental en japonés: tras una búsqueda vectorial o BM25 que devuelva decenas de fragmentos, el modelo puntúa cada par pregunta-fragmento y descarta los irrelevantes antes de pasarlos al generador, reduciendo coste y alucinaciones del LLM final.
- Reranking de segunda etapa: combinado con un retriever denso, actúa como reordenador binario de bajo coste computacional, adecuado para entornos con presupuesto de GPU limitado.
- Sistemas de QA sobre Wikipedia japonesa: su entrenamiento con fragmentos derivados de Wikipedia y datasets como JEMHopQA lo hace directamente aplicable a bases de conocimiento enciclopédicas en japonés.
- Validación de contexto en asistentes conversacionales: antes de inyectar un documento en el prompt del modelo generador, se comprueba que realmente responde a la consulta del usuario, evitando contexto ruidoso.
- Detección de preguntas multi-hop: para consultas que requieren combinar varias fuentes, el modelo puede señalar qué fragmentos aportan pistas parciales, guiando una recuperación iterativa.
- Prototipado académico y docencia: sirve como ejemplo reproducible de ajuste LoRA sobre un modelo pequeño para clasificación de relevancia, con licencia permisiva y pesos abiertos.
- Moderación de recuperación en producción: como clasificador binario rápido (853 M de parámetros), puede desplegarse en CPU para prefiltrar grandes volúmenes de pares pregunta-documento con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones cuantitativas con otros rerankers.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos (853 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,9-1,2 GB; en 4 bits, alrededor de 0,5-0,8 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB, RTX 4060, RTX 4090 o incluso una GTX 1650 de 4 GB en fp16 son suficientes. En entornos de servidor, A100/H100 no son necesarios, pero permitirían alto throughput por batching.
- Cabe en GPU consumer: sí, holgadamente, en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera latencia de decenas de milisegundos por par en GPU consumer y batching eficiente en servidor, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `s-ds-hiro/qwen35-08b-matsuoken2-evsel` | 853 M | no disponible | Reranker binario RAG (japonés) | Apache 2.0 | Hugging Face, 12 descargas |
| `Qwen/Qwen3.5-0.8B` (base) | ~0.8 B | no disponible | Generación multimodal | Apache 2.0 | Hugging Face |
| Rerankers multilingües tipo BGE-reranker-v2-m3 | ~568 M | 8192 tokens | Reranking cross-encoder multilingüe | Apache 2.0 / MIT según variante | Hugging Face, ampliamente usado |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado métricas de este modelo frente a alternativas. Frente al base Qwen3.5-0.8B, la diferencia es funcional (clasificador especializado frente a generador). Frente a rerankers consolidados como BGE-reranker, la ventaja de este ajuste es su especialización en japonés y su origen en datos de QA japonés, pero carece de evaluación pública que respalde su superioridad.

## Limitaciones y advertencias

- Uso restringido a clasificación de relevancia: la model card prohíbe explícitamente emplearlo para generar respuestas; hacerlo produciría salidas no fiables.
- Idiomas: no se documentan idiomas soportados en metadatos; el entrenamiento es exclusivamente en japonés, por lo que su rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Sesgos: los corpus de entrenamiento (Wikipedia japonesa, JEMHopQA, NIILC QA, JSQuAD) pueden introducir sesgos de cobertura temática y de estilo enciclopédico; no se documenta ninguna mitigación.
- Alucinación: al ser un clasificador binario, el riesgo se manifiesta como falsos positivos (aceptar fragmentos irrelevantes) o falsos negativos (descartar fragmentos útiles), sin métricas publicadas que cuantifiquen la tasa de error.
- Licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas de esos datos; conviene revisar la compatibilidad antes de un despliegue comercial.
- Contexto: no se especifica la longitud máxima de contexto efectiva; fragmentos largos podrían truncarse sin aviso.
- Madurez: 12 descargas y 0 likes en el momento de la consulta; es un artefacto académico sin validación externa ni mantenimiento documentado.
- Reproducibilidad: se documentan hiperparámetros y hash del prompt de entrenamiento, pero no se publica el conjunto de datos exacto ni el script de evaluación, lo que limita la verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-evsel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
