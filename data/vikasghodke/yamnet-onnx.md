# vikasghodke/yamnet-onnx

## Resumen

YAMNet (Yet Another Audio MobileNet) es un modelo de clasificación de eventos sonoros desarrollado originalmente por Google. Este repositorio concreto, `vikasghodke/yamnet-onnx`, es un espejo sin modificaciones del repositorio `zeropointnine/yamnet-onnx` en el commit `ac2ca3b`, que a su vez contiene una conversion a formato ONNX del modelo original de TensorFlow publicado por Google en Kaggle Models. El autor del espejo lo mantiene unicamente para que las herramientas en navegador de quietchip.com sigan funcionando.

El modelo resuelve la tarea de clasificacion de audio: recibe una forma de onda de audio y devuelve puntuaciones para 521 clases de eventos acusticos (AudioSet ontology), incluyendo sonidos ambientales, musicales, de animales, voces humanas y efectos cotidianos. No es un modelo de lenguaje ni un transformer generativo; es una red convolucional ligera basada en la arquitectura MobileNetV1 adaptada a espectrogramas de audio.

Su relevancia practica radica en que es un clasificador de audio muy eficiente, disenado para ejecutarse en dispositivos con recursos limitados o en el navegador mediante ONNX Runtime Web. La licencia Apache 2.0 facilita su uso comercial e integracion en productos. El repositorio en si no aporta documentacion tecnica adicional: la model card solo indica que es un espejo y muestra el comando de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo MobileNetV1 sobre espectrograma log-mel (no es un transformer) |
| Parametros totales | no disponible (el modelo original YAMNet ronda los 3,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el modelo original usa ventanas de 0,975 s con salto de 0,48 s, dato no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de eventos sonoros, no procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de que se trata de una conversion ONNX del modelo YAMNet de Google. Por conocimiento general del modelo original (no confirmado en los datos de esta ficha), YAMNet es una red convolucional profunda basada en MobileNetV1 con separables en profundidad, que opera sobre espectrogramas log-mel calculados a partir de audio a 16 kHz. La conversion se realizo con `tf2onnx` a partir del SavedModel de TensorFlow, segun el comando incluido en la model card.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de las clases ni si hubo ajuste fino posterior. Tampoco se documentan innovaciones tecnicas adicionales en este repositorio. Al ser un espejo sin cambios, cualquier detalle tecnico debe consultarse en la documentacion del modelo original de Google y en el repositorio de origen `zeropointnine/yamnet-onnx`.

## Capacidades

- Clasificacion de eventos sonoros en 521 clases de la ontologia AudioSet (el numero de clases corresponde al modelo original de Google; no se confirma explicitamente en la informacion del repositorio).
- Procesamiento de audio en formato de forma de onda, apto para inferencia en navegador mediante ONNX Runtime Web.
- Deteccion de sonidos ambientales, musicales, de animales, voces y efectos cotidianos.
- Ejecucion ligera en entornos con recursos limitados gracias a la arquitectura MobileNet.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Moderacion de audio en plataformas: clasificar clips subidos por usuarios para detectar contenido sensible (gritos, musica con derechos, ruido) antes de publicacion, aprovechando la inferencia ligera en servidor o navegador.
- Herramientas web interactivas de analisis de sonido: el propio autor mantiene el espejo para que las herramientas en navegador de quietchip.com sigan operativas, lo que demuestra su uso para demos de clasificacion en tiempo real sin backend.
- Etiquetado automatico de archivos de audio: procesar bibliotecas de efectos de sonido o grabaciones de campo y asignar etiquetas de evento para facilitar la busqueda y organizacion.
- Monitorizacion ambiental con dispositivos de bajo consumo: integrar el modelo ONNX en Raspberry Pi u otros dispositivos embebidos para detectar eventos acusticos (cristales rotos, alarmas, fauna) en tiempo real.
- Preprocesado en pipelines de datos de audio: filtrar o enriquecer grandes volumenes de audio antes de tareas posteriores como transcripcion o analisis musical.
- Educacion y prototipado: servir como ejemplo accesible de conversion TensorFlow a ONNX y de despliegue de clasificadores de audio en navegador para cursos y talleres.
- Accesibilidad: detectar eventos sonoros relevantes (timbre, alarma, llanto) y generar avisos visuales para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de un modelo CNN de pocos millones de parametros, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integrada y GPU consumer como RTX 3060 o superiores sin problema.
- Cabe en cualquier GPU consumer: si, incluidas GTX 1050, RTX 2050 y similares.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), posible conversion a otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Clases | Formato | Licencia |
|---|---|---|---|---|---|
| YAMNet (este espejo ONNX) | CNN MobileNet sobre log-mel | no disponible | 521 (modelo original) | ONNX | Apache 2.0 |
| PANNs (CNN14) | CNN sobre log-mel | no disponible | 527 (AudioSet) | PyTorch | MIT (segun proyecto original) |
| AST (Audio Spectrogram Transformer) | Transformer sobre espectrograma | no disponible | 527 (AudioSet) | PyTorch | BSD-3 (segun proyecto original) |

Los datos de los modelos alternativos corresponden a sus proyectos originales y no se confirman en la informacion proporcionada para esta ficha; deben verificarse en sus respectivas paginas. No se dispone de comparativas de rendimiento numericas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; no hay soporte ni mantenimiento documentado por parte del autor del espejo.
- La model card no documenta sesgos, tasas de error ni limitaciones del modelo original; deben consultarse en la documentacion de Google.
- Riesgo de confusion entre clases acusticas similares inherente al modelo original; no cuantificado en la informacion disponible.
- No procesa lenguaje ni texto; cualquier uso que requiera comprension semantica del audio (transcripcion, resumen) queda fuera de su alcance.
- La licencia Apache 2.0 permite uso comercial, pero el autor del espejo remite la atribucion y la licencia al autor original; conviene revisar los terminos del modelo de Google en Kaggle Models.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB segun la informacion de Hugging Face, lo que sugiere que los pesos podrian no estar subidos o no ser accesibles; verificar antes de depender de el en produccion.
- Fecha de creacion y actualizacion poco habituales (2026-12-08), lo que puede indicar metadatos inconsistentes; conviene validar la integridad del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vikasghodke/yamnet-onnx
- Repositorio de origen: https://huggingface.co/zeropointnine/yamnet-onnx
- Modelo original de Google en Kaggle Models: https://www.kaggle.com/models/google/yamnet/tensorFlow2/yamnet/1
- Herramientas del autor del espejo original: https://quietchip.com
- Documentacion de tf2onnx: no disponible en la informacion proporcionada.
