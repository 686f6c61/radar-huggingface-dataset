# toiletsandpaper/vosk-tts-ru-0.10-turbo

## Resumen

Vosk TTS RU 0.10 Turbo es una modificación comunitaria del sintetizador de voz en ruso Vosk TTS de Alpha Cephei, redistribuida por el usuario toiletsandpaper en formato ONNX y orientada a inferencia en CPU. El modelo original emplea una arquitectura Matcha-TTS (flow matching sobre redes convolucionales) con un codificador BERT para el texto de entrada, y esta variante reduce el número de pasos del decodificador de Euler de 10 a 3 o 5, manteniendo los pesos y la precisión originales.

El objetivo es acelerar la síntesis en hardware limitado: en una Raspberry Pi 5 con 8 GB, el grafo de 3 pasos sintetizó el mismo conjunto de 135 pares de prompt y hablante (unos 356 segundos de audio) 2,78 veces más rápido que el grafo original de 10 pasos, con un factor de tiempo real de 0,364 frente a 1,011. La variante de 5 pasos logró una aceleración de 1,85 veces. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

Es relevante para desarrolladores que necesiten TTS en ruso en dispositivos de borde, sin GPU, donde la latencia del decodificador original impedía la síntesis en tiempo real. La contrapartida es que reducir pasos altera la forma de onda y puede afectar a la pronunciación o a la calidad de la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching con decodificador Euler) con codificador BERT; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se mantiene la precisión original de los pesos |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model-3step.onnx, model-5step.onnx) más bert/model.onnx, config.json y dictionary |
| Frecuencia de salida | PCM mono a 22.050 Hz |
| Pasos del decodificador | 3 o 5 (original: 10) |

## Arquitectura y entrenamiento

El modelo es una modificación de inferencia sobre el export ONNX de `vosk-model-tts-ru-0.10-multi`. La arquitectura subyacente es Matcha-TTS: un codificador de texto basado en BERT que alimenta un decodificador de flow matching resuelto con integración de Euler. El script `build.py` incluido en el repositorio opera sobre el export original, conserva ambas ramas del estimador en cada paso de Euler seleccionado, redirige las actualizaciones de estado, elimina nodos inalcanzables y verifica los grafos resultantes.

La rejilla de 3 pasos usa tiempos 0, 0,3 y 0,7 con intervalos 0,3, 0,4 y 0,3; la de 5 pasos emplea intervalos uniformes de 0,2. No se ha reentrenado el modelo: los pesos aprendidos y la precisión son los del original, y solo cambia el número de pasos de integración. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los documenta.

## Capacidades

- Síntesis de voz en ruso a partir de texto, con salida PCM mono a 22.050 Hz.
- Soporte de múltiples hablantes mediante `speaker_id` (la model card muestra los IDs 0 a 4 en las pruebas).
- Normalización de números en el servicio de síntesis (según la descripción del benchmark con cliente Wyoming).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecución en dispositivos de borde como Raspberry Pi 5 con ARM64 Linux.
- No se documentan capacidades de clonación de voz, control de emociones, vision, audio de entrada ni tool calling.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el grafo de 3 pasos alcanza un factor de tiempo real de 0,364 en Raspberry Pi 5, lo que permite sintetizar respuestas más rápido que en tiempo real en hardware sin GPU.
- Sistemas de domótica y automatización del hogar con interfaz hablada en ruso: la latencia mediana hasta el primer fragmento de audio es de 634 ms con 3 pasos, adecuada para confirmaciones breves y avisos.
- Integración con clientes Wyoming (por ejemplo, en pipelines de asistente local tipo Home Assistant): la model card describe un cliente Wyoming en bucle que envía prompts completos a un servicio cargado y sintetiza frase a frase.
- Lectura de notificaciones y alertas en ruso en quioscos o paneles informativos con CPU: el bajo consumo de recursos y el formato ONNX permiten desplegar en equipos modestos.
- Generación de audio para pruebas y prototipos de aplicaciones en ruso: el modelo permite producir muestras sintéticas con distintos hablantes (IDs 0 a 4) para validar interfaces de voz.
- Sustitución del grafo original en instalaciones existentes de Vosk TTS: basta reemplazar el `model.onnx` de nivel superior conservando `bert/`, `config.json` y `dictionary`, lo que facilita migrar sin cambiar el resto del pipeline.
- Síntesis por lotes de prompts cortos en servidores CPU: el benchmark con 27 prompts y 5 hablantes (135 pares, 356 s de audio) muestra que el grafo de 3 pasos completa el lote en 129,55 s frente a 360,18 s del original.

## Benchmarks y rendimiento

Mediciones en Raspberry Pi 5 de 8 GB compartida, ARM64 Linux, Vosk TTS 0.3.61 y ONNX Runtime 1.32.0. El conjunto de prueba son 27 prompts en ruso (de una palabra a respuestas de varias frases) con los hablantes 0 a 4: 135 pares, unos 356 segundos de audio.

| Pasos | Tiempo total | Factor de tiempo real | Mediana hasta primer fragmento | Aceleracion |
|---|---:|---:|---:|---:|
| 10 (original) | 360,18 s | 1,011 | 1.753 ms | 1,00x |
| 5 | 194,69 s | 0,546 | 948 ms | 1,85x |
| 3 | 129,55 s | 0,364 | 634 ms | 2,78x |

El factor de tiempo real se define como el tiempo total dividido por la duración total del audio. El cronometraje empieza en la petición y termina en el primer fragmento de audio o en el evento de finalización, y excluye la carga del modelo, el reconocimiento de voz, la latencia del LLM y la reproducción. Cada una de las dos tandas se ejecutó en orden fijo (10, 5, 3) con una pasada por configuración, usando grafos en memoria verificados frente a los grafos publicados. No se ha realizado ningún estudio formal de escucha ni evaluación de tasa de error.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no requiere GPU.
- Probado en Raspberry Pi 5 con 8 GB de RAM compartida y ARM64 Linux.
- El repositorio ocupa 0,5 GB; el modelo se distribuye como reemplazo del `model.onnx` de `vosk-model-tts-ru-0.10-multi`, por lo que el espacio en disco debe contemplar el archivo original más el grafo turbo.
- Dependencias del entorno: Python 3.13, `vosk-tts==0.3.61`, `tokenizers==0.22.2` y `onnxruntime==1.32.0` (Vosk 0.3.61 importa la API antigua de Tokenizers).
- Para reconstruir los grafos: `onnx==1.24.0` y `protobuf==7.37.0`.
- Latencia y throughput medidos: 634 ms de mediana hasta el primer fragmento con 3 pasos y factor de tiempo real 0,364 en Raspberry Pi 5; 948 ms y 0,546 con 5 pasos.
- La primera carga del modelo puede tardar; el resto de hardware, runtimes y cargas de trabajo pueden dar resultados distintos.
- No se han publicado requisitos de VRAM ni recomendaciones de GPU, al ser un modelo orientado a CPU.

## Comparativa con modelos similares

| Modelo | Pasos | Factor de tiempo real (Raspberry Pi 5) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Vosk TTS RU 0.10 Turbo (3 pasos) | 3 | 0,364 | Apache 2.0 | Hugging Face (este repo) |
| Vosk TTS RU 0.10 Turbo (5 pasos) | 5 | 0,546 | Apache 2.0 | Hugging Face (este repo) |
| Vosk TTS RU 0.10 original | 10 | 1,011 | Apache 2.0 | alphacephei.com |

No se dispone de datos comparativos frente a otros modelos TTS en ruso (por ejemplo, Piper, Silero o Coqui) en la información proporcionada.

## Limitaciones y advertencias

- Reducir el número de pasos del decodificador cambia la forma de onda y puede afectar a la pronunciación o a la calidad de la voz; no se ha realizado una evaluación formal de escucha ni de tasa de error.
- Los resultados del benchmark corresponden a un único hardware (Raspberry Pi 5 de 8 GB compartida), un runtime concreto y una carga de trabajo concreta; otros entornos pueden diferir.
- Solo soporta ruso; no hay información sobre otros idiomas.
- La transformación depende de los nombres de nodo de un export ONNX específico; el script `build.py` incluye una comprobación de hash de la fuente por ese motivo.
- El archivo original se llama 0.10-multi pero su README interno indica "Version 0.9"; la model card identifica el hash exacto de la entrada utilizada.
- Es una release comunitaria independiente, no oficial de Alpha Cephei.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de cambio incluidos en la documentación del modelo.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto más allá de las propias de un modelo TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/toiletsandpaper/vosk-tts-ru-0.10-turbo
- Grafo de 3 pasos: https://huggingface.co/toiletsandpaper/vosk-tts-ru-0.10-turbo/resolve/main/model-3step.onnx
- Grafo de 5 pasos: https://huggingface.co/toiletsandpaper/vosk-tts-ru-0.10-turbo/resolve/main/model-5step.onnx
- Archivo original de Vosk TTS RU 0.10: https://alphacephei.com/vosk/models/vosk-model-tts-ru-0.10-multi.zip
- Repositorio de Vosk TTS: https://github.com/alphacep/vosk-tts
- Script de reconstrucción: ./build.py (en el repositorio)
- Sumas de verificación: ./SHA256SUMS (en el repositorio)
- Tiempos por petición: ./benchmark.csv (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
