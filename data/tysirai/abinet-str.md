# tysirai/ABINet-STR

## Resumen

ABINet-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el identificador `tysirai/ABINet-STR`. Se trata de un modelo de vision especializado en la tarea image-to-text: recibe una imagen recortada que contiene una palabra o linea de texto y devuelve la cadena de caracteres correspondiente. Su nombre remite a la arquitectura ABINet (Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition), descrita en el paper arXiv 2103.06495, que combina un modelo visual con un modelo de lenguaje bidireccional para corregir y refinar la prediccion.

El modelo es compacto: 37.049.405 parametros totales (unos 37 millones) en pesos safetensors, con un repositorio de apenas 0,1 GB. Esto lo situa en la categoria de modelos ligeros que pueden ejecutarse en CPU o en GPUs de consumo sin dificultad. La model card lo declara como un modelo "hosted" dentro del ecosistema del autor, con licencia Apache-2.0 tanto para codigo como para pesos, lo que facilita su uso comercial.

La relevancia actual de este modelo radica en su rendimiento en benchmarks clasicos de STR: declara una precision por palabra del 98,07 % en IIIT5K, 97,37 % en SVT y 97,72 % en IC13, con un tamano muy reducido. Sin embargo, conviene senalar que los resultados no estan verificados de forma independiente y que el modelo esta entrenado sobre un conjunto de datasets que incluye COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, lo que sugiere un enfoque multilingue y multi-dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ABINet (vision + language modeling bidireccional), transformer para reconocimiento de texto en escena |
| Parametros totales | 37.049.405 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se desconoce si existen versiones GGUF/ONNX) |
| Idiomas soportados | no disponible (los datasets de entrenamiento incluyen texto multilingue: ArT, MLT19, ReCTS) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ABINet es una arquitectura disenada especificamente para el reconocimiento de texto en escena. Combina un modulo visual (un backbone convolucional que extrae caracteristicas de la imagen) con un modelo de lenguaje bidireccional que actua como corrector: el modelo visual propone una secuencia de caracteres y el modulo de lenguaje la refina de forma iterativa, permitiendo corregir caracteres ambiguos o mal segmentados. Esta innovacion, descrita en el paper arXiv 2103.06495, es la que da nombre al modelo (Autonomous, Bidirectional and Iterative Language Modeling).

En cuanto a los datos de entrenamiento, la model card lista los datasets COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, lo que indica un entrenamiento sobre una mezcla amplia de escenas naturales, texto artistico, texto curvo y texto multilingue. No se especifica el numero de tokens ni el numero de imagenes de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se detalla si el modelo fue entrenado desde cero o es un fine-tuning de un ABINet preentrenado; el autor no proporciona esa informacion en la model card.

## Capacidades

- Reconocimiento de texto en escena (STR): convierte una imagen recortada de una palabra o linea de texto en la cadena de caracteres correspondiente.
- Manejo de texto curvo, multi-orientado y artistico, segun los benchmarks declarados en Union14M-L (curve, multi-oriented, artistic).
- Soporte de texto multilingue, derivado de los datasets de entrenamiento (ArT, MLT19, ReCTS incluyen texto en varios idiomas, incluido chino).
- Capacidad de correccion mediante modelo de lenguaje bidireccional, que ayuda en casos de caracteres ambiguos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento de texto.
- No es un modelo conversacional: no genera texto libre, solo transcribe el contenido de la imagen.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede procesar recortes de palabras o lineas de documentos para extraer el texto, siendo adecuado por su alta precision en benchmarks como IIIT5K (98,07 %) y su bajo coste computacional.
- Lectura de matriculas y senales en imagenes de trafico: su rendimiento en SVT (97,37 %) y su capacidad para texto multi-orientado lo hacen util para sistemas de vision en vehiculos o control de accesos.
- Extraccion de texto en capturas de pantalla y fotos de movil: con 37 millones de parametros puede ejecutarse en dispositivos de gama media o en el navegador, lo que permite integraciones en apps de escaneo.
- Procesamiento de texto artistico o curvo en imagenes de redes sociales: los benchmarks de Union14M-L (artistic 77,22 %, curve 88,21 %) indican que puede manejar estilos no estandar, aunque con menor precision que en texto limpio.
- Reconocimiento de texto en entornos multilingues: al haberse entrenado con ArT, MLT19 y ReCTS, puede emplearse en aplicaciones de traduccion o indexacion de imagenes con texto en varios idiomas.
- Preprocesamiento para pipelines de OCR completo: se puede usar como modulo de reconocimiento de palabras dentro de un sistema mayor (deteccion + reconocimiento), integrándose con detectores de texto para digitalizar facturas, tickets o formularios.
- Indexacion y busqueda de imagenes: extraer el texto de imagenes para alimentar un motor de busqueda o un sistema de archivo documental, aprovechando su reducido tamano para procesar lotes grandes en CPU.

## Benchmarks y rendimiento

Los resultados que se muestran a continuacion son los declarados por el autor en el model-index de la model card (no verificados de forma independiente). Se presentan tal cual, con la metrica de precision por palabra (word accuracy) y 1 - NED (normalized edit distance).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 98,07 | 99,47 |
| SVT | 97,37 | 99,30 |
| IC03 | 97,30 | 98,66 |
| IC13 | 97,72 | 98,98 |
| IC15 | 88,49 | 95,90 |
| SVTP | 93,80 | 97,74 |
| CUTE80 | 97,22 | 99,28 |
| SVHN | 85,88 | 86,58 |
| COCO-Text-V2 (valid) | 78,78 | 89,98 |
| TextZoom | 94,14 | 97,18 |
| Union14M-L curve | 88,21 | 96,73 |
| Union14M-L multi-oriented | 76,33 | 91,90 |
| Union14M-L artistic | 77,22 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en la propia model card, mas alla de estos datos por dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 37 millones de parametros, la inferencia en FP32 requiere aproximadamente 150 MB de pesos, y en FP16 unos 75 MB. Con activaciones y buffers, el consumo total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA RTX 4090, A100 o H100 lo ejecutaran con holgura, pero tambien una GTX 1650 o incluso una CPU moderna pueden servir para inferencia por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (GTX 10xx en adelante) e incluso en iGPU.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors, se puede servir con PyTorch directamente, con TorchServe, con ONNX Runtime (previa conversion) o con FastAPI como microservicio. No se dispone de informacion sobre soporte en vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la informacion proporcionada. Como referencia cualitativa, se podria comparar con otros modelos de STR como CRNN, SAR o el propio ABINet original, pero no se han proporcionado sus resultados en esta ficha, por lo que no se incluyen cifras. Se indica, por tanto, que la comparativa numerica no esta disponible.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ABINet-STR | 37 M | no aplica | 98,07 % (declarado) | Apache-2.0 | Hugging Face |
| ABINet original | no disponible | no aplica | no disponible | no disponible | no disponible |
| CRNN | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El rendimiento cae notablemente en datasets dificiles: IC15 (88,49 %), SVHN (85,88 %), COCO-Text-V2 (78,78 %) y Union14M-L multi-oriented (76,33 %) y artistic (77,22 %), lo que indica limitaciones en texto muy ruidoso, de baja resolucion o con estilos extremos.
- No se especifican los idiomas soportados ni la composicion exacta del dataset de entrenamiento, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion: como modelo de reconocimiento, puede producir transcripciones incorrectas o inventar caracteres en imagenes ambiguas, especialmente en texto curvo o de baja calidad.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que la licencia de los datos de entrenamiento es "unknown", lo que podria plantear riesgos legales en determinados contextos.
- No es un modelo generativo ni conversacional: no debe usarse para tareas de razonamiento, codigo o dialogo.
- No hay informacion sobre sesgos; al ser un modelo de vision, los sesgos estarian relacionados con la distribucion de los datasets de entrenamiento (principalmente escenas naturales y texto latino/chino).
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en frameworks de inferencia populares, lo que puede requerir trabajo adicional de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ABINet-STR
- Paper de ABINet: https://arxiv.org/abs/2103.06495
- Resultados del leaderboard STR (TysirAI): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
