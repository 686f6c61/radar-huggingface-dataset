# saki22/koko-tts

## Resumen

Koko-TTS es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario saki22 y publicado en Hugging Face bajo licencia Apache 2.0. Con aproximadamente 24,6 millones de parámetros, emplea un marco de flow matching con una arquitectura UNet de estilo Matcha, condicionada por representaciones de texto basadas en RoPE, y se apoya en el vocoder neuronal Vocos de 24 kHz para generar la forma de onda final. El modelo está pensado para síntesis de voz en tiempo real con una huella computacional mínima.

El modelo se entrena sobre el dataset saki22/libritts-r-128spk-vocos-mel y ofrece 128 identidades de hablante (IDs de 0 a 127). Aunque está entrenado en inglés, el tokenizador es multilingüe. La síntesis se controla mediante parámetros de inferencia como la temperatura, la fuerza de classifier-free guidance, el número de pasos del solver ODE, el tipo de solver (euler o midpoint), el coeficiente de sway y el length_scale para ajustar la velocidad del habla.

Su relevancia radica en la combinación de un tamaño muy reducido (repo de 0,1 GB) con una calidad de audio declarada como alta y una latencia baja, lo que lo hace adecuado para despliegues en entornos con recursos limitados, incluidos dispositivos de consumo. No obstante, la información pública disponible es escasa: no se han publicado resultados de benchmarks ni detalles completos sobre el volumen de datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con UNet estilo Matcha y representaciones de texto basadas en RoPE; vocoder Vocos Mel 24 kHz |
| Parámetros totales | 24.593.097 (~24,6 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (tokenizador multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (código custom con `trust_remote_code`) |

## Arquitectura y entrenamiento

Koko-TTS sigue un paradigma de flow matching: el modelo aprende un campo de velocidad que transforma una distribución de ruido en mel-espectrogramas de 100 canales, resueltos mediante un solver ODE (euler o midpoint) con un número configurable de pasos (16 por defecto). La red principal es una UNet de estilo Matcha condicionada por representaciones de texto basadas en posiciones rotatorias (RoPE). La salida mel se convierte en audio a 24 kHz mediante el vocoder Vocos Mel 24 kHz (`charactr/vocos-mel-24khz`), que actúa como decodificador neuronal.

El entrenamiento se realizó sobre el dataset `saki22/libritts-r-128spk-vocos-mel`, derivado de LibriTTS-R con 128 hablantes y mel-espectrogramas extraídos con Vocos. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incluye una guía de fine-tuning que requiere extraer mel-espectrogramas de 100 dimensiones y duraciones por token mediante alineamiento forzado (por ejemplo, con `torchaudio.pipelines.MMS_FA`), lo que facilita su adaptación a voces y dominios propios.

## Capacidades

- Síntesis de voz a partir de texto en inglés con 128 voces predefinidas (IDs de hablante 0 a 127).
- Control fino de la generación mediante temperatura, classifier-free guidance, número de pasos ODE, solver (euler o midpoint), coeficiente de sway y length_scale para modificar la velocidad del habla.
- Salida de audio a 24 kHz mediante el vocoder Vocos.
- Tokenizador multilingüe, aunque el modelo está entrenado en inglés.
- Fine-tuning modular sobre datasets propios con mel-espectrogramas de 100 canales y duraciones por token.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de artículos y documentos: el modelo convierte texto en voz con una huella de 24,6 M de parámetros, lo que permite integrarlo en aplicaciones de lectura por voz sin depender de servicios en la nube.
- Asistentes de voz embebidos: su tamaño reducido y su inferencia con 16 pasos ODE permiten ejecutarlo en dispositivos con recursos limitados para respuestas habladas en tiempo real.
- Generación de audiolibros con múltiples voces: los 128 IDs de hablante permiten asignar voces distintas a personajes o secciones, y el length_scale ajusta el ritmo de narración.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, con control de velocidad mediante length_scale.
- Prototipado de interfaces conversacionales: la API de inferencia sencilla y la licencia Apache 2.0 facilitan experimentar con TTS en productos de voz antes de escalar a modelos mayores.
- Personalización de voces mediante fine-tuning: la guía incluida permite adaptar el modelo a un hablante concreto extrayendo mel-espectrogramas Vocos y duraciones con alineamiento forzado.
- Generación de avisos y notificaciones habladas en aplicaciones de productividad o domótica, donde la latencia baja y el consumo mínimo son prioritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,6 M de parámetros, los pesos en precisión completa ocupan aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son más que suficientes. También puede ejecutarse en CPU para aplicaciones no críticas en latencia.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, e incluso en entornos integrados.
- Opciones de despliegue: la model card documenta el uso mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y el vocoder Vocos. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor declara inferencia ultrarrápida en tiempo real, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koko-TTS | ~24,6 M | no disponible | inglés (tokenizador multilingüe) | Apache 2.0 | Hugging Face |
| Piper | no disponible | no disponible | múltiples | MIT | GitHub / Hugging Face |
| VITS | no disponible | no disponible | múltiples | MIT | GitHub |
| Matcha-TTS | no disponible | no disponible | inglés | MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad; los datos de contexto y benchmarks de las alternativas no están disponibles en esta ficha.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; aunque el tokenizador es multilingüe, la calidad en otros idiomas no está garantizada.
- No se han publicado evaluaciones objetivas de calidad (MOS, WER) ni benchmarks, por lo que el rendimiento real frente a alternativas no está cuantificado.
- Riesgo de alucinación o artefactos en la síntesis ante texto fuera de dominio, puntuación atípica o secuencias muy largas; no se documentan límites de longitud de entrada.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del autor, lo que requiere revisión de seguridad antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre las voces de LibriTTS-R ni sobre el dataset de entrenamiento.
- Los 128 hablantes están fijados por el entrenamiento; para voces nuevas es necesario fine-tuning con mel-espectrogramas Vocos y duraciones alineadas.
- No se documentan sesgos específicos de género, acento o edad en las voces disponibles.
- El repo tiene un tamaño de 0,1 GB y 56 descargas en el momento de la consulta, lo que indica una adopción aún limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saki22/koko-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/saki22/libritts-r-128spk-vocos-mel
- Vocoder Vocos Mel 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Muestras de audio: https://raw.githubusercontent.com/laki35/sempls/main/spkr0.wav, https://raw.githubusercontent.com/laki35/sempls/main/spkr46.wav, https://raw.githubusercontent.com/laki35/sempls/main/spkr123.wav
