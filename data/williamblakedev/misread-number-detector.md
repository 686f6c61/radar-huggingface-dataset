# williamblakedev/misread-number-detector

## Resumen

Misread number detector es un modelo pequeno de deteccion de errores en lecturas OCR, publicado por William Blake (williamblakedev), ingeniero de software en Auckland. Su proposito es concreto: dado un numero que un motor OCR ha transcrito con apariencia de valor valido (por ejemplo, `3.2` leido como `32`), el modelo analiza el mismo recorte de imagen y devuelve una puntuacion de sospecha entre 0 y 1, de modo que una persona pueda priorizar que cifras revisar.

Es relevante porque ataca un modo de fallo silencioso del OCR: lecturas incorrectas con confianza alta del propio motor. En el dominio clinico, un error de este tipo en una cifra puede tener consecuencias graves, y las heuristicas basadas en la confianza de Tesseract capturan solo una parte de los errores. El modelo, de 327.278 parametros y formato ONNX, combina una red convolucional con GRU bidireccional evaluada con CTC y una regresion logistica final que integra la confianza del OCR.

Se trata de una demo de investigacion entrenada y evaluada exclusivamente con paginas sinteticas y dano de escaneo simulado; el propio autor advierte que no se ha probado con escaneos reales y que no es un dispositivo medico. El repositorio ocupa 0.0 GB y figura sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de 4 capas + GRU bidireccional con salida CTC (327.278 parametros), seguida de una regresion logistica que fusiona la verosimilitud CTC con la confianza del OCR |
| Parametros totales | 327.278 (red neuronal); la regresion logistica no se cuantifica en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera sobre recortes de imagen de una unica lectura, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un reconocedor ligero de texto sobre imagen: cuatro capas convolucionales seguidas de una GRU bidireccional, entrenada con CTC para estimar la probabilidad del texto exacto que devolvio el OCR sobre un recorte. Si el recorte muestra `3.2`, la secuencia `32` obtiene una verosimilitud baja. Esa verosimilitud se combina con la confianza del OCR mediante una regresion logistica que produce la puntuacion final de 0 a 1. El modelo nunca ve el texto del OCR, el nombre de la prueba ni rangos de referencia, de modo que un valor real pero inusual no se marca por ser inusual.

El entrenamiento se realizo sobre 3.500 paginas sinteticas generadas con 15 fuentes de Google Fonts (Arimo, Carlito, Cousine, Tinos, Lato, PT Sans, PT Serif, Courier Prime, IBM Plex Mono, Fira Sans, Crimson Text, Cutive Mono, Space Mono, Poppins y VT323), con dano de escaneo simulado, a 200 ppp y leidas con Tesseract 5.4.0. Se ejecuto en CPU en 36 minutos. El checkpoint, la regresion logistica y los umbrales se seleccionaron sobre 500 paginas de validacion. El dataset asociado es `williamblakedev/misread-clinical-numbers`.

## Capacidades

- Deteccion de lecturas OCR erroneas en cifras que ya parecen numeros validos, con puntuacion continua de sospecha de 0 a 1.
- Dos modos de decision: estandar (marca lecturas con puntuacion >= 0.5) y sensible (marca >= 0.00156, umbral fijado en validacion para marcar alrededor del 5% de las lecturas).
- Manejo de lecturas compuestas por digitos, `.`, `/` y `-`.
- Integracion con la confianza del motor OCR como caracteristica de la regresion logistica.
- Funcionamiento sobre recortes de imagen derivados de la caja OCR mas un margen.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes, y no tiene capacidades multilingues mas alla del ingles.
- No verifica numeros que el OCR omitio o convirtio en algo que no es un numero.

## Casos de uso

- Revision de resultados de laboratorio en PDF escaneados: el modelo permite ordenar las lecturas por sospecha y revisar primero las cifras con mayor puntuacion, en lugar de confiar solo en la confianza de Tesseract, que en el conjunto no visto capturo un 51.9% de los errores con el mismo numero de comprobaciones frente al 76.0% del modelo en modo estandar.
- Deteccion de puntos decimales perdidos en informes clinicos: en el conjunto no visto el modelo recupero 193 de 447 puntos decimales perdidos en modo estandar y 298 de 447 en modo sensible, un fallo especialmente peligroso en dosis y unidades.
- Control de calidad en pipelines de digitalizacion documental: el score puede insertarse como paso previo a la validacion humana en un flujo de extraccion de cifras de facturas, historiales o formularios escaneados.
- Priorizacion en colas de revision humana: con el umbral sensible, marcar el 5.2% de las lecturas del conjunto de entrenamiento permitio capturar el 99.8% de los errores, reduciendo el coste de revision manual.
- Auditoria de extraccion de datos en entornos sanitarios: el modelo permite generar una lista de cifras sospechosas antes de volcar resultados a un sistema de informacion, como capa adicional independiente del motor OCR.
- Validacion de OCR en documentos historicos o de baja calidad: el modelo sigue superando a las heuristicas de Tesseract en un conjunto con fuentes no vistas y dano de fax y fotocopia (AUROC 0.920 frente a 0.805 y 0.820), aunque con mayor tasa de falsos positivos.
- Pruebas de regresion de motores OCR: comparar distintos motores o configuraciones usando la puntuacion del detector como metrica complementaria a la confianza reportada por cada motor.

## Benchmarks y rendimiento

Evaluacion sobre dos conjuntos generados y verificados con checksum antes del entrenamiento, y puntuados una sola vez. El primer conjunto comparte el tipo de escaneo del entrenamiento; el segundo introduce fuentes no vistas y dano de fax y fotocopia.

| Metrica | Mismo tipo de escaneo que entrenamiento | Fuentes no vistas, fax y fotocopia |
|---|---|---|
| Lecturas (errores) | 19.836 (917) | 9.149 (1.854) |
| AUROC, este modelo | 0.9999 | 0.920 |
| AUROC, confianza de Tesseract | 0.869 | 0.805 |
| AUROC, ejecutar Tesseract dos veces | 0.925 | 0.820 |
| Average precision, este modelo | 0.999 | 0.826 |
| Average precision, confianza de Tesseract | 0.229 | 0.492 |
| Average precision, ejecutar Tesseract dos veces | 0.442 | 0.538 |

| Metrica | Mismo tipo: estandar | Mismo tipo: sensible | No visto: estandar | No visto: sensible |
|---|---|---|---|---|
| Lecturas marcadas | 4.6% | 5.2% | 20.5% | 35.7% |
| Errores capturados | 97.9% | 99.8% | 76.0% | 89.0% |
| Marcas correctas | 99.2% | 88.4% | 75.1% | 50.6% |
| Errores capturados revisando el mismo numero de lecturas con la confianza de Tesseract | 29.6% | 33.9% | 51.9% | 75.5% |
| Puntos decimales perdidos capturados | 347 de 352 | 352 de 352 | 193 de 447 | 298 de 447 |

El autor senala una correccion posterior a la apertura de los tests: la comparacion con "ejecutar Tesseract dos veces" utilizo primero un recorte amplio del modelo que hacia leer marcas vecinas como digitos; el margen se selecciono despues en validacion, lo que fortalecio esa comparacion sin cambiar el modelo ni sus resultados.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento completo sobre 3.500 paginas se ejecuto en CPU en 36 minutos; la arquitectura de 327.278 parametros con 4 capas convolucionales y una GRU bidireccional es apta para CPU en produccion con baja latencia por recorte.
- VRAM estimada: no disponible como cifra concreta; por el tamano del modelo y el formato ONNX es inferior a 1 GB en practicamente cualquier configuracion.
- GPU recomendadas: no se documentan requisitos; cualquier GPU consumer es suficiente y no es necesaria una GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, en cualquiera (por ejemplo, RTX 4090 o modelos inferiores), y tambien en CPU.
- Opciones de despliegue: el autor distribuye un script `detect.py` sobre ONNX Runtime con el comando `python detect.py crop.png 32 --confidence 0.93`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento de 36 minutos en CPU sobre 3.500 paginas da una referencia indirecta del coste por pagina.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion proporcionada. La comparativa mas cercana que el autor reporta es frente a heuristicas del propio motor OCR:

| Enfoque | AUROC (mismo tipo) | AUROC (no visto) | Ventaja |
|---|---|---|---|
| Este modelo | 0.9999 | 0.920 | — |
| Confianza de Tesseract | 0.869 | 0.805 | 0.057 en no visto |
| Ejecutar Tesseract dos veces (margen validado) | 0.925 | 0.820 | 0.100 en no visto |

## Limitaciones y advertencias

- Demo de investigacion: entrenado y probado solo con paginas sinteticas y dano de escaneo simulado; no se ha probado con escaneos reales.
- No es un dispositivo medico: el autor prohibe explicitamente su uso para decisiones clinicas.
- La puntuacion no es una probabilidad calibrada en escaneos no familiares: en ese conjunto, el 3.5% de las lecturas con las puntuaciones mas bajas seguian siendo erroneas.
- En el conjunto no visto, en modo estandar, falla mas de la mitad de los puntos decimales perdidos (solo 193 de 447 capturados); una fotocopia intensa puede borrar el punto sin dejar rastro visible.
- Solo verifica lecturas que el OCR ha reconocido como numero; no detecta cifras omitidas ni convertidas en texto no numerico.
- En el conjunto no visto, la lectura del propio modelo fue correcta el 79.7% de las veces, igual que Tesseract: no sustituye al OCR, lo audita.
- Sesgo de dominio: entrenado con 15 fuentes concretas de Google Fonts, ingles, 200 ppp y Tesseract 5.4.0; el comportamiento fuera de esas condiciones degrada de forma medida (AUROC 0.920 en el conjunto desplazado).
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- El proceso de reconstruccion no se ha probado en una maquina limpia, segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamblakedev/misread-number-detector
- Dataset: https://huggingface.co/datasets/williamblakedev/misread-clinical-numbers
- Demo en Space: https://huggingface.co/spaces/williamblakedev/spot-the-misread
- Tesseract OCR: https://github.com/tesseract-ocr/tesseract
- Google Fonts: https://github.com/google/fonts
- Autor: https://williamblake.dev
