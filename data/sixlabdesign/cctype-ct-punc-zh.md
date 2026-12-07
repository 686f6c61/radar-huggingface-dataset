# SIXlabdesign/cctype-ct-punc-zh

## Resumen

cctype-ct-punc-zh es una conversión a Core ML del modelo de puntuación CT-Transformer de FunASR (Tongyi Lab, Alibaba). Su función es restaurar los signos de puntuación (，。？、) en texto chino que carece de ellos, admitiendo además palabras en inglés intercaladas. No es un modelo generativo: es un clasificador de tokens que asigna a cada token de entrada una de seis clases (desconocido, sin puntuación, coma, punto, interrogación, pausa enumerativa).

El modelo lo publica SIXlabdesign como componente del pipeline de ccVox, una aplicación nativa de dictado para macOS. Se usa como complemento del reconocedor de voz ccvox-seaco-paraformer-zh: el ASR produce texto sin puntuar y este modelo se encarga de segmentarlo. La relevancia es práctica: permite ejecutar la puntuación en local sobre Apple Silicon mediante Core ML, sin depender de servicios en la nube.

El repositorio pesa 0,4 GB e incluye dos variantes de pesos: FP32 (unos 280 MB) y 8 bits con cuantización lineal simétrica (unos 71 MB). La longitud máxima de entrada es de 512 tokens y el modelo base es el CT-Transformer chino-inglés de FunASR con vocabulario de 272.727 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CT-Transformer (transformer para etiquetado de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (L ≤ 512) |
| Tipos de cuantizacion | FP32 y 8 bits (cuantizacion lineal simetrica de pesos, computo en FP32) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |
| Tamano del repositorio | 0,4 GB (FP32 ~280 MB, 8 bits ~71 MB) |
| Pipeline | token-classification |
| Modelo base | iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch |
| Vocabulario | 272.727 entradas (tokens.json, identico al de FunASR) |

## Arquitectura y entrenamiento

El modelo original es un CT-Transformer de FunASR, un transformer encoder disenado para etiquetado de secuencias token a token. La tarea es de clasificacion multiclase: cada token recibe una etiqueta entre seis posibles (0 desconocido, 1 sin puntuacion, 2 coma, 3 punto, 4 interrogacion, 5 pausa enumerativa). El vocabulario combina caracteres chinos y palabras en ingles en minusculas.

La tokenizacion replica el comportamiento de FunASR sin jieba: las secuencias contiguas de caracteres ASCII se tratan como una palabra y cada caracter no ASCII como una palabra independiente. El proceso de inferencia clasifica ventanas de 20 palabras y arrastra la frase incompleta a la ventana siguiente, de forma que el contexto se mantiene entre fragmentos. La conversion a Core ML mantiene el computo en FP32 en ambas variantes; la version de 8 bits solo comprime los pesos. El autor declara que ambas variantes producen una salida identica a la del modelo original de FunASR sobre los textos de referencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Restauracion de puntuacion en texto chino sin puntuar, insertando coma, punto, interrogacion y pausa enumerativa.
- Manejo de palabras en ingles intercaladas en el texto chino.
- Etiquetado a nivel de token con seis clases discretas.
- Procesamiento por ventanas de 20 palabras con arrastre de contexto entre ventanas.
- Inferencia local en macOS sobre Core ML (Apple Silicon y CPUs compatibles).
- No genera texto, no razona, no responde a instrucciones y no soporta tool calling ni agentes.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Puntuacion de transcripciones de dictado: integrado en ccVox tras el reconocedor Paraformer, convierte la salida cruda del ASR en texto legible con comas y puntos, ejecutandose en local en el Mac del usuario.
- Postprocesado de subtitulos generados por ASR: añade puntuacion a ficheros de subtitulos en chino para mejorar la legibilidad antes de publicarlos.
- Limpieza de corpus de voz: en pipelines de datos, normaliza transcripciones sin puntuar procedentes de motores ASR antes de almacenarlas o entrenar otros modelos.
- Preprocesado para traduccion automatica: segmentar y puntuar texto chino sin puntuacion mejora la calidad de sistemas de traduccion que dependen de fronteras de frase.
- Indexacion y busqueda: la puntuacion permite dividir documentos transcritos en frases para motores de busqueda o sistemas de recuperacion (RAG) sobre audio transcrito.
- Aplicaciones de accesibilidad: dictado en tiempo real en macOS con salida puntuada, sin enviar audio ni texto a servidores externos.
- Prototipado en Swift: al ser un .mlpackage, se integra directamente en proyectos Xcode para experimentar con puntuacion en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente afirma que la salida es identica a la del modelo original de FunASR sobre los textos de referencia, sin cifras de precision, recall o F1.

## Requisitos de hardware

- VRAM: no aplica; es un modelo Core ML para macOS, no requiere GPU dedicada.
- Memoria: la variante de 8 bits ocupa unos 71 MB en disco y la FP32 unos 280 MB; la huella en memoria es reducida y apta para equipos con 8 GB de RAM.
- GPU recomendadas: no aplica en el sentido de GPU de servidor; se ejecuta sobre la Neural Engine o la GPU integrada de los chips Apple Silicon (M1 en adelante) y sobre CPU.
- Cabe en cualquier Mac moderno con Apple Silicon; no esta pensado para CUDA ni para GPUs de escritorio NVIDIA.
- Despliegue: Core ML (framework nativo de Apple), integrado en apps Swift/Objective-C. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cctype-ct-punc-zh (este) | CT-Transformer, Core ML | 512 tokens | zh, en | Apache 2.0 | .mlpackage |
| iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch (base) | CT-Transformer, PyTorch | no disponible | zh, en | Apache 2.0 | PyTorch |
| Otros modelos de puntuacion FunASR | CT-Transformer, PyTorch/ONNX | no disponible | zh | Apache 2.0 | PyTorch/ONNX |

La diferencia principal frente al modelo base es el formato: este repositorio ofrece pesos Core ML listos para macOS, mientras que el original requiere PyTorch. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no es util para otros idiomas.
- Solo inserta cuatro signos (，。？、); no genera comillas, parentesis, signos de exclamacion ni otros.
- Es un clasificador de tokens, no un modelo generativo: no comprende instrucciones ni produce texto libre.
- Limite de 512 tokens de entrada por invocacion; textos mas largos deben trocearse.
- Depende de la tokenizacion especifica de FunASR (sin jieba); un tokenizador distinto degradara los resultados.
- Riesgo de errores en fronteras de frase o en texto con mezcla inusual de idiomas; no se documentan tasas de error.
- Ligado al ecosistema Apple: no se puede ejecutar en Linux ni en Windows sin conversion adicional.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantias sobre el modelo convertido.
- El modelo original es obra de Tongyi Lab / FunASR; este repositorio solo realiza la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/SIXlabdesign/cctype-ct-punc-zh
- Modelo base (ModelScope): https://modelscope.cn/models/iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch
- Reconocedor complementario: https://huggingface.co/SIXlabdesign/ccvox-seaco-paraformer-zh
- Repositorio ccVox (scripts de conversion en Tools/punctuation): no disponible como enlace directo en la informacion proporcionada
- FunASR: no disponible como enlace directo en la informacion proporcionada
