# Sameer0313/kashmiri-tinyasr-v2-int4

## Resumen

Kashmiri TinyASR v2 (Zapformer INT4) es un modelo de reconocimiento automático del habla (ASR) ultraligero y totalmente offline, orientado a la escritura perso-árabe del cachemirí, desarrollado por el usuario Sameer0313. Está construido sobre la arquitectura Zapformer v10 de TelegramMessenger/TinyASR, con cuantización INT4 y entrenamiento con QAT (quantization-aware training), lo que permite su despliegue en dispositivos locales sin conectividad.

El modelo parte de una inicialización parcial desde el checkpoint multilingüe `hi-mr-ur` (hindi, maratí, urdu) y se adapta al cachemirí con un corpus específico y aumentación de velocidad y ruido. Con un tamaño comprimido de 34,97 MiB y 38,26 MiB sin comprimir (570 tensores), reduce significativamente el coste computacional y de almacenamiento frente a modelos ASR multilingües convencionales.

Su relevancia radica en cubrir un idioma de bajos recursos como el cachemirí con un modelo que cabe en el almacenamiento de un dispositivo móvil o embebido, aunque su WER del 58,54% en el conjunto de validación indica que la precisión actual es adecuada solo para escenarios de baja exigencia o experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (transformer de tipo encoder, segun TinyASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (cuantizacion aware del entrenamiento, QAT) |
| Idiomas soportados | cachemirí (ks, escritura perso-árabe) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | archivo `.tzf` (formato nativo de TinyASR) y `.tzf.gz` comprimido; 570 tensores |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zapformer v10 del proyecto TelegramMessenger/TinyASR, una familia diseñada para reconocimiento de voz ultraligero. Los pesos se cuantizan a INT4 mediante quantization-aware training, de forma que la inferencia en precisión reducida preserva el comportamiento del modelo tras el ajuste fino. El entrenamiento se realizó en dos fases: 16.000 pasos en float32 con inicialización parcial desde el checkpoint `hi-mr-ur`, seguidos de 2.500 pasos de QAT en INT4.

Los datos de entrenamiento provienen del corpus `programindz/kashmiri-audio-corpus` y de 35.000 clips de `humair025/KashmiriSpeech-IndicVoices`, con aumentación consistente en escalado de velocidad de 0,92x y 1,08x y ruido aditivo. La evaluación se realizó sobre 25 clips reservados del split de validación de `KashmiriSpeech-IndicVoices` usando 4 hilos de CPU.

## Capacidades

- Reconocimiento automático del habla en cachemirí con salida en escritura perso-árabe.
- Ejecución completamente offline, sin dependencia de red ni servicios externos.
- Inferencia sobre CPU, con un rendimiento medido de 8,6x tiempo real en 4 hilos.
- Huella de almacenamiento reducida por la cuantización INT4 (34,97 MiB comprimido).
- Orientado a despliegue en dispositivos con recursos limitados (on-device).
- No dispone de soporte documentado de tool calling, agentes, capacidades multimodales ni otros idiomas distintos del cachemirí.

## Casos de uso

- Transcripción offline en aplicaciones de dispositivos móviles o embebidos: el modelo cabe en ~35 MiB comprimidos y se ejecuta en CPU, por lo que puede integrarse en aplicaciones locales que necesiten transcripción en cachemirí sin conexión.
- Subtitulado o transcripción de archivos de audio cortos en contextos con poca conectividad: la velocidad de 8,6x tiempo real permite procesar audio en lotes pequeños en un portátil o un dispositivo de bolsillo.
- Asistentes de voz para idiomas de bajos recursos: sirve como base experimental para prototipos de interacción por voz en cachemirí donde no existen modelos ligeros disponibles.
- Investigación en ASR de bajos recursos: el modelo y su configuración de QAT pueden servir como punto de partida para experimentos de adaptación de TinyASR a otros idiomas de la misma familia.
- Archivado y búsqueda de grabaciones en cachemirí: transcripción previa para indexar contenido de audio en repositorios locales de baja escala.
- Integración en aplicaciones educativas o de accesibilidad: transcripción de ejercicios orales o dictado en cachemirí en entornos sin GPU ni conexión a internet.
- Evaluación comparativa de cuantización INT4 en ASR: permite medir el impacto del QAT en la degradación de WER/CER frente a la versión en float32.

## Benchmarks y rendimiento

| Metrica | Resultado | Protocolo |
|---|---|---|
| WER | 58,54% | 25 clips reservados de `KashmiriSpeech-IndicVoices` (validación), 4 hilos de CPU |
| CER | 36,25% | mismos datos y configuración |
| Velocidad | 8,6x tiempo real (110,9 s de audio en 12,92 s) | 4 hilos de CPU |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU y su tamaño (~38 MiB sin comprimir, INT4) sugiere que puede mantenerse íntegramente en memoria RAM de cualquier dispositivo actual.
- GPU recomendadas: no se especifican en la información disponible; el modelo puede ejecutarse en CPU, por lo que las GPU no son un requisito.
- Consumer GPU: cabe en cualquier tarjeta actual, así como en CPUs modestas y dispositivos embebidos, dado su tamaño en disco y en memoria.
- Opciones de despliegue: librería `tinyasr` (indicada como librería en la ficha); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: 8,6x tiempo real en 4 hilos de CPU para el conjunto de evaluación; 110,9 s de audio procesados en 12,92 s.

## Comparativa con modelos similares

| Modelo | Modalidad | Idiomas | Tamano | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kashmiri TinyASR v2 INT4 (este) | ASR Zapformer v10 | cachemirí | 38,26 MiB sin comprimir | int4 (QAT) | GPL-3.0-or-later | Hugging Face |
| TinyASR (TelegramMessenger) | ASR Zapformer v10 | multilingüe (variantes) | no disponible | float32 / int4 (variantes) | licencia del proyecto base (GPL-3.0-or-later según la ficha) | Hugging Face |
| Modelos ASR multilingües convencionales (por ejemplo, Whisper) | no disponible en la búsqueda | no disponible en la búsqueda | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables documentados en la información proporcionada para cachemirí con la misma huella.

## Limitaciones y advertencias

- Precisión limitada: WER del 58,54% y CER del 36,25% sobre 25 clips, lo que indica alto riesgo de transcripciones erróneas y lo hace inadecuado para aplicaciones de alta exigencia sin verificación humana.
- Evaluación reducida: el conjunto de validación tiene solo 25 clips, por lo que las métricas tienen poca fiabilidad estadística.
- Un solo idioma: cubre únicamente cachemirí (escritura perso-árabe); el rendimiento en otros idiomas o dialectos no está documentado.
- Licencia GPL-3.0-or-later: impone obligaciones copyleft en caso de redistribución; debe revisarse su compatibilidad con productos comerciales cerrados.
- Riesgo de sesgos por los corpus de entrenamiento (dos fuentes concretas), no documentado en la ficha.
- Dependencia de la librería `tinyasr` y del formato propietario `.tzf`, lo que puede limitar la portabilidad fuera del ecosistema TinyASR.
- No se documentan mecanismos de puntuación, normalización ortográfica ni manejo de audio fuera de la longitud o calidad esperadas.
- Repositorio sin descargas ni likes registrados en la fecha de consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sameer0313/kashmiri-tinyasr-v2-int4
- Proyecto base TinyASR (TelegramMessenger): https://huggingface.co/TelegramMessenger/TinyASR
- Corpus `programindz/kashmiri-audio-corpus`: https://huggingface.co/datasets/programindz/kashmiri-audio-corpus
- Dataset `humair025/KashmiriSpeech-IndicVoices`: https://huggingface.co/datasets/humair025/KashmiriSpeech-IndicVoices
