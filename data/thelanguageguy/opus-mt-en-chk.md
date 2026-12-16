# TheLanguageGuy/opus-mt-en-chk

## Resumen

opus-mt-en-chk es un modelo de traducción automática neuronal del tipo transformer-align, desarrollado dentro del proyecto OPUS-MT de la Universidad de Helsinki (Helsinki-NLP) y redistribuido en Hugging Face por el usuario TheLanguageGuy. Su tarea es traducir texto en inglés (en) a chukchi (chk), una lengua chucoto-kamchatka hablada en el extremo nordeste de Siberia. El modelo se entrenó sobre el corpus paralelo OPUS, con preprocesamiento basado en normalización y tokenización SentencePiece.

Se trata de un modelo pequeño y especializado, orientado a un par de idiomas de bajos recursos, lo que lo hace relevante para investigación en traducción de lenguas minoritarias y para aplicaciones de preservación lingüística. El repositorio ocupa aproximadamente 0,6 GB e incluye pesos en formato PyTorch y TensorFlow, con arquitectura Marian. La ficha del modelo no proporciona detalles sobre el número de parámetros, la longitud de contexto ni la composición exacta del conjunto de entrenamiento.

Al ser un modelo de traducción y no un modelo generativo de propósito general, no dispone de capacidades de razonamiento, código, tool calling ni agentes. Su único uso previsto es la traducción en la dirección inglés a chukchi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) como origen; chukchi (chk) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-align, una variante de transformer encoder-decoder desarrollada en el marco Marian, ampliamente utilizada en la familia OPUS-MT. El preprocesamiento combina normalización de texto y tokenización mediante SentencePiece, lo que permite segmentar tanto el inglés como el chukchi en subunidades léxicas y manejar la morfología aglutinante de esta última.

El entrenamiento se realizó sobre el corpus paralelo OPUS, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, que en un modelo de traducción de este tipo no son habituales. Los pesos originales corresponden a la versión opus-2020-01-08, publicada por Helsinki-NLP.

## Capacidades

- Traducción de texto de inglés a chukchi, en modo texto a texto.
- Procesamiento de secuencias mediante tokenización SentencePiece con normalización previa.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par en-chk.

## Casos de uso

- Traducción de documentación administrativa o educativa al chukchi: el modelo permite convertir materiales en inglés a chukchi para comunidades hablantes, aprovechando el corpus OPUS como base de entrenamiento.
- Preservación y revitalización lingüística: investigadores pueden usar el modelo para generar borradores traducidos que luego revisan hablantes nativos, acelerando la creación de recursos en una lengua de bajos recursos.
- Traducción de contenidos web o artículos divulgativos: integrado en un pipeline de procesamiento por lotes, el modelo traduce párrafos cortos en inglés a chukchi para publicaciones comunitarias.
- Investigación en traducción de lenguas minoritarias: sirve como línea base para comparar técnicas de aumento de datos, tokenización o ajuste fino en pares de bajos recursos.
- Sistemas de ayuda a la comunicación para hablantes de chukchi: el modelo puede alimentar interfaces sencillas que traduzcan consultas o mensajes en inglés a chukchi en contextos de atención pública.
- Generación de subtítulos o textos breves: para vídeos o materiales audiovisuales en inglés destinados a audiencias chukchi, el modelo puede traducir guiones o descripciones cortas.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.en.chk | 26.1 | 0.468 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que la inferencia en precisión completa cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para uso por lotes.
- Cabe en GPU consumer: sí, en modelos como GTX 1050, RTX 2060, RTX 3060 o superiores.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), Marian, y exportación a formatos como ONNX o CTranslate2 para optimización.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-en-chk | no disponible | no disponible | BLEU 26.1 (JW300) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ru | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-zh | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para los modelos alternativos en la información proporcionada. La comparativa se limita a la familia OPUS-MT por compartir arquitectura y metodología.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre el corpus OPUS, el modelo puede reflejar sesgos de dominio y de las fuentes que componen el corpus.
- Riesgo de alucinación: en traducción automática, el riesgo se manifiesta como traducciones incorrectas o inventadas, especialmente en términos técnicos o culturales del chukchi.
- Limitaciones de contexto o idioma: solo cubre el par inglés-chukchi; no se especifica la longitud máxima de secuencia soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere que no ha sido validado por la comunidad; se recomienda evaluación humana antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TheLanguageGuy/opus-mt-en-chk
- README OPUS-MT en-chk: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/en-chk/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/en-chk/opus-2020-01-08.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/en-chk/opus-2020-01-08.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/en-chk/opus-2020-01-08.eval.txt
