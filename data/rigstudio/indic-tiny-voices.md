# rigstudio/indic-tiny-voices

## Resumen

Indic Tiny Voices es un paquete de modelos de síntesis de voz (text-to-speech) en formato ONNX para 11 idiomas de la India y una variante de inglés de la India. Lo publica el equipo de Editrig (editrig.app) como agregación de los modelos originales de Sulabh Katiyar (`sulabhkatiyar` en Hugging Face), sin reentrenamiento ni modificación alguna: son copias literales de los repositorios upstream, organizadas una carpeta por código de idioma.

La relevancia de este repositorio es práctica: reúne en un único paquete de 0,5 GB los modelos TTS de cada idioma junto con un vocoder Vocos compartido (idéntico byte a byte en todos los repositorios upstream, por lo que se almacena una sola vez en `shared/vocoder.onnx`). Esto simplifica el despliegue local de TTS multilingüe para aplicaciones que necesitan cubrir hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malayalam, panyabí, odia, asamés e inglés de la India.

La arquitectura subyacente es un pipeline TTS de dos etapas: un codificador de texto (`text_encoder.onnx`, en torno a 17,7 MB) y un decodificador de flujo (`flow_decoder.onnx`, en torno a 19,2 MB), seguido del vocoder Vocos para convertir mel-espectrogramas en audio a 24 kHz. El tamaño reducido de cada pack lo hace apto para inferencia en CPU con ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos etapas: text encoder + flow decoder, con vocoder Vocos (mel 24 kHz) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX, presumiblemente FP32; no se especifica) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, en (India) |
| Licencia | CC-BY-4.0 (modelos) y MIT (vocoder Vocos, `charactr/vocos-mel-24khz`); el repo se etiqueta como `cc-by-4.0-and-mit` |
| Formato de pesos | ONNX (`text_encoder.onnx`, `flow_decoder.onnx`, `shared/vocoder.onnx`) |
| Librería | ONNX Runtime |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | text-to-speech |
| Frecuencia de muestreo | 24 kHz (según el vocoder Vocos mel-24khz) |

## Arquitectura y entrenamiento

Cada pack de idioma contiene un codificador de texto y un decodificador de flujo en ONNX, más un archivo `config.json` específico del idioma y recursos de normalización de texto (`indic_tiny_tts/textnorm/_translit/...`), que incluyen un léxico de transliteración de latino a nativo (por ejemplo, `hi.tsv.gz`, de 81 KB, con licencia MIT AND CMU-BSD-style). El vocoder Vocos (`charactr/vocos-mel-24khz`, MIT) es compartido y byte-idéntico entre todos los idiomas, por lo que se almacena una sola vez en `shared/vocoder.onnx`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La model card indica que los packs se entrenaron (en los casos en que así fue) sobre el dataset Rasa de AI4Bharat (`ai4bharat/Rasa`), y remite a los archivos `LICENSE.md` de cada carpeta y a los README upstream para las notas completas de crédito y entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) para 11 idiomas de la India y una variante de inglés de la India.
- Normalización de texto específica por idioma, incluyendo transliteración de caracteres latinos a escritura nativa mediante léxicos incluidos.
- Inferencia con ONNX Runtime, lo que permite ejecución en CPU sin GPU.
- Vocoder Vocos compartido para conversión de mel-espectrogramas a audio a 24 kHz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento (thinking): es un modelo puramente TTS.
- No se documenta soporte de control de prosodia, emociones ni clonación de voz.

## Casos de uso

- **Lectura de contenido en aplicaciones móviles multilingües**: el paquete cubre 12 variantes lingüísticas en 0,5 GB, por lo que una app puede incluir TTS local para hindi, tamil, telugu, etc. sin depender de servicios en la nube, usando ONNX Runtime en el dispositivo.
- **Accesibilidad para personas con discapacidad visual**: integración en lectores de pantalla que necesiten síntesis de voz en idiomas regionales de la India, con inferencia en CPU y latencia baja gracias al tamaño reducido de cada pack (en torno a 37 MB por idioma más el vocoder compartido).
- **Sistemas de megafonía y avisos en transporte público**: generación de anuncios pregrabados o dinámicos en varios idiomas regionales para estaciones, aeropuertos o transporte ferroviario, donde el despliegue en servidores sin GPU reduce costes.
- **Atención al cliente automatizada por voz**: combinado con un ASR y un LLM, el modelo puede generar respuestas habladas en el idioma del usuario; su naturaleza local y ligera permite desplegarlo en edge o en contenedores con CPU.
- **Generación de audiolibros y pódcast en idiomas índicos**: conversión por lotes de texto a audio a 24 kHz para contenido editorial, con la ventaja de que la licencia CC-BY-4.0 permite uso comercial con atribución.
- **Prototipado de asistentes de voz para mercados regionales**: al estar en ONNX y ser ejecutable con ONNX Runtime, se integra fácilmente en pipelines de Python, C++ o navegador (onnxruntime-web) para demos y validación rápida de producto.
- **Locución de vídeos educativos**: generación de narración en lengua materna para cursos online dirigidos a hablantes de asamés, odia, panyabí, etc., donde la oferta de TTS comercial es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica estrictamente, ya que los modelos están en ONNX y pueden ejecutarse en CPU. Cada pack de idioma ocupa en torno a 37 MB (text encoder + flow decoder) más el vocoder compartido; en memoria RAM el consumo es del orden de cientos de MB, aunque no se especifica una cifra exacta.
- **GPU recomendadas**: no se documentan requisitos de GPU. Al ser modelos pequeños, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente si se ejecuta con ONNX Runtime en modo CUDA, pero no hay datos oficiales.
- **Consumer GPU**: sí cabe con holgura en cualquier GPU consumer e incluso en CPU.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#, Java, JS), onnxruntime-web para navegador, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, los modelos TTS de AI4Bharat (IndicTTS) cubren idiomas índicos pero con arquitecturas y tamaños distintos, y los modelos de Katiyar (`sulabhkatiyar/indic-tiny-tts-*`) son precisamente el origen de este paquete. No se ofrecen cifras de parámetros, contexto ni rendimiento para comparar.

| Modelo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indic Tiny Voices (este repo) | 12 (11 índicos + inglés India) | ONNX | CC-BY-4.0 + MIT | Hugging Face |
| `sulabhkatiyar/indic-tiny-tts-*` (upstream) | 1 por repo | ONNX | CC-BY-4.0 | Hugging Face |
| Otros TTS índicos (p. ej. AI4Bharat IndicTTS) | Variable | Variable | Variable | No disponible en la información |

## Limitaciones y advertencias

- **Sin entrenamiento propio**: el repositorio es una agregación de copias sin cambios de los modelos de Sulabh Katiyar; cualquier problema de calidad o sesgo proviene de los modelos upstream.
- **Licencia con atribución obligatoria**: CC-BY-4.0 exige crédito al autor original (Sulabh Katiyar) y enlace al repositorio; el vocoder Vocos es MIT. Para uso comercial es necesario cumplir ambas licencias.
- **Licencia de los léxicos de transliteración**: MIT AND CMU-BSD-style, con avisos en `NOTICE`; conviene revisarlos antes de redistribuir.
- **Cobertura limitada a 12 variantes**: no cubre otros idiomas índicos ni variantes regionales dentro de cada idioma (dialectos, acentos).
- **Riesgo de alucinación en TTS**: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en texto fuera de dominio, siglas o nombres propios.
- **Sin datos de benchmarks ni de latencia**: no hay métricas objetivas publicadas (MOS, WER, RTF) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- **Documentación escasa**: la model card no detalla arquitectura interna, número de parámetros ni proceso de entrenamiento; para producción conviene consultar los README upstream.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-15, dato a verificar si se consulta antes de esa fecha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rigstudio/indic-tiny-voices
- Hindi upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi
- Bengalí upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali
- Tamil upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-tamil
- Telugu upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-telugu
- Maratí upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-marathi
- Guyaratí upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-gujarati
- Canarés upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-kannada
- Malayalam upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-malayalam
- Panyabí upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Odia upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- Asamés upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Inglés (India) upstream: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-english
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Dataset Rasa de AI4Bharat: https://huggingface.co/datasets/ai4bharat/Rasa
- Sitio de Editrig: https://editrig.app
