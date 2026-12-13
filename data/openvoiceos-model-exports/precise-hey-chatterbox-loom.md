# OpenVoiceOS-Model-Exports/precise-hey-chatterbox-loom

## Resumen

`precise-hey-chatterbox-loom` es un modelo de deteccion de palabra de activacion (wake word) para la frase "hey_chatterbox", exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Lo publica la organizacion OpenVoiceOS-Model-Exports y deriva del modelo original `hey_chatterbox` de la familia Mycroft Precise-lite, alojado en el repositorio OpenVoiceOS/precise-lite-models. No es un modelo de lenguaje: es un clasificador binario de audio que distingue entre "no activacion" y "activacion".

El modelo se distribuye como tres grafos GGUF complementarios: un extractor de caracteristicas MFCC que convierte ventanas de 1600 muestras de audio en 13 coeficientes, un clasificador que evalua los ultimos 29 frames (29 x 13 valores) y un grafo de ventana completa que puntua directamente 24000 muestras (1,5 segundos) de audio en una sola llamada. Esta separacion permite al plugin `ovos-ww-plugin-loom` reutilizar el extractor frame a frame y solo invocar el clasificador por cada nuevo frame, reduciendo el coste computacional.

Su relevancia es practica para el ecosistema OpenVoiceOS: ofrece una ruta de despliegue en GGUF con paridad verificada frente a onnxruntime sobre el ONNX original, lo que facilita integrar la deteccion de wake word en entornos donde ya se usa el runtime loom. El modelo es extremadamente pequeno (2264 parametros declarados en safetensors) y el repositorio ocupa 0,0 GB, por lo que su huella es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio sobre caracteristicas MFCC (Mycroft Precise-lite), exportado como grafos GGUF para loom |
| Parametros totales | 2264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 1600 muestras por frame, clasificacion sobre 29 frames (ventana completa de 24000 muestras, 1,5 s) |
| Tipos de cuantizacion | No disponible (se distribuyen grafos GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | No disponible (modelo acustico de wake word, independiente de idioma en la practica) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; hay que verificar sus terminos antes de usar) |
| Formato de pesos | GGUF (`precise_frame.gguf`, `hey_chatterbox_classifier.gguf`, `hey_chatterbox_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mycroft Precise-lite, un detector de palabra de activacion ligero que opera sobre caracteristicas acusticas MFCC en lugar de sobre audio crudo. El pipeline se compone de dos etapas: primero se extraen 13 coeficientes MFCC de cada ventana de 1600 muestras (salida `m.embed` del grafo `precise_frame.gguf`), y despues un clasificador toma los ultimos 29 frames aplanados (29 x 13 = 377 valores) y produce dos logits [not-wake, wake] mediante `m.speech2class.infer`. Existe ademas un grafo de ventana completa que realiza ambas etapas en una sola llamada sobre 24000 muestras.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de negativos ni si se aplicaron tecnicas de aumento de datos o calibracion. La model card unicamente documenta el proceso de exportacion: la verificacion de paridad frente a onnxruntime usando los MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`, y el script de extraccion en la carpeta `export/`. No se mencionan fases de ajuste fino adicionales ni innovaciones como decodificacion especulativa.

## Capacidades

- Deteccion de la palabra de activacion "hey_chatterbox" en audio en streaming.
- Extraccion de caracteristicas MFCC (13 coeficientes) por frame de 1600 muestras.
- Clasificacion incremental frame a frame reutilizando el extractor, o clasificacion de ventana completa de 1,5 segundos en una sola llamada.
- Integracion con el plugin `ovos-ww-plugin-loom` para pipelines de voz de OpenVoiceOS.
- Paridad funcional verificada con onnxruntime sobre el modelo ONNX original.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un clasificador acustico binario.
- No dispone de capacidades multilingues declaradas.

## Casos de uso

- Asistentes de voz locales: el modelo se integra como etapa de activacion en un asistente OpenVoiceOS, detectando "hey_chatterbox" antes de enviar el audio al motor de reconocimiento de voz, con una huella de 2264 parametros que permite ejecutarlo en dispositivos de bajos recursos.
- Dispositivos embebidos y Raspberry Pi: al distribuirse como GGUF y requerir solo unos pocos miles de parametros, cabe en hardware sin GPU y se ejecuta en CPU con el runtime loom.
- Sustitucion de onnxruntime en produccion: equipos que ya usan loom pueden reemplazar la inferencia ONNX por estos grafos manteniendo la paridad de puntuaciones documentada en `parity.json`.
- Procesamiento de audio en streaming: el uso recomendado (un frame por cada 800 muestras nuevas, clasificando los ultimos 29 frames) encaja en pipelines de captura continua con latencia acotada.
- Prototipado de wake words personalizadas: el script de extraccion incluido en `export/` sirve de referencia para exportar otros modelos Precise-lite a GGUF.
- Automatizacion de hogar por voz: activacion de rutinas domoticas mediante la frase clave sin depender de servicios en la nube.
- Investigacion en deteccion de palabras clave: modelo de referencia minimo para comparar pipelines MFCC + clasificador frente a alternativas mas pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad de puntuaciones frente a onnxruntime con los MFCC de sonopy, cuantificada en el fichero `parity.json`, pero no se proporcionan los valores concretos ni datos de precision, recall o tasa de falsos positivos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU dado su tamano (2264 parametros, repositorio de 0,0 GB).
- GPU recomendadas: no se especifican; cualquier GPU es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo y en practicamente cualquier SoC, incluidos dispositivos embebidos.
- Opciones de despliegue: runtime `loom-py-rt` con los grafos GGUF; el plugin `ovos-ww-plugin-loom` gestiona el uso de los grafos divididos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste por hop es menor con los grafos divididos que con el grafo de ventana completa, segun la model card, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precise-hey-chatterbox-loom | 2264 | Audio 16 kHz, ventanas de 1600 muestras | GGUF (loom) | other | Hugging Face |
| hey_chatterbox original (OpenVoiceOS/precise-lite-models) | No disponible | Audio, mismas ventanas | ONNX | Sin fichero de licencia | Hugging Face |
| Otros modelos Precise-lite de OpenVoiceOS | No disponible | Audio | ONNX | Sin fichero de licencia | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la paridad declarada frente al ONNX original.

## Limitaciones y advertencias

- Licencia "other": el repositorio de origen no incluye fichero de licencia, por lo que los terminos de uso comercial no estan claros y deben verificarse antes de cualquier despliegue en produccion.
- Modelo especifico para una unica frase ("hey_chatterbox"); no detecta otras palabras de activacion.
- Sensibilidad a las condiciones acusticas: al ser un detector clasico sobre MFCC, el rendimiento puede degradarse con ruido de fondo, reverberacion o microfonos distintos de los usados en el entrenamiento original, aunque no se aportan datos al respecto.
- Riesgo de falsos positivos y falsos negativos inherente a los clasificadores de wake word; no se publican tasas de error.
- Sin informacion sobre sesgos acusticos (acentos, idiomas, genero de voz) ni sobre la composicion del dataset de entrenamiento.
- Dependencia del runtime loom: no es directamente utilizable en frameworks como PyTorch o ONNX sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-chatterbox-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Proyecto Mycroft Precise: https://github.com/MycroftAI/mycroft-precise
- Proyecto OpenVoiceOS: https://github.com/OpenVoiceOS
- Plugin de wake word loom: https://github.com/OpenVoiceOS/ovos-ww-plugin-loom (referenciado en la model card)
