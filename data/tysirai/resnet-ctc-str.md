# tysirai/ResNet-CTC-STR

## Resumen

ResNet-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI en formato alojado dentro de su ecosistema. Convierte una imagen que contiene texto en la cadena de caracteres correspondiente. No es un modelo de lenguaje generativo, sino un modelo discriminativo de vision por computador: una red convolucional ResNet combinada con una cabeza de clasificacion CTC (Connectionist Temporal Classification) que emite secuencias de caracteres sin necesidad de segmentacion previa.

El modelo es una conversion de los pesos originales del repositorio Deep Text Recognition Benchmark de Clova AI (Baek et al., ICCV 2019), entrenado sobre los datasets sinteticos MJSynth y SynthText. Cuenta con 44.307.653 parametros (aproximadamente 44,3 millones) y el repositorio ocupa 0,2 GB. Su interes practico es que empaqueta una arquitectura clasica y bien validada de STR en un formato cargable mediante la libreria `tysirai`, con verificacion de fidelidad numerica frente a la implementacion de referencia.

La relevancia es acotada: no compite con modelos multimodales grandes, sino que cubre una tarea especifica (lectura de texto en imagenes naturales) con licencia Apache-2.0 tanto en codigo como en pesos, lo que facilita su uso comercial. El modelo es reciente en el hub (creado en diciembre de 2026) y tiene un uso muy bajo (19 descargas, 0 likes), por lo que debe tratarse como una conversion de referencia mas que como un modelo ampliamente probado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet con cabeza CTC (reconocimiento de secuencias) |
| Parametros totales | 44.307.653 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa una imagen por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, que contienen principalmente texto en ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Tarea | str/recognition (reconocimiento de texto en escena) |
| Entrada | imagen normalizada a [-1, 1] |
| Salida | `text:labels` (Text(B) [text]) |
| Tamano del repositorio | 0,2 GB |
| Libreria | tysirai |
| Fidelidad | atol 0, rtol 0 frente a la implementacion DTR de referencia |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno del Deep Text Recognition Benchmark: un extractor de caracteristicas convolucional de tipo ResNet que produce un mapa de caracteristicas secuencial, seguido de una capa de prediccion por posicion y una decodificacion CTC que alinea la secuencia de salida con los caracteres sin requerir etiquetas a nivel de caracter. Este esquema permite reconocer cadenas de longitud variable a partir de una unica imagen sin segmentacion explicita.

El entrenamiento se realizo sobre MJSynth (texto sintetico renderizado sobre fondos variados) y SynthText (texto sintetico insertado en escenas naturales). No se documentan el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado o refinamiento con datos reales. Tampoco se documenta el uso de RLHF/DPO (no aplica a esta tarea). La innovacion tecnica relevante es la conversion fiel de los pesos originales al formato TysirAI, con verificacion de que las salidas coinciden exactamente (atol 0, rtol 0) con la implementacion de referencia. Se indica que la normalizacion de entrada es [-1, 1], tal como en el codigo de entrenamiento original, y se advierte de que la primera configuracion del DTR alimentaba las imagenes en [0, 1].

## Capacidades

- Reconocimiento de texto en escena: dada una imagen, devuelve la cadena de caracteres contenida.
- Manejo de secuencias de longitud variable mediante decodificacion CTC, sin segmentacion previa de caracteres.
- Procesamiento por lotes: la interfaz declara entrada `image` y salida `Text(B) [text]`, con dimension de lote B.
- Integracion con la libreria `tysirai` mediante carga desde el hub (`hf://tysirai/ResNet-CTC-STR@v1`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no documentadas; el entrenamiento con MJSynth y SynthText sugiere orientacion al alfabeto latino y principalmente al ingles.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer lineas de texto de recortes de documentos, facturas o formularios, procesando cada recorte como una imagen y devolviendo la cadena reconocida. Es adecuado por su cabeza CTC, que evita la segmentacion manual de caracteres.
- Lectura de matriculas y senalizacion: en pipelines de vision industrial o de trafico, el modelo reconoce cadenas cortas y alfanumericas en imagenes de camara, siempre que el texto aparezca en recortes bien delimitados.
- Extraccion de texto en capturas de pantalla y UI: para automatizacion de pruebas o accesibilidad, permite leer etiquetas y campos de interfaces graficas a partir de imagenes, con salida directa de texto.
- Preprocesado para OCR en pipelines de datos: como primer paso en un sistema de ingestion documental, el modelo puede transcribir regiones de texto detectadas por un detector previo, alimentando etapas posteriores de indexacion o busqueda.
- Lectura de carteles y rotulos en imagenes de calle: util en tareas de catalogacion o moderacion de contenido donde se necesita el texto visible en fotografias, con la salvedad de que el modelo fue entrenado con datos sinteticos y puede degradarse en escenas muy complejas.
- Etiquetado y validacion de datasets de OCR: al ser una conversion fiel del modelo de referencia, sirve para generar etiquetas de texto en conjuntos de imagenes y contrastarlas con la implementacion original de DTR.
- Prototipado rapido en Python: gracias a la carga en una linea con `tysirai.load`, permite montar demos de reconocimiento de texto sin gestionar manualmente pesos ni normalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad numerica de la conversion (atol 0, rtol 0 frente a la implementacion DTR), no metricas de exactitud como exact match o tasa de error de caracteres sobre conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 44,3 millones de parametros, los pesos en FP32 ocupan aproximadamente 177 MB; en FP16, unos 89 MB. La memoria adicional depende del tamano del lote y de la resolucion de las imagenes de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura. Para lotes grandes, una GPU con 8 GB o mas es comoda.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet-CTC-STR@v1")`). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI, que ademas no son el formato natural para un modelo CNN+CTC.
- Latencia y throughput: no disponibles. Al ser una CNN pequena, se espera una latencia baja por imagen en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-CTC-STR (este) | 44,3 M | no aplica | STR (imagen a texto) | Apache-2.0 | Hugging Face, via `tysirai` |
| Modelo DTR original (Baek et al.) | no disponible | no aplica | STR | codigo Apache-2.0; pesos en Dropbox | GitHub clovaai/deep-text-recognition-benchmark |
| Tesseract OCR | no disponible | no aplica | OCR clasico | Apache-2.0 | open source, ampliamente desplegado |
| TrOCR (Microsoft) | no disponible en esta ficha | no aplica | STR basado en transformer | MIT (segun su publicacion) | Hugging Face |

La comparacion detallada con alternativas concretas no esta disponible en la informacion proporcionada; los datos de las filas de Tesseract y TrOCR son orientativos y deben verificarse en sus fuentes originales antes de usarse en una decision tecnica.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (MJSynth, SynthText); el rendimiento en escenas reales puede ser inferior al de modelos afinados con datos reales.
- No se documentan los idiomas soportados; es probable que este orientado al alfabeto latino y al ingles, con posibles fallos en alfabetos no latinos o en caracteres diacriticos.
- Riesgo de errores en texto con baja resolucion, rotaciones fuertes, perspectiva acentuada, oclusiones o fondos de bajo contraste.
- La licencia de los datos de entrenamiento figura como desconocida, lo que introduce incertidumbre sobre el uso comercial aunque los pesos y el codigo sean Apache-2.0.
- Modelo con muy poca adopcion (19 descargas, 0 likes) y publicacion reciente; no hay evidencia de validacion independiente en produccion.
- La interfaz y el formato de carga dependen de la libreria `tysirai`, lo que puede limitar la portabilidad frente a formatos estandar como ONNX.
- No es un modelo generativo: no debe usarse para tareas de lenguaje, razonamiento o dialogo.
- La normalizacion de entrada debe ser [-1, 1]; usar [0, 1] (como en la primera configuracion del DTR) puede degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ResNet-CTC-STR
- Paper de referencia (Baek et al., ICCV 2019): https://arxiv.org/abs/1904.01906
- Codigo original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://www.dropbox.com/sh/j3xmli4di1zuv3s/AAArdcPgz7UFxIHUuKNOeKv_a?dl=0
