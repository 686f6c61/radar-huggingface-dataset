# parseh/opus-mt-zhx-en

## Resumen

`parseh/opus-mt-zhx-en` es una conversión a ONNX con cuantización dinámica int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-bible-big-zhx-en`, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El autor de esta conversión es el usuario `parseh`, que la publica para el traductor de su aplicación Parseh (Android, ONNX Runtime). No hay reentrenamiento ni ajuste fino: los pesos son los originales de Helsinki-NLP y solo cambian por la exportación a ONNX y la cuantización a 8 bits.

El modelo resuelve la traducción de chino a inglés (dirección `zh-en`). La arquitectura subyacente es Marian, un transformer encoder-decoder de traducción automática neuronal, con 6 capas en el decodificador y 16 cabezas de atención de 64 dimensiones. El modelo base pertenece a la familia "big" de OPUS-MT entrenada sobre datos bíblicos y del challenge Tatoeba, con revisión `bfaecff42f39b9b328e481571f4f2ced201a68b7` (release de 2024-08-17).

La relevancia de esta ficha es práctica: se trata de un artefacto ligero (unos 0,4 GB en el repositorio, con encoder de ~137 MB y decoder de ~224 MB en int8) pensado para inferencia en CPU y dispositivos móviles mediante ONNX Runtime, no para servidores de altas prestaciones. Es una opción realista para traducción embebida en aplicaciones Android o entornos sin GPU, siempre asumiendo que no se ha medido la calidad de traducción de esta conversión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX (opset 17) |
| Parametros totales | no disponible (el modelo base es de la familia "big" de OPUS-MT; el recuento exacto no se indica en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_length de 512 tokens en el modelo fuente (longitud de generacion); ventana de entrada limitada por el encoder |
| Tipos de cuantizacion | int8 dinamica (pesos QUInt8, per channel, subgrafos incluidos) para ONNX Runtime |
| Idiomas soportados | en, zh (direccion zh-en; el modelo base es multilingue zhx-en, pero esta ficha se limita a la direccion documentada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx); tokenizador SentencePiece (source.spm, target.spm) y vocab.json |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura estándar de la familia OPUS-MT. El decodificador tiene 6 capas con 16 cabezas de atención de 64 dimensiones, y el grafo ONNX fusiona el decodificador con y sin caché en un único `decoder_model_merged.int8.onnx` que se invoca en cada paso de generación. La exportación se realizó con el exportador ONNX de `optimum` en modo `text2text-generation-with-past` (decodificador fusionado), opset 17, y la cuantización con la herramienta de cuantización dinámica de ONNX Runtime (pesos `QUInt8`, por canal, incluyendo subgrafos).

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base, más allá de que pertenece a la familia entrenada sobre datos bíblicos (tc-bible) y del Tatoeba Translation Challenge, con la nomenclatura `opusTCv20230926max50+bt+jhubc`. No se indica si hubo RLHF, DPO u otras etapas de alineación; en la familia OPUS-MT el entrenamiento es supervisado sobre corpus paralelos. La innovación técnica de esta ficha no está en el modelo sino en el artefacto: exportación ONNX con decodificador fusionado y cuantización int8 para inferencia en CPU y Android. El autor indica que el modelo se verificó con ONNX Runtime 1.32.0 (Python, CPU) con decodificación greedy sobre una frase corta, comprobando que la salida está en el alfabeto destino, es determinista entre ejecuciones y no contiene el token de pad; no se midió calidad de traducción.

## Capacidades

- Traducción automática de chino a inglés (dirección `zh-en`).
- Generación de texto secuencial con decodificación autorregresiva y caché de clave/valor (KV cache) entre pasos.
- Tokenizador SentencePiece con vocabulario compartido y mapeo a `vocab.json`; pieza desconocida mapeada a `<unk>` (id 2238) y fin de secuencia `</s>` (id 1979).
- Inferencia en CPU mediante ONNX Runtime, apta para dispositivos móviles (Android) y entornos sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de traducción puro.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe zhx-en, esta conversión documenta únicamente la dirección chino→inglés; no se garantiza el resto de direcciones.

## Casos de uso

- Traducción embebida en aplicaciones Android: el modelo se integra con ONNX Runtime en el traductor de la app Parseh, ejecutándose en CPU del dispositivo sin conexión a un servidor, gracias a los ~360 MB de pesos int8.
- Traducción de contenido chino en tiempo real en apps de mensajería: permite traducir mensajes entrantes de usuarios chinos a inglés en el propio teléfono, sin enviar texto a terceros.
- Procesamiento por lotes de documentos en servidores sin GPU: el encoder y el decoder ONNX se pueden ejecutar en CPU con ONNX Runtime para traducir corpus de chino a inglés en pipelines de datos.
- Preprocesamiento de datos para NLP: traducción de reseñas, titulares o comentarios en chino a inglés antes de pasarlos a modelos de análisis de sentimiento o clasificación entrenados en inglés.
- Traducción de subtítulos y transcripciones: con la longitud máxima de 512 tokens del modelo fuente, se pueden traducir fragmentos de subtítulos o párrafos cortos en un flujo por segmentos.
- Prototipado y pruebas de pipelines de traducción: al ser un artefacto ONNX ligero y con licencia Apache 2.0, sirve para validar integraciones de traducción en entornos de CI o de desarrollo sin depender de servicios en la nube.
- Traducción de documentación técnica o fichas de producto de chino a inglés en herramientas internas, aceptando la calidad de un modelo OPUS-MT de dominio general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la verificación realizada (una frase corta por dirección, decodificación greedy, ONNX Runtime 1.32.0 en CPU) "no es una medición de la calidad de traducción; no se hizo ninguna". No se dispone de cifras de BLEU, COMET, MMLU, HumanEval ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario previsto (CPU); en GPU, los pesos int8 ocupan aproximadamente 137 MB (encoder) + 224 MB (decoder), más las activaciones y la caché KV, por lo que cabría en GPUs con 2 GB o más, aunque no se han publicado mediciones.
- GPU recomendadas: no disponibles; el artefacto está pensado para ONNX Runtime en CPU y el autor lo verificó únicamente en CPU (Python). Cualquier GPU consumer (por ejemplo, RTX 4090) podría ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU consumer: sí por tamaño de pesos, pero sin datos de latencia ni throughput publicados.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.32.0), con los grafos `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx` y el tokenizador SentencePiece. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| parseh/opus-mt-zhx-en (esta ficha) | no disponible (familia big) | max_length 512 | Apache 2.0 | ONNX int8 | Conversion cuantizada para ONNX Runtime, verificada solo en CPU |
| Helsinki-NLP/opus-mt-tc-bible-big-zhx-en | no disponible (familia big) | max_length 512 | Apache 2.0 | PyTorch/safetensors (formato del modelo base) | Modelo original de Helsinki-NLP; sin cuantizar |
| Otros modelos OPUS-MT zh-en de la familia | no disponible | no disponible | Apache 2.0 | variable | Existen variantes OPUS-MT para zh-en; no se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo (BLEU, COMET) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se ha medido la calidad de traducción de esta conversión; la verificación del autor se limita a comprobar el formato de salida, la determinación y la ausencia del token de pad en una frase corta.
- La cuantización dinámica int8 puede degradar la calidad respecto al modelo original en PyTorch; no hay datos que cuantifiquen esa degradación.
- El modelo base está entrenado sobre datos bíblicos y del Tatoeba Challenge, lo que puede sesgar el dominio y el registro hacia textos de ese tipo y reducir la calidad en otros dominios.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción neuronal, especialmente en frases largas o ambiguas.
- Longitud máxima de generación de 512 tokens en el modelo fuente; los textos más largos deben segmentarse.
- Solo se documenta la dirección chino→inglés; el resto de direcciones del modelo base multilingüe no están garantizadas.
- La conversión no está respaldada por Helsinki-NLP; para citar el trabajo debe atribuirse a sus autores originales.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución (véase `NOTICE` en el repositorio).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-zhx-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-zhx-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (Tiedemann et al., 2023): https://doi.org/10.1007/s10579-023-09704-w
- Paper OPUS-MT servicios de traducción (Tiedemann y Thottingal, 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Translation Challenge (Tiedemann, 2020): https://aclanthology.org/2020.wmt-1.139
