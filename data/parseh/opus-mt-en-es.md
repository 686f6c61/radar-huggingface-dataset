# parseh/opus-mt-en-es

## Resumen

`parseh/opus-mt-en-es` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-es`, desarrollado originalmente por el grupo de investigación Helsinki-NLP de la Universidad de Helsinki dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce de inglés a español y esta pensado para su integración en la aplicación Parseh (Android, ONNX Runtime) como motor de traducción local.

La aportación de esta versión concreta no es el entrenamiento, sino el empaquetado: los pesos originales de Marian se han exportado con el exportador de `optimum` (opset 17, decodificador fusionado con cache) y se han cuantizado dinámicamente a int8 (QUInt8, por canal) para ONNX Runtime. El resultado son dos grafos ONNX que suman unos 350 MB en disco, lo que permite ejecutar la traducción en dispositivos con recursos limitados sin conexión a red.

El modelo base es un transformer encoder-decoder de Marian, entrenado sobre datos OPUS y el Tatoeba Translation Challenge, con tokenizacion SentencePiece. Es relevante para quien necesite un traductor en-es ligero, reproducible y con licencia permisiva (CC-BY-4.0) que pueda correr en CPU o en movil mediante ONNX Runtime, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible (el repo ocupa 0,4 GB; los dos grafos int8 suman 350.166.784 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de origen (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, por canal, subgrafos incluidos) |
| Idiomas soportados | ingles (en) y espanol (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`); tokenizador SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, con 6 capas en el decodificador, 16 cabezas de atencion de 64 dimensiones por cabeza y atencion cruzada sobre la salida del encoder. El decodificador se ha exportado como un grafo fusionado (`decoder_model_merged.int8.onnx`) que gestiona tanto el paso inicial (sin cache) como los pasos posteriores con `past_key_values`, lo que simplifica la integracion en runtimes moviles. El tokenizador es SentencePiece con vocabularios separados para origen y destino; el id de `<unk>` es 52312, el de `</s>` es 44893 y el de pad (usado como token inicial del decodificador) es 55026.

El entrenamiento original corresponde a Helsinki-NLP: el modelo `opus-mt-tc-big-en-es` procede del checkpoint `Tatoeba-MT-models/eng-spa/opusTCv20210807+bt_transformer-big_2022-03-13`, entrenado sobre datos OPUS y el Tatoeba Translation Challenge (version 2021-08-07, con backtranslation). Esta version de Parseh no ha sido reentrenada ni ajustada: solo se ha exportado con `optimum` y cuantizado con la herramienta de cuantizacion dinamica de ONNX Runtime. La model card advierte explicitamente de que la conversion no esta respaldada por Helsinki-NLP y de que no se ha realizado ninguna medicion de calidad de traduccion, solo una comprobacion de que la salida es coherente y determinista en una frase corta.

## Capacidades

- Traduccion de texto de ingles a espanol, unidireccional.
- Generacion autoregresiva con busqueda por defecto de beam 4 (configuracion de Helsinki-NLP).
- Ejecucion local en CPU mediante ONNX Runtime, sin necesidad de GPU ni de conexion.
- Inferencia determinista con decodificacion greedy (verificada por el autor en dos ejecuciones identicas).
- Soporte de lotes de una sola secuencia por paso (`[1, n]` en las entradas del encoder).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- No es multilingue: solo el par en-es.

## Casos de uso

- Traduccion offline en aplicaciones Android: el modelo esta empaquetado precisamente para la app Parseh y se ejecuta con ONNX Runtime en el dispositivo, sin enviar texto a servidores externos, lo que resulta adecuado por privacidad y por funcionamiento sin red.
- Preprocesado de corpus en pipelines de datos: traduccion por lotes de documentacion tecnica o articulos en ingles al espanol antes de indexarlos en un buscador o en un sistema RAG, aprovechando el limite de 512 tokens por segmento.
- Subtitulado y localizacion de contenido: traduccion de lineas cortas de subtitulos o cadenas de interfaz de usuario, donde las frases son breves y el coste computacional por unidad es bajo.
- Traduccion de correos y mensajes en herramientas de escritorio: integracion en clientes de correo o mensajeria que necesiten una traduccion rapida y local de mensajes individuales.
- Prototipado de sistemas de traduccion: servir como baseline ligero y reproducible en experimentos academicos o comparativas de calidad, ya que la procedencia de los pesos y los hashes SHA-256 de cada fichero estan documentados.
- Traduccion en entornos con hardware limitado: despliegue en Raspberry Pi, mini-PC o contenedores sin GPU, donde un modelo de traduccion neuronal de este tamano en int8 cabe en memoria y ofrece latencia aceptable para uso interactivo.
- Generacion de pares paralelos para ajuste fino: uso del traductor para crear datos sinteticos en-es que alimenten otros modelos o sistemas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la comprobacion realizada (una frase corta por direccion, decodificacion greedy) no constituye una medicion de calidad de traduccion y que no se ha llevado a cabo ninguna evaluacion (BLEU, COMET u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta pensado para CPU; en GPU, los dos grafos int8 ocupan unos 350 MB, por lo que caben en cualquier GPU con 1 GB o mas de memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. Si se usa GPU, cualquier tarjeta moderna (RTX 3060, RTX 4090, A100, H100) sirve, aunque el cuello de botella sera la latencia de los pasos autoregresivos, no la memoria.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual (incluso integradas) y en dispositivos moviles Android.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java/Kotlin para Android), con los grafos `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`. No se proporcionan pesos en formato GGUF, por lo que llama.cpp, Ollama o vLLM no son opciones directas sin conversion adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo verifica que la salida es coherente y determinista, sin medir tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-en-es (este) | no disponible (350 MB int8) | 512 | en-es | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-es | no disponible | 512 | en-es | CC-BY-4.0 | safetensors/PyTorch (Marian) |
| Helsinki-NLP/opus-mt-en-es | no disponible | 512 | en-es | CC-BY-4.0 | safetensors/PyTorch (Marian) |
| Facebook NLLB-200 (distilled 600M) | 600 M | 512 | 200 idiomas | CC-BY-NC-4.0 | safetensors, ONNX |

La diferencia principal frente al modelo base de Helsinki-NLP es el formato y la cuantizacion: este derivado pesa menos y esta listo para ONNX Runtime, pero no aporta mejoras de calidad. Frente a NLLB-200, este modelo es monolingue y con licencia comercial permisiva, mientras que NLLB usa una licencia no comercial. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de ingles a espanol; no admite la direccion inversa ni otros pares.
- La model card no incluye ninguna evaluacion de calidad de traduccion; el autor solo comprueba que la salida es coherente y determinista, por lo que la calidad real no esta medida.
- La cuantizacion int8 puede degradar la calidad respecto al modelo original en frases largas o ambiguas; no se documenta el impacto.
- Limite de 512 tokens de origen; los textos mas largos deben segmentarse.
- Riesgo de alucinacion y de traducciones incorrectas en terminologia especializada, jerga o dominios tecnicos poco representados en los datos OPUS.
- Sesgos potenciales heredados de los corpus OPUS y Tatoeba, que pueden reflejar desequilibrios de genero, registro o variedad dialectal del espanol.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion a Helsinki-NLP y a los autores del proyecto OPUS-MT; hay que conservar el fichero `LICENSE` y la atribucion del `NOTICE`.
- La conversion no esta respaldada por Helsinki-NLP; para produccion conviene validar la calidad en el dominio concreto de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la fecha actual del conocimiento disponible; conviene verificar la vigencia del enlace antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Paper Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139/
- Proyecto FoTran (ERC): https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
- European Language Grid, piloto 2866: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
