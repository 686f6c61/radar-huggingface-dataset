# prabhatpankaj/anahad-tts

## Resumen

Anahad TTS v0 es un modelo de conversion texto a voz (text-to-speech) de codigo abierto desarrollado por prabhatpankaj, primer miembro de la familia Anahad de modelos de voz y lenguaje. El modelo es un sintetizador acustico de 2,3 millones de parametros que predice un mel-espectrograma a partir de fonemas y lo convierte en audio de 24 kHz mediante el decodificador neuronal Vocos.

Su principal novedad es que se ha destilado a partir de Kokoro-82M, un modelo de texto a voz de 82 millones de parametros, reduciendo el tamano del modelo acustico en mas de 35 veces manteniendo un comportamiento cercano al profesor. Soporta ingles, hindi y habla mezclada ingles-hindi (Hinglish), lo que lo hace especialmente relevante para aplicaciones en mercados donde el codeswitching es habitual.

Con licencia Apache-2.0 para codigo y pesos, un fichero de checkpoint de 9,2 MB y una tasa de muestreo de 24 kHz, Anahad TTS v0 esta pensado para despliegue ligero en entornos con recursos limitados (edge, CPU o GPU de consumo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico ConvNeXt-1D (fonemas a log-mel) + decodificador Vocos con iSTFT |
| Parametros totales | ~2,3 M (modelo acustico) + 13,5 M (decodificador Vocos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), Hinglish (mezcla) |
| Licencia | Apache-2.0 (espeak-ng, dependencia opcional para hindi/OOV, es GPL-3.0) |
| Formato de pesos | PyTorch (`anahad_v0.pt`, 9,2 MB) |

## Arquitectura y entrenamiento

El modelo acustico de Anahad TTS v0 es una red ConvNeXt-1D de unos 2,3 millones de parametros que toma una secuencia de fonemas y predice un mel-espectrograma logaritmico. Ese mel-espectrograma se pasa al decodificador Vocos (13,5 millones de parametros, licencia MIT, sintesis por iSTFT) que genera audio mono a 24 kHz con 100 bandas mel.

El modelo se ha obtenido por destilacion de Kokoro-82M (Apache-2.0), que actua como profesor. La conversion grafema-fonema (G2P) emplea misaki para ingles y espeak-ng para hindi y fonemas fuera de vocabulario. Las frases de entrenamiento provienen de Tatoeba (licencia CC-BY). La evaluacion se realiza mediante ASR sintetico de ida y vuelta: se sintetiza el texto, se transcribe con Whisper-medium y se mide el error respecto a la entrada original.

## Capacidades

- Sintesis de voz en ingles, hindi y Hinglish (oraciones con palabras de ambos idiomas mezcladas).
- Generacion de audio mono a 24 kHz en un unico paso acustico seguido de decodificacion neuronal.
- Interfaz por linea de comandos (`anahad-tts`) y por API de Python (`anahad.tts.Anahad`).
- Modo Hinglish con argumento `--lang mixed` para textos codeswitched.
- Gestion automatica de descarga de pesos desde Hugging Face al primer uso.
- No dispone de clonacion de voz: una unica voz por idioma.

## Casos de uso

- Generacion de audiolibros en ingles y hindi: el modelo sintetiza frases largas a 24 kHz en un solo paso, lo que permite procesar capitulos completos de forma local sin depender de servicios en la nube.
- Asistentes de voz en aplicaciones de consumo en la India: el soporte nativo de Hinglish con `--lang mixed` cubre usuarios que mezclan ingles y hindi en una misma frase, un escenario comun en soporte y notificaciones.
- Sintesis en dispositivos con recursos limitados (edge): con 2,3 millones de parametros acusticos y un checkpoint de 9,2 MB, el modelo cabe en dispositivos embebidos o Raspberry Pi para avisos y accesibilidad.
- Prototipado rapido en entornos de investigacion: el codigo y el checkpoint son ligeros, y la CLI permite generar muestras en segundos para evaluar calidad antes de integrar el modelo en un pipeline mayor.
- Generacion de notificaciones por voz en aplicaciones moviles en ingles y hindi: la latencia y el peso reducido facilitan la sintetizacion local sin conexion.
- Benchmark de tecnicas de destilacion TTS: al provenir de Kokoro-82M, sirve como referencia reproducible para comparar estrategias de compresion de modelos de voz.

## Benchmarks y rendimiento

| Idioma | Anahad (WER / CER) | Kokoro (profesor, WER / CER) | Diferencia |
|---|---|---|---|
| en | 21,2 % / 11,9 % | 4,6 % / 3,5 % | ~16 puntos WER |
| hi | 32,9 % / 17,3 % | 27,5 % / 10,9 % | ~5 puntos WER |

Evaluacion mediante ASR sintetico de ida y vuelta con Whisper-medium sobre frases retenidas. El profesor Kokoro-82M se muestra como techo de calidad bajo el mismo esquema de evaluacion.

## Requisitos de hardware

- VRAM estimada: el modelo acustico (~2,3 M) y el decodificador Vocos (~13,5 M) suman menos de 16 millones de parametros, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria en precision float32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; por ejemplo RTX 3050, RTX 4060, RTX 4090, A100 o H100 (el modelo no aprovecha grandes GPUs).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna. Tambien es viable en CPU dado el reducido numero de parametros.
- Opciones de despliegue: paquete Python `anahad` instalado desde GitHub (`pip install git+https://github.com/prabhatpankaj/anahad.git`) y CLI `anahad-tts`; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: espeak-ng debe instalarse en el sistema (por ejemplo `brew install espeak-ng` en macOS) para hindi y fonemas fuera de vocabulario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anahad TTS v0 | ~2,3 M acustico + 13,5 M Vocos | no disponible | en, hi, Hinglish | Apache-2.0 (espeak-ng opcional GPL-3.0) | Hugging Face y GitHub |
| Kokoro-82M (profesor) | 82 M | no disponible | multiidioma | Apache-2.0 | Hugging Face |
| Otros modelos TTS de codigo abierto | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

Anahad TTS v0 es una destilacion de Kokoro-82M: reduce el modelo acustico a ~2,3 M manteniendo el decodificador Vocos de 13,5 M. En la evaluacion con Whisper-medium, el WER en hindi queda a unos 5 puntos del profesor y el de ingles a unos 16 puntos.

## Limitaciones y advertencias

- La calidad esta acotada por el profesor Kokoro-82M: el modelo no puede superar a Kokoro.
- El rendimiento en hindi queda por detras del de ingles, en parte porque la voz hindi de Kokoro ya es de calidad media.
- Una unica voz por idioma; no hay clonacion de voz ni seleccion de hablante.
- El uso de espeak-ng (GPL-3.0) para hindi y fonemas fuera de vocabulario implica que una obra combinada que lo incluya queda sujeta a la GPL. Es un paquete del sistema instalado aparte, no viene empaquetado con los pesos.
- Riesgo de alucinacion o pronunciacion incorrecta en nombres propios, siglas y texto fuera de vocabulario, especialmente en hindi.
- Las frases de entrenamiento provienen de Tatoeba (CC-BY); revisar las atribuciones del fichero NOTICE del repositorio.
- Modelo en version v0 con 0 descargas en el momento de la ficha; su estabilidad y soporte en produccion no estan validados.

## Enlaces

- Hugging Face: https://huggingface.co/prabhatpankaj/anahad-tts
- Repositorio GitHub: https://github.com/prabhatpankaj/anahad
- Aviso de atribuciones (NOTICE): https://github.com/prabhatpankaj/anahad/blob/main/NOTICE
- Modelo profesor Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Decodificador Vocos: https://github.com/gemelo-ai/vocos
