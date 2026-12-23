# StatsGary/speecht5-tts-british-isles-voices

## Resumen

`StatsGary/speecht5-tts-british-isles-voices` es un ajuste fino de SpeechT5 para síntesis de voz (text-to-speech) especializado en acentos de las Islas Británicas: inglés meridional, Midlands, norteño, escocés, galés e irlandés. Lo desarrolla StatsGary como tutorial de la serie hug-and-tune (notebook 10) y parte del modelo base `microsoft/speecht5_tts`, publicado con licencia CC-BY-SA-4.0.

El modelo resuelve un problema concreto: SpeechT5 original no cubre de forma fiable la variación dialectal del inglés británico e irlandés. Este ajuste añade 110 hablantes de 11 grupos de acento procedentes del dataset UK and Ireland English Dialect, junto con un "diseñador de voces" que permite construir voces inventadas mediante sliders (pitch, rango de pitch, tamaño de voz, velocidad, volumen y breathiness) sin clonar a ninguna persona real.

Con 144,4 millones de parámetros y un repositorio de 0,6 GB, es un modelo pequeño y ligero, pensado para investigación, prototipos de accesibilidad y narración con voces sintéticas. Su relevancia radica en que demuestra un flujo completo de ajuste fino de TTS con control de acento y verificación automática de inteligibilidad (WER con Whisper) y similitud de voz (x-vectors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con pre-net y post-net, más vocoder HiFi-GAN externo) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; clips de entrenamiento de hasta 10 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (variantes británicas e irlandesas) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura encoder-decoder de tipo transformer diseñada para tareas de habla y texto, con un vocoder HiFi-GAN (`microsoft/speecht5_hifigan`) que convierte los espectrogramas en waveform a 16 kHz. El modelo usa embeddings de hablante basados en x-vectors de `speechbrain/spkrec-xvect-voxceleb`, lo que permite condicionar la síntesis a una identidad vocal concreta o a una voz inventada construida en el espacio de embeddings.

El ajuste fino se realizó sobre 8.845 clips (11,6 horas) de 110 hablantes del dataset UK and Ireland English Dialect (`ylacombe/english_dialects`), con un máximo de 2 ficheros por grupo de acento. Se eliminaron clips con dígitos o caracteres fuera del alfabeto de SpeechT5 y se recortó el silencio inicial y final. Se reservaron 60 frases (eliminando todas sus grabaciones del entrenamiento) y 10 hablantes completos (uno por grupo de acento con al menos tres hablantes). El entrenamiento consistió en 2.000 pasos de 16 clips, learning rate de 1e-05 con warm-up y decaimiento lineal, precisión fp16, clips de hasta 10 segundos; el mejor loss de validación se alcanzó en el paso 2.000 y el entrenamiento tardó 14 minutos en una GPU. El vocoder no se ajustó.

La innovación destacable es el "voice designer": una base ortonormal (`voice_basis.npz`) con dirección media, escalas y direcciones que permite generar embeddings de voz a partir de sliders, con una comprobación (`speaker_shadows`) que rechaza voces demasiado cercanas a hablantes reales. Las ediciones de pitch, rango, tamaño, velocidad, volumen y breathiness se aplican con el vocoder WORLD (`pyworld`).

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con acentos británicos e irlandeses: Southern, Midlands, Northern, Scottish, Welsh e Irish, en voces masculinas y femeninas.
- Diseño de voces inventadas mediante sliders en el espacio de embeddings de hablante.
- Control fino de prosodia y timbre: pitch, rango de pitch, tamaño de voz, velocidad, volumen y breathiness (vía WORLD/pyworld).
- Condicionamiento por hablante mediante x-vectors, lo que permite seleccionar voces conocidas o construir nuevas.
- Generación de waveform a 16 kHz con el vocoder HiFi-GAN de SpeechT5.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada).
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.

## Casos de uso

- Narración con voces inventadas: el voice designer permite generar locuciones con identidades vocales que no corresponden a ninguna persona real, útil para audiolibros, vídeos corporativos o contenido educativo sin riesgos de suplantación.
- Prototipos de accesibilidad: lectura en voz alta de textos con acentos británicos o irlandeses para usuarios que necesitan una voz regional concreta, usando los presets de `voices.json`.
- Investigación en síntesis de voz: banco de pruebas reproducible para estudiar variación dialectal, con métricas automáticas (WER con Whisper y similitud x-vector) y particiones de test por acento.
- Docencia y tutoriales: el modelo forma parte de la serie hug-and-tune (notebook 10) y sirve como ejemplo completo de ajuste fino de TTS con evaluación automática.
- Generación de datos sintéticos para entrenamiento: se pueden producir clips etiquetados por grupo de acento para aumentar datasets de ASR o de identificación de acento, siempre etiquetando el audio como generado por IA.
- Clonación de voz propia: el modelo permite condicionar la síntesis con el x-vector del propio usuario para aplicaciones personales, con consentimiento explícito.
- Pruebas de integración en pipelines de audio: al ser un modelo de 144 M de parámetros y 0,6 GB, se puede desplegar en entornos con recursos limitados para validar flujos de TTS antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden inteligibilidad (WER con `openai/whisper-large-v3-turbo`, menor es mejor) y similitud de voz (coseno entre x-vectors de audio sintético y grabaciones reales, mayor es mejor). Los intervalos de confianza al 95 % remuestrean hablantes completos.

| Modelo | Test | WER (IC 95 %) | Similitud de voz | Balbuceo o corte |
|---|---|---|---|---|
| SpeechT5 (original) | frases nuevas, voces conocidas | 0,085 (0,047 a 0,138) | 0,961 | 0 % |
| SpeechT5 (original) | frases nuevas, voces nuevas | 0,046 (0,037 a 0,056) | 0,961 | 0 % |
| Este modelo | frases nuevas, voces conocidas | 0,063 (0,042 a 0,083) | 0,960 | 0 % |
| Este modelo | frases nuevas, voces nuevas | 0,057 (0,035 a 0,080) | 0,960 | 0 % |
| Grabaciones reales (techo) | voces nuevas | 0,047 | 0,982 | - |

Desglose por grupo de acento (ambos conjuntos de test):

| Grupo de acento | Clips | WER base | WER ajustado | Similitud base | Similitud ajustada |
|---|---|---|---|---|---|
| irish_male | 14 | 0,076 | 0,070 | 0,963 | 0,964 |
| midlands_female | 6 | 0,055 | 0,041 | 0,965 | 0,967 |
| midlands_male | 14 | 0,086 | 0,079 | 0,962 | 0,964 |
| northern_female | 14 | 0,046 | 0,072 | 0,965 | 0,963 |
| northern_male | 14 | 0,032 | 0,090 | 0,957 | 0,956 |
| scottish_female | 13 | 0,043 | 0,036 | 0,961 | 0,960 |
| scottish_male | 13 | 0,152 | 0,034 | 0,960 | 0,964 |
| southern_female | 13 | 0,053 | 0,020 | 0,966 | 0,963 |
| southern_male | 13 | 0,054 | 0,046 | 0,959 | 0,960 |
| welsh_female | 13 | 0,043 | 0,086 | 0,961 | 0,954 |
| welsh_male | 13 | 0,051 | 0,065 | 0,955 | 0,948 |

Las diferencias frente al SpeechT5 original no son claras estadísticamente: en voces conocidas, -0,022 de WER (IC 95 % -0,077 a +0,014); en voces nuevas, +0,010 (IC 95 % -0,016 a +0,038). En similitud de voz, -0,001 en ambos casos (IC 95 % -0,003 a +0,001). Como referencia, dos clips del mismo hablante real puntúan una mediana de 0,970 en similitud y dos hablantes distintos 0,892.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 144,4 M de parámetros (unos 0,58 GB en fp32 y unos 0,29 GB en fp16), más el vocoder HiFi-GAN; en la práctica cabe en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para prototipos.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM; el repositorio completo ocupa 0,6 GB.
- Opciones de despliegue: `transformers` (SpeechT5Processor, SpeechT5ForTextToSpeech, SpeechT5HifiGan) es la vía documentada; el modelo está marcado como `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento de 2.000 pasos tardó 14 minutos en una GPU, lo que da una idea del coste computacional del ajuste fino, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SpeechT5 británico-irlandés) | 144,4 M | clips de hasta 10 s en entrenamiento | WER 0,057-0,063; similitud 0,960 | CC-BY-SA-4.0 | Hugging Face, transformers |
| microsoft/speecht5_tts (base) | ~144 M | no disponible | WER 0,046-0,085; similitud 0,961 | MIT (según el modelo base) | Hugging Face, transformers |
| Otros TTS multilingües open source (p. ej. XTTS, Bark) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base muestra que el ajuste fino no mejora de forma clara las métricas automáticas globales, pero sí aporta cobertura explícita de acentos británicos e irlandeses y el mecanismo de voice designer. No se dispone de datos de benchmarks de otros modelos TTS en la información proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- Las métricas publicadas son automáticas (WER con Whisper y similitud x-vector) y no capturan la naturalidad o agradabilidad percibida de la voz; no se realizó ninguna prueba de escucha con evaluadores humanos.
- Whisper puede transcribir mal grafías británicas o nombres propios, lo que introduce ruido en el WER.
- La similitud x-vector es una medida gruesa que no está diseñada para capturar el acento; diferencias de unas milésimas son pequeñas.
- El ajuste fino empeora el WER en algunos grupos de acento (northern_male pasa de 0,032 a 0,090; welsh_female de 0,043 a 0,086), aunque la variabilidad entre hablantes es alta.
- Riesgo de alucinación y de artefactos de pronunciación: como todo TTS, puede producir audio inteligible pero incorrecto en nombres, siglas o texto fuera del dominio de entrenamiento.
- Restricciones de licencia: CC-BY-SA-4.0 obliga a atribuir y a compartir derivados bajo la misma licencia; hay que revisar la compatibilidad con el uso comercial previsto.
- Uso responsable: el autor prohíbe explícitamente suplantar a personas, clonar voces sin consentimiento claro e informado y clonar figuras públicas; el audio sintético debe etiquetarse como generado por IA.
- El modelo solo cubre inglés; no se documenta soporte para otros idiomas.
- El vocoder no se ajustó, por lo que la calidad final depende del HiFi-GAN original de Microsoft.
- El modelo se publicó como tutorial; no hay garantías de mantenimiento ni de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/speecht5-tts-british-isles-voices
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder HiFi-GAN: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset UK and Ireland English Dialect: https://huggingface.co/datasets/ylacombe/english_dialects
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
- Serie hug-and-tune (notebook 10): https://github.com/StatsGary/hug-and-tune
