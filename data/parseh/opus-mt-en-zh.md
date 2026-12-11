# parseh/opus-mt-en-zh

## Resumen

`parseh/opus-mt-en-zh` es una conversion a ONNX e int8 del modelo de traduccion automatica OPUS-MT de Helsinki-NLP, concretamente del checkpoint nativo `opusTCv20210807+bt_transformer-big_2022-05-14` para la direccion ingles-chino. El autor original de los pesos es la Universidad de Helsinki, dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge; el usuario `parseh` se limita a convertir el modelo a PyTorch con el conversor Marian de transformers, exportarlo a ONNX con optimum y cuantizarlo dinamicamente a 8 bits para ONNX Runtime. No hay reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP.

El modelo resuelve la traduccion unidireccional ingles-chino (`en-zh`), con el token de idioma destino `>>cmn_Hans<<` (id 8509) como primer token de la secuencia fuente. Esta pensado para integraciones ligeras en dispositivos, en particular la aplicacion Android Parseh que usa ONNX Runtime, donde el formato ONNX int8 reduce el peso y el coste de inferencia frente al checkpoint original en PyTorch.

Es relevante para desarrolladores que necesiten un traductor ingles-chino embebible, con licencia permisiva CC-BY-4.0 y sin dependencia de frameworks de deep learning completos. La contrapartida es que es una conversion de un modelo de 2022, sin benchmarks propios publicados y con una unica verificacion funcional (salida en el alfabeto correcto, determinista y sin token pad), no una evaluacion de calidad de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), 6 capas de decoder, 16 cabezas de 64 dimensiones |
| Parametros totales | no disponible (checkpoint `transformer-big`; el repo pesa 0,4 GB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_length` de 512 tokens en la generacion (herencia del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (pesos QUInt8, por canal, subgrafos incluidos) para ONNX Runtime |
| Idiomas soportados | Ingles (en) y chino (zh, token `>>cmn_Hans<<`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`), tokenizadores SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura estandar de la familia OPUS-MT. El decoder tiene 6 capas con 16 cabezas de atencion de dimension 64. La exportacion usa el exportador ONNX de optimum en modo `text2text-generation-with-past` con decoder fusionado (un unico grafo para todos los pasos de decodificacion) y opset 17. La cuantizacion es dinamica de ONNX Runtime con pesos QUInt8 por canal.

El entrenamiento corresponde integramente a Helsinki-NLP: el checkpoint `opusTCv20210807+bt_transformer-big_2022-05-14` procede del corpus OPUS y del Tatoeba Translation Challenge, con backtranslation (`bt`). No se dispone del numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta en la model card proporcionada. La conversion no introduce ningun cambio en los pesos salvo la exportacion y la cuantizacion, y no esta avalada por Helsinki-NLP.

## Capacidades

- Traduccion automatica unidireccional ingles a chino simplificado.
- Generacion de texto condicionada a la tarea de traduccion (no es un modelo de proposito general).
- Tokenizacion SentencePiece con vocabulario compartido y token de idioma destino (`>>cmn_Hans<<`).
- Decodificacion con cache de clave-valor (`past_key_values`) para generacion autoregresiva eficiente.
- Ejecucion en ONNX Runtime sin dependencia de PyTorch en tiempo de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a la pareja en-zh de esta conversion.

## Casos de uso

- Traduccion embebida en aplicaciones moviles: el formato ONNX int8 y el tamano contenido (0,4 GB de repo) permiten integrar el traductor en una app Android con ONNX Runtime, como hace la propia aplicacion Parseh.
- Traduccion de documentacion tecnica en pipelines por lotes: el modelo procesa frases de hasta 512 tokens y puede ejecutarse en CPU, lo que facilita el procesamiento masivo de textos en servidores sin GPU.
- Localizacion de interfaces y cadenas de aplicacion: para cadenas cortas y frecuentes, la latencia de un modelo Marian de este tamano es baja y el coste por peticion es minimo.
- Preprocesamiento en sistemas de recuperacion de informacion multilingue: traducir consultas o documentos ingleses al chino antes de indexar o buscar en un corpus en chino.
- Prototipado rapido de funcionalidades de traduccion: al no requerir GPU ni entrenamiento, permite validar un flujo en-zh en horas dentro de un producto existente.
- Traduccion de subtitulos o transcripciones: frases cortas y segmentadas encajan con la ventana de 512 tokens y con la salida determinista que ofrece la decodificacion greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la verificacion realizada (salida en el alfabeto destino, identica en dos ejecuciones, sin token pad y con una linea no vacia) no constituye una medicion de calidad de traduccion y que no se realizo ninguna.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo int8 ocupa aproximadamente 224 MB (decoder) y 138 MB (encoder); en CPU el consumo de memoria es del orden de varios cientos de MB, no disponible con precision.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 1 GB de memoria libre es suficiente, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos moviles, por el formato ONNX int8.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android), con los ficheros `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`; tambien puede cargarse el modelo fuente en PyTorch con transformers y el conversor Marian.
- Latencia y throughput estimados: no disponible; la model card solo confirma una ejecucion correcta en ONNX Runtime 1.32.0 sobre CPU con decodificacion greedy y una frase corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-en-zh (este) | no disponible (transformer-big, int8) | 512 | en, zh | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-en-zh | no disponible (transformer-big) | 512 | en, zh | CC-BY-4.0 | PyTorch (safetensors) |
| Helsinki-NLP/opus-mt-en-zh (base) | no disponible (transformer base) | 512 | en, zh | CC-BY-4.0 | PyTorch |
| Modelos NLLB de Meta | no disponible | no disponible | multilingue | CC-BY-NC-4.0 (no comercial) | PyTorch |

La comparativa directa con alternativas de la misma categoria queda limitada por la ausencia de datos publicados de calidad y de parametros exactos en la informacion disponible. La diferencia principal frente al checkpoint original de Helsinki-NLP es el formato (ONNX int8 frente a PyTorch) y el tamano reducido, no la calidad esperada de traduccion.

## Limitaciones y advertencias

- El autor no ha realizado ninguna medicion de calidad de traduccion; la unica verificacion es funcional.
- Es una conversion no avalada por Helsinki-NLP; los errores de exportacion o cuantizacion son responsabilidad del conversor.
- La cuantizacion int8 puede degradar ligeramente la calidad respecto al modelo original en PyTorch; no se ha cuantificado esa perdida.
- Modelo unidireccional en-zh: no traduce de chino a ingles ni otras parejas.
- Ventana de contexto de 512 tokens, adecuada para frases y parrafos cortos, no para documentos largos sin segmentacion.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados (terminologia tecnica, legal o medica) por ser un modelo de traduccion generico entrenado con datos OPUS.
- Sesgos inhererentes al corpus OPUS y al Tatoeba Translation Challenge, no documentados en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribucion a Helsinki-NLP; es necesario conservar el aviso de licencia y citar los trabajos de Tiedemann y Thottingal (2020) y Tiedemann (2020).
- El token de idioma destino (`>>cmn_Hans<<`) debe colocarse como primer token de la secuencia fuente; omitirlo puede producir salidas incorrectas.
- El token pad (id 58791) debe excluirse de la seleccion en cada paso de decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-zh
- Checkpoint fuente (descarga): https://object.pouta.csc.fi/Tatoeba-MT-models/eng-zho/opusTCv20210807+bt_transformer-big_2022-05-14.zip
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Translation Challenge (Tiedemann, 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid, proyecto piloto 2866: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
