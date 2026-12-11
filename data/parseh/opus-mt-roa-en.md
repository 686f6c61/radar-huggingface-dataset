# parseh/opus-mt-roa-en

## Resumen

opus-mt-roa-en es una conversión a ONNX con cuantización int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-bible-big-roa-en, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. La conversión la firma el usuario parseh para el traductor de su aplicación Android, que ejecuta inferencia con ONNX Runtime en el dispositivo. No hay reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP y solo cambian por la exportación y la cuantización dinámica de 8 bits.

El modelo traduce al inglés desde tres lenguas románicas: francés, italiano y catalán. Es un transformer encoder-decoder de arquitectura Marian, la misma familia que el resto de OPUS-MT, con 6 capas en el decoder y 16 cabezas de atención de dimensión 64. La ventana de contexto efectiva viene limitada por el `max_length` de generación de 512 tokens del modelo fuente.

Su relevancia práctica está en el formato: al estar exportado a ONNX e cuantizado a int8, el repositorio ocupa unos 0,4 GB en total (217 MB el decoder fusionado, 134 MB el encoder) y puede ejecutarse en CPU sin GPU, lo que lo hace adecuado para traducción local en dispositivos móviles o entornos sin acelerador. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de generacion del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, per channel) para ONNX Runtime |
| Idiomas soportados | ca, en, fr, it (traduccion fr→en, it→en, ca→en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de traduccion de la familia Marian, concretamente el checkpoint opus-mt-tc-bible-big-roa-en de Helsinki-NLP (release de 2024-08-17, derivado de Tatoeba-MT-models/roa-eng/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17). El decoder tiene 6 capas con 16 cabezas de atencion de dimension 64, y el decoder fusionado emplea un grafo unico para todos los pasos de generacion con gestion de cache de clave-valor (`use_cache_branch`). El tokenizer es SentencePiece (source.spm y target.spm) mapeado a traves de vocab.json, con id de pad 55522, id de fin de secuencia 771 e id de token desconocido 1029.

El entrenamiento original corresponde a Helsinki-NLP: datos del corpus OPUS y del Tatoeba Translation Challenge, con el sufijo "tc-bible-big" que indica el uso de datos biblicos y de gran volumen del challenge. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos habria que consultarlos en la model card del modelo fuente. La innovacion tecnica de esta version es exclusivamente de despliegue: exportacion con el exportador ONNX de optimum (text2text-generation-with-past, opset 17) y cuantizacion dinamica con ONNX Runtime, sin cambios en los pesos mas alla de la precision.

## Capacidades

- Traduccion automatica de frances, italiano y catalan al ingles (direcciones fr-en, it-en y ca-en).
- Generacion de texto secuencial con busqueda beam (el modelo fuente usa beam 4 por defecto).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Tokenizacion SentencePiece integrada para origen y destino.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a las cuatro lenguas declaradas (ca, en, fr, it); no cubre otras lenguas romances como el espanol, el portugues o el rumano.
- No es un modelo de instrucciones ni de chat: solo traduce.

## Casos de uso

- Traduccion local en aplicaciones Android: es el escenario para el que se creo esta conversion; el traductor de la app Parseh carga los dos grafos ONNX con ONNX Runtime y traduce fr, it o ca a en sin conexion ni servidor.
- Traduccion de documentacion tecnica de catalan a ingles: el modelo procesa parrafos de hasta 512 tokens, suficiente para secciones de manuales y READMEs, y el formato ONNX permite integrarlo en un pipeline de preprocesado en Python.
- Atencion al cliente multilingue en catalan o italiano: se puede desplegar como microservicio de traduccion previa a un modelo de chat en ingles, traduciendo la consulta del usuario y la respuesta de vuelta, con la ventaja de que el modelo es pequeno y barato de ejecutar en CPU.
- Procesamiento por lotes de correos y tickets: al ser un modelo Marian de traduccion, admite batching en ONNX Runtime y puede traducir grandes volumenes de texto de fr, it o ca a en en un servidor sin GPU.
- Traduccion de subtitulos y transcripciones: las frases cortas encajan bien con el modelo y la latencia en CPU es baja, lo que permite traducir flujos de subtitulos en tiempo casi real en un portatil.
- Integracion en herramientas de escritorio sin GPU: editores de texto, clientes de correo o plugins que necesiten traducir contenido frances o italiano a ingles pueden empaquetar el modelo de 0,4 GB y ejecutarlo con ONNX Runtime en el propio equipo.
- Normalizacion de datasets multilingues: para investigadores que necesiten pasar corpus en catalan, frances o italiano a ingles antes de un analisis o de un entrenamiento, el modelo ofrece una alternativa local y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la comprobacion realizada (una frase corta por direccion, con ONNX Runtime 1.32.0 en CPU y decodificacion greedy) verifico que la salida esta en el alfabeto de destino, es determinista entre ejecuciones y no contiene el token de pad, pero senala que "no es una medicion de la calidad de traduccion; no se hizo ninguna".

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal; el modelo esta pensado para CPU. En GPU, el encoder int8 ocupa unos 134 MB y el decoder fusionado unos 217 MB, por lo que la memoria necesaria es minima (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte de ONNX Runtime (por ejemplo, una RTX 4090 o una A100) puede ejecutarlo, pero seria un sobredimensionamiento para este tamano.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles; el caso de uso declarado es Android con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android), con los grafos encoder y decoder fusionado; tambien es posible usar el modelo fuente con transformers y el pipeline de traduccion.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones; la unica comprobacion documentada es cualitativa y con una sola frase por direccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-roa-en (este) | no disponible | 512 | ca, en, fr, it | Apache 2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-bible-big-roa-en | no disponible | 512 | ca, en, fr, it | Apache 2.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-fr-en | no disponible | 512 | fr, en | Apache 2.0 | PyTorch |
| Helsinki-NLP/opus-mt-it-en | no disponible | 512 | it, en | Apache 2.0 | PyTorch |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de rendimiento de alternativas de otros proveedores en la informacion proporcionada. Frente al modelo fuente, esta version anade el formato ONNX int8 y reduce el tamano del repositorio a 0,4 GB, a costa de una posible perdida de calidad no medida. Frente a los modelos bilingues fr-en e it-en de Helsinki-NLP, este cubre ademas el catalan en un solo artefacto.

## Limitaciones y advertencias

- Solo traduce hacia el ingles; no hay direccion inversa en-en ni traduccion entre fr, it y ca.
- No cubre el espanol ni otras lenguas romances, a pesar de que el nombre "roa" pueda sugerir un ambito mas amplio.
- La cuantizacion int8 puede degradar la calidad respecto al modelo fuente; no se ha publicado ninguna evaluacion que lo cuantifique.
- Riesgo de alucinacion y de traducciones incorrectas en textos largos o especializados, comun en modelos Marian entrenados con datos de OPUS y del Tatoeba Challenge.
- Limite de 512 tokens por secuencia; textos mas largos deben dividirse en fragmentos.
- El modelo no es de instrucciones ni de chat; no admite prompts en lenguaje natural.
- La conversion no esta respaldada por Helsinki-NLP; para citar el trabajo hay que referirse a los articulos originales de OPUS-MT.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el archivo NOTICE con la atribucion y los cambios realizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-roa-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-roa-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Articulo OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Articulo OPUS-MT en EAMT 2020: https://aclanthology.org/2020.eamt-1.61
