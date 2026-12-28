# SakinaSaif/Arabic-Smart-Summarizer

## Resumen

Arabic Smart Summarizer es un modelo de generacion de texto secuencia a secuencia especializado en el resumen automatico de noticias en arabe. Lo desarrolla SakinaSaif como proyecto academico de procesamiento de lenguaje natural y consiste en un ajuste fino (fine-tuning) del modelo AraT5v2-base-1024 de UBC-NLP. La arquitectura es un transformer encoder-decoder de tipo T5 con 367.508.736 parametros totales.

El modelo resuelve la tarea concreta de condensar articulos de noticias en arabe en resumenes breves que recogen sus ideas principales. Para ello se ha entrenado sobre la parte arabe del corpus XL-Sum, una coleccion multilingue de articulos periodisticos con resumenes de referencia. El resultado es un instrumento util para quien necesita resumir contenido en arabe sin depender de servicios propietarios, aunque con las limitaciones propias de un ajuste sobre un subconjunto reducido de los datos disponibles.

Su relevancia actual radica en que el arabe esta menos representado que el ingles o el castellano en las herramientas de PLN, y este modelo ofrece un punto de partida abierto bajo el ecosistema de Transformers que se puede ejecutar en hardware modesto. Aun asi, el modelo se ha entrenado durante una sola epoca sobre 10.000 articulos, por lo que conviene tratarlo como una base experimental mas que como un sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 367.508.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada; 128 tokens de salida en entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo 1,5 GB, pipeline declarado `summarization`, tarea declarada `text2text-generation`, creado el 19 de diciembre de 2026, 131 descargas y 1 like.

## Arquitectura y entrenamiento

El modelo parte de UBC-NLP/AraT5v2-base-1024, un transformer de arquitectura T5 con encoder y decoder separados: el encoder procesa el texto de entrada y el decoder genera el resumen token a token. Esa configuracion es la habitual para la tarea de generacion abstractiva, en la que la salida no se copia de la entrada sino que se reescribe.

El ajuste fino se realizo sobre la parte arabe de XL-Sum, un corpus de articulos de noticias con resumenes de referencia. El autor aplico una limpieza previa de los datos: eliminacion de valores nulos y textos vacios, deduplicacion de pares articulo y resumen, normalizacion Unicode NFC, supresion de espacios y caracteres invisibles, y descarte de articulos con menos de 30 palabras, resumenes con menos de 5 palabras y resumenes de longitud igual o mayor que el articulo. Se conservaron 37.360 de los 37.519 articulos de entrenamiento originales (99,58 %), con 4.689 de validacion y 4.689 de test. El analisis de longitudes sobre una muestra de 1.000 articulos arrojo una mediana de 402,5 tokens y una media de 567 tokens en los articulos, frente a 31 y 33,43 tokens en los resumenes, lo que motivo fijar los limites de 1024 tokens de entrada y 128 de salida.

El entrenamiento final se ejecuto en Google Colab con una NVIDIA Tesla T4, con 10.000 muestras de entrenamiento y 500 de validacion, 1 epoca, learning rate 5e-5, batch size 1 con 8 pasos de acumulacion de gradientes, optimizador Adafactor, weight decay 0,01, warmup ratio 0,1 y semilla 42. Se completaron 1.250 pasos en 65,32 minutos, guardando checkpoints cada 250 pasos. Las perdidas registradas fueron: paso 250 con 3.7550 de train y 2.5859 de validacion; paso 500 con 3.4906 y 2.5464; paso 750 con 3.3769 y 2.5193; paso 1000 con 3.3456 y 2.4876; paso 1250 con 3.2472 y 2.4844. El mejor checkpoint segun la perdida de validacion fue el del paso 1250. No se documenta uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de resumenes abstractivos de articulos de noticias en arabe.
- Generacion de texto condicionada texto a texto (pipeline `text2text-generation`).
- Ajuste especifico a textos periodisticos en arabe moderno estandar.
- Compatibilidad con la libreria Transformers y con text-generation-inference y endpoints compatibles.
- Capacidad de partir de un modelo base con vocabulario y tokenizador de AraT5v2, pensado para el arabe.
- No se documentan capacidades de razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta un modo de razonamiento explicito (thinking) ni etiquetas think.

## Casos de uso

- Resumen de boletines y noticias para portales editoriales: el modelo condensa articulos de hasta 1024 tokens en resumenes de hasta 128 tokens, suficiente para entradillas y titulares de seccion.
- Agregadores de contenido en arabe: permite procesar lotes de articulos periodisticos y mostrarlos abreviados en un lector de feeds o una aplicacion de noticias.
- Monitorizacion de medios: en tareas de seguimiento de prensa arabe, el modelo puede generar resumenes rapidos de los articulos recopilados para que un analista lea primero las sinopsis y luego acuda a los textos completos.
- Sistemas de alerta y briefing semanal: con articulos cortos o recortados a 1024 tokens, el modelo puede producir resumenes breves para digestion rapida en informes automatizados.
- Prototipos academicos y de investigacion en PLN arabe: ofrece un punto de partida abierto y ligero para comparar tecnicas de fine-tuning, limpieza de datos o evaluacion con ROUGE y BERTScore.
- Demo interactiva y pruebas de concepto: el autor publica un Space en Hugging Face y soporta el pipeline de Transformers, de modo que se puede desplegar en un Space o en un endpoint para validar resultados con textos reales.
- Preprocesado para pipelines de los que se extraen resumenes: si llegan articulos arabes extensos, se pueden dividir en chunks y resumir cada uno para construir un resumen por secciones antes de un tratamiento posterior.

## Benchmarks y rendimiento

La model card incluye una comparacion entre el modelo antes y despues del ajuste sobre una muestra de 20 articulos de validacion, con las mismas configuraciones de generacion, evaluada con ROUGE y BERTScore. El contenido disponible en la informacion proporcionada se corta en la tabla correspondiente y no muestra los valores numericos completos, por lo que los resultados de ROUGE y BERTScore no estan disponibles de forma legible.

No se han publicado en la informacion disponible resultados comparables de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; con 367.508.736 parametros, una inferencia en FP16 ronda aproximadamente 0,75 GB de pesos, y en FP32 aproximadamente 1,5 GB, a lo que hay que sumar la memoria del KV cache y activaciones.
- Entrenamiento documentado en una NVIDIA Tesla T4 dentro de Google Colab, con batch size 1 y acumulacion de 8 pasos, lo que indica que el ajuste cabe en GPUs consumer y de gama de servidor economicas.
- GPU recomendadas: la unica confirmada por el autor es la Tesla T4; el modelo cabe holgadamente en GPUs consumer con 4 GB o mas de VRAM en punto flotante de 16 bits, como las RTX de gama media y alta, dado el reducido tamano de pesos.
- Cabe en GPU consumer: si, previsiblemente, con la salvedad de que no se han publicado mediciones de latencia o throughput.
- Opciones de despliegue: libreria Transformers (PyTorch), text-generation-inference y endpoints compatibles declarados en el Hub; no se confirma compatibilidad con llama.cpp, Ollama ni TGI mas alla del etiquetado de `text-generation-inference`.
- Latencia y throughput: no disponibles; el tiempo documentado es de 65,32 minutos para 1.250 pasos de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SakinaSaif/Arabic-Smart-Summarizer | 367.508.736 | 1024 entrada / 128 salida | arabe | no disponible | Ajuste sobre XL-Sum, entrenado en T4 |
| UBC-NLP/AraT5v2-base-1024 | no disponible en la informacion proporcionada | no disponible | arabe | no disponible | Modelo base del autor, encoder-decoder T5 |
| No disponible | no disponible | no disponible | no disponible | no disponible | No se identifican otras alternativas en la informacion proporcionada |

El dato mas relevante es la comparacion con su propio modelo base, AraT5v2-base-1024, del que hereda arquitectura y tokenizador; la model card describe que el ajuste reduce las palabras repetidas y los resumenes incompletos observados antes del fine-tuning, aunque la tabla con los valores de ROUGE no se muestra completa en la informacion disponible.

## Limitaciones y advertencias

- El modelo se ha entrenado durante una sola epoca sobre 10.000 de los 37.360 articulos limpios disponibles, de modo que no ha visto la mayor parte del corpus y aun queda margen de mejora.
- La ventana de entrada es de 1024 tokens: los articulos mas largos que ese limite deberan recortarse o dividirse en fragmentos, con el riesgo de perder informacion.
- La ventana de salida es de 128 tokens, por lo que los resumenes generados son muy breves.
- El dominio es periodistico (XL-Sum); en otros registros, como texto literario, tecnico o coloquial, el rendimiento no esta garantizado.
- Solo esta soportado el arabe; no hay capacitacion multilingue ni cambios de idioma.
- Riesgo de alucinacion y de resumenes incompletos: el propio autor documenta que el modelo base sin ajuste ya producia palabras repetidas y resumenes truncados, y el ajuste no elimina completamente ese riesgo.
- La licencia no esta declarada en el Hub, por lo que no se puede confirmar su uso comercial sin contactar con el autor.
- Al ser un proyecto academico, no se documentan sesgos, evaluaciones adversarias ni pruebas en produccion.
- La tabla de resultados de ROUGE y BERTScore aparece truncada en la informacion disponible, de modo que la mejora frente al modelo base no se puede verificar con cifras concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Smart-Summarizer
- Modelo base AraT5v2-base-1024: https://huggingface.co/UBC-NLP/AraT5v2-base-1024
- Space de demostracion: https://huggingface.co/spaces/SakinaSaif/Arabic-Smart-Summarizer
- Notebook de Colab: https://huggingface.co/SakinaSaif/Arabic-Smart-Summarizer/blob/main/Arabic_Smart_Summarizer.ipynb
- Conjunto de datos limpiado: https://huggingface.co/datasets/SakinaSaif/Arabic-Summarization-Cleaned
- Conjunto de datos original XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
