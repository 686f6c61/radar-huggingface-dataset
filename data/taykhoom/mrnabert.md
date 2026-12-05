# Taykhoom/mRNABERT

## Resumen

mRNABERT es un modelo de lenguaje especializado en secuencias de ARN mensajero (mRNA), desarrollado originalmente por el autor YYLY66 y portado a Hugging Face por Taykhoom. Se trata de un encoder tipo BERT basado en la arquitectura MosaicBERT, con 114 millones de parámetros, preentrenado mediante masked language modeling (MLM) y aprendizaje contrastivo sobre 18 millones de secuencias de mRNA curadas. Su objetivo es generar representaciones densas (embeddings) de secuencias de mRNA que integren características semánticas de aminoácidos, lo que lo hace útil para tareas de biología computacional como la predicción de estabilidad del ARN, la optimización de secuencias codificantes o la clasificación funcional.

El modelo emplea un vocabulario híbrido específico de 74 tokens que combina nucleótidos individuales (para regiones UTR) y los 64 codones posibles (para regiones CDS), junto con tokens especiales. Usa codificación posicional ALiBi en lugar de embeddings posicionales aprendidos, lo que permite extrapolación a secuencias más largas que las vistas en entrenamiento. El límite práctico configurado es de 10.000 tokens, aunque el preentrenamiento MLM se realizó con 1.024 tokens.

Este repositorio concreto contiene únicamente los pesos y el tokenizador; el código del modelo se carga desde `Taykhoom/MosaicBERT-updated` mediante `trust_remote_code=True`. La verificación de paridad bit-exacta contra el checkpoint original de YYLY66 (diferencia máxima absoluta de 0.00 en las 13 capas de representación y en los logits MLM) garantiza que se trata de un port fiel, con el añadido de soporte para SDPA y Flash Attention 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MosaicBERT encoder (post-LN, GeGLU, unpadding, ALiBi) |
| Parametros totales | 114.038.090 (~114M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10.000 tokens (límite práctico configurado); preentrenamiento MLM con 1.024 tokens; ALiBi permite crecimiento dinámico |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de secuencias biológicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

mRNABERT es un transformer encoder de 12 capas con 12 cabezas de atención, dimensión de embedding de 768 y dimensión oculta de FFN de 3.072, usando activación GeGLU con proyección de puerta sin sesgo de 6.144 valores. La normalización es LayerNorm post-LN con epsilon de 1e-12, y la codificación posicional se basa en ALiBi (sin embeddings posicionales). La atención se implementa con QKV empaquetado y soporta backends eager, SDPA y Flash Attention 2. El tokenizador es un `BertTokenizer` con vocabulario híbrido de 74 tokens: 5 especiales (`[PAD]`, `[UNK]`, `[CLS]`, `[SEP]`, `[MASK]`), 5 nucleótidos individuales (`A`, `T`, `C`, `G`, `N`) para regiones UTR, y los 64 codones para regiones CDS. Las secuencias se codifican en alfabeto de ADN (T, no U).

El preentrenamiento se realizó sobre 18 millones de secuencias de mRNA curadas, combinando masked language modeling con aprendizaje contrastivo para integrar características semánticas de aminoácidos. El checkpoint de origen es `pytorch_model.bin` del repositorio `YYLY66/mRNABERT`. Este port de Taykhoom verifica paridad bit-exacta en las 13 capas de representación (embedding más 12 bloques transformer) y en los logits MLM contra la implementación eager original, verificado en una NVIDIA H100 con PyTorch 2.7.1 y CUDA 12.9. Las mejoras respecto al original son el soporte de SDPA y Flash Attention 2, además de correcciones de bugs documentadas en el repositorio del código.

## Capacidades

- Generación de embeddings contextuales de 768 dimensiones para secuencias de mRNA, útiles como features para modelos downstream.
- Masked language modeling sobre vocabulario de nucleótidos y codones (predicción de tokens enmascarados).
- Representación de regiones UTR mediante nucleótidos individuales y regiones CDS mediante codones, con tokenización CDS-aware automática vía `batch_encode_with_cds()`.
- Soporte de secuencias largas gracias a ALiBi, con límite práctico de 10.000 tokens.
- Procesamiento por lotes con unpadding (concatenación de tokens sin relleno) para eficiencia computacional.
- Backends de atención seleccionables: eager, SDPA y Flash Attention 2.
- Integración con el ecosistema `transformers` mediante `AutoTokenizer`, `AutoModel` y `AutoModelForMaskedLM` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso; es un encoder de representaciones, no un modelo generativo de instrucciones.

## Casos de uso

- Predicción de estabilidad del mRNA: los embeddings del modelo pueden alimentar un regresor para estimar la vida media o estabilidad de secuencias de mRNA, aprovechando que el preentrenamiento captura estructura funcional de 18 millones de secuencias.
- Optimización de secuencias codificantes: usar los logits MLM para evaluar la probabilidad de cada codón en contexto y guiar la síntesis de secuencias con mejor expresión proteica, respetando la tokenización CDS-aware.
- Clasificación funcional de transcritos: extraer embeddings medios (768 dimensiones) y entrenar un clasificador ligero para distinguir tipos de mRNA, tejidos de origen o funciones biológicas.
- Búsqueda de similitud entre secuencias: comparar embeddings de mRNA para recuperar secuencias homólogas o funcionalmente relacionadas en bases de datos, con la ventaja de que el modelo integra semántica de aminoácidos.
- Anotación de regiones UTR y CDS: el tokenizador híbrido permite procesar secuencias completas con ambas regiones y generar representaciones por posición para tareas de anotación.
- Investigación en biología computacional: servir como encoder base (backbone) congelado o fine-tuneado para tareas downstream como predicción de estructura secundaria, sitios de unión de proteínas o eficiencia de traducción.
- Detección de variantes y mutaciones: evaluar el impacto de mutaciones puntuales comparando la probabilidad MLM del codón original frente al mutado en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,46 GB solo para pesos (114M parámetros × 4 bytes), más activaciones y overhead; en la práctica, menos de 2 GB para lotes moderados.
- VRAM estimada en FP16/BF16: aproximadamente 0,23 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; para máximo throughput, A100 o H100 permiten aprovechar Flash Attention 2 y lotes grandes. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son viables.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con PyTorch (eager, SDPA o Flash Attention 2); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos de lenguaje natural.
- Latencia y throughput estimados: no disponibles; dependen del backend de atención y del tamaño de lote. Flash Attention 2 y SDPA reducen el coste de atención en secuencias largas respecto al backend eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mRNABERT (este) | ~114M | 10.000 tokens (practico) | Apache 2.0 | Hugging Face, `trust_remote_code` | Port con SDPA y Flash Attention 2; paridad bit-exacta con el original |
| mRNABERT (YYLY66) | ~118M (segun model card) | 1.024 tokens (preentrenamiento) | no disponible en la informacion | Hugging Face | Checkpoint original; implementacion eager |
| Otros modelos de mRNA | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de lenguaje natural: no genera texto, no responde instrucciones y no soporta conversación ni tool calling.
- Requiere preprocesamiento específico: las regiones UTR deben ir separadas por espacios a nivel de nucleótido y las CDS a nivel de codón; el tokenizador solo lo automatiza si se proporciona la pista CDS.
- Las secuencias deben usar T (no U) aunque el modelo se entrene con mRNA; usar U produciría tokens `[UNK]`.
- El límite práctico de 10.000 tokens es una configuración, no un límite arquitectónico; ALiBi permite secuencias más largas pero el rendimiento más allá de lo visto en entrenamiento (1.024 tokens) no está validado.
- Riesgo de alucinación en el sentido de predicciones MLM plausibles pero biológicamente incorrectas; los logits no deben interpretarse como verdad biológica sin validación experimental.
- Sesgos potenciales derivados de los 18 millones de secuencias curadas: la distribución del dataset (organismos, tipos de transcrito) condiciona las representaciones y puede infrarepresentar ciertos taxones o clases de mRNA.
- La licencia Apache 2.0 permite uso comercial, pero el código se carga desde `Taykhoom/MosaicBERT-updated` con `trust_remote_code=True`, lo que implica ejecutar código remoto; conviene auditar ese repositorio antes de desplegar en producción.
- El repositorio tiene muy pocas descargas (133) y ningún like, por lo que la validación comunitaria es escasa; la paridad bit-exacta con el original mitiga parcialmente este riesgo.
- No se documentan tipos de cuantización soportados ni resultados de benchmarks; cualquier estimación de rendimiento downstream requiere evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taykhoom/mRNABERT
- Checkpoint original: https://huggingface.co/YYLY66/mRNABERT
- Repositorio del código (MosaicBERT actualizado): https://huggingface.co/Taykhoom/MosaicBERT-updated
- Colección mRNABERT: https://huggingface.co/collections/Taykhoom/mrnabert-6a8d0684dc0c38a95ece751d
