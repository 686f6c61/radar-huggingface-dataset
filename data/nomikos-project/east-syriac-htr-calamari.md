# nomikos-project/east-syriac-htr-calamari

## Resumen

East Syriac HTR (BibOCR) v2 es un checkpoint de reconocimiento de texto manuscrito (HTR) para líneas de manuscritos en **siríaco oriental** (Madnhaya), publicado por nomikos-project. El modelo toma recortes ya segmentados de líneas manuscritas y los transcribe a texto Unicode siríaco mediante un pipeline image-to-text con decodificación CTC.

La arquitectura es una red convolucional-recurrente compacta: un encoder ResNet slim (convolución 3x3 de tallo más 3 bloques básicos con anchuras 40/60/80 y adaptador 1x1 a 60) seguido de 2 LSTM bidireccionales de 200 unidades con dropout 0.3, con altura de línea fija de 48 píxeles y un conjunto de caracteres CTC de 41 clases. El modelo tiene solo 2,68 millones de parámetros, lo que lo hace extremadamente ligero y desplegable en CPU.

Es relevante porque el siríaco oriental manuscrito está escasamente cubierto por los sistemas OCR convencionales: según la propia model card, Tesseract 5 con `syr` alcanza un CER de 0,61 en modo zero-shot y los modelos anteriores entrenados con objetivos en orden lógico llegaban a 0,37, mientras que este checkpoint reporta un CER de 0,11. Su publicación el 29 de diciembre de 2026 lo convierte en una versión recién estrenada, pensada para flujos de HTR con revisión humana experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet encoder slim (conv 3x3 de tallo + 3 bloques basicos, anchuras 40/60/80, adaptador 1x1 a 60) + 2 LSTM bidireccionales de 200 unidades (dropout 0.3); CTC |
| Parametros totales | 2,68 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada es imagen de linea, altura 48 px, anchura dinamica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | siríaco oriental (Madnhaya), codigo `syr` |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (PyTorch, bibocr-pytorch-v1) y `best.onnx` (opset 17, anchura dinamica, float32) |

Datos adicionales: altura de linea 48 px, tamano del charset CTC 41, normalizacion centrada por columnas obligatoria, orden de texto de salida en *display* (izquierda a derecha tal como aparece en la imagen). El repositorio ocupa 0,0 GB y no tiene descargas ni likes registrados.

## Arquitectura y entrenamiento

El modelo sigue el esquema BMHCR/CRNN clasico para HTR: encoder convolutional ResNet ligero que reduce la imagen de linea normalizada a una secuencia de vectores, seguido de dos capas LSTM bidireccionales de 200 unidades que modelan el contexto secuencial, y una cabeza lineal CTC de 41 clases. La entrada debe normalizarse con un proceso de correccion de curvatura basado en el centro de tinta por columna (*center normalization*), que es el cargador por defecto del repositorio de entrenamiento.

El entrenamiento fue en una sola etapa, desde cero, exclusivamente sobre el split de ajuste fino de siríaco oriental. Datos: lineas completamente vocalizadas de Vat. Borg. sir. 81 (capitulo 4), con caracteres pequenos (unos 11 px en las imagenes originales) donde los puntos diacriticos y vocales son significativos. Split: 550 lineas de train, 48 de validacion y 49 de test, con unas 51 caracteres por linea. Hiperparametros: batch 16, semilla 1, learning rate 1e-4 con 9 % de warmup, weight decay 0,01, hasta 100 epocas con early stopping (paciencia 20) sobre CER de validacion, EMA 0,99. Aumento de datos: cinco copias por linea (dos faciles de tres operaciones, dos moderadas de dos y una dura de una) mas el original. Mejor CER de validacion: 0,0896 en la epoca 73. Entrenado el 29 de diciembre de 2026 en una RTX A6000. Existe una variante de dos etapas que parte del checkpoint de preentrenamiento de siríaco occidental y sera la que sustituya a este archivo si obtiene mejor puntuacion.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre recortes de linea de manuscritos en siríaco oriental (Madnhaya).
- Transcripcion a Unicode siríaco mediante decodificacion CTC voraz.
- Emision en orden de visualizacion (display), con conversion necesaria a orden logico por parte del consumidor.
- Exportacion ONNX con anchura dinamica (`image: (1, time, 48, 1)`, float32, tinta clara sobre fondo cero) y metadatos `charset`, `line_height`, `blank_index` y `text_order`.
- Soporte de lineas densamente vocalizadas, aunque con mayor tasa de error en los puntos diacriticos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Digitalizacion asistida de manuscritos siriacos orientales: transcripcion de lineas ya segmentadas de Vat. Borg. sir. 81 y fondos con manos similares, con un CER de 0,11 que reduce sustancialmente el trabajo de tecleo frente a Tesseract (CER 0,61 zero-shot).
- HTR con experto en el bucle (expert-in-the-loop): el modelo propone una transcripcion y un filologo la corrige; el bajo coste computacional (2,68 M de parametros) permite procesar lotes grandes en CPU en paralelo.
- Integracion en pipelines de edicion critica digital: combinado con un paso de conversion display a logico (`bidi.algorithm.get_display` o `to_logical_order`) y con correccion manual de puntos diacriticos, donde segun el autor se concentran los errores.
- Despliegue embebido o en servidor modesto: al ejecutarse en ONNX con anchura dinamica y solo 2,68 M de parametros, puede servirse en una CPU sin GPU para un servicio de transcripcion por lotes.
- Generacion de datos anotados para entrenar modelos mayores: las transcripciones de este checkpoint sobre fondos adicionales sirven como etiquetas iniciales para ampliar el conjunto de 550 lineas actual.
- Investigacion en HTR de escrituras semiticas: la comparativa de CER frente a modelos entrenados en orden logico (0,37) y Tesseract (0,61) convierte este checkpoint en una linea base metodologica para evaluar la normalizacion centrada y los objetivos en orden display.
- Procesado de material vocalizado: al estar entrenado sobre lineas densamente vocalizadas, es adecuado para manuscritos liturgicos y biblicos con diacriticos, siempre que se acepte la mayor tasa de error en esos puntos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos no verificados). Evaluados con el evaluador del repositorio de entrenamiento sobre el split de test reservado (49 lineas, 2.528 caracteres), comparando texto en orden logico.

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Test CER (v2) | 0,1100 | Test (49 lineas) | No |
| Test WER (v2) | 0,3528 | Test (49 lineas) | No |
| Test exact match (v2) | 0,2449 | Test (49 lineas) | No |

Referencias aportadas por el autor en la model card:

| Modelo | CER en el mismo split | Comentario |
|---|---|---|
| Este checkpoint (v2) | 0,1100 | Orden display, normalizacion centrada |
| Modelos anteriores en orden logico | 0,37 | Segun la model card |
| Tesseract 5 `syr` | 0,61 | Zero-shot |

Metricas adicionales citadas en la model card: mejor CER de validacion 0,0896 (epoca 73) y CER 0,1104 en CPU con el ONNX y decodificacion voraz tras conversion a orden logico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,68 M de parametros el peso en float32 ronda los 10,7 MB, de modo que cabe en practicamente cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponibles como requisito; el autor indica que el entrenamiento se hizo en una RTX A6000, pero la inferencia del ONNX se verifico en CPU (CER 0,1104 por linea).
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en GPU integradas; tambien en CPU sin problemas.
- Opciones de despliegue: ONNX Runtime (archivo `best.onnx`, opset 17), PyTorch con el repositorio `kkkamur07/nomikos` (rama `main`, commit `cd6b0082` o posterior) mediante `python -m src.evaluate.bibocr data=finetuning/east_syriac evaluation.checkpoint=best.pt`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card menciona solo ejecucion en CPU a razon de una linea por llamada.

## Comparativa con modelos similares

| Modelo | Script | Parametros | Contexto | CER en el split | Licencia | Formato |
|---|---|---|---|---|---|---|
| east-syriac-htr-calamari v2 (este) | Siríaco oriental (Madnhaya) | 2,68 M | no aplica (linea, altura 48 px) | 0,1100 | no disponible | `.pt` + `.onnx` |
| syriac-htr-calamari (nomikos-project) | Siríaco occidental / combinado v1 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos anteriores del mismo autor | Siríaco (objetivos en orden logico) | no disponible | no aplica | 0,37 | no disponible | no disponible |
| Tesseract 5 (`syr`) | Siríaco | no es neuronal | no aplica | 0,61 (zero-shot) | Apache-2.0 (Tesseract) | no disponible |

La comparativa de parametros y licencia de los modelos de la familia nomikos-project no se detalla en la informacion disponible; solo consta que el repositorio hermano `syriac-htr-calamari` cubre el siríaco occidental.

## Limitaciones y advertencias

- Orden de salida invertido respecto al siríaco: el checkpoint emite caracteres en orden de visualizacion (izquierda a derecha). Sin aplicar la conversion a orden logico (por ejemplo `bidi.algorithm.get_display` o `to_logical_order`), el texto sale invertido y el CER sube a aproximadamente el 80 %.
- Normalizacion obligatoria: la entrada debe pasar por normalizacion centrada (correccion de curvatura por centro de tinta por columna). Sin ella, el rendimiento degradara.
- Conjunto de entrenamiento muy pequeno (550 lineas de train, 49 de test): el propio autor indica que la puntuacion es solo indicativa y no debe tomarse como estimacion robusta de generalizacion.
- Generalizacion limitada a manos similares a Vat. Borg. sir. 81 (capitulo 4); no se han documentado resultados en otros manuscritos.
- Fuera de alcance: segmentacion y layout a nivel de pagina, otras escrituras, serto o estrangela, y folios sin segmentar en lineas.
- Errores concentrados en los puntos diacriticos y vocales, que son semanticamente importantes en siríaco; un WER de 0,3528 y un exact match de 0,2449 confirman que la salida requiere revision.
- Licencia no disponible: no puede asumirse uso comercial sin aclaracion del autor.
- Vocabulario CTC limitado a 41 clases; caracteres fuera de ese conjunto no se reconocen.
- Tamano del repositorio de 0,0 GB, sin descargas ni likes: no hay evidencia de uso en produccion ni de soporte continuo.
- El checkpoint sera sustituido por una variante de dos etapas (preentrenada en siríaco occidental) si esta obtiene mejor resultado; conviene fijar la revision `v2` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomikos-project/east-syriac-htr-calamari
- Rama v2: https://huggingface.co/nomikos-project/east-syriac-htr-calamari/tree/v2
- Repositorio hermano (siríaco occidental / combinado v1): https://huggingface.co/nomikos-project/syriac-htr-calamari
- Organizacion en Hugging Face: https://huggingface.co/nomikos-project
- Repositorio de entrenamiento: https://github.com/kkkamur07/nomikos (rama `main`, commit `cd6b0082` o posterior)
