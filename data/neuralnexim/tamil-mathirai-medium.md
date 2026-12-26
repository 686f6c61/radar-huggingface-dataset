# NeuralNexim/tamil-mathirai-medium

## Resumen

tamil-mathirai-medium es un modelo de lenguaje base de 121.845.504 parametros entrenado desde cero por NeuralNexim con enfoque principal en tamil. Emplea una arquitectura de decoder estilo Llama (12 capas, hidden size 768, 12 cabezas de atencion, SwiGLU con dimension intermedia 2.048, RoPE y embeddings atados) y una longitud de contexto de 1.024 tokens. Resuelve el problema de disponer de un modelo pequeno, inspeccionable y ejecutable en CPU con una tokenizacion nativa de tamil que no fragmenta aksharas y con una fertilidad de 1,61 tokens por palabra.

El entrenamiento se realizo sobre el mismo corpus tamil que tamil-mathirai-small (fuente ai4bharat/sangraha), durante dos epocas, aproximadamente 4.900 millones de tokens. Segun el autor, mejora al modelo small en un 5,4 % menos de bits por caracter en texto retenido y gana en todas las categorias medidas (noticias, prensa, web y texto literario). Es relevante ahora porque demuestra que un modelo dominado por tamil puede entrenarse desde el tokenizador hacia arriba con licencia Apache-2.0, pesos abiertos y un coste de inferencia compatible con un ordenador convencional, como punto de partida para fine-tuning en clasificacion o adaptacion de dominio.

Es un modelo base de completado crudo: no tiene ajuste por instrucciones ni plantilla de chat. El autor recomienda explicitamente no usarlo como asistente conversacional ni como fuente de hechos fiables, sino como base para fine-tuning o investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 12 capas, hidden size 768, 12 cabezas, SwiGLU (2.048), RoPE, embeddings atados |
| Parametros totales | 121.845.504 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el autor solo indica pesos en float32 de 487 MB; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | tamil (ta) y ingles (en), con entrenamiento dominado por tamil |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tokenizador | Unigram de 48.036 tokens (`hf_pua`), el mismo que tamil-mathirai-small; fertilidad tamil de 1,61 tokens por palabra |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de decoder tipo Llama con normalizacion RMSNorm, atencion multi-cabeza de 12 cabezas sobre un estado oculto de 768 dimensiones, activacion SwiGLU con dimension intermedia de 2.048, embeddings rotatorios (RoPE) y embeddings de entrada y salida atados. El tokenizador Unigram, entrenado especificamente para tamil, no parte un akshara entre tokens, lo que mejora la densidad de informacion util dentro de la ventana de 1.024 tokens. El texto de entrenamiento se normalizo en NFC y se convirtio cada salto de linea en un espacio, de modo que los documentos se representan en una sola linea y se separan con el token especial `[SEP]` (id 3), usado tambien como fin de secuencia; el relleno es `[PAD]` (id 0).

El preentrenamiento se realizo desde cero sobre texto tamil proveniente de ai4bharat/sangraha, durante dos epocas, con un total de aproximadamente 4.900 millones de tokens, exactamente el mismo corpus que alimentó a tamil-mathirai-small. No se menciona ajuste por instrucciones (SFT), RLHF ni DPO en la informacion disponible. El `generation_config.json` fija por defecto muestreo con temperatura 0,7, top-p 0,9, top-k 40, `repetition_penalty` de 1,15, `no_repeat_ngram_size` de 4 y `max_new_tokens` de 256, de modo que una llamada simple a `model.generate()` ya aplica control de repeticiones.

## Capacidades

- Generacion de texto en tamil en estilo noticia, prensa, web y texto literario, con continuacion neurótica coherente dentro de ventanas cortas.
- Completado de documentos en bruto (raw completion): el modelo continua la entrada sin seguir instrucciones ni mantener un papel de asistente.
- Distincion gramatical y ortografica en tamil: segun el autor, elige la oracion correcta en el 97,97 % de 3.000 pares minimos tamil que evaluan orden de palabras, desinencias de caso y ortografia.
- Conocimiento limitado de ingles, derivado de la presencia de ingles en el corpus compartido, sin ajuste especifico para ese idioma.
- Funciones de generacion controlada por parametros de muestreo y penalizacion de repeticiones ya configuradas en el repositorio.
- Soporte limitado (no verificado) de tool calling, agentes o razonamiento multi-paso: el autor indica explicitamente que no hay ajuste por instrucciones, por lo que no estan disponibles en la model card.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (no se documentan etiquetas think).

## Casos de uso

- Generacion de titulares y entradillas de noticia en tamil: alimentar con un prefijo de dateline y cuerpo factual para obtener texto informativo en el estilo de prensa regional; es el dominio mejor valorado por el autor.
- Fine-tuning para clasificacion de texto tamil (categorias de prensa, opinion, anuncios) en una sola GPU de consumo, aprovechando la base entrenada y el tokenizador nativo de tamil.
- Adaptacion de dominio para sectores concretos (agricultura, administracion local, sanidad) mediante fine-tuning ligero sobre 122M de parametros, factible en una RTX 4090 o inferior.
- Puntuacion de fluidez y perplejidad de texto tamil generado por otros sistemas, usando el modelo como evaluador lingüistico en castellano técnico en pipelines de investigacion.
- Investigacion sobre modelos pequenos para idiomas de bajos recursos: comparativa de eficiencia de tokenizacion y efecto de la arquitectura en la generacion en tamil.
- Generacion de texto sintetico tamil para aumentacion de datasets de entrenamiento de clasificadores o traductores, siempre con revision humana por el riesgo de alucinaciones factuales.
- Prototipos de completado en aplicaciones offline de bajo consumo (documentos, formularios, texto administrativo), dado que los pesos en float32 de 487 MB se ejecutan en CPU con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparativas cualitativas y dos cifras propias: un 5,4 % menos de bits por caracter en texto retenido frente a tamil-mathirai-small y una precision del 97,97 % en 3.000 pares minimos tamil. No hay datos de MMLU, HumanEval, GSM8K ni comparativas frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 487 MB; en bfloat16 o float16 aproximadamente 244 MB; en cuantizacion de 4 bits, alrededor de 70-80 MB (no publicada por el autor).
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM libre; no requiere A100, H100 ni GPU de gama alta.
- Cabe en GPU de consumo ampliamente (GTX 1050 Ti, RTX 3050, RTX 4090) y ejecuta tambien en CPU con transformers, segun los ejemplos del autor.
- Opciones de despliegue: transformers (probado con torch 2.14 y transformers 5.18), text-generation-inference segun tags del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica ejecucion en CPU sin cifras.
- Nota: el tokenizador depende de sympy; en Google Colab debe actualizarse y reiniciarse la sesion para evitar errores de importacion de `LlamaConfig`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| tamil-mathirai-medium | 121.845.504 | 1.024 | ta, en | apache-2.0 | Referencia base; 5,4 % menos bits/caracter que small |
| tamil-mathirai-small | no disponible | no disponible | ta, en | apache-2.0 (segun la model card enlazada) | Inferior al medium en todas las categorias segun el autor |
| Otros modelos tamil de tamano similar | no disponible | no disponible | no disponible | no disponible | El autor indica que no los ha comparado |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni plantilla de chat: no responde preguntas ni sigue ordenes de forma fiable.
- Riesgo alto de alucinacion factual; el ejemplo del autor advierte de que la prediccion meteorologica generada es inventada.
- Repeticiones de frases pese a `repetition_penalty` y `no_repeat_ngram_size`.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para historiales de conversacion o documentos largos.
- Inferior en ingles que un modelo multilingue de mayor tamano; no es adecuado para produccion en ingles.
- Generacion debil en historias largas y dialogos, segun el propio autor.
- Sesgos: no se documentan analisis de sesgos; los textos de prensa tamil pueden introducir sesgos de la fuente original.
- Restricciones de licencia: Apache-2.0 en los pesos, pero el autor remite a las licencias de las fuentes de entrenamiento no incluidas en la informacion disponible; verificar antes de uso comercial.
- El preprocesado obliga a mantener una linea por documento y evitar saltos de linea en los prompts; las etiquetas de fin de secuencia y relleno son `[SEP]` (3) y `[PAD]` (0).
- No se han publicado metricas de benchmark frente a terceros; cualquier comparativa externa carece de base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-medium
- Modelo relacionado tamil-mathirai-small: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Referencia arXiv citada en los tags del Hub (2403.06350): https://arxiv.org/abs/2403.06350
