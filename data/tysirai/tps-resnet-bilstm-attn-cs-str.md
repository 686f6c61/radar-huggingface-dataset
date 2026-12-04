# tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-CS-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face, empaquetado para su uso a traves de la libreria `tysirai`. No es un modelo de lenguaje, sino un modelo de vision por computador especializado en transcribir texto contenido en imagenes (letreros, senalizacion, capturas, documentos fotografiados) a cadenas de texto. Su nombre describe con precision la arquitectura: una red de transformacion de perspectiva (TPS), un extractor convolucional ResNet, una capa recurrente BiLSTM y un mecanismo de atencion para la decodificacion.

El modelo es una conversion de los pesos originales publicados junto al articulo de Baek et al. (ICCV 2019), "What Is Wrong With Scene Text Recognition Model Comparisons? Dataset and Model Analysis", que establecio un marco de comparacion reproducible para STR y cuyo codigo vive en el repositorio `clovaai/deep-text-recognition-benchmark`. La variante concreta corresponde a la configuracion TPS + ResNet + BiLSTM + Attention entrenada sobre MJSynth y SynthText, es decir, exclusivamente con datos sinteticos.

Con 49.730.297 parametros y un repositorio de solo 0,2 GB, es un modelo ligero y desplegable en hardware modesto. Su relevancia actual es la de un componente de referencia para pipelines de OCR: una pieza bien documentada, con licencia Apache-2.0 y fidelidad verificada frente a la implementacion original, util como linea base o como modulo de reconocimiento dentro de sistemas mayores de extraccion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + Attention (STR) |
| Parametros totales | 49.730.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); no disponible la longitud maxima de secuencia decodificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (entrenado con MJSynth y SynthText, que contienen texto mayoritariamente en ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de cuatro etapas del benchmark de Baek et al. La etapa de transformacion (TPS, Thin-Plate Spline) aprende una correccion geometrica de la imagen de entrada para rectificar texto curvado o en perspectiva. Le sigue un backbone convolucional ResNet que extrae un mapa de caracteristicas, una capa BiLSTM que modela la secuencia de caracteristicas en ambas direcciones y, finalmente, un decodificador basado en atencion que genera la transcripcion caracter a caracter sin necesidad de segmentacion previa. Es, por tanto, un modelo encoder-decoder secuencial, no un transformer ni un modelo de lenguaje.

El entrenamiento se realizo unicamente con datos sinteticos: MJSynth y SynthText como conjuntos de entrenamiento. No hay indicios de ajuste fino supervisado con datos reales, RLHF ni tecnicas de alineacion, algo que no aplica a esta tarea. La model card documenta dos detalles tecnicos relevantes: los pesos se convirtieron desde la publicacion original y las salidas se verificaron contra la implementacion DeepTextRecognition (DTR) con tolerancias `atol=0` y `rtol=0` sobre el conjunto de fidelidad, y la normalizacion de entrada debe ser en el rango [-1, 1], tal como en el codigo de entrenamiento original (la primera configuracion de DTR alimentaba las imagenes en [0, 1], lo que constituye una fuente tipica de error al integrarlo).

## Capacidades

- Reconocimiento de texto en imagenes (scene text recognition): transcribe el contenido textual de una imagen de entrada a una o varias etiquetas de texto.
- Manejo de texto en perspectiva o curvado gracias a la etapa TPS de rectificacion.
- Decodificacion secuencial sin segmentacion de caracteres mediante atencion.
- Entrada multimodal de una sola modalidad: imagen; salida de tipo texto.
- Procesamiento por lotes: la interfaz declara la salida como `Text(B)`, es decir, un lote de B imagenes produce B transcripciones.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision general (solo texto en imagen), audio ni generacion de lenguaje libre.

## Casos de uso

- Digitalizacion de documentos escaneados o fotografiados: el modelo transcribe lineas de texto recortadas de facturas, formularios o libros, aprovechando la rectificacion TPS para corregir inclinaciones y perspectivas del escaneo.
- Lectura de senalizacion y letreros en imagenes urbanas: adecuado para tareas de STR clasicas (nombres de calles, carteles, matriculas) siempre que el texto sea predominantemente latino y en ingles.
- Preprocesado en pipelines de OCR de dos etapas: un detector de texto localiza regiones y este modelo las transcribe; su bajo numero de parametros (unos 50 M) permite ejecutarlo en CPU o GPU de gama baja dentro del pipeline.
- Moderacion y busqueda de contenido en imagenes: extraer el texto incrustado en capturas o memes para indexarlo o filtrarlo en un sistema de busqueda.
- Automatizacion de la introduccion de datos desde capturas de pantalla: transcripcion de campos de texto en imagenes de interfaces para pruebas automatizadas o migracion de datos.
- Linea base de evaluacion en investigacion: al ser la configuracion de referencia del benchmark de Baek et al., sirve para comparar nuevas propuestas de STR con una implementacion reproducible y con fidelidad verificada.
- Extraccion de texto en imagenes de producto o catalogo: lectura de etiquetas y envases para enriquecer fichas de catalogo, con la cautela de que el entrenamiento sintetico puede limitar el rendimiento en dominios muy distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la conversion (salidas identicas a la implementacion DTR, con `atol=0` y `rtol=0`), no metricas de exactitud sobre conjuntos de evaluacion como IIIT5K, SVT o CUTE80.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~50 M de parametros, los pesos en precision completa ocupan aproximadamente 0,2 GB, y en fp16 alrededor de 0,1 GB, mas el coste de activaciones segun el tamano del lote y la resolucion de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo salvo que se procesen lotes muy grandes. Una GPU de gama de entrada (GTX 1650, T4) es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 1-2 GB de VRAM libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR@v1")`); tambien puede ejecutarse con la implementacion original de `clovaai/deep-text-recognition-benchmark` cargando los pesos safetensors convertidos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-CS-STR (este) | 49,7 M | no aplica | STR (texto en escena) | Apache-2.0 | Hugging Face (tysirai) |
| Otras variantes del benchmark de Baek et al. (p. ej. sin TPS, con CTC) | del orden de decenas de millones | no aplica | STR | Apache-2.0 (codigo) | Repositorio clovaai y pesos originales |
| Tesseract OCR | no disponible | no aplica | OCR clasico | Apache-2.0 | Ampliamente distribuido |
| Modelos OCR basados en transformers (p. ej. TrOCR) | cientos de millones | secuencia limitada | OCR de lineas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos (MJSynth, SynthText): el rendimiento en texto real, especialmente con fuentes, ruido o dominios alejados de la distribucion sintetica, puede degradarse y no esta cuantificado en la informacion disponible.
- Idiomas: la model card no declara idiomas soportados; los conjuntos sinteticos usados contienen mayoritariamente texto en ingles, por lo que el soporte de otros alfabetos o del castellano con tildes y caracteres especiales no esta garantizado.
- Normalizacion de entrada critica: las imagenes deben normalizarse a [-1, 1]; usar [0, 1] produce salidas incorrectas, como advierte la propia model card.
- Riesgo de error de transcripcion en texto muy pequeno, borroso, ocluido o con tipografias no vistas; no hay metricas publicadas para estimar la tasa de error.
- La licencia de los datos de entrenamiento figura como desconocida, lo que introduce incertidumbre sobre el uso comercial aunque los pesos y el codigo sean Apache-2.0.
- No es un modelo generativo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es un error de uso.
- La fidelidad verificada es frente a la implementacion DTR, no frente a un conjunto de evaluacion independiente; la ausencia de benchmarks publicos impide comparar su calidad con alternativas.
- Dependencia de la libreria `tysirai` para la via de carga documentada; la integracion con otros frameworks requiere trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR
- Paper de referencia (Baek et al., ICCV 2019): https://arxiv.org/abs/1904.01906
- Codigo original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://drive.google.com/open?id=1ajONZOgiG9pEYsQ-eBmgkVbMDuHgPCaY
