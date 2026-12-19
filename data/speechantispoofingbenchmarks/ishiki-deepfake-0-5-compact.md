# SpeechAntiSpoofingBenchmarks/Ishiki-Deepfake-0.5-Compact

## Resumen

Ishiki-Deepfake-0.5-Compact es un modelo de deteccion de audio falso (anti-spoofing) de 86,8 millones de parametros, derivado del checkpoint compacto de ishiki-labs/ishiki-deepfake-0.5. El modelo se publica bajo el espacio SpeechAntiSpoofingBenchmarks como una copia empaquetada para la Speech Anti-Spoofing Arena, con el objetivo de facilitar la evaluacion reproducible de sistemas de deteccion de voz sintetica o manipulada.

La tarea que resuelve es la clasificacion binaria de audio: distinguir entre audio genuino (bona fide) y audio deepfake o spoofed. El score devuelto es el negativo de la salida original del modelo, de modo que un valor mas alto indica mayor probabilidad de audio genuino. El modelo se distribuye con pesos en safetensors sin modificar respecto al upstream, junto con codigo de inferencia (wrapper de la Arena y runtime vendorizado del modelo base) y un motor TensorRT opcional para el tronco wav2vec2.

Su relevancia actual radica en que la deteccion de deepfakes de voz es una linea de defensa critica frente a fraude por voz, suplantacion de identidad y desinformacion, y este checkpoint compacto permite ejecutar inferencia en hardware modesto con una interfaz estandarizada para benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de clasificacion de audio con tronco wav2vec2 (según descripcion del paquete: motor TensorRT opcional para el tronco wav2vec2) |
| Parametros totales | 88.375.496 (~86,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio: 16 kHz, primeros 64.600 muestras, ~4,04 s; clips mas cortos se repiten en mosaico) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; motor TensorRT opcional para el tronco wav2vec2) |
| Idiomas soportados | no disponible (modelo de clasificacion de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es una red de clasificacion de audio para anti-spoofing construida sobre un tronco wav2vec2, según se deduce del paquete publicado (que incluye un motor TensorRT opcional especificamente para el tronco wav2vec2 y un modulo vendorizado denominado ishiki_aasist, lo que sugiere una arquitectura del tipo AASIST sobre representaciones de wav2vec2). El checkpoint corresponde a la variante compacta de 86,8 M de parametros del modelo ishiki-labs/ishiki-deepfake-0.5, en la revision e318dc00.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. El articulo asociado, "Weight-Space Programming for Audio Models: LLMs Can Directly Edit Audio Model Weights and Compress Them" (Ishiki Labs, 2026), sugiere que la compresion del modelo se logro mediante edicion directa de pesos en el espacio de pesos guiada por LLMs, una innovacion tecnica destacable del upstream. El protocolo de inferencia fija 16 kHz, toma las primeras 64.600 muestras (repitiendo en mosaico los clips mas cortos) y realiza un unico recorte; el score se obtiene negando la salida del upstream, de modo que un valor mayor indica audio bona fide. Segun la model card, el comportamiento coincide con el create_predictor del upstream (Spearman 1,0 en clips reales). No se dispone de informacion sobre decodificacion especulativa ni attention linear.

## Capacidades

- Clasificacion binaria de audio para deteccion de deepfake de voz (bona fide frente a spoofed).
- Puntuacion por lotes mediante score_batch, que acepta arrays de audio a 16 kHz y sus longitudes.
- Interfaz estandarizada para la Speech Anti-Spoofing Arena, con protocolo de preprocesado fijo (16 kHz, 64.600 muestras, un recorte).
- Inferencia acelerada opcional mediante motor TensorRT para el tronco wav2vec2.
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision o audio generativo.
- Capacidades multilingues: no aplica (clasificador de audio independiente del idioma).

## Casos de uso

- Deteccion de fraude por voz en banca y telefonia: el modelo puntua llamadas entrantes para identificar audio sintetico o manipulado antes de autorizar operaciones, aprovechando su tamano compacto (86,8 M) para inferencia de baja latencia en servidores de atencion telefonica.
- Moderacion de contenido en plataformas de audio: clasificacion por lotes de clips subidos por usuarios para marcar posibles deepfakes de voz, usando score_batch sobre ventanas de ~4 s a 16 kHz.
- Verificacion de autenticidad en periodismo y verificacion de hechos: analisis de grabaciones de voz atribuidas a figuras publicas para detectar suplantaciones, con el score normalizado (mayor = bona fide) como indicador de confianza.
- Evaluacion comparativa de sistemas anti-spoofing: el modelo sirve como linea base reproducible en la Speech Anti-Spoofing Arena, con protocolo fijo y coincidencia verificada con el upstream (Spearman 1,0).
- Filtrado previo en pipelines de datos de voz: descarte de audio sintetico en conjuntos de datos de entrenamiento de ASR o TTS, ejecutando inferencia por lotes con el wrapper IshikiDeepfakeCompact.
- Monitorizacion de campanas de desinformacion: procesamiento de grandes volumenes de audio de redes sociales para cuantificar la proporcion de voz generada artificialmente, aprovechando que el checkpoint compacto cabe en GPU de consumo.
- Integracion en plataformas de identidad vocal: capa adicional de anti-spoofing en sistemas de verificacion de hablante, combinando el score del modelo con el reconocimiento de locutor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el comportamiento coincide con el create_predictor del upstream (Spearman 1,0 en clips reales), sin valores de EER, AUC ni tasas de error.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en pesos safetensors en precision nativa (tamano del repo: 0,4 GB); con activaciones y overhead de runtime, el consumo cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para produccion con TensorRT, GPU NVIDIA (T4, L4, A10, A100, H100) por el motor opcional del tronco wav2vec2.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU para cargas por lotes moderadas.
- Opciones de despliegue: PyTorch (wrapper IshikiDeepfakeCompact con score_batch), motor TensorRT opcional para el tronco wav2vec2; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparativa cuantitativa. Como referencia estructural, el propio modelo base ishiki-labs/ishiki-deepfake-0.5 (del que este checkpoint es la variante compacta de 86,8 M) seria el comparable mas directo; otros sistemas anti-spoofing basados en wav2vec2 + AASIST existen en la literatura, pero no se incluyen datos verificables en esta ficha.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ishiki-Deepfake-0.5-Compact | 86,8 M | 64.600 muestras a 16 kHz | MIT | Hugging Face |
| ishiki-labs/ishiki-deepfake-0.5 (upstream) | no disponible | no disponible | MIT | Hugging Face |
| Otros sistemas anti-spoofing wav2vec2+AASIST | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un clasificador de audio, puede heredar sesgos de los datos de entrenamiento del upstream (no documentados aqui).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de falsos positivos y falsos negativos en la clasificacion; no se publican tasas de error.
- Limitaciones de contexto o idioma: la entrada se restringe a las primeras 64.600 muestras (~4,04 s) a 16 kHz con un unico recorte; clips mas cortos se repiten en mosaico, lo que puede degradar la deteccion en audios muy breves. No hay informacion sobre cobertura idiomatica.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; el credito del modelo corresponde a Ishiki Labs.
- Caveats para produccion: el score es el negativo de la salida del upstream (mayor = bona fide), por lo que cualquier integracion debe respetar esa convencion; el paquete vendoriza el runtime upstream eliminando imports faltantes (edits/models) y un modulo fairseq falso, lo que conviene revisar antes de desplegar; el modelo es una copia de Arena con 0 descargas y 0 likes en el momento de la consulta, por lo que su mantenimiento no esta garantizado; no se dispone de informacion sobre robustez frente a ataques adversarios o codecs de compresion.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/Ishiki-Deepfake-0.5-Compact
- Modelo base: https://huggingface.co/ishiki-labs/ishiki-deepfake-0.5
- Speech Anti-Spoofing Arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Codigo del paper (Weight-Space Programming for Audio Models): https://github.com/ishikilabsinc/audiowsp
