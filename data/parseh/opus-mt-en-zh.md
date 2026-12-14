# parseh/opus-mt-en-zh

## Resumen

`parseh/opus-mt-en-zh` es una conversion a ONNX con cuantizacion dinamica a int8 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-zh`, desarrollado por el grupo de investigacion Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo original es un transformer encoder-decoder de arquitectura Marian, entrenado para traducir de ingles a chino, y esta version lo empaqueta para su ejecucion en ONNX Runtime en dispositivos moviles Android dentro de la aplicacion Parseh.

La relevancia de esta ficha radica en que demuestra el flujo habitual de despliegue en el borde: exportar un modelo Marian de Hugging Face con `optimum` (opset 17, decoder fusionado con cache) y aplicar cuantizacion dinamica de pesos a QUInt8 por canal, reduciendo el peso del encoder a unos 53 MB y el del decoder a unos 94 MB. No hay reentrenamiento ni ajuste fino: los pesos son los de Helsinki-NLP y solo cambian la exportacion y la cuantizacion. La licencia es CC-BY-4.0, heredada del archivo `LICENSE` del paquete original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (6 capas de decoder, 8 cabezas de 64) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, por canal), exportacion ONNX opset 17 |
| Idiomas soportados | ingles (en) y chino (zh); token de idioma destino `>>cmn_Hans<<` (id 5) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, el estandar de OPUS-MT para traduccion neuronal de proposito general. El decoder tiene 6 capas con 8 cabezas de atencion de dimension 64, y el grafo exportado fusiona el decoder con cache de clave-valor para permitir generacion autoregresiva en un unico grafo (`decoder_model_merged.int8.onnx`). El tokenizador es SentencePiece (`source.spm` y `target.spm`) mapeado a traves de `vocab.json`, tal como lo distribuye Helsinki-NLP.

El entrenamiento original corresponde al modelo `Tatoeba-MT-models/eng-zho/opus-2020-07-17.zip` publicado en julio de 2020 dentro del Tatoeba Translation Challenge. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; la model card de esta conversion no los incluye. La unica transformacion aplicada aqui es la exportacion con `optimum` (`text2text-generation-with-past`, decoder fusionado, opset 17) y la cuantizacion dinamica de ONNX Runtime con pesos QUInt8 por canal, incluyendo subgrafos. No hubo reentrenamiento ni ajuste fino.

## Capacidades

- Traduccion automatica de ingles a chino (direccion unica `en-zh`).
- Generacion autoregresiva con cache de clave-valor en un unico grafo ONNX.
- Ejecucion en CPU con ONNX Runtime, pensada para entornos sin GPU como Android.
- Tokenizacion SentencePiece integrada mediante `source.spm`, `target.spm` y `vocab.json`.
- Control de idioma destino mediante el token `>>cmn_Hans<<` (id 5) al inicio de la frase fuente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Traduccion integrada en aplicacion movil Android: el modelo esta empaquetado en ONNX Runtime precisamente para la app Parseh, de modo que puede traducir texto en ingles a chino en el dispositivo sin conexion a red, con un peso combinado de unos 147 MB en disco.
- Traduccion de contenido de interfaz y documentacion tecnica: para cadenas cortas en ingles que deben mostrarse en chino simplificado, el modelo ofrece una ventana de 512 tokens y un tokenizador SentencePiece que cubre texto general.
- Preprocesado de corpus en pipelines de investigacion: al ser una exportacion ONNX, puede integrarse en scripts de Python con `onnxruntime` para traducir lotes de frases en entornos sin GPU y sin dependencias de PyTorch.
- Traduccion de subtitulos o transcripciones largas por fragmentos: la ventana de 512 tokens permite procesar segmentos de una o varias frases, y el decoder con cache reduce el coste por token generado.
- Servicio de traduccion en el borde con presupuesto de memoria reducido: los grafos int8 de 53 MB (encoder) y 94 MB (decoder) caben en dispositivos con RAM limitada donde no se puede cargar un modelo de traduccion de mayor tamano.
- Comparacion de calidad entre el modelo original y su version cuantizada: sirve como caso de estudio para medir el impacto de la cuantizacion dinamica int8 en una tarea de traduccion, aunque la propia model card advierte que no se realizo ninguna medicion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la comprobacion realizada con ONNX Runtime 1.32.0 (Python, CPU, decodificacion greedy, una frase corta por direccion) solo verifico que la salida estaba en el alfabeto destino, era identica en dos ejecuciones, no contenia el token pad y producia una linea no vacia. El autor declara que no se realizo ninguna medicion de calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo esta pensado para ejecucion en CPU con ONNX Runtime; los grafos int8 suman aproximadamente 147 MB en disco (53 MB el encoder y 94 MB el decoder).
- GPU recomendadas: no disponible. La model card solo documenta ejecucion en CPU con ONNX Runtime 1.32.0 en Python.
- Cabe en GPU de consumo: no disponible como dato medido; por tamano de pesos (menos de 150 MB) es compatible con cualquier GPU de consumo, pero no se ha publicado una prueba.
- Opciones de despliegue: ONNX Runtime (documentado por el autor, versiones 1.32.0 en Python y en Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `parseh/opus-mt-en-zh` | no disponible | 512 tokens | en, zh | CC-BY-4.0 | ONNX int8 | Conversion cuantizada para ONNX Runtime |
| `Helsinki-NLP/opus-mt-en-zh` | no disponible | 512 tokens | en, zh | CC-BY-4.0 (el archivo `LICENSE` del paquete; la card de HF aparece como apache-2.0) | PyTorch / safetensors | Modelo original sin cuantizar |
| Otros modelos de traduccion en->zh | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser una traduccion de OPUS-MT, hereda las limitaciones del modelo original de Helsinki-NLP, pero no se detallan en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el autor no realizo mediciones de calidad de traduccion.
- La direccion es unica (`en-zh`); no se garantiza el comportamiento inverso ni la traduccion a otras variantes de chino distintas de `cmn_Hans`.
- El token de idioma destino `>>cmn_Hans<<` (id 5) debe colocarse al inicio de la frase fuente; omitirlo o usar otro token puede degradar la salida.
- El token pad (id 65000) debe excluirse en cada paso de decodificacion, y la generacion debe detenerse en `</s>` (id 0) o al alcanzar el limite de longitud.
- La licencia es CC-BY-4.0, lo que exige atribucion a Helsinki-NLP; la model card advierte de una discrepancia entre la etiqueta `apache-2.0` de la card de Hugging Face y el archivo `LICENSE` del paquete original, que es CC-BY-4.0, y esta conversion sigue el archivo de licencia.
- Esta conversion no esta respaldada por Helsinki-NLP.
- La cuantizacion dinamica int8 puede introducir degradacion de calidad no medida; no se han publicado comparativas frente al modelo original.
- El modelo esta orientado a frases cortas y no se ha validado en documentos largos ni en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-zh
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Articulo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Articulo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
