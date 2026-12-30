# ShUnYA200/ShunyaWake-v1

## Resumen

ShunyaWake-v1 es un detector de palabra de activación (wake-word) de tamaño extremadamente reducido, con 41.825 parámetros y un único archivo ONNX de 165 KB en FP32. Lo desarrolla Shunya Studio (autor ShUnYA200) como parte de la pila de audio offline Shunya-Suite, y su función es activar un asistente al detectar las frases "Hey Shunya", "Shunya", "हे शून्य" y "शून्य" en inglés, hindi y maratí.

El modelo resuelve el problema de la detección continua de wake-word en CPU sin dependencias de PyTorch, empleando únicamente NumPy y ONNX Runtime. Su relevancia radica en la eficiencia: según el autor, procesa ventanas de 1,5 s en 0,46 ms por hilo de CPU (unas 3.284 veces más rápido que tiempo real), con una tasa de falsos positivos del 0,49% y recall y precisión del 99,12% en validación.

La información disponible no detalla la arquitectura interna del modelo ni la longitud de contexto, y el repositorio de Hugging Face ocupa 0,0 GB, coherente con el tamaño declarado del archivo. Se trata de un modelo muy reciente (creado el 30 de diciembre de 2026) y sin métricas de comunidad (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de audio en ONNX) |
| Parametros totales | 41.825 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas de audio de 1,5 s a 16 kHz en streaming) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32 ONNX) |
| Idiomas soportados | Inglés (en), hindi (hi), maratí (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime en CPU) |

## Arquitectura y entrenamiento

La información disponible no especifica el tipo de red neuronal empleada (no se indica si es una CNN, un transformer reducido u otra arquitectura), más allá de que el modelo se distribuye como grafo ONNX y se ejecuta con ONNX Runtime sobre CPU. El autor indica que el modelo se entrenó en PyTorch y se exportó a ONNX, con una diferencia máxima entre ambas implementaciones de 4,77e-07.

El entrenamiento se realizó mediante auto-generación (bootstrapping) usando ShunyaVoice-v1, otro modelo del mismo autor, para generar voces positivas en inglés, hindi y maratí. Estas muestras se aumentaron con ruido ambiental real procedente de ESC-50, reverberación y perturbaciones de velocidad y tono. Además, se introdujeron negativos difíciles ("Hey Surya", "Hey Sony", "Suno", "Shuru") junto con miles de clips de habla real en inglés, hindi y maratí. No se indica el número total de tokens ni de horas de audio, ni si se empleó RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Detección de las frases "Hey Shunya", "Shunya", "हे शून्य" y "शून्य" en audio de 16 kHz.
- Clasificación de audio en streaming mediante `create_stream` con umbral de detección configurable (por defecto 0,75).
- Ejecución en CPU sin PyTorch, usando NumPy y ONNX Runtime.
- Flujo de trabajo por lotes (revisión de archivos WAV) y por micrófono en tiempo real.
- Multilingüe en inglés, hindi y maratí para las mismas frases de activación.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un clasificador binario de wake-word.

## Casos de uso

- Activación de asistentes de voz locales: el modelo permitiría mantener un asistente siempre escuchando en un dispositivo de bajo consumo, activándose al detectar "Hey Shunya" en inglés, hindi o maratí sin necesidad de nube ni GPU.
- Aplicaciones de escritorio y móviles con ONNX Runtime: cualquier aplicación que ya use ONNX Runtime puede integrar el modelo (165 KB) para activar funciones por voz sin añadir PyTorch ni un servidor de inferencia.
- Aplicaciones de accesibilidad: personas que necesitan control por voz en hindi o maratí podrían activar una interfaz mediante la palabra de activación, con una huella de memoria y CPU mínima.
- Automatización doméstica (IoT): dispositivos como Raspberry Pi o altavoces inteligentes de bajo coste pueden ejecutar la detección en un único hilo de CPU con una tasa de falsos positivos declarada del 0,49%, reduciendo activaciones erróneas.
- Transcripción y análisis en streaming: el modelo sirve como gatillo para iniciar una etapa de reconocimiento de voz (ASR) solo cuando se detecta la palabra clave, ahorrando cómputo en sistemas con presupuesto energético limitado.
- Investigación en detección de palabras clave multilingües: el modelo puede usarse como punto de partida para comparar técnicas de aumento de datos (ESC-50, reverb, perturbación de pitch) y medir el equilibrio entre recall y tasa de falsos positivos en hindi y maratí.

## Benchmarks y rendimiento

Los datos disponibles provienen del propio autor y corresponden a validación sobre positivos sintéticos retenidos y negativos reales en inglés, hindi y maratí más ESC-50.

| Metrica | Valor |
|---|---|
| Recall | 99,12% |
| Precision | 99,12% |
| False-Positive Rate | 0,49% |
| Latencia por ventana de 1,5 s | 0,46 ms (MacBook Air M4, 1 hilo de CPU) |
| Velocidad respecto a tiempo real | 3.284× |
| Uso de CPU a 10 Hz de sondeo | <0,5% de un núcleo |
| Diferencia máxima PyTorch vs ONNX | 4,77e-07 |

No se han publicado resultados de benchmarks comparativos con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU (tamaño de archivo 165 KB en FP32 ONNX).
- GPU recomendadas: no requiere GPU.
- Cabe en cualquier consumer GPU o CPU, incluidos portátiles y dispositivos embebidos (Raspberry Pi, box de IoT) siempre que soporten ONNX Runtime.
- Opciones de despliegue: ONNX Runtime sobre CPU con NumPy; el script `shunya_wake.py` proporcionado por el autor facilita la inferencia por archivo y mediante stream.
- Latencia y throughput: 0,46 ms por ventana de 1,5 s en un MacBook Air M4 con un hilo de CPU; el autor reporta 3.284× tiempo real.
- Dependencias: `numpy`, `onnxruntime`, `huggingface_hub` y `soundfile`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables (como Porcupine, Snowboy o modelos de wake-word multilingüe de código abierto) en la información proporcionada.

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaWake-v1 | 41.825 | Ventana de 1,5 s a 16 kHz | en, hi, mr | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas (Porcupine, Snowboy, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los positivos de entrenamiento de la v1 son sintéticos, generados con ShunyaVoice-v1 y aumentados; el autor advierte de que el recall en acentos muy inusuales o susurros mejorará en la v2, cuando se incorporen grabaciones humanas reales de "Hey Shunya".
- Las métricas de recall, precisión y falsos positivos provienen de validación del propio autor sobre datos sintéticos y negativos reales, no de evaluaciones independientes.
- El modelo solo reconoce las frases de activación en inglés, hindi y maratí; no se documentan otros idiomas ni frases alternativas.
- Al ser un clasificador de wake-word, no genera texto ni razona; cualquier alucinación o falsa activación se traduce en un falso positivo de la palabra clave.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y preservación de avisos.
- Riesgo de sobreajuste a las voces sintéticas de ShunyaVoice-v1 en dominios reales; conviene calibrar el umbral (por defecto 0,75) en el entorno de despliegue.
- No se especifican sesgos demográficos, de género o de acento en los datos de entrenamiento más allá de la procedencia sintética de las voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaWake-v1
- Repositorio Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
- Modelo ShunyaVoice v1 (usado para generar los datos): https://huggingface.co/ShUnYA200/ShunyaVoice-v1
- Dataset ESC-50 (referenciado en la model card): https://github.com/karolpiczak/ESC-50
