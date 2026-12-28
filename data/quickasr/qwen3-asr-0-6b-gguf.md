# quickasr/Qwen3-ASR-0.6B-GGUF

## Resumen

Qwen3-ASR-0.6B-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, publicada por el usuario quickasr el 25 de diciembre de 2026. El paquete contiene el decodificador cuantizado a Q8_0 (8 bits con una escala por cada 32 pesos) y el codificador de audio en BF16 sin cuantizar, con el objetivo de reducir el consumo de memoria sin degradar la precisión del transcript. El modelo base tiene 596.049.920 parámetros.

La cuantización está pensada para el runtime quickasr (versión 0.8.0 o superior), una herramienta de speech-to-text para hardware de consumo, y los archivos también son compatibles con el formato de llama.cpp mediante `llama-mtmd-cli`. La relevancia práctica está en que reduce el consumo de memoria de 2,2 GB a 1,5 GB en CPU (y de 1,6 GB a 1,3 GB en GPU) manteniendo tasas de error equivalentes a los pesos originales, lo que permite ejecutar ASR de calidad en portátiles y equipos sin GPU dedicada.

El modelo soporta transcripción offline y en streaming con chunks de 2 segundos, y está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal audio-texto (codificador de audio BF16 + decodificador cuantizado Q8_0); arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | 596.049.920 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (decodificador, 8 bits con una escala por cada 32 pesos); codificador de audio en BF16 |
| Idiomas soportados | No disponible como lista oficial; los benchmarks del autor cubren inglés, chino, japonés, alemán, español, francés y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: `Qwen3-ASR-0.6B-Q8_0.gguf` de 785 MB y `mmproj-Qwen3-ASR-0.6B-BF16.gguf` de 379 MB) |

## Arquitectura y entrenamiento

El repositorio distribuye una cuantización de un modelo base de Qwen (Qwen3-ASR-0.6B, revisión `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`). La estructura del paquete GGUF separa dos componentes: el decodificador, cuyas matrices se cuantizan a Q8_0 (enteros de 8 bits con una escala compartida por cada 32 pesos), y el codificador de audio, que se mantiene en BF16 para preservar la precisión. Ambos archivos son necesarios para la inferencia.

La información disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles. Tampoco se indican innovaciones técnicas del modelo base; la innovación del repositorio es la propia cuantización selectiva del decodificador. El modelo escribe primero el idioma detectado con el formato `language English<asr_text>` y a continuación el transcript; en llama.cpp se invoca con `--temp 0 --jinja` y la plantilla de prompt `<__media__>`.

## Capacidades

- Transcripción de voz a texto (automatic-speech-recognition) en modo offline sobre archivos de audio.
- Transcripción en streaming con chunks de 2 segundos, con texto comprometido y provisional por líneas JSON.
- Detección e indicación explícita del idioma antes del transcript.
- Entrada de audio por stdin a 16 kHz mono s16le o WAV.
- Uso en CPU o GPU mediante el runtime quickasr (`--device gpu` usa Metal en macOS y Vulkan en el resto de plataformas).
- Compatibilidad con llama.cpp mediante `llama-mtmd-cli` con `--mmproj`.
- Uso como subtitulado en tiempo real bilingüe a través de livesub (proyecto relacionado del mismo autor).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni otras modalidades en la información disponible.

## Casos de uso

- Subtitulado en directo de retransmisiones: la modalidad `--stream` con chunks de 2 s y salida JSON de texto provisional y comprometido permite generar subtítulos en vivo con latencia mediana de 1,09-1,31 s en GPU (Apple M1 Pro, chino/inglés), suficiente para streams y videollamadas.
- Transcripción offline de reuniones y llamadas: el modo offline procesa audio a 17,9x en CPU y 27,0x en GPU (M1 Pro) con solo 1,3-1,5 GB de memoria, lo que permite transcribir horas de grabación en equipos portátiles sin GPU dedicada.
- Generación de subtítulos para vídeo y pódcast en producción: el JSON lines por chunks con texto comprometido y provisional simplifica la construcción de ficheros SRT/VTT con corrección incremental.
- Transcripción multilingüe en atención al cliente: los benchmarks del autor muestran tasas de error competitivas en español, francés y alemán (FLEURS, WER de 6,1% / 9,9% / 5,9% en Q8_0), lo que lo hace adecuado para transcribir llamadas de soporte en varios idiomas.
- Dictado y entrada de voz local: al caber en 1,5 GB de RAM en CPU, puede embeberse en aplicaciones de escritorio que requieren privacidad total sin enviar audio a la nube.
- Integración en pipelines de transcripción masiva en servidores modestos: llama.cpp y quickasr permiten desplegar sin GPU con 17,9x de velocidad en tiempo real en un M1 Pro (CPU), optimizando coste por hora de audio procesada.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Apple M1 Pro (16 GB) con quickasr, sobre una grabación de 119 s (velocidad en segundos de audio transcritos por segundo):

| Configuración | Offline | `--stream` (chunks 2 s) | Latencia en vivo (chino / inglés) | Memoria pico |
|---|---|---|---|---|
| Q8_0, CPU | 17,9x | 4,5x | 1,29 / 1,53 s | 1,5 GB |
| Q8_0, GPU | 27,0x | 9,4x | 1,09 / 1,31 s | 1,3 GB |

Los pesos originales BF16 requieren 2,2 GB en CPU y 1,6 GB en GPU; Q8_0 es además entre un 4% y un 15% más rápido.

Tasas de error en streaming en GPU con chunks de 2 s e idioma fijado:

| Benchmark | Original (BF16) | Q8_0 |
|---|---|---|
| Conversaciones en japonés, 93 min (CER) | 14,3% | 14,3% |
| Chino, AISHELL-1 (CER) | 1,9% | 1,9% |
| Inglés, LibriSpeech (WER) | 3,2% | 3,2% |
| Alemán / Español / Francés, FLEURS (WER) | 6,8 / 6,1 / 10,0% | 5,9 / 6,1 / 9,9% |
| Japonés / Coreano / Chino, FLEURS (CER) | 9,5 / 4,9 / 10,1% | 9,5 / 5,3 / 10,1% |

No se han publicado resultados de benchmarks comparativos frente a otros modelos ASR en la información disponible; todas las cifras anteriores comparan la cuantización Q8_0 con los pesos originales del mismo modelo.

## Requisitos de hardware

- Memoria: aproximadamente 1,5 GB en CPU y 1,3 GB en GPU durante streaming (modelo incluido) según el autor; el repositorio completo ocupa 1,2 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta pruebas en Apple M1 Pro con Metal (macOS) y soporte Vulkan en el resto de plataformas mediante quickasr.
- Cabe en GPU de consumo: sí, con 1,3 GB de memoria pico en GPU (M1 Pro); la cuantización Q8_0 del decodificador hace viable su uso en hardware integrado.
- Opciones de despliegue: quickasr 0.8.0 o superior (`npm install -g quickasr`), o llama.cpp en el commit `868803e` con `llama-mtmd-cli -m ... --mmproj ... --audio ... --temp 0 --jinja`; también aparece referencia a `lemonade pull quickasr/Qwen3-ASR-0.6B-GGUF:Q8_0` en la búsqueda web.
- Latencia y throughput: 17,9x offline y 4,5x en streaming en CPU, 27,0x offline y 9,4x en streaming en GPU (M1 Pro, grabación de 119 s); latencia mediana de 1,09-1,53 s en streaming (chino/inglés).

## Comparativa con modelos similares

No hay datos publicados en la información disponible que comparen este modelo con otras alternativas ASR del mismo rango. La única comparación documentada es frente a los pesos originales BF16 del mismo modelo base:

| Modelo | Parámetros | Memoria CPU | Memoria GPU | Formatos | Licencia |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (BF16) | 596.049.920 | 2,2 GB | 1,6 GB | Safetensors (original) | Apache-2.0 |
| quickasr/Qwen3-ASR-0.6B-GGUF (Q8_0) | 596.049.920 (decodificador Q8_0, codificador BF16) | 1,5 GB | 1,3 GB | GGUF | Apache-2.0 |

## Limitaciones y advertencias

- Es una cuantización Q8_0 del decodificador: aunque las tasas de error publicadas son prácticamente idénticas a las BF16, el codificador de audio en BF16 no se ha cuantizado y por tanto el ahorro de memoria es parcial.
- Los benchmarks de precisión y velocidad se han medido únicamente en Apple M1 Pro (16 GB) con quickasr; el rendimiento en otras plataformas puede variar.
- El paquete requiere ambos archivos (`Qwen3-ASR-0.6B-Q8_0.gguf` y `mmproj-Qwen3-ASR-0.6B-BF16.gguf`); usar solo uno provoca una carga incorrecta del modelo.
- En llama.cpp la compatibilidad se ha probado en el commit `868803e`; versiones distintas pueden no cargar correctamente el modelo.
- El modelo escribe siempre el idioma detectado antes del texto con el formato `language <idioma><asr_text>`; un post-procesado mal implementado puede filtrar esa etiqueta en la salida final.
- Las latencias documentadas (1,09-1,53 s) se han medido con chunks de 2 s en streaming; latencias menores no están garantizadas.
- No se ha documentado la lista oficial de idiomas soportados ni la longitud de contexto del modelo base.
- Uso comercial permitido bajo Apache-2.0, siempre que se mantengan las atribuciones y avisos de la licencia.
- La model card no menciona sesgos conocidos ni riesgos específicos de alucinación en transcripción; como en todo ASR, la salida puede contener errores en audio con ruido, acentos marcados o solapamiento de voces.

## Enlaces

- Hugging Face: https://huggingface.co/quickasr/Qwen3-ASR-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio quickasr: https://github.com/nexustar/quickasr
- Repositorio livesub: https://github.com/nexustar/livesub
- Documentación de rendimiento: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
