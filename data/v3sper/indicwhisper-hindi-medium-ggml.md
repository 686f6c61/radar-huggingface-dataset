# V3SPER/indicwhisper-hindi-medium-ggml

## Resumen

IndicWhisper Hindi Medium GGML es una conversión no oficial del checkpoint IndicWhisper Hindi de AI4Bharat (variante `whisper-medium-hi_alldata_multigpu`) al formato GGML para su uso con whisper.cpp y aplicaciones derivadas. El modelo original es un fine-tuning de OpenAI Whisper medium (769 millones de parámetros) sobre datos de habla hindi, desarrollado en el marco del proyecto Vistaar, descrito en el artículo "Vistaar: Diverse Benchmarks and Training Sets for Indian Language ASR" (Bhogale et al., Interspeech 2023). La salida es texto hindi en escritura devanagari.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR especializado en hindi en entornos sin GPU dedicada, teléfonos móviles y aplicaciones de escritorio, gracias a los tres formatos cuantizados publicados (Q5_0, Q8_0 y F16). El repositorio ocupa 2,9 GB e incluye únicamente los pesos convertidos, sin modificaciones más allá del cambio de formato y la cuantización. La licencia es MIT y el modelo base es `openai/whisper-medium`.

Es importante señalar que el checkpoint fue entrenado con el token `<|notimestamps|>`, por lo que debe desactivarse la decodificación de timestamps; en caso contrario, la calidad se degrada severamente (en torno al 40 % de WER en las pruebas del autor). Además, existe un problema conocido de truncamiento en ventanas densas de 30 segundos cuando se opera sin timestamps, documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 448 tokens de texto; ventanas de audio de 30 segundos |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin`) para whisper.cpp |
| Modelo base | openai/whisper-medium (fine-tuning) |
| Tamano de los ficheros | Q5_0: 539.212.484 bytes; Q8_0: 823.369.796 bytes; F16: 1.533.763.076 bytes |
| Entrada de audio | 16 kHz mono, float samples (las APIs de librería) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium de OpenAI: un transformer encoder-decoder con 769 millones de parámetros, entrenado originalmente para transcripción multilingüe y traducción de voz. AI4Bharat realizó un fine-tuning sobre este checkpoint con datos de habla hindi del proyecto Vistaar, que reúne corpus diversos de ASR para lenguas indias. El modelo resultante produce transcripciones en devanagari y fue entrenado con el token especial `<|notimestamps|>`, lo que condiciona su modo de decodificación óptimo.

La conversión a GGML no altera los pesos más allá del cambio de formato y la cuantización. No se dispone de información sobre el volumen exacto de tokens de audio, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original y no se detallan en la model card de esta conversión. La innovación técnica destacable es la disponibilidad de cuantizaciones que permiten ejecución en CPU y dispositivos móviles, con Q5_0 recomendado para teléfonos.

## Capacidades

- Transcripción de voz a texto en hindi con salida en escritura devanagari.
- Reconocimiento de habla sobre audio de 16 kHz mono.
- Ejecución en CPU mediante whisper.cpp, sin requerir GPU.
- Compatibilidad con whisper.rn (React Native) y transcribe.cpp además de whisper.cpp.
- Decodificación sin timestamps (modo recomendado por el autor).
- No soporta traducción a otros idiomas de forma fiable (el modelo está especializado en hindi).
- No genera timestamps de forma nativa; en modo timestamp produce texto degenerado.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en hindi: el modelo convierte audio de 16 kHz en texto devanagari, adecuado para actas y subtitulado interno, siempre que se desactiven los timestamps y se trocee el audio en pausas.
- Subtitulado de contenido audiovisual en hindi: con segmentación previa por VAD (por ejemplo Silero) y cortes en pausas, se obtienen transcripciones con límites aproximados de reproducción, útiles para subtítulos no sincronizados al milisegundo.
- Aplicaciones móviles de dictado en hindi: la cuantización Q5_0 (539 MB) permite integrar el modelo en apps React Native mediante whisper.rn, con decodificación en CPU y bajo consumo de memoria.
- Investigación en ASR para lenguas indias: sirve como línea base reproducible en formato GGML para comparar con otros checkpoints sobre los conjuntos Kathbath, FLEURS, Common Voice, IndicTTS, MUCS y Gram Vaani.
- Archivado y búsqueda de audio en hindi: transcripción por lotes de grabaciones para indexación y búsqueda textual, aprovechando la ejecución en CPU en servidores sin GPU.
- Atención al cliente en hindi con transcripción previa: conversión de llamadas grabadas a texto para análisis de calidad y extracción de intenciones, con la cautela de revisar manualmente los segmentos densos que puedan truncarse.
- Evaluación de pipelines ASR en producción: integración en CI para medir WER sobre clips de referencia con las distintas cuantizaciones y ajustar la segmentación.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo original (paper, Tabla 3) y a pruebas de humo del autor de la conversión. No se han publicado resultados adicionales en la información disponible.

| Conjunto / prueba | WER |
|---|---|
| Kathbath (modelo original, paper) | 10,3 |
| Kathbath-Hard (modelo original, paper) | 12,0 |
| FLEURS (modelo original, paper) | 11,4 |
| Common Voice (modelo original, paper) | 15,0 |
| IndicTTS (modelo original, paper) | 7,6 |
| MUCS (modelo original, paper) | 12,0 |
| Gram Vaani (modelo original, paper) | 26,8 |
| F16, 9 clips FLEURS, sin timestamps, `-mc 0` | 11,15 % |
| F16, 9 clips FLEURS, modo timestamp | ~40 % (texto degenerado) |
| F16, 9 clips FLEURS, cortes `prev-end` con VAD | 7,09 % |
| Original con ventanas fijas, 9 clips | 10,47 % |
| Clip unico de 80,6 s, cortes en punto medio | 4,64 % (original: 5,30 %) |
| F16, 9 clips con cortes en punto medio | 12,84 % |

Nota: la model card advierte que la Tabla 4 del paper y la primera tabla del README de Vistaar intercambian las cifras de FLEURS y Common Voice (15,0 y 11,4).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el consumo de memoria ronda los 0,5 GB (Q5_0), 0,8 GB (Q8_0) y 1,5 GB (F16) para los pesos, más overhead de decodificación.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU con soporte CUDA en whisper.cpp puede acelerar la inferencia, pero no se publican cifras de rendimiento específicas.
- Cabe en cualquier GPU de consumo e incluso en teléfonos móviles con la cuantización Q5_0.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli`), whisper.rn (React Native), transcribe.cpp (probado v0.5.2). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR y no un LLM.
- Latencia y throughput: no disponibles. El autor indica que usó `-t 8` (8 hilos) en sus pruebas, sin publicar tiempos por clip.
- Recomendación del autor: Q5_0 para teléfonos; los tres formatos obtuvieron puntuaciones similares en la prueba de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| IndicWhisper Hindi Medium (esta conversion) | 769 M | 448 tokens / 30 s audio | hindi | MIT | GGML | Fine-tuning de Whisper medium; sin timestamps nativos |
| openai/whisper-medium | 769 M | 448 tokens / 30 s audio | multilingue | MIT | safetensors, GGML | Modelo base; menor especializacion en hindi |
| openai/whisper-large-v3 | 1550 M | 448 tokens / 30 s audio | multilingue | MIT | safetensors, GGML | Mayor tamano y coste; mejor WER general pero no especializado en hindi |

No se dispone de datos comparativos de WER entre estos modelos en la información proporcionada para esta conversión.

## Limitaciones y advertencias

- El modelo solo soporta hindi; forzar otro idioma o dejar la detección automática puede degradar la salida.
- Debe desactivarse la decodificación de timestamps (`no_timestamps = true`); en modo timestamp produce caracteres basura y texto repetido (~40 % WER).
- Problema conocido de truncamiento: en modo sin timestamps, whisper.cpp limita a 220 pasos de muestreo por ventana de 30 s; el hindi en devanagari es denso en tokens (~11 tokens/s), por lo que ventanas densas pueden perder parte del habla. Se recomienda trocear el audio en pausas con VAD (Silero) o elevar el límite en una compilación propia.
- Los cortes de segmentación deben hacerse al final de la región anterior (`prev-end`); cortar en el punto medio de la pausa puede recortar el inicio de una palabra y provocar texto inventado.
- No genera timestamps nativos; los límites de cada segmento solo sirven como referencia aproximada de reproducción.
- Riesgo de alucinación en segmentos con poco habla o ruido, documentado en las pruebas con cortes incorrectos.
- Sesgos: no se detallan en la model card; al derivar de Whisper medium, puede heredar sesgos del corpus original.
- Licencia MIT permite uso comercial, pero es una conversión no oficial no respaldada por AI4Bharat ni OpenAI.
- whisper.rn 0.7.4 no expone el flag `no_timestamps`; se requiere una compilación que lo active nativamente.
- No apto para tareas de traducción, tool calling, agentes ni razonamiento multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/V3SPER/indicwhisper-hindi-medium-ggml
- Repositorio Vistaar (AI4Bharat): https://github.com/AI4Bharat/vistaar
- Paper Vistaar (Interspeech 2023): https://www.isca-archive.org/interspeech_2023/bhogale23_interspeech.pdf
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Modelo base: https://huggingface.co/openai/whisper-medium
