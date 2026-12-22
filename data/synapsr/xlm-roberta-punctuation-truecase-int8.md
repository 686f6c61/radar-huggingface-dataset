# Synapsr/xlm-roberta-punctuation-truecase-int8

## Resumen

`Synapsr/xlm-roberta-punctuation-truecase-int8` es una version cuantizada a int8 del modelo `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un token classifier basado en XLM-RoBERTa que anade mayusculas y signos de puntuacion (comas, puntos, interrogaciones) a texto en minusculas y sin puntuar, tipicamente la salida de un sistema de reconocimiento automatico del habla (ASR). Lo publica el usuario Synapsr y se utiliza en su proyecto Sondine, concretamente en el pipeline de DiCoW.

El modelo no modifica ninguna palabra: solo inserta capitalizacion y marcas de puntuacion sobre la transcripcion existente. Su relevancia practica radica en que permite postprocesar salidas de ASR en 23 idiomas con un modelo ONNX de apenas 0,3 GB, ejecutable en CPU, lo que lo hace adecuado para despliegues locales o de bajo coste.

La cuantizacion se realizo con `quantize_dynamic` de ONNX Runtime (`QuantType.QUInt8`) sobre los operadores `MatMul` y `Gather`, sin otros cambios respecto al modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) para token classification |
| Parametros totales | no disponible (el repo ONNX int8 ocupa 278.908.644 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QUInt8) sobre MatMul y Gather |
| Idiomas soportados | 23 medidos: bg, de, en, es, et, fi, fr, hr, hu, id, it, kk, ky, lt, lv, mk, nl, pl, pt, ro, ru, sr, uk (el modelo fuente conoce 47) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`q8.onnx`), tokenizer SentencePiece (`sp.model`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens derivado de XLM-RoBERTa, pensado para etiquetar cada token con la capitalizacion y la puntuacion correspondientes. La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo fuente `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` y no se reproducen en esta ficha.

La unica transformacion aplicada respecto al modelo fuente es la cuantizacion dinamica a int8 mediante ONNX Runtime (`quantize_dynamic`, `QuantType.QUInt8`, operadores `MatMul` y `Gather`). El archivo `sp.model` del tokenizer se mantiene sin cambios. La reconstruccion es reproducible byte a byte con onnx 1.24.0 y onnxruntime 1.32.0 mediante el script `quantize-readable.py` del repositorio Sondine.

## Capacidades

- Restauracion de mayusculas (truecasing) sobre texto en minusculas.
- Insercion de comas, puntos y signos de interrogacion.
- Segmentacion de frases (cortes donde el texto original no los tiene).
- Procesamiento multilingue en 23 idiomas medidos.
- No altera palabras: mantiene contracciones y posesivos tal como los escribio el ASR.
- No es un modelo generativo: no produce texto nuevo, solo etiquetas por token.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Postprocesado de transcripciones ASR: integrar el modelo al final de un pipeline de reconocimiento de voz (como DiCoW) para convertir la salida en minusculas y sin puntuar en texto legible con mayusculas y signos, sin tocar las palabras reconocidas.
- Generacion de subtitulos: aplicar el modelo a transcripciones de video para anadir puntuacion y mayusculas antes de exportar SRT o VTT, con un coste de ejecucion bajo en CPU.
- Actas de reuniones: en el caso medido por el autor sobre reuniones ICSI en ingles, el modelo inserta cortes de frase y signos sobre la salida del ASR, util para generar resumenes posteriores.
- Sistemas de dictado local: desplegar el modelo ONNX en un equipo de escritorio (por ejemplo, un Mac M2 con 16 GB) para postprocesar dictado sin conexion, con un pico de memoria de 735 MB medido.
- Normalizacion de texto para busqueda o indexacion: aplicar puntuacion y capitalizacion a documentos o consultas en minusculas antes de almacenarlos, mejorando la legibilidad sin modificar el contenido lexico.
- Pipelines multilingues de transcripcion: usar el mismo modelo para 23 idiomas (por ejemplo, es, fr, de, pl, ru, uk) en lugar de mantener un modelo por idioma, simplificando el despliegue.

## Benchmarks y rendimiento

El autor publica F1 de mayusculas, comas y puntos sobre FLEURS (test, primeras 80 frases distintas por idioma, en minusculas y sin marcas), y el numero de cortes de frase por cada 1.000 palabras ("Cut"). Resultados seleccionados:

| Idioma | Capital | Coma | Punto | Cut |
|---|---|---|---|---|
| bg | 89.7 | 85.0 | 85.4 | 9.5 |
| de | 97.9 | 89.5 | 96.7 | 3.5 |
| en | 86.0 | 75.0 | 86.2 | 11.5 |
| es | 82.7 | 79.4 | 79.6 | 16.8 |
| et | 91.0 | 91.4 | 92.1 | 4.6 |
| fi | 90.7 | 87.7 | 91.9 | 7.7 |
| fr | 82.8 | 77.3 | 79.2 | 16.6 |
| hu | 83.4 | 82.7 | 84.2 | 7.0 |
| it | 84.5 | 77.3 | 83.8 | 12.4 |
| lv | 89.9 | 93.2 | 90.6 | 3.5 |
| nl | 88.2 | 76.1 | 87.6 | 8.5 |
| pl | 86.6 | 89.5 | 89.4 | 7.6 |
| pt | 83.0 | 76.8 | 85.3 | 11.0 |
| ro | 85.9 | 71.6 | 82.8 | 13.3 |
| ru | 88.4 | 89.6 | 88.5 | 6.9 |
| uk | 84.5 | 85.1 | 87.3 | 9.3 |

En conversacion real (reuniones ICSI en ingles, salida de DiCoW, tres reuniones, minutos 3 a 15): capital 76.5, coma 41.9, punto 56.3, interrogacion 39.7, 50.6 cortes por 1.000 palabras.

Rendimiento medido: en un Mac M2 (16 GB, 4 hilos), ocho reuniones de 2,63 h en total tardaron 18,9 s, la mas larga 3,3 s, con pico de 735 MB; en un servidor i7-14700KF (2 hilos), entre 4 y 15 s por reunion de 12 a 20 min, con pico de 509 MB.

## Requisitos de hardware

- VRAM/RAM: el archivo int8 ocupa unos 279 MB; pico de memoria medido de 509 a 735 MB en CPU.
- GPU recomendada: no disponible; el modelo esta pensado para ejecucion en CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo, aunque el autor no reporta uso de GPU.
- Despliegue: ONNX Runtime (version probada 1.32.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 4 a 15 s por reunion de 12 a 20 min en i7-14700KF con 2 hilos; 18,9 s para 2,63 h de audio en Mac M2 con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Synapsr/xlm-roberta-punctuation-truecase-int8 | no disponible (ONNX int8 de 279 MB) | no disponible | 23 medidos | Apache 2.0 | ONNX int8 |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | no disponible | no disponible | 47 segun el autor | Apache 2.0 | ONNX sin cuantizar |
| Otros modelos de puntuacion multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo fuente, ya que la informacion proporcionada no incluye otros modelos de puntuacion con datos verificables.

## Limitaciones y advertencias

- FLEURS es habla leida; en conversacion real las metricas bajan notablemente (en ingles: coma 41.9, punto 56.3, interrogacion 39.7).
- La calidad en conversacion en frances no esta medida porque el corpus SUMM-RE no tiene mayusculas ni puntuacion en la referencia.
- Las interrogaciones solo se midieron en ingles.
- No modifica palabras: contracciones y posesivos separados por el ASR permanecen separados.
- El mismo archivo marca de forma distinta el 4,8 % de las palabras en x86 frente a ARM (37.012 palabras de reuniones en frances e ingles); ninguno de los dos es mas cercano al modelo fuente antes de int8 y ambos puntuan igual en FLEURS.
- Idiomas descartados tras medir: afrikaans, somali y swahili (F1 de coma por debajo de 65); turco (mayusculas de « ı » y « i » incorrectas), islandes (pocas frases), griego (signo de interrogacion « ; ») y lenguas con otros alfabetos o marcas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- No es un modelo generativo: no corrige errores de reconocimiento ni reescribe texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/xlm-roberta-punctuation-truecase-int8
- Modelo fuente: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio Sondine: https://github.com/Synapsr/sondine
