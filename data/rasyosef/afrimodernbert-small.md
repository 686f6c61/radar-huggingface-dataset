# rasyosef/AfriModernBERT-small

## Resumen

AfriModernBERT-small es un codificador (encoder) de tipo ModernBERT desarrollado por el usuario rasyosef, preentrenado desde cero sobre un corpus de aproximadamente 3.000 millones de tokens que cubre 16 lenguas africanas. El modelo resuelve el problema de la escasez de codificadores especializados en estas lenguas: la mayoria de los transformers disponibles estan dominados por ingles y otras lenguas de altos recursos, lo que degrada el rendimiento en tareas de comprension y etiquetado sobre texto africano.

La arquitectura sigue el diseno ModernBERT (pre-norm, GeGLU, RoPE y atencion alterna local/global), con 16 capas, dimension oculta de 384 y una ventana de contexto nativa de 4.096 tokens, muy superior a los 512 tokens tipicos de BERT-base. Incorpora un tokenizador BPE de 65.152 entradas entrenado especificamente sobre la mezcla de preentrenamiento, lo que reduce la fragmentacion en lenguas con morfologia aglutinante como el suajili o el zulu.

Con 55,9 millones de parametros totales (unos 31 millones no de embedding), es un modelo compacto pensado para extraccion de caracteristicas, clasificacion de secuencias, etiquetado de tokens y relleno de mascaras, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, pre-norm, GeGLU, RoPE, atencion local/global alterna) |
| Parametros totales | 55.914.880 (~56 M; ~31 M no de embedding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | am, ti, om, so, sw, ha, yo, ig, rw, rn, lg, ny, sn, sot, xh, zu (16 lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 16 capas x 384 de dimension oculta, 6 cabezas de atencion (dimension por cabeza 64), tamano de feed-forward 1.152, atencion global cada tercera capa y ventana deslizante de 128 tokens en el resto, RoPE theta de 160.000 en capas globales y 10.000 en locales, vocabulario BPE de 65.152 entradas.

## Arquitectura y entrenamiento

El modelo es un encoder transformer puro de la familia ModernBERT. Combina normalizacion previa a la atencion, activacion GeGLU, embeddings rotatorios (RoPE) y un esquema de atencion mixta: una capa de atencion global cada tres, con ventana deslizante de 128 tokens en las demas. Este diseno reduce el coste cuadratico en secuencias largas y permite sostener 4.096 tokens de contexto con un coste computacional contenido para su tamano.

El preentrenamiento se realizo en dos fases sobre aproximadamente 3.000 millones de tokens de texto web extraidos de los subconjuntos de 16 lenguas de FineWeb-2. La fase 1 consistio en 7 epocas a 512 tokens con enmascaramiento del 30% y tasa de aprendizaje maxima de 5e-4 con decaimiento lineal hasta 1.5e-4. La fase 2, de extension de contexto, supuso 3 epocas a 4.096 tokens con enmascaramiento del 15% y tasa de 1.5e-4 decayendo linealmente hasta cero. El entrenamiento se ejecuto en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB con precision mixta bf16 y FlashAttention-2. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de tipo masked language modeling.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre las 16 lenguas africanas del corpus.
- Extraccion de representaciones contextuales para clasificacion de secuencias (sentimiento, topicos, deteccion de toxicidad).
- Etiquetado de tokens: reconocimiento de entidades nombradas, etiquetado morfosintactico y chunking.
- Procesamiento de documentos largos gracias a la ventana nativa de 4.096 tokens, sin necesidad de truncar articulos o parrafos extensos.
- Tokenizacion adaptada a las lenguas objetivo, con menor fragmentacion que tokenizadores multilingues genericos.
- Base para fine-tuning supervisado en tareas downstream; el autor sugiere `AutoModelForSequenceClassification` y `AutoModelForTokenClassification`.
- Aceleracion con FlashAttention-2 mediante `attn_implementation="flash_attention_2"`.
- No soporta tool calling, agentes, vision ni audio: es un encoder, no un modelo generativo.

## Casos de uso

- Reconocimiento de entidades nombradas en noticias africanas: fine-tuning sobre MasakhaNER 2.0 para extraer personas, organizaciones y lugares en suajili, hausa, yoruba o amharico, aprovechando el contexto de 4.096 tokens para procesar articulos completos sin truncar.
- Clasificacion de noticias por tematica: adaptacion sobre MasakhaNEWS para enrutar contenidos en redacciones multilingues, con un modelo de 56 M que cabe en CPU y permite clasificar a bajo coste.
- Analisis de sentimiento en redes sociales: ajuste sobre AfriSenti para monitorizar opinion publica en yoruba, igbo, hausa o suajili, idiomas habitualmente mal cubiertos por modelos genericos.
- Moderacion de contenido en plataformas comunitarias: clasificador de toxicidad o spam entrenado sobre texto en kinyarwanda, luganda o chichewa, donde los filtros basados en ingles fallan por falta de cobertura lexica.
- Busqueda semantica y recuperacion de documentos: usar los embeddings del encoder para indexar y recuperar pasajes en lenguas de bajos recursos dentro de un motor RAG, con vectores densos de 384 dimensiones.
- Etiquetado linguistico y anotacion asistida: preetiquetar corpus para proyectos de documentacion de lenguas (sesotho, xhosa, zulu, tigrinya) y acelerar la revision humana en pipelines de anotacion.
- Relleno de huecos en herramientas educativas: ejercicios de lengua o correccion de texto mediante la cabeza de fill-mask, util en aplicaciones de aprendizaje de suajili o amharico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados downstream (MasakhaNER 2.0, MasakhaNEWS, AfriSenti) estan pendientes de publicacion.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 0,12 GB para los pesos (56 M parametros), mas memoria de activaciones segun la longitud de secuencia.
- En cuantizacion int8: en torno a 60 MB; en int4: en torno a 30 MB (estimaciones teoricas, no documentadas por el autor).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 4090, A100, H100 o RTX PRO 6000; el preentrenamiento original uso una RTX PRO 6000 Blackwell de 96 GB.
- Despliegue: transformers (pipeline nativo), con soporte de FlashAttention-2; tambien es viable exportarlo a ONNX o TorchScript para servir en CPU. No se documenta soporte especifico en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por secuencia en GPU moderna, pero sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AfriModernBERT-small | ~56 M | 4.096 | 16 lenguas africanas | Apache 2.0 | Encoder especializado, tokenizador propio |
| ModernBERT-base (answerdotai) | ~149 M | 8.192 | Principalmente ingles | Apache 2.0 | Referencia arquitectonica; no cubre lenguas africanas |
| AfroXLMR-base | ~278 M | 512 | Lenguas africanas (adaptado de XLM-R) | MIT (heredada de XLM-R) | Mayor tamano, contexto mucho menor |
| AfriBERTa-base | ~126 M | 512 | Lenguas africanas | MIT | Entrenado desde cero en corpus africanos, sin contexto largo |

La comparativa se basa en caracteristicas publicas de cada familia; no hay datos de benchmarks comparativos disponibles para AfriModernBERT-small. Frente a AfroXLMR y AfriBERTa, la ventaja principal es la ventana de 4.096 tokens y un tokenizador especifico; la desventaja es su menor tamano, que puede limitar la capacidad en tareas complejas.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto web de FineWeb-2: puede contener errores, sesgos y contenido ofensivo pese al filtrado.
- No se entreno en ingles ni en otras lenguas de altos recursos, por lo que el texto con cambio de codigo (code-switching) y las entidades extranjeras pueden manejarse peor.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de predicciones erroneas en fill-mask y clasificacion, especialmente en dominios alejados del texto web.
- Al ser un encoder, no genera texto libre ni soporta instrucciones conversacionales; no debe presentarse como sustituto de un LLM.
- La cobertura por lengua es desigual: depende del volumen disponible en FineWeb-2 para cada una de las 16 lenguas, no documentado en detalle.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no impone restricciones de uso adicionales.
- Para produccion, conviene validar el rendimiento en el dominio concreto antes de desplegar, dado que no hay evaluaciones downstream publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/AfriModernBERT-small
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de FineWeb-2: https://arxiv.org/abs/2506.20920
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- ModernBERT-base (referencia arquitectonica): https://huggingface.co/answerdotai/ModernBERT-base
