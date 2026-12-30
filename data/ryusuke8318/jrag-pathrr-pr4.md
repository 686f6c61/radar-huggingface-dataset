# ryusuke8318/JRAG-PathRR-pr4

## Resumen

JRAG-PathRR-pr4 es un modelo de reranking en japonés desarrollado por el usuario ryusuke8318, obtenido mediante ajuste fino completo (fine-tuning de todos los parámetros) del modelo cl-nagoya/ruri-v3-reranker-310m. Su función es puntuar candidatos en la segunda etapa de un pipeline de recuperación multi-etapa (multi-hop retrieval) sobre Wikipedia en japonés, dentro de un sistema RAG. El ajuste se realizó con pérdida BCE, tasa de aprendizaje 1e-5, una época, peso 4.0 para los positivos y longitud máxima de 512 tokens.

El modelo se creó para el proyecto final del curso "LLM講座2 2026", una competición de RAG en la que un LLM (Qwen3.5-0.8B) responde preguntas recuperando información de Wikipedia japonesa. La relevancia actual reside en que aborda un problema específico y poco cubierto: el reranking en búsquedas de múltiples saltos, donde la primera etapa recupera artículos y una segunda etapa debe puntuar fragmentos concretos dentro de las rutas de recuperación.

Con 315.203.329 parámetros y un repositorio de 0,6 GB en formato safetensors (float16), es un modelo compacto orientado a inferencia eficiente. Su licencia Apache-2.0 facilita su uso comercial, aunque el modelo base y los datos de entrenamiento tienen sus propias condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base cl-nagoya/ruri-v3-reranker-310m) |
| Parámetros totales | 315.203.329 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos guardados en float16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de cl-nagoya/ruri-v3-reranker-310m, un reranker basado en ModernBERT de 310M de parámetros. Sobre esa base se realizó un ajuste fino completo de todos los parámetros con pérdida BCE (binary cross-entropy), learning rate de 1e-5, una época, peso de 4.0 para los ejemplos positivos y longitud máxima de 512 tokens. Los pesos se guardaron en float16.

Los datos de entrenamiento son 4.925 preguntas sintéticas de dos saltos generadas por reglas (concatenando nombres de artículo y plantillas, sin generación por LLM ni corrección humana). Estas preguntas se pasaron por el mismo pipeline de recuperación multi-etapa del notebook de entrega (hasta el paso Step 6.4), y los pares (pregunta con chunks recorridos, candidato) se etiquetaron por reglas: se asigna 1 al chunk correcto de la última etapa en el haz que sigue el artículo correcto de la primera etapa, y 0 al resto de candidatos. Se excluyeron los chunks incorrectos que contenían la cadena de la respuesta. Las preguntas y chunks de evidencia del conjunto de evaluación propio no se incluyeron en el entrenamiento.

Las fuentes de datos son JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido en el curso (Wikipedia japonesa, CC BY-SA 4.0). Los datos fueron filtrados, combinados por reglas y reformateados para el entrenamiento.

## Capacidades

- Reranking de candidatos en japonés: puntúa pares (consulta, fragmento) para ordenar resultados de recuperación.
- Búsqueda multi-hop: diseñado específicamente para la segunda etapa de recuperación en pipelines de múltiples saltos sobre Wikipedia japonesa.
- Procesamiento de contexto de hasta 512 tokens por par consulta-documento.
- Integración en pipelines RAG: pensado para combinarse con un retriever de primera etapa y un LLM generador.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Reranking en sistemas RAG sobre Wikipedia japonesa: el modelo puntúa los fragmentos candidatos recuperados en una primera etapa para que el LLM generador reciba solo los más relevantes, reduciendo ruido en el contexto.
- Búsqueda multi-hop en bases documentales japonesas: en consultas que requieren encadenar información de varios artículos, el modelo puntúa los candidatos de la segunda etapa siguiendo las rutas de recuperación.
- Sistemas de preguntas y respuestas sobre corpus japoneses: mejora la precisión del contexto entregado al generador en aplicaciones de QA con documentación en japonés.
- Filtrado de resultados en motores de búsqueda internos en japonés: ordena los documentos recuperados por relevancia antes de mostrarlos al usuario.
- Evaluación de pipelines de recuperación: sirve como componente de scoring para comparar configuraciones de retrieval en experimentos de investigación.
- Integración en sistemas de atención al cliente en japonés: al priorizar los fragmentos más relevantes de una base de conocimiento, mejora la calidad de las respuestas generadas por un LLM.
- Componente de ensembles de reranking: el autor lo combinó con el modelo base promediando pesos (0.8 del original + 0.2 de este modelo, en float32) en el modelo JRAG-PathRR-pr4s2, lo que sugiere su uso como pieza de un ensemble.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de evaluación (como nDCG, MRR o precisión de recuperación) para este modelo ni para el ensemble JRAG-PathRR-pr4s2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en float16 para los pesos (315M de parámetros); en cuantización de 8 bits o 4 bits podría reducirse a unos 0,3-0,4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, con amplio margen; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo de tipo encoder/reranker basado en ModernBERT, es compatible con bibliotecas de transformers y con frameworks de serving como TGI o vLLM (soporte de rerankers sujeto a la versión); no se indica compatibilidad con llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4 | 315M | 512 tokens | japonés | Apache-2.0 | Fine-tune de ruri-v3-reranker-310m para reranking multi-hop |
| cl-nagoya/ruri-v3-reranker-310m | 310M | no disponible | japonés | Apache-2.0 | Modelo base; reranker general en japonés |
| JRAG-PathRR-pr4s2 | no disponible | no disponible | japonés | no disponible | Ensemble del autor (0.8 base + 0.2 pr4) usado en la entrega |

El modelo base cl-nagoya/ruri-v3-reranker-310m es la alternativa directa más comparable, ya que comparte arquitectura y tamaño. La diferencia principal es que JRAG-PathRR-pr4 está especializado en la segunda etapa de recuperación multi-hop sobre Wikipedia japonesa, mientras que el base es un reranker de propósito más general. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente con 4.925 preguntas sintéticas de dos saltos sobre Wikipedia japonesa; su rendimiento fuera de ese dominio (otros corpus, otros idiomas, consultas de un solo salto) no está validado.
- Solo japonés: el modelo está etiquetado con el idioma ja y no se ha evaluado en otros idiomas.
- Ventana de contexto limitada a 512 tokens, lo que restringe el tamaño de los fragmentos que puede puntuar.
- Datos de entrenamiento sintéticos generados por reglas, sin verificación humana ni generación por LLM, lo que puede introducir sesgos en la distribución de positivos y negativos.
- Riesgo de sobreajuste al pipeline de recuperación específico del curso (configuración de búsqueda del notebook de entrega), ya que los ejemplos se generaron con esa configuración concreta.
- No es un modelo generativo: no puede usarse para responder preguntas directamente, solo para puntuar candidatos.
- El autor recomienda no usarlo solo, sino combinado con el modelo base mediante promedio de pesos (JRAG-PathRR-pr4s2) para la entrega.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento incluyen fuentes con licencias CC BY-SA 3.0 y CC BY-SA 4.0, cuyas condiciones de atribución y compartición podrían afectar a usos derivados.
- Sin resultados de benchmarks publicados, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4
- Ensemble JRAG-PathRR-pr4s2: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s2
- Modelo base cl-nagoya/ruri-v3-reranker-310m: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
