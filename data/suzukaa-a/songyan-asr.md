# Suzukaa-a/songyan-asr

## Resumen

Songyan ASR es un paquete de modelos de reconocimiento automatico del habla (ASR) offline y on-device, junto con pesos de post-procesado de texto, desarrollado por Suzukaa-a para el metodo de entrada Songyan Input Method (Android e iOS). El paquete esta construido como fine-tuning y cuantizacion de FireRedASR2-AED de FireRedTeam y cubre mandarin, ingles, cantoness y cambio de codigo mandarin-ingles. El repositorio pesa 2,0 GB y contiene el modelo acustico cuantizado `mandarin.syad`, un detector de actividad de voz (`voice.syav`) y un modelo de puntuacion, limpieza de repeticiones y formateo numerico (`voice.sypost`).

Su relevancia radica en el compromiso entre precision y huella: con cuantizacion de 4 bits y un tamano de 662 MB, consigue un MER macro medio del 9,69 % en un conjunto de siete pruebas publicas multilingues, frente al 10,39 % del modelo base en FP16 y aproximadamente 2,3 GB. La inferencia es 100 % offline con un runtime C++20 y `mmap`, lo que le permite caber en extensiones de teclado de iOS y Android con un pico de memoria sucia de 33-36 MB en audio continuo de 32 segundos.

El modelo esta publicado bajo AGPL-3.0-only, se apoya en el trabajo previo de FireRedTeam y se distribuye como pesos propietarios en un formato empaquetado (`.syad`, `.syav`, `.sypost`) con verificacion SHA-256 mediante `manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder acustico (basado en FireRedASR2-AED, modelo de tipo AED) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4G32, W8, KV cache Q4G32 |
| Idiomas soportados | zh (mandarin), en (ingles), yue (cantoness); cambio de codigo mandarin-ingles |
| Licencia | AGPL-3.0-only |
| Formato de pesos | Pack propietario `.syad` (acustico), `.syav` (VAD), `.sypost` (post-procesado) y `manifest.json` con tamano y SHA-256 |

## Arquitectura y entrenamiento

El modelo acustico `mandarin.syad` es un fine-tuning de FireRedASR2-AED, un modelo de reconocimiento del habla con arquitectura encoder-decoder cuyos detalles internos (numero de capas, atencion, dimensiones) no se especifican en la documentacion disponible. Sobre esa base se aplica cuantizacion de cadenas de pesos en W4G32 y W8, ademas de una cache KV en Q4G32, lo que reduce el tamano del modelo a 662 MB y lo hace apto para inferencia en movil. El runtime lo proporciona el proyecto `Suzukaa-a/songyan-asr`, escrito en C++20 con operadores especificos y carga mediante `mmap`.

El paquete se completa con dos modulos auxiliares: `voice.syav`, una puerta ligera de actividad de voz, y `voice.sypost`, un modelo de post-procesado que aplica puntuacion, limpieza de repeticiones y formateo de numeros. No se publican datos sobre el corpus de fine-tuning, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La deteccion de idioma es automatica, sin pistas oracle.

## Capacidades

- Reconocimiento automatico del habla offline para mandarin, ingles y cantoness.
- Cambio de codigo mandarin-ingles dentro de una misma locucion.
- Deteccion automatica de idioma por locucion, sin indicacion externa.
- Deteccion de actividad de voz para segmentar y descartar silencio o ruido ambiente.
- Post-procesado de texto: puntuacion, eliminacion de repeticiones y formateo de numeros.
- Inferencia 100 % on-device, sin conexion de red y con memoria de trabajo reducida.
- Verificacion de integridad de los pesos mediante SHA-256 antes de la carga.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Metodos de entrada en movil: el paquete esta disenado para teclados de Android e iOS que necesitan dictado offline con mandarin, ingles y cambio de codigo sin depender de la nube, con una huella de 662 MB en disco y 33-36 MB de memoria sucia.
- Dictado en entornos sin cobertura: al ejecutarse por completo offline, sirve para apps de notas de voz en aviones, metro o zonas rurales, donde la deteccion de actividad de voz reduce transcripciones espurias sobre silencio.
- Transcripcion de audio comprimido y ruidoso: los resultados con Opus a 12 kbps y mezclas de metro/carretera a +5 dB muestran un MER medio del 17,61 %, lo que lo hace adecuado para grabaciones de mensajeria o llamadas comprimidas.
- Subtitulado local de grabaciones cortas: soporta audio continuo de al menos 32 segundos con manejo estable de memoria, util para transcripcion de notas, entrevistas breves o mensajes de voz.
- Asistentes de accesibilidad: usuarios que necesitan dictado sin conexion en aplicaciones de terceros pueden integrar el runtime C++20 con enlace `mmap` en extensiones del sistema.
- Procesamiento en dispositivos con memoria limitada: por el bajo pico de memoria fisica sucia, encaja en entornos con presupuestos de memoria estrictos, como extensiones de teclado sujetas a limites de Jetsam en iOS.
- Evaluacion y prototipado de ASR multilingue: disponible como referencia cuantizada para estudios de cambio de codigo zh-en y cantoness, con la advertencia de la licencia AGPL.

## Benchmarks y rendimiento

MER macro (%) por locucion con el mismo normalizador de texto y deteccion automatica de idioma (menor es mejor).

| Modelo | Precision / tamano | ASCEND CSW (250) | CS-Dialogue (350) | ASCEND ZH (111) | WenetSpeech-Yue (500) | WenetSpeech-Chuan (120) | ContextASR ZH (200) | ContextASR EN (200) | Media 7 splits |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Songyan ASR | 4-bit / 662 MB | 11,38 % | 9,95 % | 8,12 % | 5,10 % | 14,41 % | 4,42 % | 14,44 % | 9,69 % |
| FireRedASR2-AED (upstream) | FP16 / ~2,3 GB | 13,38 % | 11,67 % | 9,40 % | 5,00 % | 14,82 % | 4,04 % | 14,43 % | 10,39 % |
| Qwen3-ASR-0.6B | BF16 / ~1,2 GB | 15,38 % | 13,30 % | 11,73 % | 8,40 % | 17,69 % | 2,70 % | 7,23 % | 10,92 % |
| Qwen3-ASR-1.7B | BF16 / ~3,4 GB | 14,64 % | 14,09 % | 8,08 % | 6,34 % | 15,48 % | 1,22 % | 3,85 % | 9,10 % |
| Whisper-large-v3-turbo | FP16 / ~1,6 GB | 22,64 % | 33,69 % | 57,12 % | 47,14 % | 85,70 % | 18,85 % | 9,99 % | 39,30 % |

Robustez ante ruido y codec de baja tasa: mezcla offline de grabaciones reales de metro y carretera mas Opus a 12 kbps sobre ASCEND, CS-Dialogue, WenetSpeech-Yue y WenetSpeech-Chuan (1.360 locuciones publicas x 5 condiciones, MER macro %).

| Modelo | Precision / tamano | Metro +10 dB | Carretera +10 dB | Opus 12 kbps | Metro +5 dB + Opus | Carretera +5 dB + Opus | Media 5 escenas |
|---|---|---:|---:|---:|---:|---:|---:|
| Songyan ASR | 4-bit / 662 MB | 16,05 % | 16,56 % | 17,87 % | 19,26 % | 18,34 % | 17,61 % |
| FireRedASR2-AED (upstream) | FP16 / ~2,3 GB | 17,06 % | 18,57 % | 19,14 % | 25,27 % | 25,11 % | 21,03 % |
| Qwen3-ASR-1.7B | BF16 / ~3,4 GB | 19,23 % | 20,29 % | 20,44 % | 25,77 % | 25,31 % | 22,21 % |
| Qwen3-ASR-0.6B | BF16 / ~1,2 GB | 19,51 % | 21,94 % | 21,48 % | 25,77 % | 28,97 % | 23,53 % |

Los evaluadores advierten que Whisper-large-v3-turbo se evaluo con deteccion automatica de idioma y conversion tradicional a simplificado con OpenCC; sin pistas oracle, las locuciones cortas en chino, cantoness o sichuan producen confusiones de idioma y bucles de repeticion que elevan el MER macro.

## Requisitos de hardware

- Inferencia on-device en Apple Silicon ARM64 con runtime C++20 y `mmap` de un solo hilo: pico de memoria fisica sucia de 33-36 MB en audio continuo de 32 segundos.
- Tamano en disco del pack: 662 MB (`mandarin.syad` + `voice.syav` + `voice.sypost`); el repositorio completo ocupa 2,0 GB.
- Cabe en dispositivos moviles contemporaneos dentro de los limites de memoria de extensiones de teclado; no se detallan requisitos de GPU de escritorio.
- Soporte de despliegue: runtime propio `Suzukaa-a/songyan-asr` (C++20). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tasa de alucinacion sobre ausencia de voz: 0/18 en silencio puro y 4/130 (3,1 %) en audio ambiente no vocal.

## Comparativa con modelos similares

| Modelo | Tamano / precision | Media 7 splits (MER) | Media 5 escenas (MER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Songyan ASR | 662 MB / 4-bit | 9,69 % | 17,61 % | AGPL-3.0-only | Hugging Face (Suzukaa-a/songyan-asr) |
| FireRedASR2-AED | ~2,3 GB / FP16 | 10,39 % | 21,03 % | No disponible en la informacion | Hugging Face (FireRedTeam) |
| Qwen3-ASR-1.7B | ~3,4 GB / BF16 | 9,10 % | 22,21 % | No disponible en la informacion | No disponible en la informacion |
| Qwen3-ASR-0.6B | ~1,2 GB / BF16 | 10,92 % | 23,53 % | No disponible en la informacion | No disponible en la informacion |

En contexto largo en chino (ContextASR ZH), Qwen3-ASR-1.7B obtiene 1,22 % frente al 4,42 % de Songyan, y en ingles (ContextASR EN) 3,85 % frente a 14,44 %; en cambio, Songyan lidera en CSW, CS-Dialogue, WenetSpeech-Chuan y en las cinco escenas de ruido y codec.

## Limitaciones y advertencias

- Licencia AGPL-3.0-only: cualquier uso en red o producto distribuido obliga a liberar el codigo fuente correspondiente; debe revisarse antes de integrarlo en un producto comercial.
- El rendimiento en ingles es inferior al de Qwen3-ASR: 14,44 % frente a 3,85 % en ContextASR EN.
- En chino con contexto, Qwen3-ASR-1.7B es mas preciso (1,22 % frente a 4,42 % en ContextASR ZH).
- El pack esta orientado a mandarin, ingles y cantoness; no se documenta cobertura de otras lenguas.
- El runtime y los operadores son propietarios del proyecto (`Suzukaa-a/songyan-asr`); no hay integracion estandar con frameworks genericos de inferencia.
- La longitud de contexto, el numero de parametros y los detalles de entrenamiento no estan disponibles, lo que dificulta un dimensionamiento preciso de recursos.
- Existe riesgo de transcripciones espurias en audio ambiente no vocal (4 de 130 casos) y de confusiones de idioma en locuciones muy cortas sin pistas.
- No hay evidencia publicada de comportamiento con tool calling, razonamiento multietapa ni capacidades multimodales.
- El repositorio tiene 0 descargas y 1 like en Hugging Face, por lo que su adopcion y madurez de produccion son limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suzukaa-a/songyan-asr
- Modelo base: https://huggingface.co/FireRedTeam/FireRedASR2-AED
- Escritorio de FireRedTeam: https://huggingface.co/FireRedTeam
- Repositorio FireRedASR2S: https://github.com/FireRedTeam/FireRedASR2S
- Aplicacion Songyan Input Method: https://github.com/Suzukaa-a/songyan-android
- Runtime y operadores C++20: https://github.com/Suzukaa-a/songyan-asr
