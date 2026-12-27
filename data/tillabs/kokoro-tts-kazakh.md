# TilLabs/kokoro-tts-kazakh

## Resumen

Kokoro TTS Kazakh (`km_m1`) es un modelo de síntesis de voz (text-to-speech) de un solo hablante para el idioma kazajo, desarrollado por TilLabs mediante el ajuste fino de la arquitectura Kokoro-82M de hexgrad sobre el corpus ISSAI KazakhTTS2. Con 82 millones de parámetros y una frecuencia de muestreo de 24 kHz, resuelve la generación de voz natural en kazajo, un idioma con escasa cobertura en los sistemas TTS comerciales y open source habituales.

La relevancia del checkpoint radica en su eficiencia y en la metodología de selección documentada por los autores: el modelo funciona en tiempo real incluso en CPU de un solo hilo (factor de tiempo real de 0,39× con 6 núcleos físicos y un pico de memoria de aproximadamente 1,4 GB), sin necesidad de GPU. Además, los autores validaron los checkpoints candidatos mediante WER sobre frases reservadas, descartando variantes con colapso del codificador de estilo (131,3 % y 217,4 % de WER) frente al 16,4 % del checkpoint final.

El modelo se publica bajo licencia Apache 2.0, con un repositorio de 0,7 GB, y va dirigido a desarrolladores que necesiten voces kazajas ligeras para aplicaciones de lectura, accesibilidad o integración en pipelines de audio sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (basada en StyleTTS2, con codificador de estilo y PL-BERT para prosodia) |
| Parametros totales | 82 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la entrada es texto fonemizado sin ventana de contexto fija) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante; el checkpoint `.pth` se usa tal cual en CPU) |
| Idiomas soportados | Kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch con formato legacy `weight_norm` mediante claves `weight_g`/`weight_v`), voicepack `.pt`, `config.json` |
| Frecuencia de muestreo | 24 kHz, 80 bandas mel |
| Hablante | `km_m1` (masculino, un solo hablante) |
| Fonemización | espeak-ng vía misaki, salida IPA |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, una arquitectura de 82 millones de parámetros derivada de StyleTTS2 que combina un generador acústico, un codificador de estilo y un modelo de lenguaje fonémico (PL-BERT) para modelar prosodia. La fonemización se realiza con espeak-ng a través de la librería misaki, generando transcripciones IPA que alimentan la red. El entrenamiento se llevó a cabo con el framework kikiri-tts (StyleTTS2 en dos etapas), con tamaño de lote de 12, optimizador AdamW (betas 0,0/0,99, eps 1e-9, weight decay 1e-4) y tasas de aprendizaje de 1e-4 para el módulo acústico y 1e-5 para PL-BERT.

Los datos provienen del corpus ISSAI KazakhTTS2, con un total de 269,9 horas y 5 hablantes; para la voz `km_m1` se emplearon 102,8 horas distribuidas en 48.154 clips de audio. El entrenamiento constó de 5 épocas de etapa 1 (13 horas) y 5 épocas de etapa 2 (38,6 horas), con `joint_epoch` fijado en 2 para introducir las pérdidas adversariales y de SLM, condición que los autores señalan como necesaria para evitar el colapso del codificador de estilo. La pérdida de validación de la etapa 2 descendió de forma monótona de 0,402 a 0,385.

Como innovación destacable en el proceso, los autores evaluaron varios checkpoints candidatos sintetizando 20 frases de validación reservadas y calculando el WER con un modelo Whisper ajustado a kazajo mediante `jiwer`: el checkpoint final obtuvo 16,4 % de WER, mientras que un candidato etiquetado `epoch4_good` dio 131,3 % (bucle repetitivo) y `epoch9_collapsed` dio 217,4 % (colapso confirmado del codificador de estilo). El voicepack `km_m1.pt` y el decodificador `kokoro_kazakh.pth` se exportaron del mismo checkpoint de entrenamiento, lo que evita desajustes entre ambos.

## Capacidades

- Síntesis de voz en kazajo de un solo hablante masculino (`km_m1`) a 24 kHz.
- Entrada de texto en kazajo con fonemización automática a IPA mediante espeak-ng/misaki.
- Control de velocidad de síntesis mediante el parámetro `speed` (valor por defecto 1,0).
- Inferencia en tiempo real sin GPU, con factor de tiempo real inferior a 1× incluso en un solo hilo de CPU.
- Voicepack seleccionable mediante la longitud de la secuencia de fonemas (`ref_s`), lo que permite ajustar el estilo de referencia por longitud.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y artículos en kazajo: el modelo sintetiza texto plano con fonemización automática y funciona en CPU a más de 2× tiempo real con 6 hilos, por lo que puede servir contenido en webs sin servidores con GPU.
- Accesibilidad para usuarios con discapacidad visual: integración en lectores de pantalla o aplicaciones móviles que conviertan texto kazajo en audio, gracias a un consumo de memoria estable de unos 1,4 GB y a la ausencia de requisitos de aceleración.
- Avisos y mensajes pregrabados en sistemas de megafonía o atención telefónica: se puede pregenerar audio para notificaciones, menús IVR o alertas del transporte público en kazajo y almacenar los WAV resultantes.
- Producción de audiolibros y material educativo en kazajo: el modelo permite generar capítulos completos por lotes en una máquina de escritorio; conviene revisar la prosodia por la limitación de un único hablante y el WER del 16,4 % en validación.
- Localización de contenido audiovisual: generación de pistas de voz en off para vídeos educativos, tutoriales o presentaciones institucionales que requieran una voz masculina en kazajo.
- Prototipado de asistentes conversacionales kazajos: uso del modelo como módulo TTS junto a un LLM y un ASR en pruebas de concepto sin infraestructura de GPU, sustituyendo después por un sistema de mayor calidad si la producción lo exige.
- Generación de datos sintéticos de voz para entrenamiento: creación de pares texto-audio en kazajo para aumentar corpus de ASR o de reconocimiento de hablante, con control de velocidad y longitud de referencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la evaluación de calidad mediante WER sobre 20 frases reservadas (Whisper ajustado a kazajo y `jiwer`) y a las pruebas de rendimiento en CPU. No se han publicado resultados de benchmarks estándar (MOS, MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Voicepack | WER en conjunto reservado | Verdict del autor |
|---|---|---|
| `final` (esta release) | 16,4 % | Voz limpia e inteligible |
| `epoch4_good` | 131,3 % | Bucle repetitivo, incompatible con el decodificador actual |
| `epoch9_collapsed` | 217,4 % | Colapso confirmado del codificador de estilo |

Rendimiento en CPU (AMD Ryzen 5 5500U, 6 núcleos físicos / 12 hilos SMT, sin GPU; conjunto de prueba de 3 frases y 22,45 s de audio):

| Hilos de CPU | Tiempo de síntesis | RTF | Velocidad vs. tiempo real | RAM pico |
|---|---|---|---|---|
| 1 | 20,9 s | 0,93× | 1,1× | 1,46 GB |
| 2 | 13,1 s | 0,58× | 1,7× | 1,46 GB |
| 3 | 11,0 s | 0,49× | 2,0× | 1,39 GB |
| 4 | 9,5 s | 0,42× | 2,4× | 1,41 GB |
| 5 | 9,1 s | 0,41× | 2,5× | 1,41 GB |
| 6 | 8,7 s | 0,39× | 2,6× (pico) | 1,41 GB |
| 8 | 9,7 s | 0,43× | 2,3× | 1,42 GB |
| 10 | 9,7 s | 0,43× | 2,3× | 1,42 GB |
| 12 | 10,1 s | 0,45× | 2,2× | 1,39 GB |

El rendimiento escala hasta el número de núcleos físicos (6 en esta máquina); a partir de ahí, los hilos SMT añaden sobrecarga de planificación y el rendimiento empeora ligeramente. La memoria pico se mantiene plana en torno a 1,4 GB.

## Requisitos de hardware

- VRAM estimada: no aplica para el uso previsto (CPU); el modelo no requiere GPU. Si se ejecuta en GPU, el checkpoint de 82 M de parámetros ocupa unos pocos cientos de MB, aunque los autores no publican cifras de VRAM.
- Memoria RAM: pico estable de aproximadamente 1,4 GB durante la síntesis, medido en Ryzen 5 5500U.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU y los autores no documentan GPU específicas.
- Cabe en GPU de consumo: sí, por tamaño (82 M de parámetros), pero no es el escenario documentado. Funciona en CPU de escritorio y en portátiles como el Ryzen 5 5500U.
- Opciones de despliegue: `kokoro` de PyTorch con `misaki[kk]` (espeak-ng) y el script `inference_kazakh.py` del repositorio kikiri-tts. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: RTF de 0,93× con 1 hilo y 0,39× con 6 hilos (2,6× más rápido que el tiempo real) para un conjunto de 22,45 s de audio. Con 12 hilos, RTF de 0,45×.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la tabla se limita a los datos objetivos de arquitectura, licencia y disponibilidad.

| Modelo | Parametros | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TilLabs/kokoro-tts-kazakh (`km_m1`) | 82 M | Kazajo (`kk`) | Texto sin límite fijo documentado | Apache 2.0 | Hugging Face (508 descargas, 4 likes) |
| hexgrad/Kokoro-82M (base) | 82 M | Multilingüe (no documentado en detalle) | Texto sin límite fijo documentado | Apache 2.0 | Hugging Face |
| ISSAI KazakhTTS2 | No disponible | Kazajo (`kk`) | Corpus de 269,9 h, 5 hablantes | No disponible | Repositorio GitHub IS2AI |
| StyleTTS2 (referencia) | No disponible | Inglés principalmente | Texto sin límite fijo documentado | MIT (según su repositorio) | GitHub |

La comparación de calidad objetiva entre Kokoro-82M base y este ajuste kazajo no está disponible en la información proporcionada; el único dato de calidad del checkpoint es el WER del 16,4 % en el conjunto reservado.

## Limitaciones y advertencias

- Un solo hablante (voz masculina `km_m1`): no hay voces femeninas ni variedad de estilos en esta release; el corpus completo ISSAI KazakhTTS2 tiene 5 hablantes.
- Riesgo de alucinación y artefactos: en modelos TTS se manifiesta como bucles repetitivos o audio ininteligible; el WER del 16,4 % en validación indica que una fracción no trivial de palabras puede no reconocerse correctamente, por lo que conviene revisar audio antes de publicación.
- El entrenamiento con StyleTTS2/GAN puede colapsar silenciosamente el codificador de estilo: los propios autores advierten de que no se deben seleccionar checkpoints por nombre o número de época sin evaluar WER.
- Sensibilidad al formato de pesos: el checkpoint usa el formato legacy `weight_norm` (`weight_g`/`weight_v`). Si se reexporta desde otra versión de PyTorch con `parametrizations.weight.original0`/`original1`, `load_state_dict` puede omitir silenciosamente los pesos del decodificador y del predictor, generando ruido en lugar de voz.
- Limitación de idioma: solo kazajo; no se documenta soporte multilingüe ni mezcla con otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo hereda las condiciones de Kokoro-82M y kikiri-tts; conviene revisar las dependencias (espeak-ng y misaki) por si imponen condiciones adicionales.
- Requiere dependencias nativas: `espeak-ng` para la fonemización kazaja; sin él, la conversión a IPA falla.
- El control de estilo mediante `ref_s` depende de la longitud de la secuencia de fonemas y del voicepack; no se documentan instrucciones para ajustar prosodia, emoción o acento.
- No hay datos publicados de sesgos demográficos ni de evaluación MOS subjetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TilLabs/kokoro-tts-kazakh
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Corpus ISSAI KazakhTTS2: https://github.com/IS2AI/Kazakh_TTS
- Framework kikiri-tts: https://github.com/semidark/kikiri-tts
- StyleTTS2: https://github.com/yl4579/StyleTTS2
- misaki (fonemización): https://github.com/hexgrad/misaki
- Perfil de Nuraidar Mambetaly: https://www.linkedin.com/in/nuraidar-mambetaly-b4120a330/
- Perfil de Anuar Sultanbekov: https://www.linkedin.com/in/anuar-sultanbekov-747288249
- Perfil de Altair Balakhazy: https://www.linkedin.com/in/altair-balakhazy-197843354/
