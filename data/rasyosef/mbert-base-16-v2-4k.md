# rasyosef/mBERT-base-16-v2-4k

## Resumen

AfriModernBERT-base es un codificador (encoder) de tipo ModernBERT entrenado desde cero por el desarrollador independiente rasyosef sobre un corpus de aproximadamente 3.000 millones de tokens procedentes de 16 lenguas africanas, extraido del dataset FineWeb-2. El modelo resuelve el problema de la escasez de codificadores especializados en lenguas africanas de bajos recursos: la mayoria de los encoders multilingues disponibles (XLM-R, mBERT) dedican una fraccion minima de su capacidad a estos idiomas y emplean tokenizadores ineficientes para sus alfabetos y morfologia.

El identificador del repositorio es `rasyosef/mBERT-base-16-v2-4k`, aunque la model card lo denomina AfriModernBERT-base; se trata de la variante "base" de la familia AfriModernBERT, hermana mayor de AfriModernBERT-small, con la que comparte tokenizador y datos de entrenamiento. Incorpora una ventana de contexto nativa de 4.096 tokens, muy superior a los 512 tokens tipicos de los encoders BERT clasicos, lo que lo hace adecuado para tareas de clasificacion y etiquetado sobre documentos largos.

Con 130.933.888 parametros totales (unos 81 millones no correspondientes a embeddings) y licencia Apache 2.0, el modelo esta pensado como base para fine-tuning en tareas de comprension del lenguaje (clasificacion de secuencias, NER, fill-mask) en amharico, tigrina, oromo, somali, suajili, hausa, yoruba, igbo, kinyarwanda, kirundi, luganda, chichewa, shona, sesotho, xhosa y zulu. Es relevante ahora porque la arquitectura ModernBERT permite combinar atencion local y global con RoPE, lo que abarata el entrenamiento y la inferencia en contextos largos frente a los encoders tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (pre-norm, GeGLU, RoPE, atencion local/global alternada) |
| Parametros totales | 130.933.888 (~131M; ~81M no-embedding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | am, ti, om, so, sw, ha, yo, ig, rw, rn, lg, ny, sn, sot, xh, zu (16 lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: 16 capas, hidden size 768, 12 cabezas de atencion (dimension de cabeza 64), tamano de feed-forward 1.152, vocabulario BPE de 65.152 tokens, RoPE theta 160.000 en capas globales y 10.000 en locales, atencion global cada tercera capa y ventana deslizante de 128 tokens en el resto.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: transformer encoder con normalizacion pre-norm, activacion GeGLU, embeddings rotatorios (RoPE) en lugar de posicionales absolutos y un patron de atencion alternada que intercala capas de atencion global (cada tercera capa) con capas de atencion local de ventana deslizante de 128 tokens. Este diseno reduce el coste cuadratico en secuencias largas y permite sostener una ventana de 4.096 tokens con un coste computacional contenido. El tokenizador BPE de 65.152 entradas se entreno especificamente sobre la mezcla de preentrenamiento, lo que mejora la eficiencia de tokenizacion frente a vocabularios multilingues genericos.

El entrenamiento se realizo en dos fases sobre unos 3.000 millones de tokens de texto web de los subconjuntos de FineWeb-2 para las 16 lenguas. La fase 1 consistio en 5 epocas a 512 tokens con enmascaramiento del 15% y learning rate pico de 3e-4 con decaimiento lineal; la fase 2, de extension de contexto, aplico 3 epocas a 4.096 tokens con enmascaramiento del 15% y learning rate de 1.2e-4 con decaimiento lineal hasta cero. Todo el entrenamiento se ejecuto en una unica GPU NVIDIA RTX PRO 6000 Blackwell (96 GB) con precision mixta bf16 y FlashAttention-2. No se documenta en la informacion disponible el uso de RLHF, DPO ni objetivos distintos del masked language modeling.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre las 16 lenguas africanas del corpus.
- Generacion de representaciones contextuales para fine-tuning en clasificacion de secuencias (`AutoModelForSequenceClassification`).
- Etiquetado a nivel de token para NER, POS tagging y tareas similares (`AutoModelForTokenClassification`).
- Procesamiento de documentos largos gracias a su contexto nativo de 4.096 tokens, sin necesidad de truncar agresivamente.
- Tokenizacion eficiente de alfabetos etiope (amharico, tigrina) y de morfologia aglutinante bantu, al haberse entrenado el vocabulario sobre la mezcla objetivo.
- Aceleracion de inferencia en entradas largas mediante FlashAttention-2 (`attn_implementation="flash_attention_2"`).
- No es un modelo generativo autoregresivo: no soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision ni audio.
- No se ha entrenado en ingles ni en otras lenguas de altos recursos, por lo que el rendimiento en texto con code-switching es limitado.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en lenguas africanas: fine-tuning con `AutoModelForTokenClassification` sobre datasets como MasakhaNER 2.0 para extraer personas, organizaciones y lugares en noticias y documentos administrativos en suajili, hausa o amharico.
- Clasificacion de noticias y contenidos: ajuste con `AutoModelForSequenceClassification` sobre MasakhaNEWS para categorizar articulos por tematica en las 16 lenguas, aprovechando el contexto de 4.096 tokens para procesar el cuerpo completo del articulo sin truncar.
- Moderacion de contenido en plataformas regionales: clasificacion de comentarios y publicaciones en lenguas de Africa oriental y occidental para detectar discurso de odio o spam, con la ventaja de un tokenizador adaptado que reduce el numero de tokens por palabra.
- Analisis de sentimiento en resenas y redes sociales: fine-tuning sobre corpus etiquetados en suajili, yoruba o zulu para monitorizar la percepcion de marca en mercados africanos, donde los modelos multilingues genericos rinden peor por falta de representacion.
- Etiquetado linguistico y anotacion asistida: uso del modelo como preanotador en pipelines de anotacion de corpus para POS tagging y morfologia en lenguas de bajos recursos, reduciendo el esfuerzo manual de los anotadores.
- Busqueda semantica y recuperacion de documentos: extraccion de embeddings contextuales de parrafos completos (hasta 4.096 tokens) para indexar y recuperar documentos en lenguas africanas en sistemas de gestion documental o bibliotecas digitales.
- Rellenado de huecos y evaluacion linguistica: uso directo del pipeline `fill-mask` para pruebas de conocimiento linguistico, correccion de texto o generacion de candidatos en tareas de aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados en tareas downstream (MasakhaNER 2.0, MasakhaNEWS, SIB-200) estan "coming soon" y no se proporcionan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 130,9 millones de parametros ocupan aproximadamente 262 MB de pesos; con activaciones y overhead de atencion para secuencias de 4.096 tokens, el consumo tipico se situa en torno a 1-2 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, asi como en GPUs de datacenter (A100, H100, L40S) para lotes grandes.
- Tambien puede ejecutarse en CPU para inferencia puntual, aunque con mayor latencia en secuencias largas.
- Opciones de despliegue: transformers (nativo), TGI (Text Generation Inference no aplica por ser encoder; se usaria el servidor de embeddings/reranking de TGI o un servidor propio), Optimum/ONNX Runtime, y exportacion a GGUF para llama.cpp en el caso de pipelines de embeddings. vLLM no esta orientado a encoders de este tipo en su configuracion habitual.
- Aceleracion recomendada: instalar FlashAttention-2 y cargar con `attn_implementation="flash_attention_2"`; el autor indica una gran mejora de velocidad en entradas largas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AfriModernBERT-base (este) | ~131M | 4.096 | 16 lenguas africanas | Apache 2.0 | Entrenado desde cero sobre FineWeb-2; tokenizador especifico |
| AfriModernBERT-small | no disponible | no disponible | mismas 16 lenguas | Apache 2.0 | Hermano menor, mismo tokenizador y datos |
| ModernBERT-base | ~149M | 8.192 | principalmente ingles | Apache 2.0 | Arquitectura de referencia; no cubre lenguas africanas |
| XLM-RoBERTa-base | ~278M | 512 | 100 idiomas | MIT | Multilingue generico; representacion limitada por lengua y contexto corto |
| mBERT (bert-base-multilingual) | ~178M | 512 | 104 idiomas | Apache 2.0 | Multilingue generico; tokenizador poco eficiente para alfabetos africanos |

La comparacion con XLM-R y mBERT se basa en caracteristicas publicas de esos modelos; no se dispone de resultados de benchmarks comparativos del modelo evaluado en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto web de FineWeb-2, que puede contener errores, sesgos y contenido ofensivo pese al filtrado; el modelo puede reproducir esos sesgos en las representaciones que genera.
- No se entreno en ingles ni en otras lenguas de altos recursos, por lo que el texto con code-switching y las entidades nombradas extranjeras pueden procesarse peor.
- Riesgo de alucinacion no aplica en sentido estricto al ser un encoder no generativo, pero si puede producir predicciones de fill-mask incorrectas o poco calibradas en contextos ambiguos.
- La ventana de 4.096 tokens es inferior a la de ModernBERT-base (8.192), lo que limita documentos muy largos.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en tareas downstream es desconocido y debe validarse antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni sobre posibles reclamaciones derivadas del corpus de entrenamiento.
- El modelo tiene solo 45 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria muy limitada.
- No dispone de soporte nativo para tool calling ni agentes; su uso en pipelines de agentes requeriria combinarlo con un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/mBERT-base-16-v2-4k
- Modelo base: https://huggingface.co/rasyosef/mBERT-base-16-v2
- Modelo hermano AfriModernBERT-small: https://huggingface.co/rasyosef/AfriModernBERT-small
- Arquitectura ModernBERT de referencia: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de FineWeb-2: https://arxiv.org/abs/2506.20920
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
