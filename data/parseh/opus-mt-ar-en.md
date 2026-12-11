# parseh/opus-mt-ar-en

## Resumen

parseh/opus-mt-ar-en es una exportación a ONNX con cuantización dinámica a int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-ar-en, desarrollado originalmente por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce de árabe a inglés y está pensado para ejecutarse en el traductor de la aplicación Parseh en Android mediante ONNX Runtime, sin reentrenamiento ni ajuste fino: los pesos son los originales de Helsinki-NLP y solo han sido transformados por la exportación y la cuantización.

La arquitectura es un transformer encoder-decoder de tipo Marian con 6 capas en el decodificador y 16 cabezas de atención de 64 dimensiones, tokenizador SentencePiece con vocabularios separados para origen y destino, y una longitud máxima de generación de 512 tokens. El repositorio ocupa 0,4 GB e incluye el encoder (139,9 MB) y el decodificador fusionado con caché (229 MB) en formato ONNX int8, además de los ficheros del tokenizador.

Su relevancia actual radica en que permite desplegar traducción árabe-inglés en dispositivos con recursos limitados sin necesidad de GPU ni de frameworks de deep learning pesados, a costa de una pérdida de calidad frente al modelo original en fp32 que el autor no ha medido. Es un artefacto de conversión, no un modelo nuevo, y su utilidad principal es la integración en pipelines ONNX Runtime en entornos móviles o de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (6 capas en decodificador, 16 cabezas de 64 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de longitud máxima de generación (max_length del modelo origen) |
| Tipos de cuantizacion | int8 dinámica (QUInt8, per channel) para ONNX Runtime |
| Idiomas soportados | árabe (ar) → inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de Marian, la arquitectura empleada por Helsinki-NLP en la familia OPUS-MT. El decodificador consta de 6 capas con 16 cabezas de atención de 64 dimensiones, y el modelo utiliza atención con caché de clave-valor (past_key_values) para la generación autorregresiva. El tokenizador es SentencePiece con modelos independientes para origen (source.spm) y destino (target.spm), mapeados a través de vocab.json; el token de relleno del decodificador es el id 61108 y el de fin de secuencia el 25894.

No se ha realizado ningún reentrenamiento ni ajuste fino en esta conversión: los pesos proceden de Helsinki-NLP/opus-mt-tc-big-ar-en en la revisión bcb4acd39ee8e3552e171653a8e31a10729b4330 (publicada el 2022-03-09), correspondiente al modelo Marian original Tatoeba-MT-models/ara-eng/opusTCv20210807+bt_transformer-big_2022-03-09. La conversión se hizo con el exportador ONNX de optimum (tarea text2text-generation-with-past, decodificador fusionado, opset 17) y la cuantización con la herramienta de cuantización dinámica de ONNX Runtime (pesos QUInt8, por canal, incluyendo subgrafos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Traducción de texto de árabe a inglés, en una única dirección.
- Generación autorregresiva con búsqueda por haz (beam search); el valor por defecto de Helsinki-NLP es beam 4.
- Ejecución en ONNX Runtime con grafos separados de encoder y decodificador fusionado con caché.
- Funcionamiento en CPU sin GPU, adecuado para dispositivos móviles y entornos de borde.
- Tokenización SentencePiece con vocabularios independientes de origen y destino.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada: solo el par ar-en; el modelo base es multilingüe y requiere el token de idioma destino (por ejemplo >>fas<<) como primer token de la frase origen, pero esta conversión está documentada únicamente para ar-en.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está diseñado para el traductor de la app Parseh y se ejecuta con ONNX Runtime en el dispositivo, sin conexión a servidores externos y con un peso total de 0,4 GB.
- Traducción de contenido árabe en pipelines de procesamiento por lotes: al ser ONNX int8, se puede integrar en servicios backend ligeros que traduzcan grandes volúmenes de texto sin infraestructura GPU.
- Preprocesamiento de datos para NLP en inglés: traducción de corpus árabes a inglés antes de aplicar modelos de análisis de sentimiento, clasificación o extracción de entidades entrenados en inglés.
- Atención al cliente en contextos bilingües: traducción de mensajes de usuarios arabófonos a inglés para que un agente o un sistema posterior los procese, con la ventaja de ejecutarse localmente y preservar la privacidad.
- Traducción en entornos con conectividad limitada o requisitos de soberanía de datos: al no requerir API externa, el modelo puede desplegarse en dispositivos o servidores locales.
- Prototipado rápido de sistemas de traducción: la disponibilidad en ONNX permite probar el par ar-en en notebooks o scripts con onnxruntime sin instalar transformers ni PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la comprobación realizada con ONNX Runtime 1.32.0 (Python, CPU, greedy, una frase corta por dirección) no es una medición de calidad de traducción y que no se hizo ninguna evaluación de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo int8 ocupa aproximadamente 0,37 GB en disco (139,9 MB encoder + 229 MB decodificador), por lo que la memoria necesaria es del orden de 1 GB o menos incluyendo activaciones y caché de atención.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo está pensado para CPU y no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, GTX 1050 o superior) e incluso en dispositivos móviles Android.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android, etc.), con los grafos encoder_model.int8.onnx y decoder_model_merged.int8.onnx; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo sino un modelo de traducción Marian.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| parseh/opus-mt-ar-en (este) | no disponible | 512 tokens de generación | ar → en | CC-BY-4.0 | ONNX int8 | Cuantizado para ONNX Runtime, orientado a móvil |
| Helsinki-NLP/opus-mt-tc-big-ar-en | no disponible | 512 tokens de generación | ar → en | CC-BY-4.0 | PyTorch/safetensors (no confirmado) | Modelo original en precisión completa; calidad superior esperada frente al int8 |
| Helsinki-NLP/opus-mt-ar-en | no disponible | 512 tokens de generación | ar → en | CC-BY-4.0 | PyTorch | Variante OPUS-MT más antigua y presumiblemente más pequeña; no verificada en la información disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización dinámica a int8 puede degradar la calidad de traducción respecto al modelo original en fp32; el autor no ha medido esta pérdida.
- El modelo solo traduce de árabe a inglés; no soporta la dirección inversa ni otros pares de idiomas en esta conversión.
- Longitud máxima de generación de 512 tokens, lo que limita la traducción de documentos largos en una sola pasada.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción automática, especialmente con texto especializado, dialectal o con errores ortográficos.
- No se han documentado sesgos específicos, pero al derivar de un modelo entrenado con corpus OPUS/Tatoeba puede heredar sesgos de dominio y de registro de esos datos.
- La licencia CC-BY-4.0 exige atribución a Helsinki-NLP y al autor de la conversión; es apta para uso comercial siempre que se cumpla la atribución.
- Esta conversión no está respaldada por Helsinki-NLP, según indica el propio autor.
- El modelo no es un modelo de lenguaje conversacional: no soporta instrucciones, tool calling ni razonamiento; su uso debe limitarse a traducción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-ar-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-ar-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid: https://www.european-language-grid.eu/
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
