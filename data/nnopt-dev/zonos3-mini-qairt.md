# nnopt-dev/ZONOS3-Mini-QAIRT

## Resumen

ZONOS3-Mini-QAIRT es un port del modelo de texto a voz ZONOS3-Mini de Zyphra, junto con su códec ZAC-1, compilado para ejecutarse íntegramente en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850). El trabajo lo ha realizado nnopt (job NN-BB811C) y se ha verificado en un Samsung Galaxy S26+ con Android 16. El repositorio contiene 24 binarios de contexto de Qualcomm QNN en fp16 (4,25 GB) y un runner propio en C++ que no depende de llama.cpp, LiteRT ni ONNX Runtime.

El modelo resuelve la síntesis de voz local en dispositivos móviles sin conexión a la nube: el backbone (11 capas, mezcla de expertos), el muestreador y el decodificador ZAC-1 (con iSTFT, remuestreador y limitador) se ejecutan en la NPU, mientras que la CPU solo normaliza y tokeniza el texto, genera los números aleatorios del muestreador y escribe el WAV. En la verificación publicada alcanza 0,85 s por frase, 0,31 s hasta el primer audio y un factor de tiempo real de 0,21, con un pico de memoria de 882 MB.

Es relevante porque demuestra un pipeline de TTS completo ejecutado en NPU móvil con precisión fp16 sin cuantización, una alternativa práctica a los servicios de voz en la nube para aplicaciones Android que requieren baja latencia y privacidad. La licencia es Apache 2.0, igual que los modelos base de Zyphra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer de 11 capas con mezcla de expertos (MoE) y decodificador de audio ZAC-1 (iSTFT, remuestreador, limitador); compilado como binarios de contexto QNN para Hexagon HTP v81 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo es MoE, pero no se detalla el número de expertos ni los parámetros activos) |
| Longitud de contexto | no disponible; límite de síntesis de hasta 34 s de audio por llamada |
| Tipos de cuantización | fp16 (pesos y activaciones, sin cuantización) |
| Idiomas soportados | inglés (`en`); voz por defecto, sin clonación de voz |
| Licencia | Apache 2.0 (el runtime QAIRT de Qualcomm se obtiene aparte bajo licencia de Qualcomm) |
| Formato de pesos | 24 binarios de contexto QNN (QNN context binaries), 4,25 GB en fp16, más tokenizador |
| Pipeline | text-to-speech (texto a WAV mono de 44,1 kHz) |
| Plataforma objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon HTP v81, Android 16 |
| Runtime | Qualcomm QAIRT 2.50.0.260828, backend QNN HTP |
| Tamaño del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

ZONOS3-Mini-QAIRT no es un modelo entrenado desde cero, sino un port de inferencia de Zyphra/ZONOS3-Mini y del códec Zyphra/ZAC-1. El backbone de ZONOS3-Mini tiene 11 capas con mezcla de expertos; sobre él se ejecuta un muestreador con penalización por repetición, temperatura, top-k y top-p, y a continuación el decodificador ZAC-1, que incluye iSTFT, remuestreador y limitador para producir audio a 44,1 kHz en mono. Todo el cómputo numérico se descarga en la NPU Hexagon; la CPU solo realiza la normalización y tokenización del texto, la generación de números aleatorios a partir de la semilla y la escritura del archivo WAV.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento. La innovación del repositorio es de despliegue: compilación de los grafos a binarios de contexto QNN en fp16 y un runner propio en C++ con el backend QNN HTP, sin capa de cuantización int8 y sin fallback a CPU.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida WAV mono a 44,1 kHz.
- Voz por defecto fija; no incluye clonación de voz ni selección de hablante.
- Generación de hasta 34 s de audio por llamada; los textos más largos deben dividirse en frases.
- Control de muestreo mediante semilla, penalización por repetición, temperatura, top-k y top-p, ejecutados en la NPU.
- Ejecución íntegra en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5, con fallback a CPU desactivado.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes: el pipeline es exclusivamente texto a voz.

## Casos de uso

- Lectura de notificaciones y mensajes en Android: el modelo sintetiza frases cortas en menos de un segundo por frase (0,85 s medidas), adecuado para anuncios de voz en tiempo real dentro de una app.
- Asistentes de voz sin conexión: al ejecutarse por completo en la NPU del teléfono, permite respuestas habladas sin enviar texto a servicios en la nube, con un pico de memoria de 882 MB.
- Accesibilidad para personas con discapacidad visual: lectura de contenido de pantalla en inglés con una latencia hasta el primer audio de 0,31 s, lo que reduce la espera percibida al navegar.
- Navegación y avisos en vehículo o en movilidad: mensajes de tráfico o instrucciones generados localmente con factor de tiempo real de 0,21, lo que deja margen de CPU para otras tareas.
- Contenido educativo o audible en aplicaciones móviles: conversión de artículos y resúmenes en inglés a audio dividiendo el texto en frases de hasta 34 s por llamada.
- Integración en pipelines de evaluación y pruebas: el repositorio incluye scripts (`fetch.sh`, `build.sh`, `deploy.sh`, `run.sh`) y un informe de verificación (`report.html`) que permiten reproducir medidas de latencia, memoria y calidad de voz en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de síntesis de voz. Los datos de rendimiento publicados en el dispositivo son los siguientes:

| Métrica | Valor |
|---|---|
| Tiempo por frase (frase de referencia de 13 palabras) | 0,85 s |
| Tiempo hasta el primer audio | 0,31 s |
| Factor de tiempo real (RTF) | 0,21 |
| Tiempo de carga | 3,94 s |
| Memoria pico | 882 MB |
| Prueba de demostración | 5,9 s de audio generados en 1,22 s, con primer audio a los 0,36 s |
| Verificación de calidad | 11 de 11 comprobaciones superadas en 15 casos |
| WER con Whisper tiny | 4,66 % sobre la voz generada en el teléfono frente a 3,94 % del modelo original (límite: como máximo 5 puntos más) |

## Requisitos de hardware

- Dispositivo obligatorio: teléfono con Snapdragon 8 Elite Gen 5 (SM8850), es decir, Galaxy S26, S26+ o S26 Ultra con Snapdragon; probado en el S26+ con Android 16 y NPU Hexagon HTP v81.
- Almacenamiento: aproximadamente 4,5 GB libres en `/data` del dispositivo para los grafos (4,25 GB), el runner, las librerías QNN y el tokenizador.
- No cabe en GPU de consumo ni en otros SoC: los binarios de contexto QNN están compilados específicamente para la NPU SM8850 y no son portables a x86, NVIDIA, AMD ni a otros Qualcomm.
- Host de compilación: Linux x86-64 o macOS arm64 con git, curl, python3, unzip y compilador de C; se requiere Android NDK r27d y QAIRT 2.50.0.260828 (2,6 GB) descargado por `build.sh` bajo licencia de Qualcomm.
- Memoria en dispositivo: pico de 882 MB durante la inferencia.
- Despliegue: runner propio en C++ con backend QNN HTP; no se usa vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: 0,85 s por frase, 0,31 s hasta el primer audio, RTF 0,21 y carga inicial de 3,94 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Precisión | Licencia | Plataforma |
|---|---|---|---|---|---|
| ZONOS3-Mini-QAIRT | no disponible (backbone MoE de 11 capas) | hasta 34 s de audio por llamada | fp16 | Apache 2.0 | NPU Snapdragon 8 Elite Gen 5 (SM8850) |
| Zyphra/ZONOS3-Mini (original) | no disponible en la información | no disponible | no disponible | Apache 2.0 | Código de referencia de Zyphra, fuera de NPU móvil |
| Zyphra/ZAC-1 (códec) | no disponible | no disponible | fp16 en este port | Apache 2.0 | Integrado en el decodificador |

El resto de alternativas de TTS en NPU móvil o de ZONOS3-Mini en cuantizaciones int8 no están documentadas en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés y una única voz por defecto; no hay clonación ni cambio de hablante.
- Duración máxima de 34 s de audio por llamada; los textos largos deben trocearse en frases, lo que puede introducir cortes en la prosodia.
- Dependencia estricta del hardware: exclusivo para SM8850 con NPU Hexagon v81; no funciona en otros Android, en iOS, en GPU de consumo ni en servidores.
- El runtime QAIRT de Qualcomm no se distribuye en el repositorio: `build.sh` lo descarga bajo la licencia de Qualcomm, que puede imponer restricciones distintas de Apache 2.0.
- La licencia Apache 2.0 cubre el port y los modelos de Zyphra; los derechos sobre los binarios QNN generados y sobre el runtime de Qualcomm deben revisarse antes de redistribuir.
- No se ha publicado el tamaño en parámetros, la composición del dataset ni la existencia de sesgos; no hay datos sobre alucinaciones prosódicas o artefactos de audio más allá del WER medido con Whisper tiny (4,66 % frente a 3,94 % del original).
- Requiere adb, NDK r27d y aproximadamente 4,5 GB en el dispositivo; el proceso de compilación y despliegue no es apto para entornos sin shell de Android.
- El modelo se publica con 0 descargas y 0 likes y se actualizó el mismo día de su creación, por lo que no hay evidencia de uso en producción ni de mantenimiento prolongado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/ZONOS3-Mini-QAIRT
- Carpeta del port SM8850: https://huggingface.co/nnopt-dev/ZONOS3-Mini-QAIRT/tree/main/sm8850-npu-fp16
- Demo de audio generada en el teléfono: https://huggingface.co/nnopt-dev/ZONOS3-Mini-QAIRT/blob/main/sm8850-npu-fp16/demo/output.wav
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Códec de audio: https://huggingface.co/Zyphra/ZAC-1
- Plataforma nnopt: https://nnopt.dev
