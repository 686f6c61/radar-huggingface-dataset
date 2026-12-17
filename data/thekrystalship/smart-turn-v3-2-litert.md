# thekrystalship/smart-turn-v3.2-litert

## Resumen

Smart Turn v3.2 LiteRT es una conversión a formato `.tflite` del modelo de detección de fin de turno (end-of-turn) Smart Turn v3.2 de Pipecat, empaquetado como un único fichero de 32,1 MB en precisión fp32. El modelo recibe los últimos 8 segundos de audio de una persona hablando, en forma de espectrograma log-mel de Whisper (16 kHz, 80 bandas), y devuelve la probabilidad de que el hablante haya terminado su turno. Se usa como VAD semántico en asistentes de voz, en particular en Pocket, un asistente Android cuya pila de voz se ejecuta íntegramente en el dispositivo.

La relevancia de esta variante radica en que Pipecat solo publica el modelo en ONNX; esta conversión, generada con `litert-torch`, permite ejecutar la inferencia en LiteRT sobre CPU móvil con una latencia de aproximadamente 90 ms por veredicto y un consumo de memoria de 80 a 100 MB. La arquitectura subyacente es un encoder Whisper Tiny (4 capas, dimensión 384) seguido de un clasificador lineal con attention pooling. La licencia BSD-2-Clause se mantiene sin cambios respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper Tiny (4 capas, 384 de ancho) + clasificador lineal con attention pooling (`SmartTurnV3Model`) |
| Parametros totales | no disponible (fichero fp32 de 32.118.976 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio (ventana fija de entrada) |
| Tipos de cuantizacion | Solo fp32 (el autor descarta int8 por divergencias entre runtimes) |
| Idiomas soportados | Independiente del idioma (opera sobre características acústicas log-mel) |
| Licencia | BSD-2-Clause |
| Formato de pesos | LiteRT (`.tflite`), un único fichero `smart-turn-v3.2-fp32.tflite` |
| Entrada | `input_features`: float32 `[1, 80, 800]`, log-mel de Whisper (16 kHz, FFT de 400 puntos, hop 160, 80 bandas mel), normalizado a media cero y varianza unitaria, con relleno de ceros al inicio si hay menos de 8 s |
| Salida | float32 `[1, 1]`, probabilidad de fin de turno (umbral de Pipecat: 0,5; umbral de Pocket: 0,7) |
| Pipeline | `voice-activity-detection` |

## Arquitectura y entrenamiento

El modelo es una adaptación del encoder de Whisper Tiny (4 capas transformer, dimensión 384) a la que se añade un clasificador lineal con attention pooling sobre la secuencia de estados ocultos. La tarea no es transcripción, sino clasificación binaria: predecir si el hablante ha terminado su turno a partir de los últimos 8 segundos de audio. El modelo base es `pipecat-ai/smart-turn-v3` en la revisión `f766f81d3cfdf7737ac64aad813d91bbfd56bf93` ("Smart Turn v3.2"), concretamente el fichero fp32 `smart-turn-v3.2-gpu.onnx`.

La conversión se realizó con `convert.py` del autor: se reconstruye el módulo PyTorch a partir de la definición de `train.py` del repositorio `pipecat-ai/smart-turn` (commit `4e12f2bbef04e47c348836f57100885f6973a5ae`), se cargan los pesos desde el ONNX fp32, se verifica el módulo contra ONNX Runtime, se convierte con `litert-torch` y se valida el `.tflite` de nuevo contra ONNX Runtime. El resultado es reproducible byte a byte con litert-torch 0.11.1, torch 2.14.1 (CPU), transformers 5.27.1, onnx 1.23.2 y onnxruntime 1.32.0. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Detección de fin de turno (end-of-turn) sobre audio conversacional: devuelve una probabilidad continua en `[0, 1]`.
- VAD semántico: distingue pausas internas de fin real de turno, a diferencia de un VAD energético clásico.
- Ventana fija de 8 segundos con relleno de ceros para audios más cortos.
- Independiente del idioma en la medida en que las características log-mel de Whisper son agnósticas al contenido léxico.
- No realiza transcripción, generación de texto, tool calling, razonamiento multi-paso ni procesamiento de visión.
- No incluye modo de razonamiento ni etiquetas think.
- Ejecución en dispositivo mediante LiteRT `CompiledModel` (CPU móvil, 4 hilos).

## Casos de uso

- Asistentes de voz en dispositivo (on-device): integrar el modelo en un pipeline de ASR + TTS en Android para decidir cuándo el usuario ha terminado de hablar, con ~90 ms de latencia y 80-100 MB de memoria, sin enviar audio a la nube.
- Gestión de turnos en agentes conversacionales: sustituir o complementar un VAD energético para evitar que el asistente interrumpa al usuario en pausas naturales dentro de una frase.
- Atención al cliente telefónica: en un sistema IVR o agente de voz, usar la probabilidad de fin de turno con umbral configurable (0,5 o 0,7) para disparar la respuesta del bot en el momento adecuado.
- Transcripción de reuniones y subtitulado: segmentar audio largo en turnos de hablante antes de pasar cada segmento al ASR, reduciendo cortes erróneos.
- Pipelines de voz en tiempo real con Pipecat: el modelo es compatible con el ecosistema Pipecat, por lo que puede insertarse como procesador de turno en flujos existentes que ya usan Smart Turn v3.
- Aplicaciones de accesibilidad: asistentes para personas con habla pausada o disartria, donde los VAD por energía fallan y se necesita un criterio semántico de fin de turno.
- Evaluación offline de grabaciones: procesar lotes de audio para etiquetar límites de turno y construir datasets de segmentación conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta una verificación de equivalencia frente al ONNX fp32 de referencia bajo ONNX Runtime, sobre 114 cortes de audio conversacional grabado (las grabaciones no se publican), con las mismas características de entrada:

| Metrica | Valor |
|---|---|
| Diferencia máxima de probabilidad frente a ONNX fp32 | 5,9e-6 |
| Veredictos que cambian de lado en umbral 0,7 | 0 de 114 |
| Latencia en CPU móvil (LiteRT `CompiledModel`, 4 hilos) | ~90 ms por veredicto |
| Memoria en carga | ~80-100 MB |

Como contexto, el autor indica que la build int8 de Pipecat difiere de fp32 hasta en 0,83 en audio conversacional cortado y mueve 7 de 40 decisiones a través del umbral, motivo por el que esta conversión mantiene fp32.

## Requisitos de hardware

- VRAM/RAM estimada: ~80-100 MB en carga según el autor; el fichero pesa 32,1 MB.
- GPU recomendadas: no requiere GPU; el caso de uso declarado es CPU móvil con LiteRT.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y en cualquier móvil Android moderno, aunque el objetivo es ejecución en CPU.
- Opciones de despliegue: LiteRT (`CompiledModel`) en Android; el modelo original está disponible en ONNX para servidores con ONNX Runtime; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: ~90 ms por veredicto en CPU móvil con 4 hilos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Smart Turn v3.2 LiteRT (este) | no disponible (32,1 MB fp32) | 8 s de audio | End-of-turn / VAD semántico | BSD-2-Clause | `.tflite` |
| Smart Turn v3.2 (pipecat-ai) | no disponible | 8 s de audio | End-of-turn / VAD semántico | BSD-2-Clause | ONNX (fp32 e int8) |
| VAD energético clásico (p. ej. Silero VAD) | no disponible | variable | VAD por energía/probabilidad de voz | no disponible | ONNX, etc. |

La diferencia principal frente al Smart Turn v3.2 original es el formato (`.tflite` frente a ONNX) y la precisión fija en fp32; frente a un VAD clásico, Smart Turn añade criterio semántico de fin de turno en lugar de detección de voz. No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ventana fija de 8 segundos: audios más largos se truncan y audios más cortos se rellenan con ceros; no hay contexto más allá de esa ventana.
- Solo fp32: el fichero de 32,1 MB no ofrece una variante cuantizada, lo que limita el ahorro de memoria y ancho de banda en dispositivos muy restringidos.
- Umbral dependiente de la aplicación: Pipecat usa 0,5 y Pocket 0,7; el umbral debe calibrarse con audio del dominio de despliegue.
- Verificación limitada: la equivalencia frente a ONNX se comprobó sobre 114 cortes no publicados, por lo que no es posible reproducir la evaluación.
- Riesgo de error en audio con ruido, solapamiento de hablantes o música de fondo; no se han publicado métricas específicas.
- Licencia BSD-2-Clause: permite uso comercial con atribución y conservación del aviso de copyright; no se han identificado restricciones adicionales en la información disponible.
- Sesgos conocidos: no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado documentación sobre el dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/thekrystalship/smart-turn-v3.2-litert
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Revisión del modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3/tree/f766f81d3cfdf7737ac64aad813d91bbfd56bf93
- Repositorio de entrenamiento: https://github.com/pipecat-ai/smart-turn
- Commit de la arquitectura: https://github.com/pipecat-ai/smart-turn/tree/4e12f2bbef04e47c348836f57100885f6973a5ae
- litert-torch: https://github.com/google-ai-edge/litert-torch
