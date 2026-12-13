# OpenVoiceOS-Model-Exports/precise-christopher-loom

## Resumen

Precise `christopher` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Se trata de la conversion del modelo Precise-lite `christopher`, originalmente publicado por OpenVoiceOS en el repositorio `precise-lite-models`, a grafos GGUF ejecutables por el motor loom. No es un modelo de lenguaje generativo: es un clasificador binario de audio que distingue entre "no activacion" y "activacion" de la palabra clave `christopher`.

El modelo resuelve un problema muy concreto en el ecosistema de asistentes de voz: la deteccion local y de baja latencia de una palabra de activacion sin depender de servicios en la nube. Al estar empaquetado como grafos GGUF, puede ejecutarse en el runtime loom, lo que facilita su integracion en entornos embebidos y aplicaciones de voz open source como las del ecosistema OpenVoiceOS.

La relevancia de esta ficha es acotada: se trata de un artefacto de exportacion (el repositorio tiene 0 descargas y 0 likes en el momento de la consulta) con un tamano de repo de 0.0 GB y 2264 parametros en safetensors. Es util para desarrolladores que quieran integrar el wake word `christopher` en pipelines basados en loom, pero no constituye un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de audio (Precise-lite), exportada como grafos GGUF para loom |
| Parametros totales | 2264 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 24000 muestras (1.5 s) en el grafo full-window |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (depende de la palabra de activacion, no del idioma) |
| Licencia | other (el repositorio fuente no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) y safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite, un diseno compacto de deteccion de palabras de activacion basado en caracteristicas MFCC y una red neuronal ligera. La exportacion a loom se divide en tres grafos GGUF: `precise_frame.gguf`, que toma 1600 muestras float y produce 13 valores MFCC; `christopher_classifier.gguf`, que recibe los ultimos 29 frames de 13 coeficientes en formato plano y devuelve las puntuaciones [not-wake, wake]; y `christopher_fullwindow.gguf`, que procesa una ventana completa de 24000 muestras (1.5 s) y devuelve directamente las puntuaciones.

El flujo de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar los ultimos 29 frames con el clasificador. El grafo full-window ofrece la misma puntuacion en una sola llamada, a mayor coste por salto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje y la model card no lo detalla.

## Capacidades

- Deteccion de palabra de activacion binaria: clasifica audio en [not-wake, wake] para la palabra `christopher`.
- Extraccion de caracteristicas MFCC: el grafo `precise_frame` genera 13 coeficientes MFCC a partir de muestras de audio.
- Inferencia por frames: permite un procesamiento incremental con un frame por cada 800 muestras nuevas.
- Inferencia de ventana completa: el grafo full-window procesa 1.5 s de audio en una sola llamada.
- Paridad verificada: las puntuaciones coinciden con onnxruntime sobre el ONNX fuente con MFCC de sonopy, segun `parity.json`.
- Integracion con loom: disenado para el runtime `loom-py-rt` y el plugin `ovos-ww-plugin-loom`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Deteccion de wake word en asistentes de voz locales: el modelo clasifica audio en tiempo real para activar el asistente cuando se pronuncia `christopher`, sin enviar audio a la nube, gracias a su tamano reducido y a la inferencia por frames.
- Integracion en el ecosistema OpenVoiceOS: el plugin `ovos-ww-plugin-loom` utiliza los grafos divididos para alimentar el pipeline de activacion de OVOS con puntuaciones de wake word.
- Dispositivos embebidos y de bajo consumo: con 2264 parametros y formato GGUF, el modelo puede ejecutarse en hardware limitado donde un modelo de lenguaje no cabria.
- Procesamiento incremental de audio en streaming: el esquema de un frame por cada 800 muestras permite evaluar la activacion de forma continua con baja latencia.
- Validacion y pruebas de paridad: el grafo full-window y `parity.json` permiten comparar resultados frente a onnxruntime en tareas de verificacion de exportaciones.
- Prototipado de pipelines de voz: desarrolladores que experimentan con loom pueden usar este modelo como componente de activacion en demos y pruebas de concepto.
- Investigacion sobre deteccion de palabras clave: sirve como referencia compacta para estudiar el comportamiento de Precise-lite en formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que las puntuaciones coinciden con onnxruntime sobre el ONNX fuente usando MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`, pero no se proporcionan cifras de precision, recall ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; con 2264 parametros y un repo de 0.0 GB, la huella de memoria es minima.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion ligera, probablemente en CPU o hardware embebido.
- Cabe en GPU de consumo: si, por su tamano reducido, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; el plugin `ovos-ww-plugin-loom` para el ecosistema OpenVoiceOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de wake word comparables (parametros, contexto, rendimiento o licencia) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia ambigua: la licencia figura como `other` y el repositorio fuente no incluye fichero de licencia; es necesario revisar sus terminos antes de cualquier uso, especialmente comercial.
- Ambito muy restringido: solo detecta la palabra `christopher`; no es un modelo de proposito general ni admite otras tareas.
- Sin datos de rendimiento: no hay cifras publicadas de precision, recall, falsos positivos ni latencia, lo que dificulta evaluar su calidad en produccion.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario de audio, puede activarse con sonidos similares o no detectar la palabra en condiciones de ruido; no se documentan tasas de error.
- Dependencia del runtime: requiere loom (`loom-py-rt`) y los grafos GGUF especificos; no es directamente usable con otras herramientas sin conversion.
- Idiomas no documentados: el comportamiento depende de la pronunciacion de la palabra clave y no se especifican condiciones linguisticas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-christopher-loom
- Repositorio fuente de modelos Precise-lite: OpenVoiceOS/precise-lite-models (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
