# tarruda/silero-vad-gguf

## Resumen

`tarruda/silero-vad-gguf` es una conversión a formato GGUF del detector de actividad de voz (VAD) Silero VAD 5.1.2, extraído del checkpoint TorchScript oficial del proyecto Silero y empaquetado en precisión F32 para su uso con `llamp.cpp`. El modelo realiza clasificación de audio binaria (voz / no voz) sobre tramas de audio y sirve para delimitar fronteras de habla en pipelines de reconocimiento o síntesis de voz.

El interés de esta ficha es acotado pero práctico: permite integrar un VAD ligero y de referencia dentro de un stack de inferencia en C/C++ sin depender de PyTorch ni de TorchScript, algo relevante en despliegues embebidos, en tiempo real o en entornos donde no se quiere arrastrar un runtime de Python. El repositorio es de autor individual (tarruda), con 12 descargas y 0 likes en el momento de la consulta, y licencia MIT heredada de Silero.

Se trata de un modelo muy pequeño (unos 309.633 parámetros según los metadatos del Hub), sin contexto textual ni capacidades generativas: es exclusivamente un clasificador de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para detección de actividad de voz (VAD) extraída del checkpoint TorchScript de Silero VAD 5.1.2; arquitectura interna no detallada en la model card |
| Parámetros totales | 309.633 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de audio por tramas) |
| Tipos de cuantización | F32 (único formato publicado en el repo) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del detector; únicamente indica que los pesos se extrajeron del checkpoint TorchScript de Silero VAD 5.1.2 (referenciado a un commit concreto del repositorio `snakers4/silero-vad`) y se empaquetaron en GGUF a precisión F32. No se documentan en la información disponible los datos de entrenamiento, el número de tokens o muestras de audio, ni si hubo etapas de ajuste fino o refuerzo.

El repositorio publica dos variantes según la frecuencia de muestreo de entrada: una para 8 kHz y otra para 16 kHz. El usuario debe seleccionar el fichero correspondiente a la tasa de muestreo del audio que va a procesar. El modelo está pensado para integrarse en el pipeline de voz de `llamp.cpp` y detectar fronteras de habla.

## Capacidades

- Clasificación de audio binaria orientada a detección de actividad de voz (voz / no voz) sobre tramas de audio.
- Funcionamiento a 8 kHz y 16 kHz, con ficheros GGUF separados para cada tasa de muestreo.
- Integración directa en pipelines en C/C++ mediante `llamp.cpp`, sin dependencia de PyTorch.
- Detección de fronteras de habla para segmentación de audio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multimodales.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- El comportamiento es independiente del idioma del hablante, aunque no se documenta explícitamente el conjunto de idiomas evaluados.

## Casos de uso

- Segmentación previa a ASR: usar el VAD para trocear un flujo de audio continuo en segmentos que contienen habla antes de enviarlos a un modelo de reconocimiento de voz, reduciendo el cómputo en silencios y ruido de fondo.
- Detección de turnos en asistentes de voz: integrar el detector en `llamp.cpp` para identificar cuándo el usuario empieza y termina de hablar y disparar la respuesta del asistente en el momento adecuado.
- Filtrado de audio en pipelines de grabación: descartar automáticamente tramos sin voz en grabaciones largas (reuniones, llamadas, podcasts) para ahorrar almacenamiento y acelerar el postprocesado.
- Telefonía y VoIP: al soportar 8 kHz, encaja en flujos de audio telefónico donde se necesita un VAD ligero y de baja latencia para controlar la transmisión o activar la detección de voz.
- Despliegue embebido o en el borde: al ser un modelo de ~310 mil parámetros en GGUF F32 y no requerir Python ni PyTorch, es adecuado para dispositivos con recursos limitados que ya usen `llamp.cpp`.
- Control de calidad de datasets de audio: preetiquetar automáticamente qué ficheros o tramos contienen voz antes de entrenar o evaluar modelos de ASR o de síntesis de voz.
- Ahorro de cómputo en cadenas de STT/TTS: evitar invocar el modelo de reconocimiento o de síntesis cuando el VAD determina que no hay habla, reduciendo el consumo de GPU en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 309.633 parámetros en F32 el peso ronda 1,2 MB, por lo que cabe en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: no se requiere GPU; el modelo es apto para ejecución en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada, aunque no aporta ventaja significativa frente a CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: `llamp.cpp` (runtime objetivo declarado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son runtimes orientados a VAD.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarruda/silero-vad-gguf | 309.633 | no aplica | GGUF (F32) | MIT | Hugging Face, 12 descargas |
| Silero VAD 5.1.2 (original) | no disponible en la información | no aplica | TorchScript | MIT | Repositorio GitHub de Silero |
| WebRTC VAD | no disponible | no aplica | Librería C | BSD (según proyecto WebRTC) | Integrado en WebRTC |
| Otros VAD (por ejemplo, basados en CRNN) | no disponible | no aplica | variable | variable | no disponible |

La comparación relevante es frente al Silero VAD original en TorchScript: este repositorio no cambia el modelo, sino que lo reempaqueta en GGUF para `llamp.cpp`, eliminando la dependencia de PyTorch a cambio de fijar el formato y la precisión F32.

## Limitaciones y advertencias

- Es un clasificador de voz, no un modelo de lenguaje: no genera texto ni responde preguntas.
- Solo se publica en F32; no hay versiones cuantizadas (Q8, Q4, etc.) en el repositorio, lo que limita el ahorro de memoria en dispositivos muy restringidos.
- El repositorio tiene muy poca tracción (12 descargas, 0 likes) y fue creado y actualizado en la misma fecha, por lo que no hay historial de mantenimiento ni validación comunitaria.
- La model card no documenta métricas de precisión,召回率 ni tasas de falsos positivos, por lo que el rendimiento real en producción no está verificado en la información disponible.
- No se documentan sesgos, comportamiento en idiomas concretos ni robustez frente a ruido, música o habla superpuesta.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del proyecto Silero original y del checkpoint del que se extrajeron los pesos.
- No se detalla la arquitectura interna ni el proceso de conversión a GGUF, lo que dificulta auditar la fidelidad respecto al checkpoint original.
- El uso previsto es dentro de `llamp.cpp`; no se garantiza compatibilidad con otros runtimes GGUF como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/tarruda/silero-vad-gguf
- Silero VAD (repositorio original): https://github.com/snakers4/silero-vad
- Checkpoint de referencia citado en la model card: https://github.com/snakers4/silero-vad/tree/6478567951ae5c9979ad7b234185b5515f4be7a1
