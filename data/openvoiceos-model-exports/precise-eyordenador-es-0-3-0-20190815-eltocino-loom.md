# OpenVoiceOS-Model-Exports/precise-eyordenador-es-0-3-0-20190815-eltocino-loom

## Resumen

El modelo `precise-eyordenador-es-0-3-0-20190815-eltocino-loom` es un detector de palabra de activacion (wake word) en espanol, exportado a formato GGUF para su uso con el runtime loom. No es un modelo de lenguaje generativo: se trata de una red neuronal de clasificacion binaria, derivada de un modelo Precise-lite de Mycroft, que decide si un fragmento de audio contiene la frase de activacion "ey ordenador" o no. Lo publica el proyecto OpenVoiceOS bajo el espacio `OpenVoiceOS-Model-Exports`, que reempaqueta modelos de voz para su ecosistema de asistentes.

El modelo original proviene de la coleccion `OpenVoiceOS/precise-lite-models` y lleva la fecha de entrenamiento 2019-08-15 en el nombre. La exportacion convierte el grafo ONNX original en tres grafos GGUF separados: un extractor de caracteristicas MFCC, un clasificador sobre 29 frames y una variante de ventana completa de 1,5 segundos. Su relevancia es practica: permite ejecutar la deteccion de wake word en el runtime loom sin depender de onnxruntime, con paridad de puntuaciones verificada.

El tamano es minimo (2264 parametros en los pesos safetensors reportados), lo que lo hace apto para dispositivos embebidos y ejecucion en CPU. No es un modelo de proposito general ni soporta generacion de texto, razonamiento ni ninguna de las capacidades tipicas de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion binaria tipo Precise-lite (procesado de audio con MFCC y clasificador sobre frames) |
| Parametros totales | 2264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 1,5 s (24000 muestras) en el grafo de ventana completa |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen como grafos GGUF de loom) |
| Idiomas soportados | Espanol (frase de activacion "ey ordenador") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (grafos loom) y safetensors (pesos reportados) |

## Arquitectura y entrenamiento

El modelo sigue el diseno Precise-lite de Mycroft: un pipeline de dos etapas. Primero se extraen coeficientes MFCC del audio (13 valores por frame, calculados a partir de ventanas de 1600 muestras, es decir, un frame por cada 800 muestras nuevas). Despues, un clasificador recibe los ultimos 29 frames aplanados (29 x 13 valores) y produce una salida de dos clases: `not-wake` y `wake`. La exportacion a loom separa estas dos etapas en grafos GGUF independientes (`precise_frame.gguf` para el extractor y `<modelo>_classifier.gguf` para el clasificador) y anade un grafo de ventana completa (`<modelo>_fullwindow.gguf`) que calcula la misma puntuacion en una sola llamada a partir de 24000 muestras (1,5 s), con mayor coste por paso.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino especifico. La model card indica que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el extractor MFCC de sonopy, y que el fichero `parity.json` recoge las diferencias medidas; la carpeta `export/` contiene el script de extraccion. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal, ya que no es un modelo generativo.

## Capacidades

- Deteccion de palabra de activacion: clasifica audio en dos clases (`not-wake`, `wake`) para la frase "ey ordenador" en espanol.
- Extraccion de caracteristicas MFCC: el grafo `precise_frame.gguf` genera 13 valores MFCC por frame a partir de 1600 muestras de audio en coma flotante.
- Clasificacion por frames: el grafo clasificador puntua los ultimos 29 frames (29 x 13 valores aplanados).
- Clasificacion de ventana completa: el grafo `fullwindow.gguf` puntua 24000 muestras (1,5 s) en una sola llamada.
- Integracion con el plugin de OpenVoiceOS: `ovos-ww-plugin-loom` consume los grafos separados para la deteccion en tiempo real.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues mas alla de la frase entrenada.

## Casos de uso

- Activacion por voz en asistentes domoticos: el modelo detecta la frase "ey ordenador" en audio continuo y dispara el asistente; su tamano minimo permite ejecutarlo en una Raspberry Pi o un dispositivo embebido sin GPU.
- Sustitucion de onnxruntime en el ecosistema OpenVoiceOS: al estar exportado a GGUF para loom, permite desplegar la deteccion de wake word con el runtime loom manteniendo la paridad de puntuaciones verificada con el modelo ONNX original.
- Procesamiento en local con privacidad: al ejecutarse en el dispositivo, el audio no sale del equipo, lo que resulta adecuado para entornos donde no se permite enviar audio a la nube.
- Deteccion de bajo consumo en dispositivos con CPU limitada: con 2264 parametros y una ventana de 1,5 s, el coste computacional por paso es minimo, apto para sistemas con restricciones de energia.
- Prototipado de interfaces de voz en espanol: util para experimentar con pipelines de wake word sobre loom antes de integrar un reconocedor de voz completo.
- Integracion en pipelines de audio con procesamiento por frames: el uso de grafos separados (frame + clasificador) permite un control fino del flujo de audio en aplicaciones que ya procesan muestras por bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta paridad de puntuaciones con onnxruntime sobre el fichero ONNX de origen usando el extractor MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`. No se proporcionan metricas de precision, recall, tasa de falsos positivos ni latencia.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 2264 parametros y esta pensado para ejecucion en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en dispositivos embebidos.
- Cabe en cualquier GPU consumer y en hardware de muy bajas prestaciones (Raspberry Pi, microcontroladores con capacidad suficiente para el runtime loom).
- Opciones de despliegue: runtime loom (`loom-py-rt`) y el plugin `ovos-ww-plugin-loom` de OpenVoiceOS. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-eyordenador-es-0-3-0-20190815-eltocino-loom | 2264 | 1,5 s (24000 muestras) | GGUF (loom) | other | Hugging Face (OpenVoiceOS-Model-Exports) |
| Modelo Precise-lite original `eyordenador-es-0.3.0-20190815-eltocino` | no disponible | no disponible | ONNX | other (sin fichero de licencia) | Repositorio OpenVoiceOS/precise-lite-models |
| Otros modelos Precise-lite de OpenVoiceOS | no disponible | no disponible | ONNX | other | Repositorio OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia ambigua: el repositorio de origen no incluye fichero de licencia y la model card advierte explicitamente de que hay que comprobar sus terminos antes de usarlo; no se garantiza el uso comercial.
- Modelo especifico de una unica frase: solo detecta "ey ordenador" en espanol; no generaliza a otras frases ni idiomas.
- Sin datos de entrenamiento publicados: no se puede evaluar la cobertura de acentos, ruido de fondo ni condiciones acusticas adversas.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario de wake word; no se reportan tasas de error.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; usarlo fuera de la deteccion de wake word no tiene sentido.
- Dependencia del runtime loom y del plugin `ovos-ww-plugin-loom` para el flujo de inferencia previsto.
- Sin informacion sobre sesgos acusticos (genero, edad, dialecto) del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-eyordenador-es-0-3-0-20190815-eltocino-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Proyecto OpenVoiceOS: https://github.com/OpenVoiceOS
- Plugin de wake word para loom: https://github.com/OpenVoiceOS/ovos-ww-plugin-loom
- Runtime loom (`loom-py-rt`): no disponible en la informacion proporcionada
- Precise de Mycroft: https://github.com/MycroftAI/mycroft-precise
- Extractor MFCC sonopy: https://github.com/MycroftAI/sonopy
