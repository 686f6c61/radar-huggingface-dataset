# openmirlab/efficientat-onnx

## Resumen

EfficientAT mn04 es un modelo de clasificacion de audio (audio tagging) basado en la familia EfficientAT, desarrollado originalmente por Florian Schmid, Khaled Koutini y Gerhard Widmer (arXiv:2211.04772) y convertido a ONNX por OpenMIRLab. El modelo resuelve el etiquetado multietiqueta de audio sobre las 527 clases del vocabulario AudioSet, produciendo puntuaciones sigmoideas independientes por clase y un embedding de 384 dimensiones. Su relevancia radica en que ofrece una alternativa compacta y verificable para pipelines de clasificacion de audio en produccion, con un grafo ONNX de apenas 3,97 MB (3.971.465 bytes) que puede ejecutarse en CPU o en navegador mediante ONNX Runtime Web.

La arquitectura subyacente es una red convolucional derivada de EfficientAT, obtenida mediante destilacion de conocimiento transformer-a-CNN, que opera sobre caracteristicas log-mel nativas de 128 bandas Kaldi a 32 kHz. El repositorio publica unicamente el artefacto ONNX con paridad numerica verificada frente al paquete Python original (error maximo de score 2,03e-06 y coseno minimo 0,999999999993), sin reentrenar ni cuantizar los pesos.

La ficha se centra en el artefacto ONNX publicado en Hugging Face, con licencia MIT y orientado a inferencia de audio clasificacion en entornos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientAT (destilada desde transformer), exportada a ONNX opset 17 |
| Parametros totales | No disponible (peso ONNX de 3.971.465 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de frames dinamica sobre audio completo (sin segmentacion automatica de 10 s) |
| Tipos de cuantizacion | No disponible (el repositorio publica unicamente el grafo float32 sin cuantizar) |
| Idiomas soportados | No disponible (modelo de audio, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (float32, opset 17, batch fijo 1) |

## Arquitectura y entrenamiento

EfficientAT mn04 es una red convolucional para audio tagging obtenida mediante destilacion de conocimiento desde un modelo transformer (metodo descrito en arXiv:2211.04772, "Efficient Large-scale Audio Tagging via Transformer-to-CNN Knowledge Distillation"). El modelo original fue entrenado por Schmid, Koutini y Widmer sobre AudioSet, y el checkpoint de referencia es `mn04_as_mAP_432.pt` de la release v0.0.1 del autor (SHA-256 `899a8c6217063f6941793102a2780b3dd788ab11fce468d9cf5f0577c453321c`). El detalle exacto de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no esta disponible en la informacion proporcionada.

El artefacto ONNX no reentrena, cuantiza ni altera los parametros aprendidos: es una conversion fiel del checkpoint original. El grafo recibe como entrada `mel` (float32, forma `[1, 128, frames]` con numero de frames dinamico) y devuelve dos salidas en orden: `scores` (float32, `[1, 527]`, sigmoides independientes por clase AudioSet) y `embedding` (float32, `[1, 384]`, caracteristicas pooled nativas sin normalizar). El preprocesado (pre-enfasis, STFT centrada con ventana Hann de 1024 y hop 320, 128 bandas mel Kaldi, log y normalizacion) se realiza en el host, no en el grafo ONNX. El batch esta fijo a 1 y no hay reescritura de operadores. La verificacion cubre 19 comparaciones (controles deterministas y 14 casos musicales canonicos, incluido audio de 300 s) frente a `EfficientATSession('mn04', device='cpu')` sin parchear.

## Capacidades

- Clasificacion de audio multietiqueta sobre 527 clases del vocabulario AudioSet con puntuaciones sigmoideas independientes.
- Extraccion de embeddings de audio de 384 dimensiones (caracteristicas pooled nativas, no alineadas a texto tipo CLAP).
- Procesamiento de audio mono float32 a 32 kHz con numero de frames dinamico (sin segmentacion automatica de 10 s ni salida de eventos con marcas temporales).
- Ejecucion en CPU y en navegador mediante ONNX Runtime Web (WASM), con evidencia verificada en Chromium 150 y ORT-Web 1.23.2 sobre 14 fixtures de PCM.
- Reutilizacion de sesion, liberacion y recarga verificadas en el entorno JS empaquetado.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo thinking (es un modelo de audio, no de lenguaje).
- No se ha verificado decodificacion/resampling de medios, movil, Worker, streaming ni WebGPU.

## Casos de uso

- Etiquetado automatico de catalogos musicales: el modelo recibe audio mono a 32 kHz y devuelve 527 puntuaciones AudioSet, util para indexar bibliotecas por genero, instrumentos y ambiente sin segmentacion manual.
- Moderacion de contenido audiovisual: las sigmoides por clase permiten filtrar categorias sensibles (violencia, discurso, musica explicita) aplicando umbrales por clase sobre `scores`.
- Deteccion de eventos acusticos en entornos de fabrica o ciudad: al aceptar frames dinamicos, puede procesar ventanas de audio arbitrarias y clasificar sonidos ambientales para monitorizacion continua.
- Busqueda por similitud de audio: el embedding de 384 dimensiones permite construir indices vectoriales para recuperacion de audio por vecino mas cercano, sin necesidad de alineamiento texto-audio.
- Clasificacion en el navegador: el grafo ONNX de 3,97 MB y la evidencia WASM permiten ejecutar tagging de audio en cliente sin enviar datos al servidor, adecuado para aplicaciones de privacidad.
- Filtrado previo en pipelines de ASR o diarizacion: como etapa ligera en CPU, descarta segmentos sin voz o clasifica el tipo de fuente antes de invocar modelos mas costosos.
- Analisis de archivos de larga duracion: la verificacion cubre fixtures de hasta 300 s, lo que permite procesar pistas completas con padding explicito controlado por el host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente metricas de paridad de la conversion ONNX (error maximo de score 2,0265579e-06, error maximo de embedding 4,1723251e-06, coseno minimo 0,999999999993, top-1 y top-5 identicos), no cifras de precision sobre AudioSet ni comparaciones de rendimiento con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32, dado que el grafo ONNX ocupa 3.971.465 bytes y el batch es fijo a 1.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090, RTX 3090, etc.); el modelo es lo bastante pequeno para que la GPU no sea el cuello de botella.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, y tambien en CPU (la verificacion se realizo con ORT Python 1.23.2 en CPU con cuatro hilos).
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/WASM), ONNX Runtime Web para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput estimados: no disponibles; la verificacion no reporta tiempos, solo errores numericos y paridad de clases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientAT mn04 (ONNX) | No disponible (3,97 MB en ONNX) | Audio mono 32 kHz, frames dinamicos | Sin benchmarks publicados en la ficha | MIT | Hugging Face (openmirlab/efficientat-onnx) |
| EfficientAT mn10 (original) | No disponible | Audio mono 32 kHz | No disponible en la informacion | MIT | Repositorio GitHub del autor |
| Alternativas AudioSet | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de audio tagging.

## Limitaciones y advertencias

- Las puntuaciones de salida no estan calibradas como confianza; deben tratarse como sigmoides independientes, no como probabilidades calibradas.
- El embedding de 384 dimensiones no esta alineado a texto (no es un modelo tipo CLAP); no sirve para busqueda texto-audio directa.
- No hay segmentacion automatica de 10 s ni salida de eventos con marcas temporales; el padding es responsabilidad del host.
- El batch esta fijo a 1, lo que limita el throughput en escenarios de alto volumen.
- El preprocesado (pre-enfasis, STFT, mel, normalizacion) debe replicarse fielmente en el host; discrepancias en el frontend degradan la precision.
- No se ha verificado el uso en movil, Worker, streaming ni WebGPU; la evidencia WASM se limita a Chromium 150 con ORT-Web 1.23.2.
- Los fixtures de cinco minutos repiten musica corta, no canciones nuevas; la generalizacion a audio largo real no esta validada por esos casos.
- La licencia MIT cubre la distribucion del modelo, pero los terminos del vocabulario AudioSet (Google) son independientes y deben respetarse; no se redistribuye media de AudioSet.
- El modelo es de audio: no soporta texto, tool calling, agentes ni capacidades multilingues.
- Los consumidores deben fijar el commit de Hugging Face y verificar los SHA-256 de cada fichero; una nueva exportacion crea una revision nueva, nunca un reemplazo silencioso.

## Enlaces

- Hugging Face: https://huggingface.co/openmirlab/efficientat-onnx
- Repositorio upstream EfficientAT: https://github.com/fschmid56/EfficientAT/tree/a425fdce92572e602a1d5634799bd9f1f2efa806
- Repositorio de exportacion: https://github.com/openmirlab/efficientat-infer/tree/76472c11454f501aa5b49bd817c3219e394c5865
- Guia de instalacion JavaScript: https://github.com/openmirlab/efficientat-infer/blob/b9e9610ea3de47c02788ca69675e58560a7019a0/js/README.md
- Paper (arXiv): https://arxiv.org/abs/2211.04772
- Licencia del modelo: https://github.com/fschmid56/EfficientAT/blob/main/LICENSE
- Aclaracion de licencia del checkpoint: https://github.com/fschmid56/EfficientAT/issues/44#issuecomment-5576247702
- Vocabulario AudioSet: https://research.google.com/audioset/download.html
