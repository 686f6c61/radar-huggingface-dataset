# veripazari/Mursit-Base

## Resumen

Mursit-Base es un modelo de lenguaje enmascarado (MLM) para turco, desarrollado originalmente por NewMindAI y archivado en el repositorio de VeriPazarı. Se trata de un modelo entrenado desde cero sobre un corpus de aproximadamente 112.700 millones de tokens de dominio turco, con un peso especial en texto jurídico (sentencias del Tribunal de Casación, del Consejo de Estado y tesis doctorales). La arquitectura es ModernBERT-base, con 156.299.392 parámetros totales (155M según la model card), 22 capas y una longitud máxima de secuencia de 1.024 tokens.

El modelo no es generativo: su función es producir representaciones contextuales y rellenar máscaras (fill-mask), sirviendo como base para tareas posteriores como clasificación de texto, reconocimiento de entidades nombradas y extracción de características. Su relevancia radica en que se inicializa aleatoriamente y se preentrena desde cero, en lugar de partir de un checkpoint multilingüe ya existente, lo que permite adaptar el tokenizador a la morfología aglutinante del turco y concentrar el entrenamiento en el dominio legal turco.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y también en formato ONNX, y está registrado en el paper "Mecellem Models: Turkish Models Trained from Scratch and Continually Pre-trained for the Legal Domain" (arXiv:2601.16018).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder, atención con ventana deslizante) |
| Parametros totales | 156.299.392 (safetensors); 155M según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors y ONNX; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

Mursit-Base es un transformer encoder de tipo ModernBERT con 22 capas, dimensión oculta de 768, FFN de 1.152, 12 cabezas de atención de 64 dimensiones cada una, activación GeGLU, normalización RMSNorm y embeddings posicionales rotatorios (RoPE) con θ=10.000. Incorpora atención de ventana deslizante con tamaño de ventana 128 en las capas locales. El vocabulario es de 59.008 tokens, con un tokenizador ajustado a la estructura morfológica del turco.

El preentrenamiento se realizó con enmascaramiento MLM al 30% (enfoque ModernBERT/RoBERTa), aunque la evaluación se hace al 15% para comparación justa, usando la estrategia 80-10-10 (80% token de máscara, 10% token aleatorio, 10% sin cambio). El corpus combina fuentes legales (Yargıtay: 10,3M secuencias y ~3,43B tokens; Danıştay: 151K secuencias y ~0,11B tokens; YÖKTEZ: 21,1M secuencias y ~9,61B tokens tras procesamiento OCR) con fuentes generales (FineWeb2 y CulturaX, subconjunto turco: 212M secuencias y ~96,17B tokens). Se aplicó deduplicación semántica con SemHash, filtrado de calidad FineWeb y page-packing para los documentos de YÖKTEZ. El entrenamiento usó MosaicML Composer con el optimizador Decoupled StableAdamW, tasa de aprendizaje 5×10⁻⁴, esquema warmup_stable_decay y precisión mixta BF16, sobre 16 nodos con 64 GPU NVIDIA H100 de 64 GB en el sistema MareNostrum 5 ACC del Barcelona Supercomputing Center, con interconexión InfiniBand de 800 Gb/s.

## Capacidades

- Relleno de máscaras (fill-mask) en turco, con precisión MLM del 64,05% en los datasets de evaluación.
- Extracción de características y generación de embeddings contextuales para texto turco.
- Clasificación de texto y reconocimiento de entidades nombradas como tareas posteriores.
- Modelo base para recuperación de información (la variante Mursit-Base-TR-Retrieval se construye sobre él).
- Comprensión de texto jurídico turco (sentencias, resoluciones, tesis académicas).
- Soporte bilingüe turco-inglés, aunque el entrenamiento está dominado por el turco.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso, al ser un encoder MLM.

## Casos de uso

- Clasificación de documentos jurídicos: el modelo puede usarse como encoder para etiquetar sentencias del Tribunal de Casación o del Consejo de Estado por materia, gracias al preentrenamiento sobre corpus legal turco.
- Reconocimiento de entidades nombradas en textos legales: extracción de partes, fechas y referencias normativas en resoluciones judiciales usando las representaciones contextuales del modelo.
- Búsqueda semántica en corpus jurídicos: generación de embeddings para un motor de recuperación sobre tesis y sentencias, aprovechando la variante Mursit-Base-TR-Retrieval.
- Análisis de opiniones de productos en turco: clasificación de reseñas y detección de sentimiento, dado que el corpus de evaluación incluye reseñas de productos turcos.
- Procesamiento de corpus biomédicos en turco: clasificación y extracción de información en textos clínicos, uno de los dominios de evaluación del modelo.
- Filtrado y deduplicación de datasets turcos: uso de los embeddings para agrupar documentos similares en pipelines de curación de datos.
- Rellenado de huecos en textos legales o académicos: tareas de fill-mask para asistir en la reconstrucción de fragmentos en documentos históricos o dañados.

## Benchmarks y rendimiento

Precisión MLM media (estrategia 80-10-10) en datasets turcos (blackerx/turkish_v2, fthbrmnby/turkish_product_reviews, hazal/Turkish-Biomedical-corpus-trM, newmindai/EuroHPC-Legal):

| Modelo | MLM medio (%) |
|---|---|
| boun-tabilab/TabiBERT | 69,57 |
| newmindai/Mursit-Large | 67,25 |
| ytu-ce-cosmos/turkish-large-bert-cased | 65,03 |
| dbmdz/bert-base-turkish-cased | 64,98 |
| newmindai/Mursit-Base (este modelo) | 64,05 |
| KocLab-Bilkent/BERTurk-Legal | 54,10 |
| ytu-ce-cosmos/turkish-base-bert-uncased | 52,69 |

La model card menciona una visualización de rendimiento en el benchmark MTEB-Turkish, pero no se proporcionan cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB para los pesos (156M parámetros), más memoria para activaciones y batch.
- VRAM estimada en FP32: aproximadamente 0,6 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; el preentrenamiento original usó 64× H100 de 64 GB.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Text Embeddings Inference (TEI), endpoints compatibles; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MLM medio (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mursit-Base | 156M | 1.024 | 64,05 | Apache 2.0 | Hugging Face |
| boun-tabilab/TabiBERT | No disponible | No disponible | 69,57 | No disponible | Hugging Face |
| dbmdz/bert-base-turkish-cased | No disponible | No disponible | 64,98 | No disponible | Hugging Face |
| KocLab-Bilkent/BERTurk-Legal | No disponible | No disponible | 54,10 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo MLM, no generativo: no puede usarse para chat, generación de texto libre ni agentes.
- Longitud de contexto limitada a 1.024 tokens, insuficiente para documentos legales largos sin segmentación previa.
- El entrenamiento está dominado por turco; el soporte de inglés es secundario y no se detalla su calidad.
- Riesgo de sesgos presentes en el corpus legal y web turco (sentencias, tesis, datos de FineWeb2 y CulturaX).
- Riesgo de alucinación en tareas de fill-mask: las predicciones pueden ser plausibles pero incorrectas, especialmente en dominios especializados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datos de origen (sentencias judiciales y tesis) para uso comercial en producción.
- El repositorio es un archivo de VeriPazarı del modelo original de NewMindAI; la documentación y el mantenimiento dependen del autor original.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp u Ollama, lo que limita despliegues ligeros fuera de transformers/ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/Mursit-Base
- Modelo original: https://huggingface.co/newmindai/Mursit-Base
- Paper: https://huggingface.co/papers/2601.16018
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Demo (HF Space Mizan): https://huggingface.co/spaces/newmindai/Mizan
- Plataforma VeriPazarı: https://veripazari.com.tr
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
