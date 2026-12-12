# Yesianrohn/openocrv2

## Resumen

OpenOCRv2 es un conjunto de modelos para deteccion y reconocimiento de texto en imagenes de escenas y documentos, publicado en Hugging Face por el usuario Yesianrohn y construido sobre la investigacion del equipo OpenOCR. No es un modelo de lenguaje generativo, sino un pipeline OCR especializado que se distribuye como tres submodelos independientes dentro de un mismo repositorio: un detector de lineas de texto y dos reconocedores con estrategias de decodificacion distintas.

El detector (OpenOCRv2-Det) emplea representaciones de contorno de bajo rango heredadas de LRANet y la supervision densa y dispersa de Prism, con un backbone compacto HGNetV2-B4 y adaptadores deformables en los strides 8 y 16. Los reconocedores extienden la familia SVTR/SVTRv2: un encoder visual con bloques ConvNeXt locales seguido de self-attention global con embeddings posicionales rotatorios bidimensionales, del que derivan dos cabezas, una CTC paralela y otra autorregresiva.

Su relevancia practica radica en el tamano: los tres modelos suman unos 68 millones de parametros y 0,3 GB de pesos, lo que permite ejecutar OCR de pagina completa en CPU o en GPU de consumo con `torch` y `transformers` sin dependencias pesadas. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: LRANet + Prism con backbone HGNetV2-B4 y adaptadores deformables. Reconocedores: encoder visual derivado de SVTRv2 (ConvNeXt local + self-attention global con RoPE 2D) con cabeza CTC o decoder autorregresivo |
| Parametros totales | 9,4M (det) + 22,0M (rec_ctc) + 36,7M (rec_ar); 68,1M en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible en la model card; el reconocimiento depende del dataset de entrenamiento, no declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36 MB det, 85 MB rec_ctc, 141 MB rec_ar) |

## Arquitectura y entrenamiento

OpenOCRv2 se compone de tres redes independientes que se combinan en inferencia. El detector utiliza la representacion de contorno de bajo rango de LRANet, que modela cada instancia de texto como un poligono con parametros de rango reducido, y anade la supervision complementaria densa y dispersa de Prism. El backbone es HGNetV2-B4, con adaptadores deformables en los strides 8 y 16 que permiten seguir la geometria variable de las lineas de texto (rotadas, curvadas o en perspectiva).

Los dos reconocedores comparten el mismo diseno de encoder visual, con bloques ConvNeXt locales y self-attention global con embeddings posicionales rotatorios bidimensionales, pero se entrenan con pesos independientes. El reconocedor CTC agrupa a lo largo de la altura y predice todas las posiciones en paralelo, lo que maximiza el throughput. El reconocedor AR decodifica un token cada vez a partir de las caracteristicas 2D, priorizando precision sobre latencia. Cualquiera de los dos puede emparejarse con el mismo detector. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado adicional.

## Capacidades

- Deteccion de lineas de texto en imagenes de escenas y documentos, devolviendo poligonos (cuadrilateros) por region.
- Reconocimiento de texto con dos modos: CTC (rapido, paralelo) y AR (mas preciso, token a token).
- OCR de pagina completa con orden de lectura configurable: `top_left` (por defecto, ordena por esquina superior izquierda) o `layout` (agrupa en filas y lee columnas separadas de izquierda a derecha).
- Deduplicacion opcional de regiones solapadas con transcripciones identicas y supresion de regiones contenidas cuyo texto es subcadena de una linea envolvente con geometria compatible.
- Filtrado por umbral de confianza (`drop_score`) y procesamiento por lotes configurable (`batch_size`, por defecto 32).
- Ejecucion en CPU y GPU mediante `torch` y `transformers`, con `trust_remote_code=True`.
- No soporta tool calling, agentes ni generacion de texto libre; es exclusivamente un pipeline OCR.

## Casos de uso

- Digitalizacion de documentos escaneados: el pipeline `det.ocr(image, rec)` extrae el texto de una pagina completa en orden de lectura, adecuado para archivos, facturas y formularios con varias columnas usando `reading_order="layout"`.
- Extraccion de texto en imagenes de escenas: el detector con adaptadores deformables maneja lineas rotadas o en perspectiva, util para fotos de carteles, senalizacion o productos.
- Procesamiento por lotes de alto volumen: el reconocedor CTC predice todas las posiciones en paralelo, por lo que conviene cuando prima el throughput sobre la precision maxima, por ejemplo en la indexacion masiva de PDFs.
- Transcripcion de precision en documentos criticos: el reconocedor AR, mas lento pero mas exacto, se emplea cuando los errores de caracter tienen coste, como en datos financieros o legales.
- Preprocesado para pipelines RAG: el OCR alimenta la extraccion de texto de documentos antes de trocearlos e indexarlos en un sistema de recuperacion, con la ventaja de que los 68M de parametros totales permiten ejecutarlo en la misma maquina que el resto del pipeline.
- Ejecucion en entornos sin GPU: al caber en CPU con dependencias minimas (`torch`, `transformers`, `numpy`, `pillow` y `opencv-python-headless` solo para el recorte), es viable en portatiles, contenedores ligeros o dispositivos edge.
- Limpieza de resultados OCR: las opciones `deduplicate` y `drop_score` permiten filtrar regiones solapadas y de baja confianza antes de entregar el texto a un sistema posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los tres modelos suman 0,3 GB de pesos en safetensors, por lo que la inferencia completa cabe en menos de 2 GB de memoria en la mayoria de configuraciones, dependiendo del tamano de imagen y del `batch_size`.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- GPU de consumo: si, cabe holgadamente en cualquier GPU consumer moderna e incluso en CPU.
- Despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y subcarpetas `det`, `rec_ctc` o `rec_ar`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica cualitativamente que CTC es mas rapido y AR mas lento por su decodificacion secuencial.
- Dependencias: `torch==2.14.0`, `transformers==5.22.2`, `safetensors==0.8.0`, `numpy==2.2.6`, `pillow==12.3.0` y `opencv-python-headless==5.0.0.93` (esta ultima solo para el recorte de `det.ocr(...)`). No requiere `torchvision`.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Notas |
|---|---|---|---|---|
| OpenOCRv2 (este) | 68,1M en total (9,4M det + 22,0M CTC + 36,7M AR) | Deteccion + reconocimiento, doble cabeza CTC/AR | Apache 2.0 | Tres submodelos en un repo, ejecutable en CPU |
| PaddleOCR | no disponible | Deteccion + reconocimiento | Apache 2.0 | Ecosistema mas amplio y multilingue; requiere PaddlePaddle |
| EasyOCR | no disponible | Deteccion + reconocimiento | Apache 2.0 | Basado en PyTorch, multilingue, facil de usar |
| Tesseract | no disponible | OCR clasico | Apache 2.0 | Sin aprendizaje profundo; rapido pero menos robusto en escenas |

Los datos de parametros y rendimiento de PaddleOCR, EasyOCR y Tesseract no estan disponibles en la informacion proporcionada; la comparacion se limita a enfoque, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados ni la composicion del dataset de entrenamiento, por lo que el rendimiento multilingue es incierto y debe validarse con datos propios.
- No hay benchmarks publicados; no es posible estimar la precision frente a alternativas establecidas sin evaluacion propia.
- El reconocedor AR es secuencial y por tanto mas lento; en volumenes altos puede no cumplir requisitos de latencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene revisarlo antes de desplegarlo en produccion.
- La version de `transformers` indicada (5.22.2) y la de `torch` (2.14.0) son especificas; incompatibilidades de version pueden provocar errores como `operator torchvision::nms does not exist`.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- Riesgo de errores en texto con fuentes muy decorativas, baja resolucion o idiomas no representados en el entrenamiento; el umbral `drop_score` ayuda a filtrar pero no corrige.
- Licencia Apache 2.0 permite uso comercial, pero al no documentarse el origen de los datos de entrenamiento no puede descartarse riesgo de sesgos en la transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yesianrohn/openocrv2
- LRANet (paper): https://arxiv.org/abs/2306.15142
- Prism (paper): https://arxiv.org/abs/2611.26254
- SVTR (paper): https://arxiv.org/abs/2205.00159
- SVTRv2 (paper): https://arxiv.org/abs/2411.15858
- Guia de instalacion de PyTorch: https://pytorch.org/get-started/locally/
