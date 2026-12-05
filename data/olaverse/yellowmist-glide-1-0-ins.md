# olaverse/YellowMIST-Glide-1.0-INS

## Resumen

YellowMIST-Glide-1.0-INS es un modelo de prediccion de siguiente palabra (next-word prediction / autocompletado) disenado especificamente para teclados y cajas de texto en dispositivos, desarrollado por Olaverse. Pertenece a la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escrituras; esta variante concreta, identificada con el sufijo INS, cubre el grupo brahmic-south con seis idiomas: tamil (tam_Taml), malayalam (mal_Mlym), telugu (tel_Telu), kannada (kan_Knda), cingales (sin_Sinh) y tulu (tcy_Knda).

El modelo aborda un problema concreto: los teclados de telefonos moviles ofrecen un autocompletado pobre para lenguas del sur de la India y Sri Lanka. Con aproximadamente 15,16 millones de parametros, un tamano de repositorio de 0,3 GB y unos 20 MB en formato int8 ONNX, el modelo esta pensado para ejecutarse en el propio dispositivo (on-device) con una latencia de unos 20 ms por sugerencia.

Arquitectura de tipo decoder al estilo GPT-2 con 8 capas, dimension de modelo 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Se distribuye bajo licencia Apache 2.0 y esta disponible en formatos ONNX (int8 y fp32) y un checkpoint PyTorch. Es relevante por su enfoque en eficiencia extrema y cobertura de lenguas de bajos recursos, un nicho habitualmente desatendido por los grandes modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | tamil (tam_Taml), malayalam (mal_Mlym), telugu (tel_Telu), kannada (kan_Knda), cingales (sin_Sinh), tulu (tcy_Knda) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx, model.onnx), PyTorch (next.pt), tokenizer.json (BPE byte-level, 16.384 tokens) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autorregresivo de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. Utiliza un tokenizador BPE byte-level de 16.384 tokens. La inferencia se realiza mediante ONNX Runtime sobre CPU, lo que permite su ejecucion en dispositivos sin GPU dedicada.

El prompt de inferencia consiste en un token de idioma especifico (por ejemplo, `tam_Taml`) seguido del texto ya escrito; la entrada ONNX `ids` (int64, `[batch, time]`) produce `logits` (`[batch, time, vocab]`) y se toma la ultima posicion para predecir el siguiente token. La libreria `yellowmist` anade logica adicional: completa la palabra a medio escribir mediante una pequena busqueda en haz (beam search) sobre las piezas que la componen, continua mientras el modelo tiene confianza, recurre a una lista de palabras (`bigram/<label>.tsv.gz`) como respaldo y aplica los ajustes calibrados por idioma desde `calibration.json`. El parametro `eagerness` (0-1) controla cuantas sugerencias se muestran. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card menciona que el texto de evaluacion (FLORES, Wikipedia, SMOL, web) nunca se solapa con el de entrenamiento (sin secuencias de 13 palabras compartidas).

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto en seis lenguas del sur de la India y Sri Lanka.
- Completado de palabras a medio escribir mediante busqueda en haz sobre las piezas del tokenizador.
- Generacion de sugerencias condicionada por token de idioma, con calibracion por lengua.
- Respaldo a lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ajuste fino y continuacion de preentrenamiento sobre texto propio (notebook disponible).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Teclados moviles en lenguas del sur de Asia: el modelo puede integrarse como motor de autocompletado en teclados Android o iOS para tamil, malayalam, telugu, kannada, cingales y tulu, ofreciendo sugerencias en unos 20 ms por pulsacion y sin conexion de red.
- Cajas de texto en aplicaciones de mensajeria: incorporar la prediccion de siguiente palabra en chats y campos de entrada para acelerar la escritura en lenguas de bajos recursos, con un modelo de 20 MB en int8 que no penaliza el tamano de la aplicacion.
- Redaccion asistida en navegador o editor: usar la libreria `yellowmist` para ofrecer autocompletado contextual en formularios web y editores de texto, aplicando la calibracion por idioma para ajustar el numero de sugerencias mostradas.
- Ahorro de pulsaciones en entornos con teclados limitados: en dispositivos de gama baja o teclados fisicos reducidos, el modelo permite ahorrar pulsaciones (hasta un 6,4 % en telugu segun la benchmark propia) mediante la tecla Tab.
- Investigacion en PLN de bajos recursos: servir como punto de partida para experimentos de modelado de lenguaje en lenguas brahmicas, con posibilidad de continuar el preentrenamiento y ajustar el modelo sobre corpus propios.
- Prototipado rapido de funciones de autocompletado: gracias a su licencia Apache 2.0 y a los formatos ONNX, se puede desplegar en demos y pruebas de concepto sin coste de licencia ni infraestructura GPU.
- Aplicaciones sin conectividad: al ejecutarse on-device, resulta adecuado para escenarios offline o con privacidad estricta donde el texto no debe salir del dispositivo.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (next track) sobre texto tecleado, medidos como porcentaje de pulsaciones ahorradas con Tab. *Default* = Glide con umbral fijo de 0,4; *calibrated* = ajustes de `calibration.json`; *bigram* = linea base de lista de palabras + bigramas.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved | usos | texto de prueba |
|---|---|---|---|---|---|---|
| tam_Taml | 1,4 % | 5,2 % | 48,7 % | 2,2 % | glide + bigram fallback | no disponible |
| mal_Mlym | 0,6 % | 1,9 % | 50,9 % | 1,3 % | glide only | no disponible |
| tel_Telu | 1,7 % | 6,4 % | 47,8 % | 3,1 % | glide + bigram fallback | no disponible |
| kan_Knda | 0,7 % | 3,2 % | 47,0 % | 0,9 % | glide + bigram fallback | no disponible |
| sin_Sinh | 1,4 % | 5,9 % | 43,9 % | 1,4 % | glide + bigram fallback | no disponible |
| tcy_Knda | 0,5 % | 2,5 % | 44,9 % | 0,8 % | glide + bigram fallback | Wikipedia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (CPU); el modelo int8 ocupa unos 20 MB en disco y una huella de memoria muy reducida en RAM.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU mediante ONNX Runtime. Cualquier GPU puede ejecutarlo, pero no es su objetivo.
- Cabe en cualquier dispositivo consumer: telefonos moviles, portatiles y equipos de gama baja, dado su tamano de aproximadamente 15 millones de parametros.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level` basico), libreria `yellowmist` (Python y npm), y ejecucion directa con el checkpoint PyTorch (`next.pt`).
- Latencia y throughput: aproximadamente 20 ms por sugerencia segun la model card; no se detalla throughput adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-INS | 15,16 M | 512 | Autocompletado on-device, 6 lenguas brahmicas | Apache 2.0 | Hugging Face (ONNX, PyTorch) |
| Modelos de teclado comerciales (p. ej. Gboard) | no disponible | no disponible | Autocompletado integrado en teclado | propietaria | no disponible |
| Alternativas open source de next-word prediction | no disponible | no disponible | Autocompletado generico | variable | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con especificaciones publicas detalladas de la misma categoria y cobertura linguistica.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un modelo de chat ni de razonamiento general; su uso previsto es la prediccion de siguiente palabra y el autocompletado.
- Cobertura limitada a seis lenguas brahmicas del sur; no soporta otros idiomas ni escrituras fuera de ese grupo.
- Ventana de contexto corta (512 tokens), suficiente para autocompletado pero no para tareas de contexto largo.
- Riesgo de sugerencias incorrectas: la tasa de acierto calibrada ronda el 44-51 % segun idioma, por lo que parte de las sugerencias no seran las esperadas.
- Posibles sesgos derivados de los datos de entrenamiento (texto web, Wikipedia, FLORES, SMOL), no documentados en detalle.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes, no detalladas.
- No se documentan resultados en benchmarks estandar, lo que limita la comparacion con otros modelos.
- El rendimiento en produccion depende de la calibracion por idioma y del uso del respaldo bigrama, que no esta disponible para todos los idiomas (malayalam usa solo glide).

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-INS
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
