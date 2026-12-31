# pictograph/parseq-reader-s

## Resumen

PARSeq-Reader-S es un modelo de reconocimiento de texto en imagenes (text recognition / image-to-text) basado en la arquitectura PARSeq Small y distribuido por Pictograph bajo su organizacion Pictograph Research. Convierte recortes de imagen que contienen texto en cadenas de caracteres, una tarea clasica de vision por computador aplicable a lectura de matrículas, carteles, etiquetas o lineas de documentos.

El modelo se publica exclusivamente en formato ONNX con precision FP32 y un `config.json` asociado, lo que permite ejecutarlo tanto con el SDK de Pictograph (que encapsula el preprocesado y el postprocesado especificos de la arquitectura) como con ONNX Runtime directamente. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo pequeno, adecuado para inferencia en CPU o en GPU de gama baja.

Su relevancia practica radica en que ofrece un pipeline de reconocimiento de texto ya entrenado y empaquetado para despliegue, con metricas declaradas por el autor: 72,7 % de accuracy y 6,1 % de caracteres erroneos sobre el conjunto de evaluacion. No es un modelo de lenguaje: no genera texto libre ni soporta contextos largos; su ambito es estrictamente la transcripcion de texto contenido en imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq Small (reconocimiento de texto en imagenes, familia PARSeq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no gestiona contexto textual) |
| Tipos de cuantizacion | FP32 (unica precision publicada; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0) |
| Formato de pesos | ONNX (`parseq-reader-s.onnx`) + `config.json` |
| Tamano del repositorio | ~0,1 GB |
| Version | 1.0.0 |
| Tarea (pipeline) | image-to-text |
| Precision | FP32 |
| Entrada | tensor NCHW float32 (tamano de entrada y normalizacion definidos en `config.json`) |
| Salida | texto reconocido por region, con caja delimitadora en pixeles de la imagen original y confianza (via SDK) |

## Arquitectura y entrenamiento

PARSeq es una arquitectura de reconocimiento de texto escena (scene text recognition) basada en transformers encoder-decoder con permutaciones de contexto para el entrenamiento autoregresivo no autoregresivo-paralelo. La variante publicada aqui es PARSeq Small, distribuida como grafo ONNX con precision FP32 y acompannada de un archivo de configuracion que fija el tamano de entrada y la normalizacion.

Los hiperparametros de entrenamiento declarados en la model card son: un conjunto de 55.715 imagenes, 20 epocas, tamano de lote (batch size) de 64 y tasa de aprendizaje 0,0002. No se especifica en la informacion disponible la composicion del dataset, si hubo aumento de datos, ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla el numero de parametros ni el presupuesto computacional de entrenamiento.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text): transcribe cadenas de caracteres contenidas en recortes o regiones de imagen.
- Deteccion por region con cajas delimitadoras: a traves del SDK de Pictograph, devuelve predicciones con `bounding_box` en pixeles de la imagen fuente y un `confidence` por prediccion.
- Preprocesado y postprocesado incluidos en el SDK: `load_model(..., task="text_recognition")` aplica la normalizacion y la decodificacion especificas de PARSeq.
- Ejecucion local con ONNX Runtime: es posible cargar el grafo con `onnxruntime.InferenceSession` y ejecutar inferencia sobre lotes de recortes preprocesados manualmente (la decodificacion debe implementarse por cuenta del usuario).
- Despliegue gestionado: Pictograph ofrece prueba en navegador, API alojada y despliegue como endpoint siempre activo.
- No soporta: generacion de texto libre, razonamiento, codigo, matematicas, tool calling, agentes, multimodalidad audio, ni conversacion multi-turno.

## Casos de uso

- Lectura de matriculas y rotulos en imagenes de trafico: el modelo transcribe la cadena de caracteres de cada recorte de placa; con el SDK se obtienen cajas y confianza, lo que permite filtrar por umbral las lecturas dudosas en un pipeline de control de accesos o peajes.
- Digitalizacion de etiquetas y envases: en inspeccion de producto o logistica, se recortan las etiquetas y se transcriben codigos y nombres para poblar un registro; el modelo pequeno (repo de 0,1 GB) se ejecuta en el mismo equipo de captura.
- Extraccion de texto en documentos escaneados por lineas: segmentada la pagina en lineas o campos, PARSeq-Reader-S las transcribe una a una para alimentar un posterior postprocesado con reglas o un modelo de lenguaje.
- Verificacion de series y numeros de lote en fabricacion: en una linea industrial, la camara captura el codigo impreso y el modelo lo compara contra la orden de fabricacion; su ejecucion por ONNX Runtime en CPU permite desplegarlo en un PC industrial sin GPU.
- Indexacion de carteles y senalizacion: para catalogar imagenes de archivo fotografico, se detectan regiones de texto y se transcriben para generar metadatos de busqueda.
- Prototipado rápido sin infraestructura propia: mediante la API alojada o la demo en navegador de Pictograph se pueden evaluar resultados del modelo sobre un lote de imagenes antes de montar el despliegue local.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre el conjunto de evaluacion indicado en el model-index:

| Metrica | Valor | Verificado |
|---|---:|---|
| Accuracy | 72,7 % (0,7271) | no |
| Character errors (CER) | 6,1 % (0,0613) | no |

No se han publicado en la informacion disponible resultados adicionales sobre otros conjuntos de datos (por ejemplo, benchmarks publicos de scene text recognition) ni comparaciones frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con un repositorio de ~0,1 GB en FP32 y arquitectura "small", los requisitos son muy bajos; el modelo cabe holgadamente en una GPU de consumo y practicamente en cualquier GPU con 2-4 GB de VRAM, aunque el dato no se ha publicado.
- Ejecucion en CPU: viable mediante ONNX Runtime con `CPUExecutionProvider`, tal como muestra la model card.
- GPU recomendadas: no se especifican; por tamano del artefacto, cualquier GPU NVIDIA de consumo reciente (RTX 3060 o superior) es suficiente, aunque el dato concreto no esta publicado.
- Ejecucion en GPU de consumo: si, para un modelo de este tamano; modelo concreto no disponible.
- Opciones de despliegue: ONNX Runtime local, SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada de Pictograph y despliegue como endpoint gestionado en Pictograph.
- Latencia y throughput: no disponibles; no se publiска ninguna medicion de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Formato | Licencia | Rendimiento reportado |
|---|---|---|---:|---|---|
| PARSeq-Reader-S (pictograph) | PARSeq Small | no disponible | ONNX (FP32) | CC BY-SA 4.0 | 72,7 % accuracy; CER 6,1 % |
| CRNN / CTC clasico | CNN + RNN + CTC | no disponible | no disponible | variable | no disponible |
| TrOCR (variantes) | Encoder-decoder transformer para OCR | no disponible | PyTorch | MIT (segun version; no verificado aqui) | no disponible |

En la informacion disponible no se han encontrado resultados comparables publicados para modelos alternativos en el mismo conjunto de evaluacion, por lo que no es posible establecer una comparacion cuantitativa directa. La comparativa anterior es meramente estructural y no implica cifras verificadas de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta analisis de sesgos ni de cobertura de dominios (idiomas, fuentes, escenarios de captura). El conjunto de entrenamiento de 55.715 imagenes es reducido, lo que puede limitar la generalizacion a tipografias, iluminaciones o angulos alejados de los vistos en entrenamiento.
- Riesgo de alucinacion: aunque no es un modelo generativo de lenguaje libre, el decodificador puede producir transcripciones incorrectas plausibles, especialmente en caracteres ambiguos (O/0, I/1, S/5). Se recomienda usar el umbral de confianza por prediccion que expone el SDK.
- Contexto e idioma: el modelo no procesa contexto textual ninguno; el idioma o alfabeto soportado no se indica en la model card ("no disponible"), por lo que no debe asumirse cobertura multilingue.
- Riesgo de alucinacion en cascadas: si las salidas se pasan a un modelo de lenguaje posterior, los errores de transcripcion pueden propagarse y amplificarse.
- Licencia: CC BY-SA 4.0 es una licencia de tipo copyleft; exige atribucion y obliga a distribuir las obras derivadas bajo la misma licencia. Si el usuario quiere mantener confidencialidad sobre adaptaciones o modelos derivados, debe evaluar la implicacion legal antes de integrarlo en un producto
- Caveats de produccion: la model card no detalla el tamano de entrada requerido (esta en `config.json`), ni el procedimiento de decodificacion (queda del lado del SDK), ni budget d e latencia; ademas los resultados de benchmark no estan verificados por un tercero.
- Advertencia sobre la salida de ejemplo de la model card: el ejemplo mostrado (clases "car", "person") no corresponde a una salida de reconocimiento de texto y debe interpretarse como ilustrativo del formato de prediccion, no como comportamiento real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/parseq-reader-s
- Ficha en Pictograph: https://pictograph.io/models/pictograph-research/parseq-reader-s
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK: https://pictograph.io/docs
- Guia de inferencia local: https://pictograph.io/docs/local-inference
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Imagen de cabecera del modelo: https://storage.googleapis.com/pictograph-assets/hf/heroes/parseq-reader-s.png?v=554c5b1a5105
