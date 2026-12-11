# rasyosef/AfriModernBERT-base

## Resumen

AfriModernBERT-base es un modelo de lenguaje tipo encoder basado en la arquitectura ModernBERT, desarrollado por el usuario rasyosef. Se ha preentrenado desde cero sobre un corpus de aproximadamente 3.000 millones de tokens que cubre 16 lenguas africanas, con una ventana de contexto nativa de 4.096 tokens y un tokenizador BPE (65.152 entradas) entrenado específicamente sobre esa mezcla de idiomas. Es el hermano mayor de AfriModernBERT-small y comparte con él tokenizador y datos de entrenamiento.

El modelo resuelve el problema de la escasez de encoders de calidad para lenguas africanas de bajos recursos: la mayoría de modelos multilingües disponibles están dominados por inglés y otras lenguas de altos recursos, lo que degrada su rendimiento en amárico, suajili, hausa, yoruba, zulú, etc. AfriModernBERT-base ofrece una alternativa ligera (131 millones de parámetros) y de licencia permisiva para tareas de comprensión del lenguaje (masked language modeling y fine-tuning posterior en clasificación de secuencias y de tokens).

Su relevancia actual radica en combinar la eficiencia arquitectónica de ModernBERT (atención alterna local/global, RoPE, GeGLU, pre-norm) con un contexto largo de 4.096 tokens y un vocabulario adaptado, lo que lo hace adecuado para NER, clasificación de noticias, análisis de sentimiento y otras tareas de NLP en lenguas africanas con recursos computacionales modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (pre-norm, GeGLU, RoPE, atención alterna local/global) |
| Parametros totales | 130.933.888 (131M; ~81M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16/fp32; admite cuantización estándar vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | am, ti, om, so, sw, ha, yo, ig, rw, rn, lg, ny, sn, sot, xh, zu (16 lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura recogidos en la model card: 16 capas × tamaño oculto 768, 12 cabezas de atención (dimensión de cabeza 64), tamaño de feed-forward 1.152, atención global cada 3.ª capa y ventana deslizante de 128 tokens en el resto, RoPE θ de 160.000 (global) y 10.000 (local), vocabulario BPE de 65.152 entradas.

## Arquitectura y entrenamiento

AfriModernBERT-base es un transformer encoder de la familia ModernBERT. Emplea normalización pre-norm, activación GeGLU, embeddings rotatorios (RoPE) y un esquema de atención alterna: una capa de atención global cada tres capas y ventana deslizante de 128 tokens en las demás, lo que reduce el coste cuadrático en secuencias largas y permite operar con 4.096 tokens de contexto de forma eficiente. El tokenizador BPE se entrenó sobre la propia mezcla de preentrenamiento, lo que mejora la cobertura morfológica de las lenguas incluidas.

El entrenamiento se realizó en dos fases sobre aproximadamente 3.000 millones de tokens de texto web extraídos de los subconjuntos de FineWeb-2 para las 16 lenguas. La fase 1 consistió en 5 épocas a 512 tokens con 15 % de masking y learning rate máximo de 3e-4 con decaimiento lineal. La fase 2, de extensión de contexto, supuso 3 épocas a 4.096 tokens con 15 % de masking y learning rate de 1,2e-4 decayendo linealmente a cero. Todo el entrenamiento se ejecutó en una única GPU NVIDIA RTX PRO 6000 Blackwell (96 GB) con precisión mixta bf16 y FlashAttention-2. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por preferencias, lo cual es coherente con un modelo exclusivamente encoder y orientado a masked language modeling.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) en 16 lenguas africanas: amárico, tigriña, oromo, somalí, suajili, hausa, yoruba, igbo, kinyarwanda, kirundi, luganda, chichewa, shona, sesoto, xhosa y zulú.
- Codificación contextual de texto para fine-tuning en clasificación de secuencias (sentimiento, tópicos, detección de toxicidad) y clasificación de tokens (NER, POS, chunking).
- Manejo de contexto largo de hasta 4.096 tokens, útil para documentos y artículos completos.
- Tokenizador adaptado a la morfología de las lenguas incluidas, con vocabulario de 65.152 entradas.
- Compatibilidad con FlashAttention-2 mediante `attn_implementation="flash_attention_2"` para acelerar entradas largas.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un encoder, no un modelo generativo causal.
- Capacidad multilingüe limitada a las 16 lenguas listadas; no entrena sobre inglés ni otras lenguas de altos recursos.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en lenguas africanas: fine-tuning con `AutoModelForTokenClassification` sobre datasets como MasakhaNER 2.0 para extraer personas, organizaciones y lugares en amárico, suajili, hausa, yoruba, zulú, etc. El vocabulario adaptado y el contexto de 4.096 tokens permiten procesar documentos completos sin truncar.
- Clasificación de noticias y tópicos: ajuste con `AutoModelForSequenceClassification` sobre MasakhaNEWS para categorizar artículos periodísticos en suajili, somalí, tigriña o xhosa, aprovechando la ventana larga para cubrir el cuerpo completo de la noticia.
- Análisis de sentimiento en redes sociales y reseñas: clasificación de opiniones en hausa, yoruba, igbo o zulú, donde el tokenizador específico reduce la fragmentación de palabras frente a tokenizadores multilingües genéricos.
- Filtrado y moderación de contenido: detección de toxicidad y discurso de odio en lenguas de bajos recursos mediante fine-tuning de clasificación, un caso donde los modelos multilingües dominados por inglés suelen fallar.
- Enriquecimiento de corpus y anotación semiautomática: uso de fill-mask para completar etiquetas o resolver ambigüedades léxicas en pipelines de anotación lingüística y construcción de datasets para lenguas africanas.
- Búsqueda semántica y recuperación de documentos: extracción de embeddings contextuales del encoder para indexar y recuperar pasajes en suajili, somalí o kinyarwanda, con la ventaja de procesar fragmentos de hasta 4.096 tokens.
- Investigación lingüística computacional: análisis de morfología y sintaxis en lenguas aglutinantes (zulú, xhosa, luganda) gracias al tokenizador BPE entrenado sobre la mezcla específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados en tareas downstream (MasakhaNER 2.0, MasakhaNEWS, SIB-200) están "coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 131M parámetros (~262 MB en bf16, ~524 MB en fp32). En la práctica, con activaciones y overhead de transformers, cabe holgadamente en menos de 2 GB de VRAM en bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060 12 GB, RTX 4060, RTX 4090). Para entrenamiento a contexto completo de 4.096 tokens se recomienda al menos 16-24 GB (RTX 4090, A10, L4, A100); el autor usó una RTX PRO 6000 Blackwell de 96 GB para el preentrenamiento.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más para inferencia; incluso en CPU es viable para lotes pequeños.
- Opciones de despliegue: transformers (pipeline `fill-mask`), TGI (Text Generation Inference no aplica a encoders, pero se puede servir vía Inference Endpoints), ONNX Runtime, TorchScript; no hay pesos GGUF publicados, por lo que llama.cpp/Ollama no están soportados de forma nativa sin conversión.
- Latencia y throughput estimados: no disponible. Con FlashAttention-2 y bf16 en una RTX 4090 se espera un throughput alto para un encoder de 131M, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AfriModernBERT-base | 131M | 4.096 | 16 lenguas africanas | Apache 2.0 | safetensors |
| AfriModernBERT-small | no disponible en la información | no disponible | mismas 16 lenguas | Apache 2.0 | safetensors |
| ModernBERT-base (answerdotai) | ~149M | 8.192 | principalmente inglés | Apache 2.0 | safetensors |
| XLM-RoBERTa-base | ~278M | 512 | 100 idiomas | MIT | safetensors |

AfriModernBERT-base se posiciona como alternativa ligera y especializada frente a XLM-RoBERTa-base (más parámetros, contexto mucho menor y cobertura multilingüe superficial en lenguas africanas) y frente a ModernBERT-base (mejor contexto pero sin cobertura de lenguas africanas). No se dispone de datos de benchmarks comparativos publicados para cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto web de FineWeb-2, que puede contener errores, sesgos y contenido ofensivo pese al filtrado; el modelo puede reproducir esos sesgos en tareas downstream.
- No se ha entrenado con inglés ni otras lenguas de altos recursos, por lo que el texto con code-switching y las entidades nombradas extranjeras pueden manejarse peor.
- Riesgo de alucinación: al ser un encoder de masked language modeling, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas o reflejar coocurrencias espurias del corpus web.
- Limitación de contexto: 4.096 tokens; secuencias más largas requieren truncado o chunking.
- Cobertura lingüística limitada a las 16 lenguas listadas; no cubre otras lenguas africanas ni variantes dialectales no representadas en FineWeb-2.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar sesgos antes de desplegar en producción.
- No hay resultados de evaluación downstream publicados, por lo que el rendimiento real en NER, clasificación o sentimiento es desconocido y debe validarse empíricamente antes de adoptarlo.
- El modelo es un encoder: no soporta generación, tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/AfriModernBERT-base
- Modelo hermano AfriModernBERT-small: https://huggingface.co/rasyosef/AfriModernBERT-small
- Arquitectura ModernBERT (paper): https://arxiv.org/abs/2412.13663
- Dataset FineWeb-2 (paper): https://arxiv.org/abs/2506.20920
- Dataset FineWeb-2 en Hugging Face: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- ModernBERT-base de referencia: https://huggingface.co/answerdotai/ModernBERT-base
