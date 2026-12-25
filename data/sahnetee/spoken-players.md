# sahnetee/spoken-players

## Resumen

Spoken Players es una colección de modelos de síntesis de voz (text-to-speech) multihablante desarrollada por el usuario sahnetee y publicada en Hugging Face. Cada carpeta del repositorio contiene un modelo Piper basado en la arquitectura VITS, empaquetado específicamente para su uso con el motor sherpa-onnx, con los ficheros `model.onnx`, `tokens.txt` y `voice.json` que describen los hablantes disponibles.

Los modelos están afinados (fine-tuned) a partir de los checkpoints `en_US-libritts_r-medium` y `en_GB-vctk-medium` de Piper, disponibles en el dataset rhasspy/piper-checkpoints. El modelo trabaja con fonemas espeak-ng en variante `en-us` y genera audio a 22050 Hz, lo que lo sitúa en la gama de TTS ligero y desplegable en local sin depender de servicios en la nube.

Su relevancia radica en que ofrece voces multihablante listas para producción con sherpa-onnx, un runtime de inferencia ONNX optimizado para aplicaciones en tiempo real (incluyendo dispositivos embebidos y móviles). El repositorio ocupa 8,8 GB, con cero descargas registradas y 4 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Piper), empaquetado para sherpa-onnx |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantización | ONNX (cuantización específica no disponible) |
| Idiomas soportados | Inglés (`en`, fonemas espeak-ng `en-us`) |
| Licencia | other |
| Formato de pesos | ONNX (`model.onnx`), con `tokens.txt` y `voice.json` por carpeta |

## Arquitectura y entrenamiento

Spoken Players utiliza la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) tal como la implementa el proyecto Piper. VITS combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial para producir audio de forma end-to-end a partir de fonemas. En este caso, la entrada de texto se convierte a fonemas mediante espeak-ng (`en-us`) y la salida se genera a 22050 Hz.

Los modelos están afinados a partir de dos checkpoints multihablante de Piper: `en_US-libritts_r-medium` y `en_GB-vctk-medium`, procedentes del dataset rhasspy/piper-checkpoints. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en TTS no son habituales). El empaquetado para sherpa-onnx incluye por cada carpeta los ficheros `model.onnx`, `tokens.txt` y `voice.json` con la información de los hablantes.

## Capacidades

- Síntesis de voz (text-to-speech) multihablante en inglés.
- Conversión de texto a fonemas mediante espeak-ng (`en-us`).
- Generación de audio a 22050 Hz.
- Empaquetado listo para sherpa-onnx, orientado a inferencia ONNX en tiempo real.
- Soporte de múltiples voces por carpeta, gestionadas mediante `voice.json`.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Locuciones para vídeo y podcast: cada carpeta ofrece varias voces en inglés que pueden alternarse para narrar contenidos con distintos hablantes sin grabar en estudio.
- Asistentes de voz embebidos: al empaquetarse para sherpa-onnx y ONNX, puede integrarse en dispositivos con recursos limitados (Raspberry Pi, móviles) para generar respuestas habladas en local.
- Sistemas de lectura accesible: conversión de texto a voz para aplicaciones de accesibilidad en inglés, con latencia baja al ejecutarse en local sin red.
- Audiolibros automatizados: generación por lotes de narración usando las distintas voces de `voice.json` para asignar personajes o capítulos.
- Sistemas de megafonía y avisos: anuncios dinámicos en inglés en entornos industriales o de transporte que requieren ejecución offline.
- Prototipado de interfaces conversacionales: evaluación rápida de voces multihablante en pipelines de diálogo antes de invertir en modelos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño total del repositorio es de 8,8 GB, repartido entre varias carpetas de modelos; cada modelo individual es presumiblemente mucho menor, aunque no se detalla el tamaño por carpeta.
- VRAM estimada para inferencia: no disponible de forma específica; los modelos VITS/ONNX de Piper suelen ejecutarse en CPU con requisitos mínimos de memoria, pero no hay cifras confirmadas en la información.
- GPU recomendadas: no disponible. Al ser modelos ONNX ligeros, el despliegue típico de sherpa-onnx se realiza en CPU.
- Cabe en GPU consumer: no disponible; por la naturaleza de Piper/VITS es esperable que pueda ejecutarse incluso en CPU, pero no se confirma.
- Opciones de despliegue: sherpa-onnx (runtime objetivo), con el formato ONNX y los ficheros `tokens.txt` y `voice.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spoken Players (sahnetee) | VITS / Piper empaquetado para sherpa-onnx | Inglés | other | ONNX | Hugging Face (0 descargas) |
| Piper oficial (rhasspy/piper) | VITS | Multiidioma | MIT (según proyecto Piper) | ONNX | Hugging Face / GitHub |
| Coqui TTS (XTTS) | Modelo neuronal TTS | Multilingüe | No comercial / CPC | Varios | GitHub / Hugging Face |

Los datos de comparación de parámetros, contexto y rendimiento de las alternativas no están disponibles en la información proporcionada; la tabla recoge únicamente los aspectos conocidos.

## Limitaciones y advertencias

- Licencia marcada como "other": no se especifican los términos exactos, por lo que es obligatorio revisar el fichero de licencia antes de cualquier uso comercial.
- Solo soporta inglés con fonemas espeak-ng (`en-us`); no hay soporte multilingüe.
- No se han publicado benchmarks: no hay evidencia objetiva de calidad de síntesis frente a otros modelos.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de palabras poco comunes, siglas o extranjerismos propios del modelo de fonemas.
- Repositorio con 0 descargas y escasa validación por la comunidad (4 likes), lo que implica bajo respaldo práctico.
- Al estar empaquetado exclusivamente para sherpa-onnx, el uso con otros runtimes (vLLM, llama.cpp, etc.) no es directo.
- Es un modelo TTS puro: no genera texto ni razona, y no debe usarse para tareas de lenguaje natural más allá de la síntesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/sahnetee/spoken-players
- Dataset de checkpoints de Piper: https://huggingface.co/datasets/rhasspy/piper-checkpoints
- sherpa-onnx: no disponible en la información proporcionada
- Paper de VITS: no disponible en la información proporcionada
- Repositorio de Piper: no disponible en la información proporcionada
