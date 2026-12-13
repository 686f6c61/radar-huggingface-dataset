# OpenVoiceOS-Model-Exports/precise-android-loom

## Resumen

Precise-android-loom es un modelo de deteccion de palabra de activacion (wake word) para el nombre "android", exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Lo desarrolla OpenVoiceOS-Model-Exports y deriva del modelo Precise-lite `android` del repositorio OpenVoiceOS/precise-lite-models. No es un modelo de lenguaje: es un clasificador de audio binario que distingue entre "no-wake" y "wake" a partir de ventanas de muestras de audio.

El modelo se distribuye como tres grafos GGUF complementarios: un extractor de caracteristicas (`precise_frame.gguf`) que convierte 1600 muestras de audio en 13 valores MFCC, un clasificador (`android_classifier.gguf`) que puntua las ultimas 29 tramas (29 x 13 valores), y un grafo de ventana completa (`android_fullwindow.gguf`) que evalua 24000 muestras (1,5 s) en una sola llamada. La libreria asociada es `loom` y el plugin de integracion es `ovos-ww-plugin-loom`.

Es relevante para desarrolladores que trabajan en asistentes de voz de codigo abierto y quieren ejecutar la deteccion de wake word con el runtime loom en lugar de onnxruntime, manteniendo la paridad de puntuaciones con la implementacion de referencia. El modelo tiene 2264 parametros totales, lo que lo situa en la categoria de modelos ultraligeros para inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera Precise-lite (clasificador de audio), exportada como grafos GGUF para loom |
| Parametros totales | 2264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1600 muestras (trama) y 24000 muestras (1,5 s) en el grafo de ventana completa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo detecta la palabra "android", independiente del idioma) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; verificar terminos antes de usar) |
| Formato de pesos | GGUF (tres grafos: `precise_frame.gguf`, `android_classifier.gguf`, `android_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo es una exportacion del Precise-lite `android` de OpenVoiceOS, una red neuronal ligera disenada para deteccion de palabra de activacion en dispositivos con recursos limitados. La arquitectura original Precise-lite combina un extractor de caracteristicas MFCC con un clasificador neuronal compacto; en esta exportacion, el pipeline se divide en grafos GGUF separados que reproducen el flujo completo: extraccion de MFCC por trama y clasificacion sobre una secuencia de tramas.

El flujo de inferencia documentado es: generar una trama por cada 800 muestras nuevas a partir de las ultimas 1600 muestras, y puntuar las ultimas 29 tramas con el clasificador. El grafo de ventana completa ofrece la misma puntuacion en una sola llamada sobre 24000 muestras (1,5 s), a mayor coste por salto. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o muestras, ni sobre tecnicas de ajuste como RLHF o DPO. La model card indica que las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas.

## Capacidades

- Deteccion de palabra de activacion binaria: clasifica audio en "no-wake" o "wake" para la palabra "android".
- Extraccion de caracteristicas MFCC: el grafo `precise_frame.gguf` produce 13 valores MFCC (`m.embed`) a partir de 1600 muestras de audio en coma flotante.
- Clasificacion por secuencia de tramas: el grafo `android_classifier.gguf` puntua las ultimas 29 tramas (29 x 13 valores aplanados).
- Evaluacion de ventana completa: el grafo `android_fullwindow.gguf` procesa 24000 muestras (1,5 s) en una sola llamada.
- Integracion con el ecosistema OpenVoiceOS mediante `ovos-ww-plugin-loom`, que usa los grafos divididos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Deteccion de wake word en asistentes de voz locales: el modelo permite activar un asistente tipo OpenVoiceOS al pronunciar "android", ejecutandose en el dispositivo con el runtime loom y sin dependencia de onnxruntime.
- Sustitucion de onnxruntime en pipelines existentes: al mantener paridad de puntuaciones con el ONNX de origen (verificada en `parity.json`), se puede migrar la inferencia a loom sin recalibrar umbrales de activacion.
- Despliegue en hardware embebido: con 2264 parametros y grafos GGUF ligeros, es adecuado para Raspberry Pi y dispositivos similares donde el coste computacional por trama debe ser minimo.
- Evaluacion de dos estrategias de inferencia: el par de grafos divididos (trama a trama) frente al grafo de ventana completa permite comparar latencia y coste por salto en funcion del presupuesto de computo disponible.
- Pruebas de integracion en el plugin `ovos-ww-plugin-loom`: sirve como modelo de referencia para validar el correcto funcionamiento del plugin y del runtime loom en entornos de desarrollo.
- Investigacion sobre deteccion de wake word ultraligera: util como punto de partida para estudiar el comportamiento de clasificadores Precise-lite exportados a GGUF y comparar con otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la paridad de puntuaciones con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 2264 parametros y grafos GGUF, el modelo cabe en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, GTX 1050 o superior) es mas que suficiente. Para despliegue en servidor no aplica.
- Cabe en GPU consumer: si, en cualquier modelo, y tambien en CPU y en dispositivos embebidos como Raspberry Pi.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; integracion mediante `ovos-ww-plugin-loom`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que el grafo de ventana completa tiene mayor coste por salto que los grafos divididos, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-android-loom | 2264 | 1600 muestras por trama; 24000 muestras (1,5 s) ventana completa | GGUF (loom) | other | Hugging Face |
| Precise-lite `android` (ONNX, origen) | no disponible | misma logica de tramas | ONNX | sin fichero de licencia en el repo de origen | OpenVoiceOS/precise-lite-models |
| Otros modelos Precise-lite de OpenVoiceOS | no disponible | no disponible | ONNX | no disponible | OpenVoiceOS/precise-lite-models |

La comparativa se limita al ecosistema Precise-lite de OpenVoiceOS, ya que no se dispone de datos de otros modelos de wake word en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo detecta la palabra "android"; no es un modelo de lenguaje ni sirve para otras tareas.
- Licencia incierta: la licencia figura como "other" y el repositorio de origen no incluye fichero de licencia; es imprescindible verificar los terminos antes de cualquier uso, incluido el comercial.
- Sin datos de entrenamiento publicados: no se conoce la composicion del dataset ni los posibles sesgos acusticos (idioma, acento, ruido de fondo).
- Riesgo de falsos positivos y negativos inherente a la deteccion de wake word; no se documentan tasas de error en la informacion disponible.
- Dependencia del runtime loom: los grafos estan pensados para `loom-py-rt`; su uso fuera de ese runtime no esta documentado.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No hay informacion sobre cuantizaciones disponibles ni sobre el impacto de reducir precision en la paridad con onnxruntime.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-android-loom
- Repositorio de modelos de origen: OpenVoiceOS/precise-lite-models (referenciado en la model card)
- Plugin de integracion: `ovos-ww-plugin-loom` (referenciado en la model card)
- Fichero de paridad: `parity.json` (incluido en el repositorio)
- Carpeta de exportacion: `export/` (incluida en el repositorio, contiene el script del extractor)
