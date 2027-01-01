# Sameer0313/kashmiri-tinyasr-v1-int4

## Resumen

Kashmiri TinyASR v1 (Zapformer INT4) es un modelo de reconocimiento automático del habla (ASR) ultracompacto para kashmiri, desarrollado por el usuario Sameer0313 y basado en la arquitectura Zapformer v10 de `TelegramMessenger/TinyASR`. Está diseñado para funcionar íntegramente en local, sin conexión, sobre dispositivos ARM64, con un peso comprimido de 34,17 MiB y 38,26 MB descomprimido en 570 tensores cuantizados a INT4.

El modelo resuelve la transcripción de audio en kashmiri (escritura perso-árabe, کٲشُر) en escenarios de bajos recursos computacionales, y se construyó específicamente para Koshur Studio, una aplicación móvil de subtitulado de vídeos cortos que opera en un rango de 1 a 3 segundos por inferencia en ARM64. Su relevancia radica en cubrir un idioma de bajos recursos con un modelo de menos de 40 MB, entrenado con pasos de cuantización-aware training (QAT) para INT4.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas adicionales soportados más allá del kashmiri.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (TinyASR, `TelegramMessenger/TinyASR`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (QAT, cuantización-aware training); formato empaquetado `.tzf` / `.tzf.gz` |
| Idiomas soportados | kashmiri (`ks`) |
| Licencia | GPL-3.0-or-later (heredada de `TelegramMessenger/TinyASR`) |
| Formato de pesos | `.tzf` (formato propietario de TinyASR, 570 tensores) y `.tzf.gz` comprimido (34,17 MiB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zapformer v10 de TinyASR, una familia de modelos ASR ultracompactos orientados a inferencia en dispositivo. Los pesos se almacenan en formato `.tzf` con 570 tensores y cuantización INT4, lo que reduce el tamaño descomprimido a 38,26 MB y el comprimido a 34,17 MiB. No se detalla en la información disponible la composición interna de capas, mecanismos de atención ni el tipo exacto de codificador/decodificador.

El entrenamiento consistió en 6.000 pasos en precisión float32 seguidos de 1.500 pasos de cuantización-aware training (INT4 QAT) sobre dos corpus de audio en kashmiri: `programindz/kashmiri-audio-corpus` y `humair025/KashmiriSpeech-IndicVoices`. No se indica si hubo ajuste fino con RLHF o DPO, ni el número total de horas de audio o de tokens de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en kashmiri con escritura perso-árabe (کٲشُر).
- Inferencia 100 % offline en dispositivo, sin dependencia de servicios en la nube.
- Ejecución en hardware ARM64 con latencias declaradas de 1 a 3 segundos por inferencia.
- Cuantización INT4 optimizada mediante QAT para reducir el consumo de memoria y disco.
- Empaquetado en un único archivo `.tzf` (comprimible a `.tzf.gz`) de 570 tensores.
- No se documentan capacidades de traducción, diálogo, tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Subtitulado automático de vídeos cortos en móvil: integrado en Koshur Studio para generar subtítulos en kashmiri sobre dispositivos ARM64 en 1-3 segundos por segmento, sin conexión a internet.
- Transcripción de notas de voz en aplicaciones de mensajería offline: el modelo cabe en 34,17 MiB comprimidos, por lo que puede incluirse en el paquete de una app móvil y transcribir grabaciones locales sin enviar audio a servidores.
- Grabación y digitalización de entrevistas de campo en zonas con conectividad limitada: al ejecutarse en local sobre ARM64, permite transcribir audio en kashmiri en entornos rurales o sin red.
- Accesibilidad para personas sordas o con dificultad auditiva: generación de subtítulos en tiempo casi real (1-3 s de latencia) en contenidos en kashmiri reproducidos en el dispositivo.
- Archivado y búsqueda de audio histórico en kashmiri: transcripción por lotes de grabaciones para indexar y buscar por texto, aprovechando el bajo consumo de memoria del formato INT4.
- Integración en dispositivos de borde (edge) con RAM limitada: el tamaño descomprimido de 38,26 MB permite desplegarlo en placas ARM64 o móviles de gama baja donde no caben modelos ASR de mayor tamaño.
- Prototipado de pipelines ASR para idiomas de bajos recursos: sirve como punto de partida para ajuste fino o evaluación en kashmiri con un coste computacional mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo descomprimido ocupa 38,26 MB en disco (570 tensores INT4) y 34,17 MiB comprimido; no se especifica el pico de memoria en ejecución, aunque por tamaño debería ser del orden de decenas de MB.
- GPU recomendadas: no se indica ninguna GPU; el modelo está orientado a CPU ARM64.
- Cabe en GPU consumer: sí, por tamaño (38,26 MB) cabría en cualquier GPU consumer, aunque no es el objetivo declarado del modelo.
- Opciones de despliegue: runtime de TinyASR con formato `.tzf` / `.tzf.gz`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1 a 3 segundos por inferencia en ARM64 según la model card; no se proporciona throughput (RTF) ni latencia en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni benchmarks, ni contexto de alternativas ASR para kashmiri). Se indica "no disponible".

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: cualquier uso, distribución o integración en productos derivados debe cumplir las obligaciones copyleft de la GPL, lo que puede condicionar el uso comercial cerrado.
- Cobertura lingüística limitada exclusivamente al kashmiri (`ks`); no se documenta soporte para otros idiomas ni para mezcla de idiomas.
- No se han publicado benchmarks ni métricas de precisión (WER/CER), por lo que el rendimiento real no está verificado de forma independiente.
- Riesgo de alucinación y errores de transcripción inherente a un modelo ASR de tamaño muy reducido; no se documenta comportamiento ante ruido, acentos o habla espontánea.
- No se especifican sesgos conocidos, calidad del corpus de entrenamiento ni posibles sesgos dialectales del kashmiri.
- El formato de pesos `.tzf` es específico de TinyASR, lo que limita la portabilidad a otros runtimes estándar.
- No se indica el tamaño de contexto de audio soportado (duración máxima de segmento) ni la frecuencia de muestreo esperada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/kashmiri-tinyasr-v1-int4
- Repositorio base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Corpus de entrenamiento: https://huggingface.co/datasets/programindz/kashmiri-audio-corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/humair025/KashmiriSpeech-IndicVoices
