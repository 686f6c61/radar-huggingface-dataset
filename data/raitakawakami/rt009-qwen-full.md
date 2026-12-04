# raitakawakami/rt009-qwen-full

## Resumen

rt009-qwen-full es un modelo de reordenación (reranker) para sistemas RAG en japonés, desarrollado por el usuario raitakawakami como proyecto final del curso "LLM講座2 2026". Se trata de un ajuste fino mediante LoRA del modelo Qwen/Qwen3-Reranker-0.6B, con los pesos delta fusionados en los pesos originales. Su función es reordenar candidatos ya recuperados por un primer reranker, recibiendo como entrada la pregunta y las evidencias previamente obtenidas para volver a puntuarlas.

El modelo cuenta con 595.776.512 parámetros (aproximadamente 0,6 mil millones) y se distribuye en formato safetensors bajo licencia Apache-2.0. Está especializado exclusivamente en japonés y su pipeline declarado es text-generation, aunque su uso real es la reordenación de documentos en pipelines de recuperación aumentada.

Su relevancia es limitada y de nicho: se publica como entrega académica, con solo 8 descargas y sin métricas de evaluación publicadas. Resulta útil como referencia de cómo ajustar un reranker Qwen3 pequeño con datos japoneses de QA multietapa, pero no debe considerarse un modelo listo para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-Reranker-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-Reranker-0.6B (revision e61197ed45024b0ed8a2d74b80b4d909f1255473) |
| Metodo de ajuste | LoRA con fusion de deltas en los pesos originales |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B, un transformer decoder-only de aproximadamente 0,6 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino con LoRA, cuyos deltas se fusionaron posteriormente en los pesos originales, de modo que el artefacto publicado es un modelo denso estándar cargable con transformers. No se especifican en la model card detalles sobre hiperparámetros de entrenamiento, número de tokens vistos, rangos de LoRA ni configuración de RLHF o DPO.

Los datos de entrenamiento son exclusivamente japoneses y provienen de cinco fuentes: JEMHopQA (preguntas multietapa con evidencias, CC BY-SA 4.0), TyDi QA en japonés tarea primaria (Apache-2.0), NIILC QA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y los fragmentos distribuidos del curso final derivados de Wikipedia japonesa (CC BY-SA 4.0), incluyendo QA sintéticas generadas a partir de esos fragmentos. Los ejemplos se formatearon como pares pregunta-evidencia para la tarea de reordenación, combinando casos de un solo salto y de múltiples saltos. No se documenta ninguna innovación técnica adicional más allá del propio ajuste LoRA.

## Capacidades

- Reordenación de documentos en japonés: recibe una pregunta y un conjunto de evidencias recuperadas y vuelve a puntuar cada candidato.
- Manejo de preguntas multietapa (multi-hop), gracias a los ejemplos de JEMHopQA y a los pares sintéticos que combinan varios documentos.
- Procesamiento de pares pregunta-evidencia en formato de generación de texto, ya que el pipeline declarado es text-generation.
- Especialización monolingüe en japonés; no se declara soporte para otros idiomas.
- No se documentan capacidades de tool calling, function calling, razonamiento agéntico, visión, audio ni modo de pensamiento explícito.
- No se documenta el uso de etiquetas think en la model card.

## Casos de uso

- Segunda etapa de reordenación en un pipeline RAG japonés: tras un primer reranker que reduce el conjunto de candidatos, este modelo vuelve a puntuar los documentos seleccionados usando la pregunta y las evidencias ya recuperadas, mejorando la precisión de la selección final.
- Búsqueda documental interna en empresas japonesas: sobre un corpus de manuales o políticas, el modelo reordena los fragmentos recuperados antes de pasarlos al generador, reduciendo el ruido en las respuestas.
- Atención al cliente con base de conocimiento en japonés: integrado en un sistema de FAQ, reordena las respuestas candidatas para que el generador reciba el contexto más relevante.
- Sistemas de preguntas multietapa sobre Wikipedia japonesa: adecuado para preguntas que requieren combinar información de varios artículos, dado el entrenamiento con JEMHopQA y con pares sintéticos multi-documento.
- Evaluación académica de técnicas de ajuste LoRA en rerankers pequeños: sirve como referencia reproducible de un fine-tuning sobre Qwen3-Reranker-0.6B con datos japoneses.
- Prototipado de investigación en recuperación de información japonesa: permite experimentar con un reranker de 0,6B parámetros en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de reordenación (nDCG, MRR, MAP) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,2 GB solo para los pesos, más overhead de activaciones y KV cache; un presupuesto práctico de 2-3 GB es suficiente para lotes pequeños.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con al menos 4 GB de VRAM.
- GPU de datacenter: A100, H100 y L4 no son necesarias para este tamaño, aunque pueden usarse para alto throughput.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible) y, en principio, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se publican conversiones oficiales.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,6B, la latencia por par pregunta-evidencia debería ser de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| rt009-qwen-full | 595,8 M | no disponible | japones | apache-2.0 | Ajuste LoRA de Qwen3-Reranker-0.6B; sin benchmarks publicados |
| Qwen/Qwen3-Reranker-0.6B | ~0,6 B | no disponible en esta ficha | multilingue | apache-2.0 | Modelo base; reranker generalista de referencia |
| BAAI/bge-reranker-v2-m3 | ~0,6 B | no disponible en esta ficha | multilingue | apache-2.0 | Reranker multilingüe ampliamente usado en RAG |
| jinaai/jina-reranker-v2-base-multilingual | ~0,3 B | no disponible en esta ficha | multilingue | cc-by-nc-4.0 | Reranker multilingüe; licencia no comercial |

La comparación se limita a parámetros, licencia y disponibilidad, ya que no hay datos de rendimiento publicados para rt009-qwen-full que permitan contrastar métricas de reordenación.

## Limitaciones y advertencias

- Modelo de nicho con 8 descargas y 0 likes: no ha sido validado por la comunidad ni cuenta con evaluación independiente.
- Ausencia total de benchmarks: no hay evidencia publicada de que supere al modelo base Qwen3-Reranker-0.6B en la tarea de reordenación.
- Entrenado exclusivamente en japonés: su uso con otros idiomas no está soportado y probablemente degrade el rendimiento.
- Riesgo de sobreajuste a los datasets de entrenamiento (JEMHopQA, TyDi QA, NIILC QA, auto-wiki-qa y los fragmentos del curso), lo que puede limitar la generalización a dominios distintos.
- Los datos de entrenamiento incluyen QA sintéticas derivadas de Wikipedia japonesa, lo que puede introducir sesgos y errores factuales en la puntuación.
- Aunque la licencia es Apache-2.0, algunos datasets de entrenamiento tienen licencia CC BY-SA 4.0, lo que conviene revisar si se redistribuye el modelo con fines comerciales.
- No se documentan limitaciones de contexto ni comportamiento con entradas largas; se desconoce cómo maneja evidencias que excedan la ventana del modelo base.
- No apto para producción sin una evaluación previa con datos propios y métricas de reordenación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raitakawakami/rt009-qwen-full
- Modelo base Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Revisión concreta del modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso final: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
