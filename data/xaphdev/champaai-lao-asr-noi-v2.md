# xaphdev/champaai-lao-asr-noi-v2

## Resumen

champaai-lao-asr-noi-v2 es un modelo de reconocimiento automatico del habla (ASR) para lao, desarrollado por el usuario xaphdev. Se trata de un modelo pequeno de tipo Conformer con salida CTC, entrenado desde cero y afinado posteriormente con grabaciones propias que incluyen habla coloquial cotidiana. Con 19,4 millones de parametros y un archivo ONNX int8 de 21 MB, su propuesta principal es ofrecer transcripcion de voz en lao en CPU sin necesidad de GPU.

El modelo se distribuye en formato ONNX y se acompana de un modelo opcional de correccion ortografica de 30 MB que reduce la tasa de error de caracteres (CER) en el conjunto de prueba FLEURS `lo_la`. La relevancia actual radica en que el lao es un idioma con pocos recursos en el ecosistema ASR abierto, y este modelo cubre ese hueco con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con salida CTC |
| Parametros totales | 19,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por segmentos) |
| Tipos de cuantizacion | int8 (archivo ONNX de 21 MB) |
| Idiomas soportados | lao (codigo `lo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (transformer con modulos convolucionales integrados) con decodificacion CTC, una combinacion habitual en ASR por su equilibrio entre precision y coste computacional. Segun la model card, fue entrenado desde cero y despues afinado con grabaciones propias del autor, incluyendo conversacion informal cotidiana, lo que busca mejorar la robustez frente a habla natural.

Junto al modelo acustico se distribuye un modelo de correccion ortografica opcional de 30 MB que actua como modelo de lenguaje ligero en la decodificacion. La model card reporta metricas de CER sobre FLEURS `lo_la` (405 enunciados): 23,2 % sin modelo de lenguaje y 19,7 % con el, ignorando espacios y puntuacion; y 26,1 % frente a 22,7 % contando espacios. No se detallan el numero de horas de audio de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Transcripcion de voz a texto en lao con salida CTC.
- Ejecucion en CPU mediante ONNX Runtime, sin dependencia de PyTorch (`onnxruntime`, `soundfile`, `numpy`).
- Segmentacion automatica de archivos largos en puntos de silencio.
- Acepta audio de cualquier frecuencia de muestreo.
- Modelo de correccion ortografica opcional para mejorar la precision (activado por defecto; `--no-lm` para modo rapido).
- Interfaz web local para grabar o subir audio (`app.py`, puerto 7860).
- API de Python: `Transcriber().transcribe_file("audio.wav")`.
- No dispone de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Transcripcion de notas de voz en movil o escritorio: el modelo cabe en 21 MB y corre en CPU, por lo que puede integrarse en aplicaciones locales sin GPU para convertir grabaciones de voz en lao a texto.
- Subtitulado de contenido en lao: procesa archivos largos cortando en puntos de silencio, adecuado para generar subtitulos de videos o podcasts en lao de forma offline.
- Archivado y busqueda de audio historico: transcripcion por lotes en servidores sin GPU para indexar grabaciones en lao y hacerlas buscables por texto.
- Atencion al cliente en lao: transcripcion de llamadas o mensajes de voz para su registro y analisis posterior, con la ventaja de no requerir infraestructura GPU.
- Herramientas de accesibilidad: dictado y conversion de voz a texto para usuarios laohablantes en entornos con recursos limitados.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para construir datasets de lao, dado que el modelo es abierto y de licencia permisiva.
- Prototipado rapido con interfaz web: la UI local (`app.py`) permite probar la transcripcion sin escribir codigo, util para validacion inicial.

## Benchmarks y rendimiento

Resultados de CER sobre FLEURS `lo_la` (405 enunciados), segun la model card:

| Metrica | Sin modelo de lenguaje (`--no-lm`) | Con modelo de correccion (por defecto) |
|---|---|---|
| CER ignorando espacios y puntuacion | 23,2 % | 19,7 % |
| CER contando espacios | 26,1 % | 22,7 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU (archivo ONNX int8 de 21 MB, mas 30 MB opcionales del modelo ortografico).
- GPU recomendadas: no necesaria; puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU y dispositivos de bajo consumo.
- Opciones de despliegue: ONNX Runtime (libreria principal), script `transcribe.py` por linea de comandos, interfaz web local `app.py` e importacion directa desde Python (`lao_asr.Transcriber`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos ASR comparables para lao en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Mayor tasa de error con ruido de fondo, voces no familiares, habla rapida o coloquial, nombres propios, numeros y palabras escritas en alfabeto latino.
- CER de referencia del 19,7 % (mejor caso) sobre FLEURS; en condiciones reales fuera de dominio puede degradarse.
- Cobertura limitada a un unico idioma (lao); no soporta otros idiomas.
- No se detallan sesgos especificos ni datos de composicion del entrenamiento, lo que dificulta evaluar su comportamiento en subgrupos de hablantes.
- Licencia Apache 2.0: permite uso comercial sin coste, pero exige conservar el aviso de licencia y el archivo `ATTRIBUTION.md` al redistribuir.
- Se entrega "tal cual" sin garantia; no hay datos publicados de latencia ni de robustez en produccion.
- Modelo muy pequeno (19,4 M de parametros): no apto para tareas que requieran transcripcion de alta precision sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/xaphdev/champaai-lao-asr-noi-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
