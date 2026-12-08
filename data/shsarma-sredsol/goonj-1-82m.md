# shsarma-sredsol/goonj-1-82M

## Resumen

goonj-1-82M es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario shsarma-sredsol como un ajuste fino (finetune) de Kokoro-82M de hexgrad. Está especializado en hindi, inglés indio y hinglish (hindi romanizado), y su principal innovación es incluir 15 voicepacks de persona preintegrados, de modo que la generación solo requiere texto y el nombre de la persona, sin necesidad de audio de referencia. Resuelve el problema de desplegar voces indias naturales en entornos con recursos limitados, ya que con 82 millones de parámetros es capaz de ejecutarse en CPU.

El modelo emplea la arquitectura StyleTTS2 subyacente de Kokoro-82M, un modelo TTS no autorregresivo basado en difusión (en esta configuración sin difusión) que genera audio a 24 kHz. Se entrenó sobre el dataset sintético BH-Builds/mac-audio, compuesto por unas 5.000 clips y aproximadamente 10 horas de audio distribuidas en 15 voces. Es relevante ahora porque demuestra que es posible obtener voces multilingües indias de calidad razonable con un modelo de tan solo 82M de parámetros, apto para despliegue en el borde (edge) y en CPU, frente a alternativas de 800M a 1.7B parámetros que requieren GPU de servidor.

La licencia Apache 2.0, heredada de Kokoro-82M, facilita su uso comercial. El repositorio ocupa 0,3 GB e incluye los pesos en formato KModel (.pth), la configuración, los 15 voicepacks, un script de inferencia de referencia y un léxico de aproximadamente 300 palabras para el G2P de hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (KModel de Kokoro), no autorregresiva, sin difusion en esta configuracion |
| Parametros totales | 82M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS); entrada de texto por fonemas, voicepacks de 510 posiciones |
| Tipos de cuantizacion | no disponible (pesos en float32, formato .pth) |
| Idiomas soportados | hindi (devanagari), ingles indio, hinglish (hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (KModel); voicepacks .pt en float32 con forma [510, 1, 256] |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, la arquitectura que sustenta Kokoro-82M. Se trata de un sistema TTS no autorregresivo que combina un encoder acústico, un encoder de estilo/prosodia y un decodificador, y que en esta configuración opera sin el módulo de difusión. La generación produce audio mono a 24 kHz. Los voicepacks de persona se obtuvieron promediando las salidas de los encoders de estilo y prosodia sobre los clips de entrenamiento de cada persona, lo que permite prescindir de audio de referencia en inferencia.

El entrenamiento consistió en un ajuste fino en dos etapas sobre los pesos de Kokoro-82M v1.0, con 15 hablantes, siguiendo la receta kikiri-tts. La etapa 1 (acústica) se detuvo pronto a las 13 épocas de 30, con batch 8 y una pérdida mel de validación final de 0,264. La etapa 2 (prosodia más adversario SLM) se ejecutó durante 12 épocas con batch 6 y una pérdida mel de validación de 0,332. Todo el entrenamiento se realizó en una única NVIDIA L40S en aproximadamente 7 horas. Se requirieron dos correcciones sobre StyleTTS2 para la configuración multihablante sin difusión: una referencia no ligada en la fase conjunta y la sobrescritura del predictor_encoder al reanudar.

Los datos de entrenamiento proceden del dataset BH-Builds/mac-audio, de naturaleza sintética: unas 5.000 clips y unas 10 horas en total, con aproximadamente 2.800 clips en hindi (devanagari), 1.560 en inglés indio y 690 en hinglish romanizado. Las 15 voces de referencia se crearon con ElevenLabs y el grueso del audio se sintetizó con Fish Audio S2 Pro mediante clonación condicionada por referencia. El autor señala que VoxCPM2 de OpenBMB produjo después mejor voz sintética para hindi/hinglish, por lo que futuras versiones del dataset probablemente lo utilicen.

## Capacidades

- Síntesis de voz en hindi (devanagari), inglés indio y hinglish, con detección automática de idioma en el script de referencia.
- 15 voicepacks de persona preintegrados: 4 voces nativas de hindi (atul, meera, ravi, shivani), 10 de inglés indio (aman, ananya, arjun, dev, divya, kabir, nisha, priya, sameer, tara) y la voz base de hindi bed_hindi.
- Generación sin audio de referencia: basta el texto y el nombre de la persona.
- G2P específico por modo: espeak para hindi, G2P inglesa de misaki (US) para inglés y enrutamiento híbrido para hinglish mediante un léxico de unas 300 palabras romanizadas convertidas a devanagari.
- Inferencia rápida y apta para CPU gracias a sus 82M de parámetros.
- Salida de audio mono a 24 kHz.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para el mercado indio: el modelo permite generar respuestas habladas en hindi, inglés indio o hinglish con una de las 15 personas, sin necesidad de gestionar clips de referencia, lo que simplifica el despliegue en aplicaciones de atención al cliente.
- Lectura de contenidos y audiolibros en hindi: con la voz base bed_hindi o las voces nativas hi_*, se puede convertir texto devanagari en audio de forma masiva en CPU, abaratando la producción.
- Localización de interfaces y avisos: generar mensajes de voz para aplicaciones móviles o dispositivos IoT con voces indias concretas (por ejemplo, en_priya o hi_meera) manteniendo coherencia de persona entre sesiones.
- Sistemas de megafonía y anuncios automatizados: al ser un modelo de 82M apto para CPU, puede ejecutarse en hardware modesto para anuncios en estaciones, comercios o transporte con pronunciación india.
- Prototipado de productos de voz: los voicepacks de 512 KB permiten cambiar de persona sin recargar pesos, lo que agiliza pruebas A/B de voces en fase de diseño.
- Generación de contenido para redes y vídeos: producir narraciones en hinglish a partir de guiones con palabras romanizadas, usando el léxico para conservar la pronunciación hindi de los términos frecuentes.
- Educación y aprendizaje de idiomas: sintetizar frases en hindi e inglés indio para materiales de práctica auditiva con acentos nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta las pérdidas mel de validación del entrenamiento (0,264 en etapa 1 y 0,332 en etapa 2), que no son comparables con métricas estándar de TTS como MOS o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 82M de parámetros en float32 los pesos ocupan aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: funciona en cualquier GPU con al menos 1-2 GB de memoria; el autor entrenó en una NVIDIA L40S, pero para inferencia no se requiere hardware de ese nivel. Una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU, que es uno de sus objetivos de diseño (edge/CPU-capable).
- Opciones de despliegue: el paquete PyPI kokoro (versión >= 0.9) con KModel, tal como muestra el script kokoro_generate.py; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica que es rápido y apto para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Referencia en inferencia | Licencia | Notas |
|---|---|---|---|---|---|
| goonj-1-82M | 82M | hindi, ingles indio, hinglish | No (voicepacks) | Apache 2.0 | Finetune de Kokoro-82M, 15 personas |
| Kokoro-82M (base) | 82M | multilingue (incluye ingles) | No (voicepacks) | Apache 2.0 | Modelo base; goonj lo especializa en hindi/hinglish |
| VoxCPM2 (OpenBMB) | ~800M (LoRA en la iteracion del autor) | no disponible | Si (clonacion por referencia) | no disponible | Mejor calidad de clonacion segun el autor, pero requiere GPU de servidor |
| Qwen3-TTS | 1.7B | no disponible | no disponible | no disponible | Iteracion previa descartada por ruido y un checkpoint por persona |

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos (ElevenLabs más Fish Audio S2 Pro), por lo que el modelo hereda artefactos y peculiaridades de pronunciación de esa cadena.
- El G2P de hinglish solo cubre palabras frecuentes mediante el léxico; las palabras romanizadas poco comunes caen al G2P inglés y pueden sonar anglicanizadas.
- La fonemización inglesa es de base estadounidense; el acento indio proviene del audio, no de los fonemas, lo que puede producir inconsistencias.
- Con 82M de parámetros, el techo de naturalidad es inferior al de modelos TTS más grandes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir pronunciaciones incorrectas o artefactos acústicos en entradas fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos sintéticos de origen y de las herramientas usadas para generarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card menciona una ruta de repositorio distinta (BH-Builds/goonj-1-82M) a la del identificador publicado (shsarma-sredsol/goonj-1-82M), lo que puede afectar a la descarga directa.
- No se documentan métricas objetivas de calidad (MOS, WER) ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/shsarma-sredsol/goonj-1-82M
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Builds/mac-audio
- Receta de entrenamiento kikiri-tts: https://github.com/semidark/kikiri-tts
- VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
- ElevenLabs: https://elevenlabs.io
- Fish Audio: https://fish.audio
