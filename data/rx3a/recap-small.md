# Rx3a/recap-small

## Resumen

RECAP small 0.2 es un modelo de restauracion de puntuacion y mayusculas (truecasing) para transcripciones de voz en ingles, desarrollado por Rx3a. Toma texto procedente de reconocimiento automatico del habla, tipicamente sin signos de puntuacion y en minusculas, y le anade comas, puntos, signos de interrogacion y mayusculas. Es un modelo de token classification basado en google/electra-small-discriminator, exportado a ONNX en un unico fichero de aproximadamente 15 MB que se ejecuta en CPU.

Su relevancia practica es la de una herramienta ligera y desplegable en local para limpiar la salida de sistemas ASR sin depender de un LLM: el paquete recap-punct descarga el modelo, trocea textos largos y reescribe las etiquetas sobre el texto original. Se entreno sobre transcripciones de YouTube-Commons, combinando transcripciones cuidadas y subtitulos automaticos etiquetados por un DeBERTa-v3-base. La licencia es CC BY 4.0 y el soporte linguistico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA-small (token classification, dos cabeceras de salida: puntuacion y mayusculas) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: google/electra-small-discriminator) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el paquete trocea textos largos; las evaluaciones se hacen sobre pasajes de unas 150 palabras) |
| Tipos de cuantizacion | Pesos de 8 bits (quantization del modelo base: google/electra-small-discriminator) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 (modelo); ELECTRA base bajo Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, ~15 MB); SHA-256: ee00e7f5af5ecabdccc667462153ebc4d86af49017f019cb7f922405c9078bf7 |

## Arquitectura y entrenamiento

El modelo parte de ELECTRA-small y anade dos cabeceras de clasificacion por token: una para predecir el signo de puntuacion y otra para decidir mayusculas y minusculas. Se exporta a ONNX con pesos de 8 bits, lo que da un artefacto de unos 15 MB adecuado para inferencia en CPU.

El entrenamiento usa dos conjuntos de datos procedentes de PleIAs/YouTube-Commons. Por un lado, 5,3 millones de palabras de 2.785 videos de YouTube con transcripciones cuidadas. Por otro, 40 millones de palabras de 15.691 videos adicionales, en su mayoria subtitulos automaticos sin puntuacion: estos se etiquetaron con un DeBERTa-v3-base previamente entrenado sobre las transcripciones cuidadas. La configuracion fue de 7 epocas con los valores por defecto de `recap-punct train`, seguidas de cuantizacion a 8 bits. No se menciona RLHF ni DPO. Los videos estan marcados como Creative Commons Attribution y `sources.jsonl` documenta cada uno con su canal y enlace, incluyendo 80 adicionales usados solo para seleccionar la mejor epoca.

## Capacidades

- Restauracion de puntuacion en ingles: inserta comas, puntos y signos de interrogacion.
- Truecasing: convierte a mayusculas las iniciales de frase y los nombres propios detectados.
- Token classification sobre transcripciones ASR, tanto de habla espontanea como de reuniones y podcasts.
- Ejecucion en CPU con un ONNX de ~15 MB, sin dependencia de GPU.
- Integracion mediante el paquete `recap-punct`, que descarga el modelo, divide textos largos y reescribe las etiquetas en el texto.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido: es un modelo discriminativo de etiquetado.

## Casos de uso

- Postprocesado de ASR en produccion: insertar puntuacion y mayusculas en la salida de Whisper u otros reconocedores antes de mostrarla al usuario, con coste de CPU minimo y sin llamar a un LLM.
- Subtitulado y transcripcion de video: mejorar subtitulos automaticos de YouTube para hacerlos legibles en reproductores y plataformas de accesibilidad.
- Actas de reuniones y llamadas de ventas: limpiar transcripciones de llamadas tipo Earnings-21, donde el modelo alcanza 73,76 de F1 macro en puntuacion y 90,48 en mayusculas.
- Indexacion y busqueda sobre audio: la puntuacion y las mayusculas mejoran el troceado en frases y la calidad del texto indexado en motores de busqueda o sistemas RAG.
- Pipelines de datos para entrenamiento: normalizar grandes volumenes de transcripciones ruidosas en un servidor sin GPU antes de usarlas como corpus.
- Transcripcion de entrevistas y podcasts: aplicar el modelo a transcripciones de audio espontaneo (Rev16, CORAAL) para reducir el trabajo manual de edicion.
- Preprocesado de subtitulos multilingues traducidos al ingles: restaurar formato basico antes de publicar contenido traducido.

## Benchmarks y rendimiento

F1 macro sobre pasajes de unas 150 palabras no vistas durante el entrenamiento (resultados publicados en la model card):

| Test set | Puntuacion 0.1 | Puntuacion 0.2 | Mayusculas 0.2 |
| --- | ---: | ---: | ---: |
| SponSpeech test, videos de YouTube | 68,68 | 72,10 | 87,77 |
| Earnings-21, llamadas de resultados | 65,27 | 73,76 | 90,48 |
| Earnings-21, salida de tres reconocedores | 54,21-59,20 | 58,43-65,44 | 90,53-90,97 |
| Rev16, podcasts | 59,05 | 62,46 | 86,83 |
| CORAAL, entrevistas informales | 64,19 | 69,10 | 85,79 |

Comparacion de referencia en SponSpeech test: Edge-Punct-Casing (7,5 MB) obtiene 60,18 en puntuacion y 81,06 en mayusculas, y es aproximadamente 1,4 veces mas rapido en textos largos. Los resultados completos y sus intervalos de confianza estan en `docs/results.md` del repositorio.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU y el artefacto ONNX ocupa unos 15 MB.
- GPU: no es necesaria; puede ejecutarse en cualquier CPU moderna, incluidos portatiles y contenedores pequenos.
- Cabe en GPU de consumo sin problema, aunque no aporta ventaja frente a CPU.
- Despliegue: ONNX Runtime a traves del paquete `recap-punct`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de token classification).
- Latencia y throughput: no disponibles de forma absoluta; el unico dato relativo es que Edge-Punct-Casing es unas 1,4 veces mas rapido en textos largos.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | Puntuacion (SponSpeech) | Mayusculas (SponSpeech) | Licencia |
| --- | --- | --- | ---: | ---: | --- |
| RECAP small 0.2 | ~15 MB ONNX, 8 bits | ELECTRA-small, dos cabeceras | 72,10 | 87,77 | CC BY 4.0 |
| Edge-Punct-Casing | 7,5 MB | Modelo especifico de puntuacion y casing | 60,18 | 81,06 | No disponible |
| DeBERTa-v3-base (etiquetador usado para generar datos) | Base grande | Transformer encoder | No disponible | No disponible | MIT |

Comparativa limitada a los datos publicados en la model card; no se dispone de resultados de otros modelos comparables.

## Limitaciones y advertencias

- Solo ingles.
- No inserta signos de exclamacion, dos puntos, punto y coma ni guiones.
- Las comas y los signos de interrogacion son los signos mas debiles; puede cerrar una frase demasiado pronto y asignar entonces una mayuscula incorrecta a la palabra siguiente.
- Aumenta los errores cuando el reconocedor confunde palabras o en podcasts.
- Gran parte de las etiquetas de entrenamiento provienen de otro modelo (DeBERTa-v3-base), por lo que puede reproducir sus errores.
- En una revision de 30 transcripciones cuidadas usadas para entrenar, 6 presentaban fallos, como nombres de hablante dejados en el texto.
- Puede alterar el significado de una frase por colocar mal un signo: conviene revisar el texto antes de usos legales, medicos o sensibles.
- La licencia CC BY 4.0 exige atribucion; el modelo base ELECTRA se distribuye bajo Apache 2.0 (texto en `ELECTRA-LICENSE.txt`), y los datos de YouTube-Commons estan marcados como Creative Commons Attribution.

## Enlaces

- Hugging Face: https://huggingface.co/Rx3a/recap-small
- Repositorio del paquete: https://github.com/Rxd3/recap-punct
- Resultados detallados: https://github.com/Rxd3/recap-punct/blob/main/docs/results.md
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Dataset: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- Modelo etiquetador: https://huggingface.co/microsoft/deberta-v3-base
