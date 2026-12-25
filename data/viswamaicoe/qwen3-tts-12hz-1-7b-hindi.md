# viswamaicoe/Qwen3-TTS-12Hz-1.7B-Hindi

## Resumen

Qwen3-TTS-12Hz-1.7B-Hindi es un ajuste fino en hindi de Qwen3-TTS-12Hz-1.7B-Base, el modelo de texto a voz (TTS) con clonación de voz del equipo Qwen. Lo publica el usuario viswamaicoe y su propósito principal es introducir control explícito de pausas: una coma en el texto indica una pausa real de al menos 0,3 s. Además, mejora la precisión de lectura respecto al modelo base.

Con 1.928.677.440 parámetros y un tamaño de repositorio de 4,5 GB en formato safetensors, el modelo funciona en modo clonación de voz: se le proporciona un clip de referencia de 5-10 s y su transcripción, y genera audio con esa voz. Está entrenado sobre 45,8 horas (19.679 clips) del hablante femenino en hindi del corpus SYSPIN_S1.0 y se distribuye bajo licencia Apache-2.0.

Es relevante porque demuestra una receta reproducible de control prosódico mediante puntuación en un modelo TTS open source, y porque hace viable la síntesis en hindi de calidad controlada sin depender de servicios propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo TTS con clonación de voz; tokenizador de audio a 12 Hz); detalles del bloque no disponibles |
| Parámetros totales | 1.928.677.440 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hindi (`hi`); modo de inferencia con etiqueta `language="hindi"` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS-12Hz-1.7B-Base, un modelo de texto a voz con clonación de voz y tokenizador de audio a 12 Hz. El ajuste fino se aplicó sobre el "talker" del modelo base, con un nuevo identificador de idioma `hindi` (código de códec 2072), learning rate 3e-6, batch 8 y 1.000 pasos, incluyendo el clip de referencia en el prompt en el 70 % de las muestras. Los pesos liberados son una mezcla 0,5 × base + 0,5 × fine-tune (la fila del nuevo tag tomada del fine-tune), porque el fine-tune aislado degradaba las vocales finales (नमस्ते → नमस्ती).

El corpus de entrenamiento comprende las 19.679 clips (45,8 h) del hablante femenino en hindi de SYSPIN_S1.0, excluyendo clips con dígitos o caracteres latinos. Cada transcripción se alineó fonéticamente con su audio mediante Whisper-large-v3 (alineación por atención cruzada con DTW): toda silábica de 0,3 s o más entre dos palabras se convirtió en coma y las comas sin pausa se eliminaron, resultando en unas 2,6 comas por clip. Un primer intento con umbral de 0,15 s produjo 4,6 comas por clip y enseñó al modelo que tras una coma siempre sigue habla, de modo que no detenía la generación a final de frase. Los clips sin puntuación final recibieron `।`.

## Capacidades

- Síntesis de voz en hindi a partir de texto en devanagari.
- Clonación de voz mediante clip de referencia (5-10 s de habla limpia) más transcripción del clip (`ref_text`).
- Control de pausas mediante comas: una coma señala una pausa real del hablante de al menos 0,3 s; sin coma, las palabras se encadenan.
- Modo adicional de embedding de hablante (`x_vector_only_mode=True`), aunque menos fiable: produce balbuceo tras unas pocas palabras.
- Etiqueta de idioma `hindi` propia, ausente en el base (`auto` para hindi).
- No dispone de normalización de texto: números, fechas, abreviaturas y palabras en inglés deben escribirse en devanagari.

## Casos de uso

- Audiolibros y narración en hindi: el control de pausas por comas permite marcar respiraciones y ritmo en el texto fuente, y el modelo genera frase a frase con la voz del narrador clonada de un clip de referencia.
- Locución de noticias y boletines: con un clip de referencia de un locutor autorizado, se sintetizan titulares y párrafos breves con la entonación de ese locutor; la fiabilidad de lectura (CER medio de 0,038) lo hace adecuado para textos limpios en devanagari.
- Asistentes de voz y sistemas de IVR en hindi: la clonación con la voz de un agente permite conversaciones sintetizadas coherentes con la marca; la API con `generate_voice_clone` se integra en pipelines de aplicación.
- Accesibilidad y lectura de contenidos: conversión a audio de artículos y documentos en hindi para usuarios con discapacidad visual o como apoyo a la lectura.
- Generación de contenido para plataformas educativas: creación de lecciones en audio en hindi con una voz consistente, escribiendo los números y términos en inglés en devanagari.
- Prototipado de sonido para publicidad y vídeo: iteración rápida de locuciones en hindi clonando la voz de un presentador con consentimiento previo.
- Investigación en TTS y prosodia: base reproducible para estudiar el efecto de la puntuación en las pausas o para generar pares texto-audio controlados con fines de evaluación.

## Benchmarks y rendimiento

Evaluación del autor mediante transcripción de la salida con Whisper-large-v3 y comparación frente al texto de entrada, en modo de clip de referencia con el clip incluido en el repositorio. CER = proporción de caracteres leídos de forma incorrecta; "fallo" = CER superior a 0,3.

| Modelo | Fallos (11 frases × 2 semillas) | CER medio | CER mediana | Palabras exactas (17 frases × 3 semillas) |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (`auto`) | 0/22 | 0,083 | 0,061 | 82,6 % |
| Este modelo | 0/22 | 0,038 | 0,034 | 85,1 % |

El autor indica que la elección final entre versiones se hizo escuchando el audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1.928.677.440 parámetros totales y pesos en safetensors, la referencia más directa es el cálculo estándar de 2 bytes por parámetro en bfloat16 (≈3,9 GB) más memoria de activaciones y del tokenizador de audio, que no se especifica.
- GPU recomendadas: no disponible; el ejemplo de la model card asigna el modelo a `cuda:0` en bfloat16.
- Encaje en GPU de consumo: no confirmado por el autor; por tamaño de pesos, es esperable que quepa en GPU de 8-12 GB en bfloat16, aunque la memoria real de picos no está publicada.
- Opciones de despliegue: paquete `qwen-tts` con `Qwen3TTSModel.from_pretrained` (`device_map`, `dtype=torch.bfloat16`, `attn_implementation="sdpa"`), `example.py` para uso por línea de comandos y `soundfile` para leer y escribir WAV. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER medio en hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-TTS-12Hz-1.7B-Hindi) | 1,93 B | no disponible | 0,038 | Apache-2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base | no disponible (base del fino) | no disponible | 0,083 | Apache-2.0 | Hugging Face |
| Otros modelos TTS en hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, único punto de referencia con datos publicados en la información disponible.

## Limitaciones y advertencias

- Una sola voz de entrenamiento: una hablante femenina de estudio; otras voces se clonan, pero su pronunciación sigue a esta hablante.
- Algunas vocales finales ए/ऐ derivan ocasionalmente hacia ई (`के दिन` → `की दिन`).
- Sin normalización de texto: números, fechas, abreviaturas y palabras en inglés deben escribirse en devanagari.
- Las entradas largas son menos fiables que las frases individuales; se recomienda generar frase a frase y unir el audio.
- El modo de solo embedding de hablante (`x_vector_only_mode=True`) balbucea tras unas pocas palabras; usar el modo con `ref_text`.
- Las métricas de fiabilidad provienen de un conjunto de prueba pequeño (11 y 17 frases).
- Riesgo de uso indebido: el modelo puede imitar una voz a partir de unos segundos de audio; solo se deben clonar voces con consentimiento, no suplantar a personas ni generar declaraciones falsas, y etiquetar el audio como sintético cuando pueda confundirse con una grabación real.
- Sesgos concretos del modelo: no disponibles más allá de la voz única femenina y las derivas vocálicas señaladas.
- Licencia: pesos Apache-2.0; los datos de entrenamiento SYSPIN_S1.0 son CC-BY-4.0 y el autor pide citar el corpus en investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/Qwen3-TTS-12Hz-1.7B-Hindi
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Corpus SYSPIN_S1.0: https://vaani.iisc.ac.in/dataset/syspindataset
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Whisper-large-v3: https://huggingface.co/openai/whisper-large-v3
