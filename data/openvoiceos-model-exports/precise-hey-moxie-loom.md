# OpenVoiceOS-Model-Exports/precise-hey-moxie-loom

## Resumen

Precise `hey_moxie` para loom es un modelo de deteccion de palabra de activacion (wake word) exportado al formato GGUF para su uso con el runtime `loom-py-rt`. Lo publica la organizacion OpenVoiceOS-Model-Exports, que convierte modelos de la familia Mycroft Precise-lite a grafos GGUF ejecutables en el motor loom. El modelo original, `hey_moxie`, procede del repositorio OpenVoiceOS/precise-lite-models y esta pensado para detectar la frase de activacion "hey moxie" en flujos de audio en tiempo real.

No se trata de un modelo de lenguaje generativo: es un clasificador binario de audio que distingue entre "no wake" y "wake" a partir de caracteristicas MFCC. El repositorio contiene tres grafos: un extractor de caracteristicas por trama (1600 muestras de entrada, 13 valores MFCC de salida), un clasificador sobre las ultimas 29 tramas y un grafo de ventana completa de 1,5 segundos (24000 muestras). Su relevancia es practica para asistentes de voz open source: permite integrar deteccion de wake word en el ecosistema OVOS con un runtime ligero y con paridad verificada frente a onnxruntime.

El modelo es muy pequeno (2264 parametros en safetensors) y esta disenado para ejecutarse en dispositivos con recursos limitados, como Raspberry Pi o sistemas embebidos, dentro de un pipeline de voz que necesita baja latencia por trama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio Precise-lite (red neuronal sobre caracteristicas MFCC), exportado como grafos GGUF para loom |
| Parametros totales | 2264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1,5 s (24000 muestras) para el grafo de ventana completa, y 29 tramas en el clasificador |
| Tipos de cuantizacion | no disponible (el repo solo indica formato GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | no disponible (deteccion de una frase concreta, "hey moxie") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; hay que revisar sus terminos) |
| Formato de pesos | GGUF (grafos loom); el repo incluye `parity.json` y carpeta `export/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Precise-lite de Mycroft: un extractor de caracteristicas que calcula 13 coeficientes MFCC a partir de ventanas de 1600 muestras de audio, seguido de un clasificador que puntua las ultimas 29 tramas y devuelve dos valores de salida (`[not-wake, wake]`). La exportacion a loom separa el pipeline en grafos independientes: `precise_frame.gguf` para la extraccion de MFCC, `hey_moxie_classifier.gguf` para la clasificacion sobre tramas y `hey_moxie_fullwindow.gguf` para una inferencia directa sobre 24000 muestras (1,5 s).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de ejemplos, la composicion de negativos ni si se aplicaron tecnicas de aumento de datos o regularizacion. La model card unicamente documenta el proceso de exportacion y la paridad numerica: los scores coinciden con onnxruntime sobre el fichero ONNX de origen usando los MFCC de sonopy, y `parity.json` recoge las diferencias medidas. No se mencionan fases de RLHF ni ajuste fino adicional en esta exportacion.

## Capacidades

- Deteccion de palabra de activacion binaria: clasifica audio en "no wake" o "wake" para la frase "hey moxie".
- Extraccion de caracteristicas MFCC: el grafo `precise_frame.gguf` genera 13 valores MFCC por trama a partir de 1600 muestras.
- Clasificacion por tramas: el clasificador puntua las ultimas 29 tramas para producir un score de activacion.
- Inferencia de ventana completa: el grafo `hey_moxie_fullwindow.gguf` devuelve el mismo score en una sola llamada sobre 1,5 s de audio, con mayor coste por salto.
- Integracion con OVOS: el plugin `ovos-ww-plugin-loom` consume los grafos divididos para deteccion en tiempo real.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Asistentes de voz open source: integrar la deteccion de "hey moxie" en un asistente basado en OVOS usando `ovos-ww-plugin-loom`, con los grafos divididos para minimizar el coste por trama.
- Dispositivos embebidos y de bajo consumo: al tener 2264 parametros y formato GGUF, puede ejecutarse en Raspberry Pi u otros SoC con CPU, manteniendo el consumo de memoria bajo.
- Pipelines de voz en tiempo real: generar una trama cada 800 muestras nuevas a partir de las ultimas 1600, y puntuar las ultimas 29 tramas para obtener activacion con latencia controlada.
- Kioscos y electrodomesticos con activacion por voz: deteccion local de la frase de activacion sin enviar audio a la nube, reduciendo coste y mejorando la privacidad.
- Investigacion en wake word: servir como referencia de paridad frente a onnxruntime (via `parity.json`) para validar exportaciones a otros runtimes.
- Prototipado de asistentes personalizados: usar el grafo de ventana completa para validar rapidamente el comportamiento del detector sobre ficheros de audio de 1,5 s antes de pasar al modo por tramas.
- Sustitucion de motores de wake word en produccion: migrar de ONNX a loom manteniendo los scores, segun la paridad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad numerica con onnxruntime sobre el ONNX de origen usando los MFCC de sonopy, cuyas diferencias medidas se recogen en `parity.json`.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo de 2264 parametros disenado para CPU. El consumo de memoria es minimo (del orden de kilobytes para los pesos, mas el buffer de audio).
- GPU recomendadas: no necesarias; puede ejecutarse en CPU. No se documentan requisitos de GPU.
- GPU de consumo: irrelevante para este modelo; cualquier CPU moderna es suficiente.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; plugin `ovos-ww-plugin-loom` para OVOS.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el grafo de ventana completa tiene mayor coste por salto que los grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-moxie-loom | 2264 | Audio (MFCC, ventana 1,5 s) | GGUF (loom) | other | Hugging Face |
| Mycroft Precise-lite `hey_moxie` (origen) | no disponible | Audio (MFCC) | ONNX | no disponible (sin fichero de licencia) | OpenVoiceOS/precise-lite-models |
| Otros wake word engines (p. ej. openWakeWord, Porcupine) | no disponible | Audio | varios | varias | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo detecta la frase "hey moxie"; no sirve para otras frases ni para tareas generativas.
- Licencia incierta: el repositorio de origen no incluye fichero de licencia y la ficha indica "other"; es imprescindible revisar los terminos antes de cualquier uso comercial.
- Sin datos de entrenamiento publicados: se desconoce la composicion del dataset, los acentos y las condiciones acusticas cubiertas, lo que dificulta evaluar sesgos o robustez.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario sobre MFCC, puede activarse con audio similar o fallar en entornos ruidosos; no se documentan tasas de error.
- Dependencia del runtime: requiere `loom-py-rt` y, para OVOS, el plugin `ovos-ww-plugin-loom`; no es un modelo portable a otros runtimes sin conversion.
- Paridad condicionada: la equivalencia con onnxruntime se ha medido con los MFCC de sonopy; otras implementaciones de MFCC pueden dar scores distintos.
- Sin soporte multilingue declarado: la frase de activacion es en ingles y no se documentan variantes.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-moxie-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- OpenVoiceOS (organizacion): https://huggingface.co/OpenVoiceOS
- Mycroft Precise (proyecto original): no disponible en la informacion proporcionada
- Paper o blog de loom / loom-py-rt: no disponible en la informacion proporcionada
