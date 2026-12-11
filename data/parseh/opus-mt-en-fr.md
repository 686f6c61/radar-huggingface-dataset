# parseh/opus-mt-en-fr

## Resumen

`parseh/opus-mt-en-fr` es una exportación a ONNX con cuantización dinámica int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-fr`, desarrollado originalmente por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce exclusivamente de inglés a francés y está pensado para su integración en la aplicación Parseh (Android), que ejecuta la inferencia mediante ONNX Runtime. No hay reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP, modificados únicamente por la exportación y la cuantización.

La relevancia de esta ficha reside en que se trata de un artefacto de despliegue, no de un modelo nuevo. Frente al checkpoint original en formato Marian (PyTorch), esta versión ofrece dos grafos ONNX (`encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`) con pesos `QUInt8` por canal, lo que reduce el tamaño del repositorio a unos 0,3 GB y permite ejecutar traducción en CPU sin dependencias de PyTorch.

Arquitectura transformer encoder-decoder de tipo Marian, con 6 capas de decoder y 16 cabezas de atención de dimensión 64, tokenizador SentencePiece y licencia CC-BY-4.0 heredada del modelo base. El modelo se publicó en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX (opset 17) |
| Parametros totales | no disponible (el repositorio no declara el recuento; el tamaño de los grafos int8 es de 212.377.730 bytes para el decoder y 131.602.943 bytes para el encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de longitud máxima de generación (`max_length` del modelo fuente); la longitud máxima de entrada no se declara explícitamente |
| Tipos de cuantizacion | int8 dinámica (`QUInt8`, por canal, incluidos subgrafos) para ONNX Runtime; el modelo base original admite otras cuantizaciones no documentadas aquí |
| Idiomas soportados | inglés (en) y francés (fr), solo dirección en→fr |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8 (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`); tokenizador SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por OPUS-MT para traducción automática neuronal. La versión exportada mantiene la configuración del checkpoint original `Tatoeba-MT-models/eng-fra/opusTCv20210807+bt_transformer-big_2022-03-09.zip` (release del 9 de marzo de 2022): 6 capas de decoder con 16 cabezas de atención de dimensión 64, decoder fusionado en un único grafo que gestiona tanto el paso inicial como los pasos con caché (`use_cache_branch`). El encoder consume `input_ids` y `attention_mask` en int64 y produce `last_hidden_state`; el decoder arranca con el token de pad (id 53016) y utiliza `past_key_values` de atención propia y cruzada.

No se ha realizado ningún reentrenamiento ni ajuste fino sobre los pesos: la conversión consiste en la exportación con el exportador ONNX de `optimum` (`text2text-generation-with-past`, decoder fusionado, opset 17) y la cuantización dinámica de ONNX Runtime con pesos `QUInt8` por canal. Los datos de entrenamiento originales (composición del corpus, número de tokens, uso de RLHF/DPO) no se detallan en la información disponible; el modelo procede del Tatoeba Translation Challenge y del corpus OPUS, según la model card del autor original. El tokenizador se mantiene exactamente como lo distribuye Helsinki-NLP: SentencePiece para origen y destino más `vocab.json`, con el token `<unk>` en el id 50387 y `</s>` en el 43311.

## Capacidades

- Traducción automática unidireccional inglés → francés, con salida en script latino.
- Generación de texto condicionada a la traducción, con búsqueda por defecto de beam 4 (configuración del modelo fuente) y decodificación greedy validada por el autor de la conversión.
- Soporte de tokenizador SentencePiece con piezas mapeadas a través de `vocab.json`; las piezas desconocidas se mapean a `<unk>`.
- Gestión de caché de atención propia y cruzada en el decoder fusionado, lo que permite generación incremental paso a paso.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un modelo de traducción puro.
- Capacidad multilingüe limitada a los dos idiomas declarados (en, fr); no se documenta soporte de otros pares.

## Casos de uso

- Traducción integrada en aplicaciones Android: el modelo está empaquetado específicamente para ONNX Runtime en Android dentro de la app Parseh, de modo que puede traducir texto de inglés a francés en el dispositivo sin conexión a un servidor.
- Traducción por lotes en CPU: al estar cuantizado a int8 y exportado a ONNX, puede ejecutarse en servidores sin GPU mediante ONNX Runtime, procesando documentos o catálogos en inglés hacia francés con un coste de infraestructura bajo.
- Preprocesamiento de datos para pipelines NLP: traducción de corpus en inglés a francés antes de tareas posteriores (análisis de sentimiento, indexación, búsqueda semántica) en las que se necesita normalizar el idioma.
- Localización de contenido web o de producto: traducción de cadenas cortas y textos de interfaz del inglés al francés, aprovechando la ventana de 512 tokens y la naturaleza determinista de la decodificación greedy.
- Traducción de subtítulos o transcripciones: el modelo puede procesar segmentos de hasta 512 tokens, adecuado para frases y párrafos cortos en flujos de subtitulado.
- Servicio de traducción de bajo coste en entornos con recursos limitados: al ocupar unos 0,3 GB en disco y ejecutarse en CPU, encaja en contenedores pequeños o dispositivos edge donde no es viable desplegar un modelo mayor.
- Prototipado y evaluación de pipelines de traducción: sirve como referencia cuantizada del modelo Helsinki-NLP original para comparar latencia y calidad antes de optar por el checkpoint completo en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor de la conversión indica explícitamente que la comprobación realizada con ONNX Runtime 1.32.0 (Python, CPU, greedy, una frase corta por dirección) verifica únicamente que la salida está en el script de destino, es idéntica en dos ejecuciones, no contiene el token de pad y forma una línea no vacía; el propio autor señala que no es una medición de calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de ejecución en CPU; para ejecución en GPU, el modelo int8 ocupa aproximadamente 0,34 GB en disco entre encoder y decoder, por lo que la VRAM necesaria es muy reducida (del orden de menos de 1 GB, aunque no se documenta una medición oficial).
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo, A100, H100, RTX 4090) podría ejecutar el modelo, pero el autor no publica requisitos ni pruebas en GPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del artefacto, aunque no se documenta una validación específica en tarjetas consumer.
- Opciones de despliegue: ONNX Runtime (versión validada 1.32.0), con los grafos `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a este formato.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `parseh/opus-mt-en-fr` (esta ficha) | no disponible (grafos int8 de ~0,34 GB) | 512 tokens de generación | CC-BY-4.0 | ONNX int8 | Hugging Face, 0 descargas |
| `Helsinki-NLP/opus-mt-tc-big-en-fr` (modelo base) | no disponible en la información | 512 tokens de generación | CC-BY-4.0 | PyTorch (Marian) | Hugging Face |
| Otros modelos OPUS-MT en→fr de Helsinki-NLP | no disponible | no disponible | CC-BY-4.0 | PyTorch / ONNX según conversión | Hugging Face |

La comparación se limita al modelo base y a la familia OPUS-MT porque la información proporcionada no incluye datos de benchmarks ni de otros modelos alternativos (por ejemplo, NLLB o M2M-100) que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés → francés; no soporta la dirección inversa ni otros pares de idiomas.
- No se ha medido la calidad de traducción de esta conversión; la validación del autor es únicamente funcional (script correcto, salida estable, sin token de pad).
- La cuantización int8 dinámica puede introducir degradación de calidad respecto al checkpoint original en PyTorch; no se documenta el impacto.
- Riesgo de alucinación y de traducciones incorrectas inherente a los modelos de traducción neuronal, especialmente en frases largas, ambiguas o con terminología especializada.
- Límite de 512 tokens de longitud de generación; entradas más largas deben segmentarse.
- El tokenizador mapea piezas desconocidas a `<unk>` (id 50387), lo que puede producir pérdida de información en texto con caracteres o términos fuera del vocabulario.
- La licencia CC-BY-4.0 exige atribución a Helsinki-NLP y al autor de la conversión; es compatible con uso comercial siempre que se respete la atribución.
- La conversión no está avalada por Helsinki-NLP, según indica el propio autor.
- El modelo se publicó con 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos específicos; al ser un modelo de traducción, puede reflejar sesgos presentes en los corpus OPUS/Tatoeba utilizados en el entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (Tiedemann, 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid (proyecto piloto 2866): https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
