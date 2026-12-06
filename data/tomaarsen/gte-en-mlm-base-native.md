# tomaarsen/gte-en-mlm-base-native

## Resumen

gte-en-mlm-base-native es una copia del modelo Alibaba-NLP/gte-en-mlm-base publicada por tomaarsen con el objetivo de ofrecer soporte nativo en la libreria Transformers, eliminando la necesidad de usar `trust_remote_code=True` al cargarlo. Se trata de un modelo de representacion de texto (encoder) basado en la familia GTE (General Text Embeddings) de Alibaba, con 137 millones de parametros y una cabeza de enmascarado de tokens (fill-mask) que permite su uso como modelo de lenguaje enmascarado, ademas de servir como base para tareas de embeddings y recuperacion de informacion.

El modelo esta entrenado sobre el corpus allenai/c4 y esta especializado en ingles. Su relevancia practica es doble: por un lado, demuestra la migracion del ecosistema GTE hacia la integracion nativa en Transformers (a partir de la version 5.18.0), y por otro, sirve como base para fine-tuning en tareas de comprension del lenguaje, clasificacion o generacion de embeddings. La model card indica que Alibaba ya ha incorporado este soporte nativo en su repositorio original, por lo que esta copia queda como espejo para enlaces y codigo existentes.

Al ser una copia exacta del modelo original, sus pesos y tokenizador son identicos a los de Alibaba-NLP/gte-en-mlm-base, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia GTE), con cabeza de enmascarado de tokens (fill-mask) |
| Parametros totales | 137.398.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia GTE de Alibaba, un encoder Transformer disenado originalmente para generar representaciones de texto de alta calidad. En esta variante se anade una cabeza de enmascarado de tokens, lo que lo convierte en un modelo de lenguaje enmascarado (MLM) utilizable con la pipeline `fill-mask` de Transformers. El modelo base es Alibaba-NLP/gte-en-mlm-base, y esta copia incorpora el soporte nativo de Transformers introducido en la version 5.18.0, de modo que puede cargarse sin `trust_remote_code=True`.

Los datos de entrenamiento declarados incluyen el corpus allenai/c4, un dataset multilingue de gran escala extraido de rastreos web. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Al ser una copia del modelo original, las caracteristicas de entrenamiento son las mismas que las de Alibaba-NLP/gte-en-mlm-base, cuya model card original contiene los detalles completos.

## Capacidades

- Generacion de texto mediante enmascarado de tokens (fill-mask): predice tokens ocultos en una secuencia, util para tareas de completado y evaluacion de conocimiento linguistico.
- Generacion de embeddings de texto: al ser un encoder GTE, puede utilizarse como base para representaciones densas en tareas de recuperacion y similitud semantica.
- Comprension del lenguaje en ingles: clasificacion, analisis de sentimiento, NER y otras tareas de NLP mediante fine-tuning.
- Fine-tuning para tareas especificas: su tamano compacto (137M) facilita el ajuste fino en entornos con recursos limitados.
- Soporte nativo en Transformers (version 5.18.0 o superior) sin necesidad de codigo remoto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de embeddings para busqueda semantica: el modelo puede convertir documentos y consultas en vectores densos para sistemas de recuperacion de informacion, aprovechando su origen en la familia GTE orientada a representaciones de texto.
- Clasificacion de texto en ingles: fine-tuning sobre el encoder para tareas como deteccion de spam, analisis de sentimiento o categorizacion de tickets de soporte, con un coste computacional bajo gracias a sus 137M de parametros.
- Completado de texto y evaluacion linguistica: uso directo con la pipeline `fill-mask` para predecir tokens enmascarados, util en pruebas de conocimiento y en tareas educativas.
- Base para RAG (retrieval-augmented generation): integrado como modelo de embeddings en pipelines de recuperacion que alimentan a un LLM generativo, especialmente en dominios en ingles.
- Fine-tuning para NER y extraccion de informacion: ajuste sobre el encoder para identificar entidades en documentos en ingles, como contratos o articulos.
- Prototipado rapido en investigacion: su tamano reducido y su licencia Apache 2.0 permiten experimentar en entornos academicos y de desarrollo sin restricciones comerciales.
- Clasificacion de documentos a gran escala: al ser un modelo compacto, puede desplegarse en CPU o GPU de gama baja para procesar volumenes altos de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de Alibaba-NLP/gte-en-mlm-base para consultar los resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp32, aproximadamente 550 MB para los pesos (137M parametros); en fp16, alrededor de 275 MB. La VRAM total necesaria depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16. Se puede usar en RTX 3060, RTX 4090, A100 o H100 sin problemas; el modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Transformers (version 5.18.0 o superior), vLLM, TGI, llama.cpp (si se dispone de conversion a GGUF), Ollama (previa conversion). Al ser un encoder pequeno, tambien es viable el despliegue en CPU con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tomaarsen/gte-en-mlm-base-native | 137M | no disponible | Apache 2.0 | Hugging Face |
| Alibaba-NLP/gte-en-mlm-base | 137M | no disponible | Apache 2.0 | Hugging Face |
| BERT-base (referencia de la categoria) | 110M | 512 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de rendimiento para comparar con alternativas. El modelo es funcionalmente equivalente a Alibaba-NLP/gte-en-mlm-base, del que es una copia, y se situa en la misma categoria que BERT-base en cuanto a tamano y tarea de enmascarado de tokens.

## Limitaciones y advertencias

- Solo soporta ingles: no se ha entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas producira resultados deficientes.
- Riesgo de alucinacion: como modelo de lenguaje enmascarado, puede predecir tokens plausibles pero incorrectos, especialmente en contextos ambiguos o poco representados en el corpus de entrenamiento.
- Sesgos conocidos: al entrenarse sobre allenai/c4, un corpus web, puede heredar sesgos sociales, culturales y de representacion presentes en los datos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique los cambios realizados.
- Modelo obsoleto en la practica: la model card indica que debe usarse Alibaba-NLP/gte-en-mlm-base en su lugar, ya que el repositorio original incorpora el mismo soporte nativo. Esta copia se mantiene solo por compatibilidad con enlaces y codigo existentes.
- Longitud de contexto no documentada: se desconoce la ventana maxima de tokens, lo que limita la planificacion de pipelines con documentos largos.
- No apto para generacion de texto libre: al ser un modelo de enmascarado, no genera secuencias completas de forma autoregresiva.

## Enlaces

- [Hugging Face: tomaarsen/gte-en-mlm-base-native](https://huggingface.co/tomaarsen/gte-en-mlm-base-native)
- [Modelo original: Alibaba-NLP/gte-en-mlm-base](https://huggingface.co/Alibaba-NLP/gte-en-mlm-base)
- [Dataset allenai/c4](https://huggingface.co/datasets/allenai/c4)
