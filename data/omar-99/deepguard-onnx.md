# omar-99/deepguard-onnx

## Resumen

Deepguard-onnx es un paquete de dos detectores de deepfakes exportados a ONNX con cuantizacion dinamica int8, publicado por el usuario omar-99 como parte de la plataforma DEEPGUARD AI, un proyecto de fin de grado de la Facultad de Inteligencia Artificial de la Universidad de Menoufia. No se trata de un modelo entrenado desde cero, sino de una reempaquetado de dos checkpoints publicos: `Organika/sdxl-detector` (clasificador de imagen basado en Swin que distingue fotografias reales de imagenes generadas por IA) y `mo-thecreator/Deepfake-audio-detection` (clasificador de audio basado en wav2vec2 que distingue voz real de voz sintetica).

El objetivo del paquete es ofrecer inferencia en CPU sin dependencias de PyTorch ni de GPU, con pesos QInt8 y un peso total de repositorio de aproximadamente 0,4 GB. Los dos ficheros ONNX ocupan unos 95 MB (imagen) y 122 MB (audio), lo que permite desplegar deteccion de contenido sintetico en entornos con recursos limitados.

Es relevante por su enfoque practico de despliegue: cuantizacion int8 restringida a operadores MatMul/Gemm, preprocesado documentado y etiquetas explicitas. Ahora bien, no es un modelo fundacional ni un sistema forense: sus propios autores advierten que las puntuaciones no son probabilidades calibradas y que el detector de imagen no generaliza a manipulaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos clasificadores independientes: Swin Transformer (imagen) y wav2vec2 (audio) |
| Parametros totales | no disponible (no se especifica el recuento de parametros de los checkpoints originales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion, no generacion); audio procesado en ventanas de 4 segundos |
| Tipos de cuantizacion | QInt8 dinamica (`quantize_dynamic`), restringida a MatMul/Gemm; la Conv de patch-embedding permanece en float32 |
| Idiomas soportados | no disponible (el detector de audio se probo con muestras en ingles y arabe) |
| Licencia | other (heredada de los checkpoints de origen; consultar ambas model cards) |
| Formato de pesos | ONNX (int8), con ficheros `*_config.json` y `image_preprocessor_config.json` copiados de los checkpoints originales |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: son exportaciones ONNX de dos checkpoints publicos. El detector de imagen parte de `Organika/sdxl-detector`, un Swin Transformer que clasifica entre fotografia real y imagen generada por IA (etiquetas `{0: artificial, 1: human}`). El detector de audio parte de `mo-thecreator/Deepfake-audio-detection`, un wav2vec2 que clasifica entre voz sintetica y voz real (etiquetas `{0: fake, 1: real}`). Los detalles de dataset, numero de tokens o proceso de alineacion de los checkpoints originales no se documentan en esta model card y quedan fuera del alcance de esta ficha.

La innovacion tecnica del paquete es la cuantizacion: se aplica `onnxruntime.quantization.quantize_dynamic` con pesos QInt8 limitada a los operadores MatMul y Gemm. La capa Conv del patch-embedding del ViT se mantiene en float porque el execution provider de CPU de ONNX Runtime no dispone de kernel ConvInteger. Segun el autor, las salidas int8 se mantienen dentro de aproximadamente un punto respecto al pipeline float32 en PyTorch sobre sus ficheros de prueba.

El preprocesado de imagen es resize a 224x224 con interpolacion bicubica mediante el preprocesador del propio modelo, reescalado 1/255, normalizacion con media y desviacion estandar de ImageNet y formato NCHW float32. El de audio es 16 kHz mono float32, normalizacion por clip a media cero y varianza unitaria, y ventanas de 4 segundos promediadas.

## Capacidades

- Clasificacion binaria de imagen: fotografia real frente a imagen generada por IA (estilo SDXL/Flux).
- Clasificacion binaria de audio: voz real frente a voz sintetica.
- Inferencia en CPU sin GPU mediante ONNX Runtime con `CPUExecutionProvider`.
- Etiquetas y preprocesado documentados y compatibles con los checkpoints de origen.
- Soporte de idiomas en audio: probado con muestras en ingles y arabe (no se declara una lista formal de idiomas).
- No soporta generacion de texto, tool calling, agentes, vision general ni razonamiento multi-paso: son clasificadores, no modelos generativos.

## Casos de uso

- Moderacion de imagenes en plataformas de contenido: integrar `image_int8.onnx` en un pipeline de subida para marcar imagenes potencialmente generadas por IA antes de su publicacion, con inferencia en CPU a bajo coste.
- Verificacion de autenticidad en periodismo: prefiltrar imagenes recibidas de fuentes externas para detectar posibles generaciones sinteticas antes de la revision humana.
- Deteccion de voz sintetica en atencion al cliente: analizar grabaciones de llamadas en ventanas de 4 segundos para senalar posibles voces clonadas o TTS.
- Antifraude en verificacion de identidad por voz: usar el detector de audio como senal adicional en flujos de onboarding telefonico, siempre con revision humana.
- Despliegue en dispositivos sin GPU: al ser ONNX int8 de ~95 MB y ~122 MB, cabe en servidores modestos, contenedores ligeros o equipos de borde con CPU.
- Investigacion academica sobre deteccion de deepfakes: servir como linea base reproducible y ligera para comparar con detectores propios, dado que el preprocesado y las etiquetas estan documentados.
- Filtrado previo en datasets: clasificar lotes de imagenes o audios para separar muestras reales de sinteticas antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta pruebas cualitativas internas:

| Prueba | Resultado declarado |
|---|---|
| Detector de imagen sobre conjunto de comprobacion propio | 18/18 aciertos separando imagenes SDXL/Flux de fotografias reales |
| Detector de audio sobre muestras sinteticas y reales | 4 de 5 muestras sinteticas detectadas (gTTS en/ar, Edge neural ar); 1 voz neural inglesa paso como real; grabacion humana real clasificada correctamente |
| Desviacion int8 frente a float32 (PyTorch) | Aproximadamente 1 punto en los ficheros de prueba del autor |

No se dispone de datos de latencia ni throughput medidos.

## Requisitos de hardware

- VRAM: no requiere GPU; los dos modelos suman unos 217 MB de pesos int8 y pueden ejecutarse en CPU con RAM modesta (estimacion no publicada).
- GPU recomendadas: no aplica; el paquete esta pensado para `CPUExecutionProvider`. Podria ejecutarse en GPU con el provider CUDA de ONNX Runtime, aunque no se documenta ni se ha validado.
- GPU de consumo: irrelevante para el caso de uso previsto; el modelo cabe en cualquier equipo con CPU moderna.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con posibilidad de integrarse en servicios Python, contenedores o aplicaciones de borde.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este paquete frente a alternativas, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| omar-99/deepguard-onnx | Swin + wav2vec2, int8 | no disponible | no aplica | other | ONNX |
| Organika/sdxl-detector | Swin, deteccion de imagen IA | no disponible | no aplica | no disponible | safetensors/PyTorch |
| mo-thecreator/Deepfake-audio-detection | wav2vec2, deteccion de voz sintetica | no disponible | no aplica | no disponible | safetensors/PyTorch |

No se han identificado en la informacion disponible otros detectores comparables con datos publicados de rendimiento.

## Limitaciones y advertencias

- No es una herramienta forense: las puntuaciones son salidas del modelo, no probabilidades calibradas.
- El detector de imagen funciona bien con imagenes SDXL/Flux, pero una recompresion agresiva o un reescalado pueden empujar una foto real hacia la clase artificial.
- El detector de audio fallo con una voz neural inglesa que paso como real; la deteccion de TTS no es exhaustiva.
- No se declara una lista de idiomas soportados; las pruebas se limitan a ingles y arabe.
- La licencia es "other" y se hereda de los checkpoints de origen; es imprescindible revisar ambas model cards antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Al ser una exportacion de terceros, no hay garantia de mantenimiento ni de soporte por parte del autor.
- No debe usarse como unica evidencia en decisiones de moderacion, verificacion o legales sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omar-99/deepguard-onnx
- Checkpoint de imagen de origen: https://huggingface.co/Organika/sdxl-detector
- Checkpoint de audio de origen: https://huggingface.co/mo-thecreator/Deepfake-audio-detection
