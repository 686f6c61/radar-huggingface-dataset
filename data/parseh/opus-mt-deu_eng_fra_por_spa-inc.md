# parseh/opus-mt-deu_eng_fra_por_spa-inc

## Resumen

`parseh/opus-mt-deu_eng_fra_por_spa-inc` es una conversion a ONNX con cuantizacion dinamica int8 del modelo de traduccion neuronal `Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-inc`, desarrollado por el grupo Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El autor de la conversion es el usuario `parseh`, que lo prepara para el traductor de su aplicacion Android (Parseh) sobre ONNX Runtime.

El modelo original es un transformer Marian multilingue entrenado sobre corpus OPUS (incluyendo datos biblicos y de Tatoeba) que cubre el par de traduccion ingles a hindi con token de idioma destino. La conversion no reentrena ni ajusta los pesos: solo exporta con `optimum` (opset 17, decoder fusionado con past) y aplica cuantizacion dinamica de pesos a QUInt8 por canal. El resultado pesa unos 0,4 GB en total y esta pensado para inferencia en CPU.

Su relevancia es practica: demuestra como llevar un modelo OPUS-MT grande a un dispositivo movil con ONNX Runtime manteniendo la licencia Apache 2.0 y la trazabilidad completa de los ficheros (hashes SHA-256 incluidos). No obstante, el autor declara explicitamente que no se ha medido la calidad de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT, variante big) |
| Parametros totales | no disponible (repo de 0,4 GB tras cuantizacion int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de la busqueda original) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, por canal) para ONNX Runtime |
| Idiomas soportados | en, hi (par declarado en la model card); el modelo base cubre deu, eng, fra, por, spa e inc |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx) + SentencePiece (source.spm, target.spm) + vocab.json |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de tipo Marian, la base estandar de la familia OPUS-MT. El decoder tiene 6 capas con 16 cabezas de atencion de 64 dimensiones cada una. La exportacion usa el exporter `optimum` en modo `text2text-generation-with-past`, con un unico grafo fusionado para el decoder que gestiona tanto el paso inicial (sin cache) como los pasos posteriores (con `past_key_values`). El vocabulario se gestiona con SentencePiece separado para origen y destino.

El entrenamiento original lo realizo Helsinki-NLP sobre corpus OPUS (Tatoeba, datos biblicos y otros dominios multilingues) dentro del Tatoeba Translation Challenge; el checkpoint base corresponde a la release del 30 de mayo de 2024 (`opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30`). Esta version no incluye reentrenamiento ni fine-tuning: solo exportacion y cuantizacion dinamica int8. La busqueda por defecto del modelo original es beam 4, aunque la verificacion del autor se hizo con decodificacion greedy.

## Capacidades

- Traduccion automatica del par ingles a hindi (`en-hi`), con token de idioma destino `>>hin<<` (id 848) al inicio de la frase origen.
- El modelo base soporta adicionalmente direcciones que implican deu, eng, fra, por, spa e inc, aunque la model card solo documenta y verifica `en-hi`.
- Tokenizacion SentencePiece con vocabulario origen y destino separados y mapeo a `vocab.json`.
- Inferencia en CPU con ONNX Runtime mediante encoder y decoder fusionado con cache de clave-valor.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al conjunto de idiomas del modelo base; no se documentan capacidades generativas fuera de traduccion.

## Casos de uso

- Traduccion integrada en aplicaciones Android: el modelo esta empaquetado en ONNX int8 (unos 0,4 GB) y se ejecuta con ONNX Runtime, por lo que encaja en el traductor de la app Parseh sin depender de la nube.
- Traduccion offline en dispositivos con recursos limitados: al ser int8 y con decoder fusionado, se puede desplegar en entornos sin GPU y sin conexion.
- Preprocesado multilingue en pipelines de datos: traducir contenido ingles a hindi antes de indexacion o analisis, usando el token `>>hin<<` para forzar el idioma destino.
- Prototipado rapido de sistemas de traduccion: la licencia Apache 2.0 y la trazabilidad de ficheros (hashes) facilitan la integracion en productos comerciales.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de referencia para comparar la salida int8 frente al modelo original en Marian.
- Traduccion de documentacion o contenido web en lote: con contexto de 512 tokens y beam 4 por defecto, es adecuado para frases y parrafos cortos.
- Base para experimentos de destilacion o ajuste fino: al ser un derivado ONNX documentado, se puede usar como punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la verificacion realizada (una frase corta por direccion, decodificacion greedy, ONNX Runtime 1.32.0 en CPU) no constituye una medida de calidad de traduccion.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo int8 ocupa aproximadamente 0,4 GB en disco y una huella de memoria similar en inferencia.
- GPU recomendadas: no se documentan; al ser ONNX Runtime, funciona en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, CoreML).
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna por el tamano reducido tras cuantizacion.
- Opciones de despliegue: ONNX Runtime (Python, Android, etc.); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX y la arquitectura Marian.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-deu_eng_fra_por_spa-inc (este) | no disponible (0,4 GB int8) | 512 | en, hi (base: deu, eng, fra, por, spa, inc) | Apache 2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-inc | no disponible | 512 | deu, eng, fra, por, spa, inc | Apache 2.0 | safetensors/PyTorch |
| Otros OPUS-MT Marian bilingues | variable | 512 | par especifico | Apache 2.0 | PyTorch/ONNX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card solo documenta y verifica la direccion `en-hi`; otras direcciones del modelo base no estan validadas en esta conversion.
- No se ha medido la calidad de traduccion; la verificacion se limita a comprobar que la salida esta en el alfabeto destino y es estable entre ejecuciones.
- La cuantizacion int8 puede degradar la calidad respecto al modelo original en frases largas o dominios especializados; no se aportan datos al respecto.
- Riesgo de alucinacion y de errores en terminologia especializada, comun en modelos de traduccion neuronales.
- Contexto limitado a 512 tokens; no apta para documentos largos sin segmentacion.
- La conversion no esta respaldada por Helsinki-NLP; la atribucion y los cambios se documentan en `NOTICE`.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Helsinki-NLP y citar sus trabajos.
- El modelo esta pensado para la app Parseh; no se garantiza soporte ni mantenimiento fuera de ese contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-deu_eng_fra_por_spa-inc
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-inc
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Paper OPUS-MT servicios (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Challenge (Tiedemann, 2020): https://aclanthology.org/2020.wmt-1.1
