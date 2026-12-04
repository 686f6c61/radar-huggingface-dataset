# openmirlab/efficientat-onnx

## Resumen

EfficientAT mn04 es un modelo de etiquetado de audio (audio tagging) basado en una arquitectura MobileNetV3 adaptada, entrenada mediante destilacion de conocimiento transformer-a-CNN para clasificacion multietiqueta sobre el vocabulario de AudioSet (527 clases). El modelo original fue desarrollado por Florian Schmid, Khaled Koutini y Gerhard Widmer en el Institute of Computational Perception de la Johannes Kepler University Linz, y se describe en el articulo "Efficient Large-scale Audio Tagging via Transformer-to-CNN Knowledge Distillation" (arXiv:2211.04772).

Este repositorio concreto, publicado por OpenMIRLab, no contiene el modelo entrenado desde cero sino una conversion verificada a ONNX de los pesos originales del checkpoint `mn04_as_mAP_432.pt` (version v0.0.1). La conversion no retrena, cuantiza ni altera los parametros aprendidos: se limita a exportar el grafo con opset 17 y a validar la equivalencia numerica frente a la implementacion nativa en Python.

La relevancia de esta ficha radica en que ofrece un artefacto de inferencia portable y reproducible (ONNX, licencia MIT, con hashes SHA-256 por fichero) para una tarea de clasificacion de audio en 527 clases, con un modelo de baja huella computacional. Es util para pipelines de etiquetado musical y de eventos sonoros donde se necesita ejecutar en CPU o en navegador (ORT-Web WASM) sin depender del framework PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 adaptada (CNN) con destilacion desde transformer; exportada a ONNX opset 17 |
| Parametros totales | no disponible (el fichero ONNX ocupa 3.971.465 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada mel de `[1, 128, frames]` con numero de frames dinamico |
| Tipos de cuantizacion | no disponible (el repositorio no aplica cuantizacion; pesos en float32) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`efficientat-mn04.onnx`), mas `frontend.json`, `labels.json`, `mids.json`, `verification.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un EfficientAT variante mn04, una red convolucional tipo MobileNetV3 disenada para audio tagging eficiente. El entrenamiento original emplea destilacion de conocimiento desde un modelo transformer de mayor capacidad hacia la CNN, lo que permite obtener un rendimiento competitivo en AudioSet con un coste computacional bajo. La salida es multietiqueta: 527 scores independientes tras sigmoid, correspondientes al vocabulario AudioSet, mas un embedding pooled de 384 dimensiones.

La conversion a ONNX documentada en este repositorio no modifica los pesos ni aplica reescrituras de operadores. El grafo recibe directamente la representacion mel nativa (log-mel normalizada, 128 bandas Kaldi) y devuelve scores y embedding. El preprocesado (pre-enfasis, STFT centrada con reflect, ventana Hann de 1024 muestras, hop de 320, 128 bandas mel, log y normalizacion) corre en el host, no en el grafo ONNX. La verificacion compara 19 casos (controles deterministas y 14 casos musicales canonicos, incluyendo 300 s) contra la implementacion nativa sin parchear, con error maximo de score de 2,03e-6, error de embedding de 4,17e-6 y coseno minimo de 0,999999999993.

## Capacidades

- Clasificacion de audio multietiqueta en 527 clases del vocabulario AudioSet (scores independientes por sigmoid).
- Etiquetado de eventos sonoros y musica a partir de PCM mono float32 a 32 kHz.
- Extraccion de embeddings pooled de 384 dimensiones (no alineados a texto, no son CLAP).
- Entrada mel con numero de frames dinamico (batch fijo a uno).
- Inferencia en CPU con ONNX Runtime y en navegador mediante ORT-Web 1.23.2 WASM (verificado en Chromium 150 sobre 14 fixtures).
- No realiza segmentacion automatica en ventanas de 10 s ni genera eventos con marcas de tiempo; el padding es explicito y la entrada se puntua completa.
- No soporta tool calling, agentes, vision ni audio generativo; es exclusivamente un clasificador.

## Casos de uso

- Etiquetado musical en catalogos: dado un fragmento de audio, obtener las clases AudioSet activas (genero, instrumentos, ambiente) para indexar y buscar en bibliotecas musicales; el modelo esta entrenado sobre AudioSet y devuelve 527 scores utilizables como vectores de tags.
- Moderacion y filtrado de contenido sonoro: detectar clases de riesgo (gritos, explosiones, ciertos eventos) en pipelines de subida de audio, usando los scores como senal de revision; conviene calibrar umbrales porque los scores no son confianza calibrada.
- Analisis de contenido en el navegador: al disponer de exportacion ONNX verificada en ORT-Web WASM, se puede ejecutar la clasificacion en cliente sin enviar audio a servidores, util para privacidad en aplicaciones web de musica o podcasts.
- Enriquecimiento de metadatos en produccion de audio: clasificar stems o mezclas para sugerir etiquetas (instrumentos, genero, ambiente) en herramientas de edicion y DAW.
- Investigacion en MIR (Music Information Retrieval): usar el embedding de 384 dimensiones como caracteristica para tareas posteriores (similitud, clustering, recomendacion) sin reentrenar el extractor.
- Deteccion de eventos en archivos largos: procesar grabaciones de hasta varios minutos (verificado con 300 s) puntuando el audio completo, util para triaje de grandes volumenes de audio antes de un analisis mas fino.
- Despliegue en dispositivos de bajos recursos: al ser un modelo CNN compacto exportado a ONNX y ejecutable en CPU con cuatro hilos, encaja en entornos sin GPU para clasificacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de equivalencia de la conversion ONNX (error maximo de score 2,03e-6, error de embedding 4,17e-6, coseno minimo 0,999999999993, top-1 y top-5 coincidentes con la referencia). El nombre del checkpoint (`mn04_as_mAP_432`) sugiere un mAP de AudioSet de 0,432 para la variante mn04, pero no se confirma como benchmark formal en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el grafo ONNX pesa aproximadamente 3,97 MB en float32, por lo que el uso de memoria es muy bajo (unos pocos cientos de MB incluyendo runtime y buffers de activaciones).
- GPU recomendadas: no se especifican; el modelo esta verificado en CPU con ONNX Runtime (cuatro hilos). Cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podria ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del grafo; tambien en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, version 1.23.2 verificada), ORT-Web 1.23.2 con WASM en navegador (Chromium 150 verificado). No se documenta soporte verificado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles. La verificacion se realizo en CPU con cuatro hilos y Torch 2.13.0+cu130, sin cifras de latencia publicadas. No se verificaron movil, Worker, streaming ni WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientAT mn04 (este) | no disponible (ONNX ~3,97 MB) | mel `[1,128,frames]` dinamico | Audio tagging AudioSet 527 clases | MIT | ONNX en HF, verificado |
| EfficientAT mn10 | no disponible | mel `[1,128,frames]` | Audio tagging AudioSet 527 clases | MIT | PyTorch en repo upstream |
| Otros clasificadores AudioSet (p. ej. PANNs, AST) | no disponible | audio / espectrograma | Audio tagging AudioSet | variable | no disponible en esta informacion |

La informacion proporcionada solo permite comparar con la variante mn10 del mismo proyecto (que es el default del paquete Python original) y menciona que existen otros clasificadores AudioSet sin dar datos concretos. No se dispone de parametros, contexto ni rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Los scores no son confianza calibrada; no deben interpretarse directamente como probabilidades de certeza.
- El embedding de 384 dimensiones no esta alineado a texto (no es CLAP); no sirve para busqueda texto-audio directa.
- No hay segmentacion automatica ni salida de eventos con marcas de tiempo; la entrada se puntua completa y el padding es responsabilidad del usuario.
- Batch fijo a uno: no soporta inferencia por lotes en el grafo exportado.
- El preprocesado mel debe replicarse exactamente en el host (pre-enfasis, STFT 1024, hop 320, 128 bandas Kaldi, log y normalizacion); desviaciones degradan la equivalencia.
- Solo se verifico en CPU con ONNX Runtime 1.23.2 y en Chromium 150 con ORT-Web WASM; no se verificaron movil, Worker, streaming ni WebGPU.
- La licencia MIT cubre el modelo, pero el vocabulario y la ontologia de AudioSet tienen terminos propios de Google (https://research.google.com/audioset/download.html); no se redistribuye audio de AudioSet.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un clasificador, el riesgo se traduce en falsos positivos/negativos segun la distribucion de AudioSet.
- Para uso comercial, la model card cita la licencia MIT del repositorio y una respuesta afirmativa del autor sobre licencia comercial del checkpoint; conviene conservar autoria, LICENSE y avisos de terceros.
- Los consumidores deben fijar el commit de HF y verificar los SHA-256 de cada fichero; una nueva exportacion crea una nueva revision, nunca reemplaza silenciosamente la anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmirlab/efficientat-onnx
- Repositorio upstream EfficientAT: https://github.com/fschmid56/EfficientAT/tree/a425fdce92572e602a1d5634799bd9f1f2efa806
- Codigo de exportacion: https://github.com/openmirlab/efficientat-infer/tree/76472c11454f501aa5b49bd817c3219e394c5865
- Articulo (arXiv): https://arxiv.org/abs/2211.04772
- Licencia MIT upstream: https://github.com/fschmid56/EfficientAT/blob/main/LICENSE
- Comentario del autor sobre licencia comercial: https://github.com/fschmid56/EfficientAT/issues/44#issuecomment-5576247702
- Descarga de AudioSet (ontologia y vocabulario): https://research.google.com/audioset/download.html
