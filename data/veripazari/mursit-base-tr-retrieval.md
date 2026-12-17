# veripazari/Mursit-Base-TR-Retrieval

## Resumen

Mursit-Base-TR-Retrieval es un modelo de embeddings en turco desarrollado originalmente por newmindai y archivado por VeriPazarı. Está construido sobre una arquitectura ModernBERT-base de 155 millones de parámetros y ha sido preentrenado desde cero sobre un corpus de aproximadamente 112.700 millones de tokens con predominio del turco, incluyendo fuentes legales como resoluciones del Tribunal de Casación (Yargıtay), del Consejo de Estado (Danıştay) y tesis doctorales (YÖKTEZ). Posteriormente se ajustó mediante aprendizaje contrastivo para tareas de recuperación de información densa.

El modelo resuelve el problema de la búsqueda semántica y la recuperación de documentos en turco, con especial énfasis en el dominio jurídico. Su relevancia radica en que demuestra que los modelos MLM entrenables pueden servir como base para tareas de embeddings cuando la calidad del entrenamiento se evalúa por el rendimiento downstream y no solo por la pérdida de MLM. Obtiene una puntuación MTEB de 55,86 y una puntuación Legal de 47,52 en el benchmark MTEB-Turkish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder bidireccional con atención local y global alternada) |
| Parametros totales | 155.649.792 (155M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (max sequence length) |
| Tipos de cuantizacion | No disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | 768 |
| Capas | 22 |
| Tamano oculto | 768 |
| Tamano FFN | 1.152 |
| Cabezas de atencion | 12 cabezas de 64 dimensiones |
| Tamano de ventana | 128 (atencion de ventana deslizante en capas locales) |
| Vocabulario | 59.008 tokens |
| Tokenizador | BPE con patron de pre-tokenizacion Llama optimizado para morfologia turca |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, que incorpora avances modernos para encoders bidireccionales: atención local y global alternada para manejar contextos largos de forma eficiente, normalización previa a cada capa con RMSNorm, activación GeGLU en las capas MLP y embeddings posicionales rotatorios (RoPE) con θ=10.000. Cuenta con 22 capas transformer, tamaño oculto de 768, FFN de 1.152 y 12 cabezas de atención de 64 dimensiones cada una. El tokenizador es personalizado, entrenado sobre datos web turcos y documentos legales, con BPE y patrón de pre-tokenización Llama optimizado para la estructura morfológica del turco.

El preentrenamiento se realizó con Masked Language Modeling (MLM) al 15% de probabilidad de enmascaramiento, usando la estrategia 80-10-10 (80% token enmascarado, 10% aleatorio, 10% sin cambios). El corpus total fue de aproximadamente 112.700 millones de tokens: 3,43B del Tribunal de Casación, 0,11B del Consejo de Estado, 9,61B de tesis académicas (YÖKTEZ tras procesamiento DocsOCR) y 96,17B de fuentes generales turcas (FineWeb2 y CulturaX). Se aplicó deduplicación semántica con SemHash, filtrado de calidad FineWeb, filtrado por URL y page-packing para los documentos YÖKTEZ. El entrenamiento se ejecutó en el sistema MareNostrum 5 ACC del Barcelona Supercomputing Center con 16 nodos y 64 GPU NVIDIA H100 de 64 GB, usando MosaicML Composer con el optimizador Decoupled StableAdamW, tasa de aprendizaje 5×10⁻⁴ con schedule warmup_stable_decay y precisión mixta BF16.

El ajuste posterior para embeddings se realizó sobre el dataset MS MARCO-TR (920.106 tripletas) con la función de pérdida CachedGISTEmbedLoss y el modelo guía BGE-M3 (568M parámetros, embeddings de 1.024 dimensiones), usando Sentence Transformers, AdamW con tasa de aprendizaje 2×10⁻⁵ y weight decay 0,01, sobre 4 GPU H100 en un solo nodo con NVLink.

## Capacidades

- Generación de embeddings de oración y documento para similitud semántica y extracción de características.
- Recuperación de información densa (dense retrieval) en turco, con optimización específica para el dominio jurídico.
- Búsqueda semántica bilingüe turco-inglés (idiomas declarados tr y en).
- Ranking de pasajes y documentos mediante métricas de recuperación (nDCG@10, MRR@10, MAP@100).
- Extracción de características (feature-extraction) para pipelines de clasificación y clustering.
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- Soporte de despliegue en formato ONNX además de safetensors.

## Casos de uso

- Búsqueda semántica en bases de jurisprudencia turca: el modelo puede indexar y recuperar resoluciones del Tribunal de Casación y del Consejo de Estado usando similitud vectorial, aprovechando su entrenamiento específico sobre 3,43B y 0,11B de tokens legales respectivamente.
- Asistencia a abogados en localización de precedentes: dado un texto de consulta en turco, el modelo devuelve los pasajes legales más relevantes mediante recuperación densa, con una ventana de 1.024 tokens adecuada para fragmentos de sentencias.
- Sistemas de preguntas y respuestas sobre legislación: integrado en un pipeline RAG, el modelo actúa como recuperador sobre una base de documentos legales turcos antes de pasar el contexto a un modelo generativo.
- Búsqueda empresarial sobre tesis académicas: los documentos YÖKTEZ procesados durante el entrenamiento hacen del modelo un candidato para recuperar tesis por similitud semántica en turco.
- Clustering y deduplicación de documentos legales: los embeddings de 768 dimensiones permiten agrupar sentencias o contratos por temática y detectar duplicados semánticos en repositorios jurídicos.
- Filtrado y clasificación de documentos en flujos de trabajo legales: el modelo puede puntuar la relevancia de contratos o expedientes frente a criterios textuales en pipelines de automatización documental.
- Evaluación comparativa de sistemas de recuperación en turco: sirve como línea base reproducible para experimentos sobre MTEB-Turkish y recuperación jurídica, con métricas nDCG@10, MRR@10 y MAP@100.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| MTEB-Turkish | MTEB Score | 55,86 |
| MTEB-Turkish | Legal Score | 47,52 |

El modelo reporta estos resultados en el benchmark MTEB-Turkish, con una comparación visual frente a otros modelos turcos publicada en la model card. No se han publicado resultados desglosados por tarea (como MMLU, HumanEval o GSM8K) en la información disponible, ya que se trata de un modelo de embeddings y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 (155M parámetros); alrededor de 0,3 GB en cuantización de 8 bits; menos de 0,2 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA RTX 3050, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Sentence Transformers, text-embeddings-inference, ONNX Runtime, endpoints compatibles del Hub; no se indica soporte explícito de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Mursit-Base-TR-Retrieval | 155M | 1.024 | 768 | Apache 2.0 | MTEB 55,86 / Legal 47,52 |
| BGE-M3 (modelo guía usado en entrenamiento) | 568M | No disponible | 1.024 | No disponible en la información | No disponible |
| Otros modelos turcos de embeddings en MTEB-Turkish | No disponible | No disponible | No disponible | No disponible | Comparados gráficamente en la model card sin cifras desglosadas |

La información disponible solo permite comparar con BGE-M3 como modelo guía del entrenamiento contrastivo y con los modelos turcos representados en la gráfica comparativa de la model card, sin datos numéricos individuales. No se dispone de cifras de alternativas concretas como E5, GTE o multilingual-e5 en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero la recuperación puede devolver pasajes poco relevantes si la consulta queda fuera de la distribución de entrenamiento.
- Sesgos conocidos: el corpus está dominado por fuentes legales y web turcas, lo que puede sesgar la representación hacia el registro jurídico y descuidar otros dominios.
- Limitaciones de contexto: la ventana máxima es de 1.024 tokens, insuficiente para documentos legales completos, por lo que requiere fragmentación previa.
- Limitaciones de idioma: aunque declara turco e inglés, el entrenamiento es predominantemente turco; el rendimiento en inglés no está validado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- Caveat de producción: el modelo está archivado por VeriPazarı con la documentación original de newmindai; conviene verificar la versión original en el Hub antes de desplegar.
- El modelo no incluye cabecera de clasificación ni generación; su uso en producción requiere integrarlo en un pipeline de recuperación o similitud.
- No se han publicado datos de latencia, throughput ni consumo energético, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Hugging Face (archivo VeriPazarı): https://huggingface.co/veripazari/Mursit-Base-TR-Retrieval
- Hugging Face (original newmindai): https://huggingface.co/newmindai/Mursit-Base-TR-Retrieval
- Modelo base: https://huggingface.co/newmindai/Mursit-Base
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Demo en Hugging Face Space (Mizan): https://huggingface.co/spaces/newmindai/Mizan
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset MS MARCO-TR: https://huggingface.co/datasets/newmindai/ms-marco-turkish-triplets
- Dataset EuroHPC-Legal: https://huggingface.co/datasets/newmindai/EuroHPC-Legal
- Articulo arXiv 2601.16018: https://arxiv.org/abs/2601.16018
- Articulo arXiv 2402.03216: https://arxiv.org/abs/2402.03216
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
