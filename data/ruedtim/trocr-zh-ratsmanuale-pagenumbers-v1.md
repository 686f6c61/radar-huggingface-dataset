# ruedtim/trocr-zh-ratsmanuale-pagenumbers-v1

## Resumen

trocr-zh-ratsmanuale-pagenumbers-v1 es un modelo especializado de reconocimiento de texto manuscrito (HTR) construido sobre TrOCR base (334 millones de parametros) y ajustado por el Staatsarchiv des Kantons Zürich para leer los numeros de pagina de los Zürcher Ratsmanuale, los libros de actas del consejo de la ciudad de Zúrich entre 1484 y 1798. El modelo no transcribe texto libre: su unica tarea es convertir el recorte de una linea de numero de pagina en su valor numerico en digitos, de modo que «48.» se devuelve como `48`, sin puntuacion.

Forma parte de una familia de ajustes del modelo `dh-unibe/trocr-kurrent-XVI-XVII` (Digital Humanities Center de la Universidad de Berna, licencia MIT), orientada a la digitalizacion de documentos historicos en escritura Kurrent alemana. Mientras los modelos hermanos de la serie se ocupan de la transcripcion de lineas completas, este se limita a las regiones `page-number`, y su salida se emplea para componer las referencias de pagina de los metadatos de sesion del archivo.

Su relevancia es practica y de nicho: resuelve un subproblema concreto de los pipelines de digitalizacion de archivos, donde la numeracion de pagina manuscrita debe extraerse con exactitud para enlazar imagenes y transcripciones. Con 56.959 recortes de entrenamiento y un CER de validacion del 3,17 % en la ultima epoca, supera claramente a Transkribus en la tarea equivalente (96,5 % frente a 83,3 % de exactitud en el conjunto de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR base: encoder de vision + decoder transformer) |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (salida limitada a 8 caracteres de etiqueta en entrenamiento; `max_new_tokens=12` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32 en el ejemplo; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | aleman (`de`), en la variante historica de los Ratsmanuale de Zúrich |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un `VisionEncoderDecoderModel` de la familia TrOCR en su variante base, con 333,9 millones de parametros. El encoder procesa la imagen del recorte de linea y el decoder genera la secuencia de digitos correspondiente al numero de pagina. El ajuste parte de `ruedtim/trocr-zh-ratsmanuale-heads-v1`, que a su vez desciende de `-v2`, `-e6` y del modelo original `dh-unibe/trocr-kurrent-XVI-XVII`.

El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 2e-5, batch de 16 × 2, precision fp32, aumento de datos activado, semilla 42 y longitud de etiqueta 8, sobre 56.959 recortes de lineas de numero de pagina. La etiqueta de cada recorte es el numero que la secuencia de paginacion del volumen asigna a esa cara, con un desplazamiento por imagen confirmado mediante una lectura sobre la misma imagen alejada de saltos en la numeracion. Cada decimo volumen se reserva para validacion, con CER por epoca de 3,45 % y 3,17 %. El autor documenta una peculiaridad tecnica: se empleo una funcion de perdida de entropia cruzada propia porque transformers 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto. El entrenamiento completo de esta ejecucion duro 2,9 horas en una Apple M2 Max (MPS).

## Capacidades

- Reconocimiento de numeros de pagina manuscritos en escritura historica alemana (Kurrent) sobre recortes de linea.
- Salida restringida a digitos, sin puntuacion ni texto adicional.
- Normalizacion de la numeracion: convierte la forma manuscrita con punto final («48.») en el valor entero (`48`).
- Lectura de las regiones `page-number` de los volumenes de los Ratsmanuale de Zúrich (1484-1798).
- Integracion en pipelines de HTR como componente de extraccion de metadatos de sesion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de imagen a texto.
- Capacidad multilingue limitada al aleman historico de estos documentos; no se documentan otros idiomas.

## Casos de uso

- Digitalizacion de archivos historicos: extraer automaticamente el numero de pagina de cada imagen de los Ratsmanuale para enlazar la imagen digital con su referencia en el catalogo, usando el recorte de la region `page-number` como entrada.
- Construccion de metadatos de sesion: alimentar el campo de referencia de pagina de las fichas de sesion del archivo a partir de la salida en digitos del modelo, sin necesidad de postprocesado de puntuacion.
- Control de calidad de la paginacion: comparar la secuencia de numeros detectados con la numeracion esperada del volumen para detectar saltos, paginas faltantes o errores de digitalizacion.
- Sustitucion o complemento de Transkribus en tareas de numeracion: el modelo alcanza un 96,5 % de exactitud en validacion frente al 83,3 % de Transkribus en la misma tarea, lo que lo hace adecuado para lotes masivos donde el coste por pagina importa.
- Investigacion en humanidades digitales: generar indices de paginas citables para corpus de actas municipales de los siglos XV a XVIII, facilitando referencias verificables en publicaciones.
- Procesamiento por lotes en infraestructura modesta: con 334 millones de parametros y pesos fp32, puede ejecutarse en una sola GPU de consumo o incluso en CPU para volumenes pequenos, lo que permite desplegarlo en el propio archivo sin depender de servicios externos.
- Entrenamiento de modelos derivados: servir como punto de partida para otras series documentales con numeracion manuscrita, dado que la receta de entrenamiento y los hiperparametros estan documentados en `metadata.json`.

## Benchmarks y rendimiento

| Split | Lineas | Transkribus | pagenumbers-v1 |
|---|---:|---:|---:|
| test: lineas de numero de pagina de las paginas de test (transcripcion manual) | 320 | no disponible | 93,1 % de exactitud |
| val: volumenes reservados, etiqueta = numeracion del volumen | 3.000 | 83,3 % | 96,5 % de exactitud |

CER de validacion por epoca durante el entrenamiento: 3,45 % (epoca 1) y 3,17 % (epoca 2). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es esperable en un modelo de HTR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 para los pesos (tamano del repo), con overhead adicional del encoder de vision y del proceso de generacion; en la practica cabe en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el modelo se entreno en una Apple M2 Max mediante MPS, lo que confirma su viabilidad en hardware de consumo.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada en Apple Silicon.
- Opciones de despliegue: transformers (`TrOCRProcessor` + `VisionEncoderDecoderModel`), con integracion en pipelines de inferencia por lotes; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo vision-encoder-decoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 2 epocas sobre 56.959 recortes tardo 2,9 horas en una M2 Max, lo que da una idea del orden de magnitud del coste de inferencia por recorte.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CER / exactitud | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| trocr-zh-ratsmanuale-pagenumbers-v1 | 334 M | Numeros de pagina, Ratsmanuale | 96,5 % exactitud (val) | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v5 | 334 M | Lineas completas, todos los periodos | 4,74 % CER (test) | MIT | Hugging Face |
| dh-unibe/trocr-kurrent-XVI-XVII | TrOCR base | Lineas Kurrent siglos XVI-XVII | no disponible | MIT | Hugging Face |
| Transkribus (servicio) | no disponible | Numeros de pagina, misma tarea | 83,3 % exactitud (val) | servicio propietario | Plataforma comercial |

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo lee numeros de pagina de los Ratsmanuale de Zúrich; no transcribe texto libre ni funciona como OCR general.
- Entrenado exclusivamente con recortes de lineas de las regiones `page-number`; fuera de ese encuadre o de esa escritura, el rendimiento no esta garantizado.
- Sesgos conocidos: no documentados por el autor; el corpus se limita a una institucion, una region y un periodo (1484-1798), por lo que puede fallar ante variaciones de mano, tinta o formato no representadas.
- Riesgo de error en la lectura de digitos: aunque la exactitud en validacion es del 96,5 %, un 3,5 % de error implica numeros de pagina incorrectos en produccion; se recomienda validacion cruzada con la secuencia de paginacion del volumen.
- Limitacion de idioma: solo aleman historico; no se ha evaluado en otros idiomas ni en escritura latina moderna.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos derivan de `dh-unibe/trocr-kurrent-XVI-XVII` (MIT, Copyright (c) 2023 Digital Humanities Center, University of Bern), cuyo aviso debe conservarse segun el archivo `NOTICE`.
- En produccion: conviene fijar `num_beams` y `max_new_tokens` de forma explicita y verificar la salida contra una expresion regular de digitos, dado que el modelo esta entrenado con etiquetas de longitud 8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-pagenumbers-v1
- Modelo base: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-heads-v1
- Modelo original de la cadena: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Dataset de entrenamiento: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Contacto del autor: tim.ruediger@zh.ch
