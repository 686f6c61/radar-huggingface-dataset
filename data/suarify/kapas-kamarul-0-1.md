# Suarify/kapas-kamarul-0.1

## Resumen

Kapas Kamarul 0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa malasia desarrollado por Suarify, destilado del modelo Piper indonesio `csukuangfj/vits-piper-id_ID-news_tts-medium` (licencia MIT) cuyo frontend de espeak-ng se conmutó al idioma `ms`. Se trata de una variante de voz masculina del modelo Katijah, obtenida mediante un postprocesado en tiempo de ejecución que baja el tono cuatro semitonos; los pesos son idénticos a los de Katijah, no se ha reentrenado un modelo separado. El modelo es extremadamente pequeño: 513.131 parámetros y 550.383 bytes de pesos.

La arquitectura subyacente es VITS (variante Piper), con una etapa de duración, una etapa acústica y un decodificador, empaquetadas en un formato propietario híbrido `roota.raw-mixed.v1` con cuantización int8 por tensor (la duración en fp16). La interfaz de entrada acepta secuencias de identificadores de fonemas Piper generadas por `espeak-ng -v ms` y devuelve onda de audio a 22.050 Hz. Está pensado para despliegue ligero en el runtime sanoTTS, con un presupuesto de cómputo mínimo.

Su relevancia radica en cubrir TTS en malasio con licencia MIT y un tamaño que permite inferencia en CPU o en dispositivos de gama muy baja, a costa de una naturalidad limitada por el techo del modelo profesor y del presupuesto de 513k parámetros. No es un modelo conversacional ni multimodal: es un sintetizador de voz de una sola voz y un solo idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS / Piper (duración + acústica + decodificador) |
| Parametros totales | 513.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; se recomienda dividir el texto en frases) |
| Tipos de cuantizacion | int8 por tensor (acústica y decodificador), fp16 (duración); pesos en 550.383 bytes |
| Idiomas soportados | malasio (ms) |
| Licencia | MIT para los pesos; runtime sanoTTS MIT; herramientas GPL-3.0 |
| Formato de pesos | `roota.raw-mixed.v1` (raw binario con `manifest.json` de offsets, shapes y escalas) |
| Frecuencia de muestreo | 22.050 Hz |
| Modelo base | csukuangfj/vits-piper-id_ID-news_tts-medium (MIT) |
| Dataset de entrenamiento | malaysia-ai/scripted-malay-daily-use-speech-corpus |
| Libreria | sanotts |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS en su implementación Piper: un codificador de texto fonémico, un predictor de duraciones, un módulo acústico y un decodificador de waveform, entrenados de forma conjunta. La destilación parte del profesor `csukuangfj/vits-piper-id_ID-news_tts-medium`, al que se le sustituye el frontend de espeak-ng por la voz `ms`, de modo que la entrada al modelo son identificadores de fonemas Piper en malasio. Los pesos se serializan en un contenedor híbrido `roota.raw-mixed.v1` con cuantización int8 por tensor (descuantizada como `float32 = int8 * scale`, según `manifest.json`) y la etapa de duración en fp16.

No se dispone de información sobre el número de tokens de audio, la composición exacta del corpus ni si hubo etapas de RLHF o ajuste fino adicional más allá de la destilación. La variante Kamarul no introduce un entrenamiento nuevo: aplica un desplazamiento de tono de cuatro semitonos sobre los mismos pesos de Katijah durante la inferencia.

## Capacidades

- Síntesis de voz a partir de texto en malasio, con salida de waveform a 22.050 Hz.
- Entrada basada en fonemas: acepta secuencias de identificadores Piper generadas por `espeak-ng -v ms`.
- Voz única masculina (Kamarul), obtenida por postprocesado de tono sobre los pesos de Katijah.
- Inferencia de muy bajo coste: 513k parámetros y ~550 KB de pesos, apta para CPU y dispositivos embebidos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingüe: únicamente malasio.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones móviles en malasio: el tamaño de 550 KB permite empaquetar el modelo dentro de la app y sintetizar en el dispositivo sin conexión, con latencia baja en CPU.
- Asistentes de voz para dispositivos IoT y domótica: al requerir un presupuesto de cómputo mínimo, puede ejecutarse en microcontroladores o SBC para anuncios hablados en malasio.
- Accesibilidad para personas con discapacidad visual: lectura de textos cortos en malasio dividiendo el contenido en frases, dado que el modelo no gestiona bien entradas largas.
- Locución de contenido educativo o de divulgación: generación por lotes de audio para cursos o pódcasts en malasio, aceptando la naturalidad limitada a cambio de coste casi nulo.
- Pruebas de integración en pipelines de TTS: al usar el formato `roota.raw-mixed.v1` y el runtime sanoTTS, sirve como banco de pruebas para validar el flujo espeak-ng `ms` → fonemas → waveform.
- Prototipado de interfaces de voz en malasio: permite iterar sobre guiones y respuestas habladas sin depender de servicios en la nube ni de GPUs.
- Generación de avisos pregrabados en sistemas de megafonía o kioscos: la voz única y el bajo coste encajan en escenarios donde no se requiere variedad de locutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan unos 0,55 MB y el modelo cabe holgadamente en cualquier memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; el cuello de botella es el frontend `espeak-ng`, no la red neuronal.
- Opciones de despliegue: runtime sanoTTS (MIT), con entrada de fonemas Piper vía `espeak-ng -v ms`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en CPU, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kapas Kamarul 0.1 | 513.131 | no disponible | ms | MIT (pesos) | `roota.raw-mixed.v1` |
| csukuangfj/vits-piper-id_ID-news_tts-medium (profesor) | no disponible | no disponible | id | MIT | Piper |
| Modelos Piper multilingües de espeak-ng | variable (típicamente millones) | no disponible | varios | MIT | Piper/ONNX |

La comparación con alternativas de la misma categoría (TTS ligero basado en Piper/VITS) queda limitada porque no se dispone de datos de rendimiento publicados para este modelo ni para el profesor en la información proporcionada. Frente a Piper estándar, la diferencia principal es el empaquetado propietario `roota.raw-mixed.v1` y la cuantización int8 por tensor, que reducen el tamaño a ~550 KB.

## Limitaciones y advertencias

- Voz única y únicamente en malasio; no cubre otros idiomas ni variedad de locutores.
- Es necesario dividir el texto largo en frases; el modelo no está diseñado para entradas extensas.
- Los números y abreviaturas deben escribirse como palabras antes de la síntesis.
- La calidad está acotada por el profesor y por el presupuesto de 513k parámetros; el autor advierte que no alcanza naturalidad humana.
- Kamarul es una variante con tono desplazado de los mismos pesos de Katijah, no un modelo entrenado por separado; no debe presentarse como una voz distinta a nivel de pesos.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas en fonemas malasios poco representados en el corpus.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un profesor indonesio y un corpus malasio, la cobertura fonética y dialectal puede ser desigual.
- Licencia: pesos MIT y runtime sanoTTS MIT, pero las herramientas de destilación son GPL-3.0; conviene revisar la compatibilidad si se redistribuye el tooling junto con el modelo.
- El formato de pesos es propietario (`roota.raw-mixed.v1`); requiere el runtime sanoTTS o una implementación propia que lea `manifest.json`, lo que limita la portabilidad frente a formatos estándar como ONNX o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kapas-kamarul-0.1
- Modelo profesor: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/malaysia-ai/scripted-malay-daily-use-speech-corpus
- Runtime y herramientas sanoTTS: https://github.com/Ampixa/sanoTTS
