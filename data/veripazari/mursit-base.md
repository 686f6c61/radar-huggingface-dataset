# veripazari/Mursit-Base

## Resumen

Mursit-Base es un modelo de lenguaje enmascarado (Masked Language Model, MLM) para turco, desarrollado originalmente por NewMindAI y archivado en Hugging Face por VeriPazari. Se trata de un modelo entrenado desde cero sobre un corpus de aproximadamente 112,7 mil millones de tokens con predominio de turco, combinando fuentes legales (Yargıtay, Danıştay, tesis academicas del YOKTEZ) con datos web generales (FineWeb2, CulturaX). Su proposito es servir como modelo base para tareas de extraccion de caracteristicas, clasificacion de texto y reconocimiento de entidades en el dominio juridico turco.

Arquitectonicamente sigue ModernBERT-base, con 22 capas transformer, dimension oculta de 768, 12 cabezas de atencion y una ventana de contexto maxima de 1.024 tokens. Cuenta con 156,3 millones de parametros totales y un vocabulario de 59.008 tokens optimizado para la morfologia aglutinante del turco. A diferencia de otros modelos legales que parten de checkpoints existentes, este se inicializa aleatoriamente y se preentrena de forma completa.

Su relevancia radica en que cubre un nicho poco atendido: el procesamiento de lenguaje natural juridico en turco con un modelo entrenado nativamente, no adaptado. Publicado junto al articulo "Mecellem Models: Turkish Models Trained from Scratch and Continually Pre-trained for the Legal Domain" (arXiv:2601.16018), sirve de base para variantes posteriores como Mursit-Base-TR-Retrieval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder, MLM) |
| Parametros totales | 156.299.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

Detalles adicionales de arquitectura: 22 capas, hidden size 768, FFN 1.152, 12 cabezas de atencion de 64 dimensiones, activacion GeGLU, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE con theta=10.000), ventana deslizante local de 128 en capas locales, vocabulario de 59.008 tokens.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer con mejoras sobre BERT clasico: RoPE en lugar de embeddings posicionales absolutos, RMSNorm, GeGLU y atencion de ventana deslizante en capas alternas. Se entrena con objetivo de modelado de lenguaje enmascarado (MLM) usando la estrategia 80-10-10 (80% token [MASK], 10% aleatorio, 10% sin cambios) y una tasa de enmascaramiento del 30% durante el preentrenamiento, aunque se evalua al 15% para comparaciones justas.

El corpus de preentrenamiento suma unos 112,7 mil millones de tokens: 10,3 millones de secuencias del Yargıtay (~3,43B tokens), 151K del Danıştay (~0,11B), 21,1 millones de secuencias de tesis academicas YOKTEZ (~9,61B tras OCR) y 212 millones de secuencias web generales en turco (~96,17B tokens) procedentes de FineWeb2 y CulturaX. Se aplica deduplicacion semantica con SemHash, filtrado de calidad FineWeb y empaquetado de paginas para los documentos YOKTEZ. El entrenamiento se ejecuto en 16 nodos del supercomputador MareNostrum 5 ACC (BSC) con 64 GPU NVIDIA H100 de 64 GB, interconexion InfiniBand de 800 Gb/s y NVLink intra-nodo, usando MosaicML Composer, optimizador Decoupled StableAdamW, learning rate 5e-4 con warmup_stable_decay y precision mixta BF16.

## Capacidades

- Generacion de representaciones contextuales de texto (feature extraction) para clasificacion, NER y similitud semantica.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Modelado de lenguaje enmascarado como tarea de preentrenamiento y evaluacion.
- Procesamiento de texto juridico turco: sentencias, resoluciones y tesis academicas.
- Base para modelos de recuperacion (retrieval) e embeddings densos, como Mursit-Base-TR-Retrieval.
- Soporte bilingue turco-ingles, con foco principal en turco.
- Tokenizer adaptado a la morfologia aglutinante del turco (vocabulario de 59.008 tokens).
- No soporta tool calling, function calling, agentes, vision ni audio: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion de documentos juridicos: el modelo puede usarse como encoder para categorizar sentencias, demandas o resoluciones por materia (laboral, penal, civil) aprovechando su preentrenamiento sobre corpus del Yargıtay y Danıştay.
- Reconocimiento de entidades nombradas (NER) en textos legales: extraccion de nombres de partes, jueces, tribunales y referencias normativas en resoluciones turcas.
- Busqueda semantica en jurisprudencia: generacion de embeddings para un motor de recuperacion sobre bases de sentencias, con la variante Mursit-Base-TR-Retrieval como paso siguiente.
- Filtrado y deduplicacion de corpus legales: uso de embeddings para agrupar documentos similares y eliminar redundancias en pipelines de datos juridicos.
- Analisis de tesis academicas: clasificacion y extraccion de caracteristicas de los documentos YOKTEZ procesados con OCR, un dominio especifico cubierto por el corpus.
- Base para fine-tuning en tareas downstream: punto de partida para ajustar clasificadores de contratos, deteccion de clausulas abusivas o analisis de riesgo legal en turco.
- Moderacion y triaje de consultas legales: clasificacion de consultas entrantes por area de practica antes de derivarlas a un especialista.

## Benchmarks y rendimiento

Resultados de precision MLM (estrategia 80-10-10, evaluados al 15% de enmascaramiento) sobre los conjuntos blackerx/turkish_v2, fthbrmnby/turkish_product_reviews, hazal/Turkish-Biomedical-corpus-trM y newmindai/EuroHPC-Legal:

| Modelo | MLM medio (%) |
|---|---|
| boun-tabilab/TabiBERT | 69,57 |
| newmindai/Mursit-Large | 67,25 |
| ytu-ce-cosmos/turkish-large-bert-cased | 65,03 |
| dbmdz/bert-base-turkish-cased | 64,98 |
| newmindai/Mursit-Base | 64,05 |
| KocLab-Bilkent/BERTurk-Legal | 54,10 |
| ytu-ce-cosmos/turkish-base-bert-uncased | 52,69 |

El modelo reporta ademas una precision MLM del 57,62% segun la model card en la seccion de caracteristicas clave y del 64,05% en la tabla comparativa; la discrepancia entre ambas cifras no se aclara en la informacion disponible. No se han publicado resultados de benchmarks MTEB-Turkish completos en la informacion disponible (la model card los menciona pero el contenido aparece truncado).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 320 MB para los pesos (156M parametros); en FP32 unos 640 MB.
- En cuantizacion INT8: alrededor de 160 MB; en INT4: unos 80 MB (estimaciones teoricas, no se publican ficheros GGUF oficiales).
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes.
- GPU recomendadas para entrenamiento/fine-tuning: NVIDIA A100, H100 o RTX 4090; para inferencia basta una GPU de gama media o CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Text Embeddings Inference (TEI) del ecosistema Hugging Face, y compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponible en la informacion proporcionada; al ser un encoder de 156M parametros, el throughput por lote es alto en GPU modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MLM medio (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mursit-Base (este) | 156M | 1.024 | 64,05 | Apache 2.0 | Hugging Face |
| newmindai/Mursit-Large | no disponible | no disponible | 67,25 | no disponible | Hugging Face |
| boun-tabilab/TabiBERT | no disponible | no disponible | 69,57 | no disponible | Hugging Face |
| dbmdz/bert-base-turkish-cased | no disponible | no disponible | 64,98 | no disponible | Hugging Face |
| KocLab-Bilkent/BERTurk-Legal | no disponible | no disponible | 54,10 | no disponible | Hugging Face |

Mursit-Base se situa en la media de los BERT turcos en precision MLM, por debajo de TabiBERT y Mursit-Large pero por encima de BERTurk-Legal en el dominio juridico. Su ventaja diferencial es el preentrenamiento nativo sobre corpus legal turco y la licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Es un modelo encoder (MLM), no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Ventana de contexto limitada a 1.024 tokens, insuficiente para documentos legales largos sin truncado o segmentacion.
- Riesgo de sesgo derivado del corpus: predominio de fuentes judiciales turcas y datos web, con posible infrarrepresentacion de registros dialectales o coloquiales.
- Riesgo de alucinacion en tareas de relleno de mascaras: las predicciones no deben tomarse como hechos verificados.
- El modelo esta archivado por VeriPazari, no es el repositorio original de NewMindAI; conviene verificar la integridad y la version frente al checkpoint original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base ModernBERT y de las fuentes de datos (YOKTEZ, FineWeb2, CulturaX) por posibles restricciones subyacentes.
- No hay ficheros GGUF ni cuantizaciones publicadas; el despliegue en llama.cpp/Ollama requeriria conversion manual.
- La discrepancia entre las cifras de precision MLM reportadas (57,62% vs 64,05%) aconseja validar el rendimiento en el conjunto de datos propio antes de produccion.

## Enlaces

- Modelo en Hugging Face (archivo VeriPazari): https://huggingface.co/veripazari/Mursit-Base
- Modelo original (NewMindAI): https://huggingface.co/newmindai/Mursit-Base
- Articulo: https://huggingface.co/papers/2601.16018
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Demo (HF Space Mizan): https://huggingface.co/spaces/newmindai/Mizan
- Plataforma VeriPazari: https://veripazari.com.tr
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Dataset legal de evaluacion: https://huggingface.co/datasets/newmindai/EuroHPC-Legal
