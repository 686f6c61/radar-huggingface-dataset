# strangelab/Whisper-Hindi2Hinglish-Swift-GGUF

## Resumen

Whisper-Hindi2Hinglish-Swift-GGUF es una conversión al formato GGUF del modelo Oriserve/Whisper-Hindi2Hinglish-Swift, publicada por el usuario strangelab. Se trata de un modelo de reconocimiento automático del habla (ASR) derivado de la arquitectura Whisper, especializado en transcribir audio con mezcla de hindi e inglés de forma que el hindi se escribe en caracteres latinos (romanizado), estilo habitual en la dictación Hinglish. El modelo tiene 72.610.400 parámetros y está empaquetado como un único archivo GGUF de unos 85 MB en cuantización Q8_0.

Su relevancia radica en que permite dictado offline en herramientas locales como Hex (versión 3.8.1) y transcribe.cpp (versión 0.6.0) sin necesidad de un segundo modelo, evitando la salida en escritura devanagari que producen los Whisper estándar. En la evaluación declarada por el autor sobre 123 clips de audio mixto hindi-inglés de 21 hablantes adultos, la variante Swift Q8_0 recuperó 557 de 693 palabras latinas de referencia y no produjo salidas con caracteres no latinos, frente a las 60 salidas con otros scripts de Whisper large-v3-turbo.

El modelo se distribuye bajo licencia Apache 2.0, admite los idiomas hindi e inglés y está orientado a la transcripción de voz, no a generación de texto general. La model card recomienda seleccionar el idioma inglés durante la inferencia, incluso cuando la mayor parte del habla sea hindi, y advierte de revisar nombres, cantidades y horas antes de enviar transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), cuantizado a GGUF |
| Parametros totales | 72.610.400 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper, no detallada en la informacion) |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repositorio); el modelo base tambien existe en versiones Q5_1 .bin por terceros |
| Idiomas soportados | hi, en (con salida romanizada en caracteres latinos para el hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización Q8_0 del checkpoint Oriserve/Whisper-Hindi2Hinglish-Swift, que a su vez deriva de la arquitectura Whisper de OpenAI (encoder-decoder transformer entrenado para transcripción de audio). No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor indica que el modelo está ajustado para producir hindi romanizado (por ejemplo, "कल meeting है" se transcribe como "kal meeting hai") cuando se selecciona el idioma inglés en la inferencia.

La innovación principal de esta ficha es la conversión a GGUF para su uso con el motor de Hex 3.8.1 y transcribe.cpp 0.6.0, con un tamaño de descarga de 85 MB. El autor señala que Hex 3.8.1 rechazó el archivo .bin Q5_1 de 60 MB del mismo modelo (publicado por rohitag13) durante la importación, y que el GGUF fue aceptado. En una prueba complementaria con 61 grabaciones de tres guiones cortos, ambas versiones (Q8_0 GGUF y Q5_1 .bin) retuvieron 419 de 450 palabras inglesas listadas.

## Capacidades

- Transcripción automática del habla (ASR) de audio con mezcla de hindi e inglés.
- Salida en caracteres latinos (romanización del hindi), sin caracteres devanagari, cuando se selecciona el idioma inglés.
- Dictado offline con un único archivo de modelo, sin necesidad de un segundo modelo de traducción o transliteración.
- Compatible con los motores Hex 3.8.1 (macOS, con Metal) y transcribe.cpp 0.6.0 (archivos WAV mono a 16 kHz).
- Capacidad de procesar audio con voces adultas (21 hablantes evaluados en el conjunto de prueba).
- No dispone de tool calling, function calling, modo thinking ni capacidades de visión o audio generativo; es un modelo estrictamente de speech-to-text.
- Capacidad multilingüe limitada a los idiomas hindi e inglés declarados.

## Casos de uso

- Dictado personal en escritorio con Hex: el usuario instala el GGUF de 85 MB mediante la opción "Add model file" y transcribe grabaciones en tiempo real o desde archivo, obteniendo texto en letras latinas apto para pegar directamente en editores y aplicaciones sin convertir entre escrituras.
- Sistemas de dictado en entornos sin conexión: al ser un modelo pequeño (72,6 M de parámetros) y en formato GGUF, se puede empaquetar en aplicaciones de escritorio o portátiles que no pueden depender de servicios en la nube, manteniendo la privacidad del audio.
- Transcripción de reuniones bilingües hindi-inglés: el modelo recuperó 557 de 693 palabras latinas en 123 clips mixtos, lo que lo hace adecuado para actas y notas de reuniones donde se alterna hindi romanizado e inglés, siempre que se revisen nombres y cifras.
- Procesamiento por lotes con transcribe.cpp: la línea de comandos permite automatizar la transcripción de archivos WAV mediante scripts, integrándola en pipelines locales de procesamiento de audio o generación de subtítulos.
- Preprocesamiento para búsqueda de texto: al producir transcripciones en alfabeto latino, los textos resultantes son directamente indexables con herramientas de búsqueda estándar sin normalización de escrituras.
- Evaluación y prototipado de pipelines ASR: por su tamaño reducido y licencia Apache 2.0, sirve como base de pruebas en investigaciones sobre transliteración de código mixto (code-switching), sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la evaluación HiACC adult test (conjunto derivado de HiACC, Trelis/hiacc-adult-test-eval: 123 clips mixtos de 21 hablantes adultos, motor Hex 3.8.1, solo palabras latinas puntuadas, precisión en hindi no evaluada). Los datos no están verificados (verified: false en el model-index).

| Modelo y ajuste | Descarga (bytes) | Palabras latinas retenidas / 693 | Clips con todas las palabras / 123 | Clips con caracteres no latinos / 123 |
|---|---:|---:|---:|---:|
| Swift Q8_0 · English | 84.961.984 | 557 | 50 | 0 |
| Apex Q8_0 · English | 886.380.864 | 591 | 66 | 15 |
| Hinglish Nano Q8_0 · English | 527.798.400 | 183 | 5 | 0 |
| Whisper large-v3-turbo Q8_0 · Auto | 886.381.824 | 410 | 29 | 60 |

Notas sobre la metodología, según el autor: se cuentan coincidencias de palabras de referencia escritas igual, ignorando mayúsculas, puntuación y orden. No se puntúan palabras extra, calidad de traducción ni ortografía en hindi. Una palabra en devanagari no coincide con la misma palabra en letras latinas. El Whisper estándar suele emplear devanagari.

Prueba adicional del autor: en 61 grabaciones de tres guiones cortos, el Q8_0 GGUF y el Q5_1 .bin de 60 MB (rohitag13/whisper-hindi2hinglish-swift-GGUF) retuvieron ambos 419 de 450 palabras inglesas listadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 72,6 M de parámetros en Q8_0 (archivo de 85 MB), la inferencia es muy ligera y cabe en cualquier GPU de consumo; el autor validó el funcionamiento en un Apple M4 con Metal usando el motor Hex 3.8.1.
- GPU recomendadas: no se especifican; para CUDA no se detallan requisitos, aunque por tamaño bastaría cualquier GPU con pocos GB de VRAM. En entornos Apple se recomienda el chip con soporte Metal (M4 validado).
- Cabe en GPU de consumo: sí, previsiblemente en gamas muy básicas (el archivo es de ~85 MB). No hay datos de pruebas específicas en GPU NVIDIA en la información disponible.
- Opciones de despliegue: Hex 3.8.1 (macOS, Metal) y transcribe.cpp 0.6.0 (CLI con archivos WAV mono a 16 kHz). No se menciona soporte en vLLM, Ollama ni TGI en la documentación disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | Palabras latinas retenidas / 693 | Clips con otros scripts / 123 | Licencia |
|---|---|---:|---:|---:|---|
| Swift Q8_0 (este modelo) | 72,6 M | GGUF Q8_0, 85 MB | 557 | 0 | apache-2.0 |
| Apex Q8_0 | no disponible (archivo 886 MB) | GGUF Q8_0, 886 MB | 591 | 15 | no disponible |
| Hinglish Nano Q8_0 | no disponible (archivo 528 MB) | GGUF Q8_0, 528 MB | 183 | 0 | no disponible |
| Whisper large-v3-turbo Q8_0 | no disponible (archivo 886 MB) | GGUF Q8_0, 886 MB | 410 | 60 | no disponible |
| Swift Q5_1 .bin (rohitag13) | no disponible | .bin Q5_1, 60 MB | 419 de 450 en prueba de guiones | no disponible | no disponible |

La ventaja principal de Swift Q8_0 es su tamaño (85 MB) y la ausencia de caracteres no latinos en la salida (0 de 123 clips), a costa de retener 34 palabras latinas menos que Apex y 66 menos clips completos. Frente a Whisper large-v3-turbo, retiene 147 palabras más y evita la mezcla de escrituras (0 frente a 60 clips), con un archivo de una décima parte del tamaño.

## Limitaciones y advertencias

- La evaluación cubre solo palabras latinas: no puntúa la precisión del hindi, palabras extra ni calidad de traducción, por lo que el rendimiento real sobre hindi romanizado podría ser menor del sugerido por la tabla.
- El modelo no produce devanagari; si se necesita salida en devanagari hay que usar otro reconocedor.
- El autor recomienda verificar nombres, cantidades y horas antes de enviar transcripciones, lo que indica riesgo de errores en entidades y cifras.
- Requisito de configuración importante: seleccionar el idioma inglés durante la inferencia, incluso si la mayor parte del discurso es hindi; no hacerlo puede degradar la salida romanizada.
- La prueba se realizó con 21 hablantes adultos de un único conjunto (HiACC adult test); el comportamiento con acentos, ruido de fondo, habla infantil u otras variedades dialectales no está documentado.
- Los resultados del model-index están marcados como no verificados (verified: false).
- La licencia es Apache 2.0, que permite uso comercial con atribución y sin restricciones de campo de uso, pero la procedencia de los pesos originales (Oriserve) debe respetarse igualmente.
- La compatibilidad de motor está documentada solo para Hex 3.8.1 y transcribe.cpp 0.6.0; Hex 3.8.1 rechazó el archivo .bin Q5_1 de terceros, por lo que este GGUF es la vía recomendada en esa herramienta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Whisper-Hindi2Hinglish-Swift-GGUF
- Archivo GGUF Q8_0: https://huggingface.co/strangelab/Whisper-Hindi2Hinglish-Swift-GGUF/resolve/main/Whisper-Hindi2Hinglish-Swift-Q8_0.gguf
- Modelo base: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- Versión Q5_1 .bin de terceros: https://huggingface.co/rohitag13/whisper-hindi2hinglish-swift-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/Trelis/hiacc-adult-test-eval
- Hex 3.8.1: https://github.com/anomalyco/hex/releases/tag/v3.8.1
- transcribe.cpp 0.6.0: https://github.com/handy-computer/transcribe.cpp/releases/tag/v0.6.0
- Motor Hex 3.8.1 (commit referenciado): https://github.com/anomalyco/transcribe.cpp/tree/48a100638f108a5c65ebce08658fb05a08cdf000
