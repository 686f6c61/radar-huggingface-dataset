# Torick63/opus-mt-zh-en-onnx-int8

## Resumen

`Torick63/opus-mt-zh-en-onnx-int8` es una conversion a formato ONNX con cuantizacion dinamica int8 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-zh-en`, desarrollado originalmente por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo resuelve la tarea de traduccion chino-ingles (zh→en) y su interes principal radica en el formato: al estar exportado a ONNX con pesos int8 y un decoder fusionado, ocupa aproximadamente 150 MB y esta pensado para inferencia en dispositivo (on-device) con ONNX Runtime, sin necesidad de framework de PyTorch en produccion.

La arquitectura subyacente es Marian, un transformer encoder-decoder seq2seq clasico de la familia OPUS-MT, con tokenizacion SentencePiece. El repositorio incluye el encoder, un decoder fusionado que gestiona tanto el primer paso de decodificacion como los pasos con cache KV, los modelos SentencePiece de origen y destino, y el vocabulario compartido. No requiere token de destino explicito al traducir.

Es relevante para desarrolladores que necesitan traduccion zh→en de baja latencia y bajo consumo en entornos con recursos limitados (navegador, movil, edge), sin dependencias pesadas y con una licencia permisiva (CC BY 4.0) que permite uso comercial con atribucion. El autor reporta que con decodificacion greedy los ficheros int8 producen la misma salida que el modelo PyTorch original en 29 de 30 frases cortas de prueba, y en 817 de 1.000 frases de ejemplo HSK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible (repo de 0,1 GB; ~150 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica por canal (ONNX Runtime `quantize_dynamic`, `per_channel=True`, `EnableSubgraph`) |
| Idiomas soportados | chino (zh) y ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`), SentencePiece (`source.spm`, `target.spm`), `vocab.json` |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-zh-en` (revision `cf10909`), un transformer seq2seq de tipo Marian entrenado por el grupo OPUS-MT de la Universidad de Helsinki (Tiedemann & Thottingal, 2020) sobre corpus paralelos del proyecto OPUS. Esta conversion no reentrena el modelo: exporta el checkpoint original a ONNX con Optimum usando la tarea `text2text-generation-with-past`, generando un encoder y un decoder fusionado que maneja tanto el primer paso como los pasos con cache KV mediante la entrada `use_cache_branch`, de modo que los pesos del decoder se almacenan una sola vez.

Sobre esa exportacion se aplica cuantizacion dinamica int8 de pesos por canal con ONNX Runtime, activando `EnableSubgraph` para que tambien se cuanticen las capas internas de las ramas del decoder fusionado. El resultado son aproximadamente 150 MB en total. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que esta ficha se limita a la conversion de formato.

## Capacidades

- Traduccion automatica chino→ingles (zh→en), sin necesidad de token de destino explicito.
- Decodificacion greedy con paridad casi total frente al modelo PyTorch original en pruebas cortas (29 de 30 frases identicas; 817 de 1.000 con frases HSK).
- Inferencia en dispositivo mediante ONNX Runtime, con encoder y decoder fusionado con cache KV.
- Tokenizacion SentencePiece integrada (modelos de origen y destino incluidos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al par zh-en.

## Casos de uso

- Traduccion en navegador o aplicacion web: al ser ONNX de ~150 MB, puede cargarse con ONNX Runtime Web para traducir texto chino a ingles en el cliente, sin enviar datos a un servidor y con baja latencia.
- Traduccion en dispositivos moviles o edge: el tamano reducido y la cuantizacion int8 permiten ejecutar el modelo en telefonos o dispositivos embebidos con ONNX Runtime Mobile.
- Preprocesamiento de corpus chinos: util para traducir grandes volumenes de texto chino a ingles en pipelines de datos antes de tareas de NLP posteriores, con coste computacional bajo.
- Subtitulado y localizacion de contenido: traduccion de subtitulos o cadenas de interfaz de chino a ingles en herramientas de localizacion, aprovechando la licencia permisiva.
- Sistemas de mensajeria o chat con traduccion integrada: traduccion de mensajes zh→en en tiempo real dentro de una aplicacion, con el modelo ejecutandose localmente.
- Investigacion y prototipado: punto de partida ligero para experimentar con traduccion neuronal en entornos sin GPU o para comparar tecnicas de cuantizacion frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comparacion cualitativa de paridad de salida frente al modelo PyTorch original (29 de 30 frases cortas identicas; 817 de 1.000 frases HSK), sin metricas BLEU, METEOR ni otras.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el modelo ocupa ~150 MB en int8, por lo que la huella en memoria es muy baja (del orden de cientos de MB incluyendo runtime y buffers).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer y en muchos dispositivos embebidos; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (Python, Web, Mobile), con soporte de ejecucion en CPU o GPU. No esta pensado para vLLM, TGI ni llama.cpp, que no consumen este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Torick63/opus-mt-zh-en-onnx-int8 | no disponible (~150 MB int8) | no disponible | ONNX int8 | CC BY 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en (original) | no disponible | no disponible | PyTorch (safetensors/bin) | CC BY 4.0 | Hugging Face |
| Otros OPUS-MT zh-en | no disponible | no disponible | PyTorch | CC BY 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce chino→ingles; no soporta otras direcciones ni pares de idiomas.
- La cuantizacion int8 introduce diferencias menores de redaccion respecto al modelo original en aproximadamente 1 de cada 30 frases cortas y en cerca del 18% de las frases HSK probadas.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos Marian de traduccion, especialmente en frases largas o dominios especializados.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre su comportamiento en dominios tecnicos o legales.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya adecuadamente al grupo OPUS-MT de la Universidad de Helsinki y al autor de la conversion.
- Al ser una conversion de formato, no se garantiza soporte ni mantenimiento por parte del autor original; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No apto para tareas generativas generales, razonamiento, codigo ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Torick63/opus-mt-zh-en-onnx-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia OPUS-MT (Tiedemann & Thottingal, 2020): no disponible enlace directo en la informacion proporcionada
- Optimum (exportacion ONNX): no disponible enlace directo en la informacion proporcionada
