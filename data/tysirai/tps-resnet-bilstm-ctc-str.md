# tysirai/TPS-ResNet-BiLSTM-CTC-STR

## Resumen

TPS-ResNet-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, la tarea de transcribir a texto la cadena de caracteres contenida en una imagen recortada de texto. Lo publica el usuario tysirai en Hugging Face bajo el formato de modelo alojado de la libreria TysirAI, y su implementacion es una conversion de los pesos originales del repositorio Deep Text Recognition Benchmark de Clova AI, descritos en el articulo de Baek et al. (ICCV 2019, arXiv:1904.01906).

La arquitectura sigue el patron clasico de cuatro etapas del benchmark: transformacion espacial (TPS, thin plate spline), extractor de caracteristicas ResNet, modelado de secuencia BiLSTM y decodificacion CTC. El modelo tiene 48.958.910 parametros y un tamano de repositorio de 0,2 GB, lo que lo situa en el rango de modelos ligeros aptos para inferencia en CPU o GPU de consumo.

Es relevante porque ofrece una implementacion de referencia de STR con licencia Apache-2.0 tanto en codigo como en pesos, algo poco habitual en esta familia de modelos, y porque su salida se ha verificado contra la implementacion original. No es un modelo generativo ni un LLM: su unica funcion es leer texto de imagenes recortadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS (thin plate spline) + ResNet + BiLSTM + CTC |
| Parametros totales | 48.958.910 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el autor no declara idiomas; el dataset de entrenamiento es predominantemente ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa el pipeline de cuatro modulos del Deep Text Recognition Benchmark. El modulo de transformacion aplica una red de prediccion de puntos de control y una transformacion espacial TPS para rectificar la imagen de entrada y compensar deformaciones geometricas del texto. A continuacion, un extractor ResNet convolucional produce un mapa de caracteristicas que se reduce a una secuencia de vectores por columna. Esa secuencia se procesa con una BiLSTM bidireccional que modela el contexto entre caracteres, y finalmente una capa de decodificacion CTC convierte la secuencia en etiquetas de texto sin necesidad de segmentacion explicita por caracter.

El entrenamiento se realizo sobre MJSynth y SynthText, dos datasets sinteticos de texto en escena ampliamente usados en la literatura de STR. La model card no detalla el numero de tokens ni de imagenes, la composicion exacta del dataset ni si hubo etapas de ajuste fino o RL. La innovacion tecnica principal es el uso conjunto de TPS, ResNet, BiLSTM y CTC, que en el articulo original sirvio para aislar el efecto de cada modulo sobre el rendimiento final. Los pesos se han convertido al formato de TysirAI y la salida se ha comprobado contra la implementacion DTR con tolerancias atol=0 y rtol=0 en el conjunto de fidelidad.

## Capacidades

- Reconocimiento de texto en escena: transcribe a texto el contenido de una imagen recortada de una sola linea de texto.
- Rectificacion geometrica: el modulo TPS corrige rotaciones, curvaturas y deformaciones leves del texto.
- Modelado de contexto secuencial: la BiLSTM captura dependencias entre caracteres contiguos.
- Decodificacion CTC: no requiere segmentacion previa por caracter ni un diccionario de longitud fija.
- Entrada de imagen con normalizacion en el rango [-1, 1], tal como en el codigo de entrenamiento original.
- Salida estructurada como etiquetas de texto (`text:labels`) para un lote de imagenes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue de forma declarada; no hay capacidad de vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de documentos escaneados: recortar cada linea de texto de un escaneo y pasar la imagen por el modelo para obtener la transcripcion, aprovechando la rectificacion TPS para lineas ligeramente torcidas.
- Lectura de matriculas y rotulos: en un pipeline de vision previo (deteccion de la region de interes) el modelo transcribe el texto recortado, con coste bajo por su tamano de 49 M de parametros.
- Extraccion de texto en capturas de pantalla: procesar recortes de interfaz de usuario o de terminales para indexar contenido, dado que el modelo acepta imagenes de una sola linea.
- Preprocesado para pipelines de OCR en produccion: usar el modelo como segunda etapa tras un detector de texto, sustituyendo o complementando motores OCR comerciales en entornos con requisitos de licencia permisiva.
- Analisis de imagenes de calle para investigacion: reconocimiento de senalizacion y rotulos en datasets de scene text, con la ventaja de disponer de pesos Apache-2.0 reproducibles.
- Verificacion y auditoria de OCR: comparar la salida del modelo con la de otro motor para detectar discrepancias en tareas de control de calidad documental.
- Prototipado rapido en CPU: al tener menos de 50 M de parametros, permite montar una demo de reconocimiento de texto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una prueba de fidelidad frente a la implementacion DTR con tolerancias atol=0 y rtol=0, sin cifras de exactitud sobre conjuntos como IIIT5K, SVT o ICDAR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para un lote pequeno, dado el tamano de 49 M de parametros y un repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa porque el modelo es muy pequeno.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria TysirAI (`tysirai.load("hf://tysirai/TPS-ResNet-BiLSTM-CTC-STR@v1")`); tambien es posible cargar los pesos safetensors en PyTorch con la implementacion DTR original. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-CTC-STR | 48,9 M | no aplica | STR | Apache-2.0 | Hugging Face (TysirAI) |
| TPS-ResNet-BiLSTM-Attn (DTR) | no disponible | no aplica | STR | Apache-2.0 (codigo) | GitHub clovaai, pesos en Dropbox |
| CRNN (Shi et al.) | no disponible | no aplica | STR | no disponible | Implementaciones varias |
| PaddleOCR (modelos de reconocimiento) | no disponible | no aplica | OCR/STR | Apache-2.0 | PaddlePaddle |

La comparativa se limita a la familia STR porque no hay datos publicados de rendimiento para este modelo que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo reconoce texto en imagenes recortadas de una linea; no detecta regiones de texto dentro de una imagen completa.
- El entrenamiento con MJSynth y SynthText, mayoritariamente en ingles, limita la precision en otros alfabetos y en caracteres acentuados o no latinos.
- No hay datos publicados de exactitud, por lo que no se puede garantizar un umbral de calidad en produccion sin una evaluacion propia.
- Riesgo de confusion en caracteres visualmente similares (O/0, l/1, I) y en textos con ruido, baja resolucion o fuentes no vistas.
- La normalizacion de entrada debe ser [-1, 1]; usar [0, 1] degrada la salida, segun advierte la propia model card.
- La licencia de los datos de entrenamiento es desconocida, lo que puede afectar a auditorias de cumplimiento en uso comercial aunque los pesos sean Apache-2.0.
- El modelo no es generativo: no admite prompts, tool calling ni razonamiento; cualquier uso fuera de STR dara resultados sin sentido.
- La libreria TysirAI es poco comun y puede tener soporte limitado a largo plazo; conviene conservar una via de carga alternativa en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-CTC-STR
- Paper: https://arxiv.org/abs/1904.01906
- Codigo original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://www.dropbox.com/sh/j3xmli4di1zuv3s/AAArdcPgz7UFxIHUuKNOeKv_a?dl=0
