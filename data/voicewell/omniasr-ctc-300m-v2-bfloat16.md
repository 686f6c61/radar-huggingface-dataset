# voicewell/omniasr-ctc-300m-v2-bfloat16

## Resumen

`voicewell/omniasr-ctc-300m-v2-bfloat16` es una conversión a bfloat16 del modelo `hf-audio/omniasr-ctc-300m-v2`, un sistema de reconocimiento automático del habla (ASR) multilingüe de 325.982.768 parámetros basado en el proyecto OmniASR / Omnilingual ASR. El modelo emplea una cabeza de salida CTC sobre un codificador de audio y está entrenado de forma conjunta sobre un corpus masivo de idiomas, con la particularidad de cubrir más de un millar de códigos ISO 639-3, incluyendo lenguas de bajos recursos y variedades regionales poco representadas en otros sistemas ASR.

La relevancia de este lanzamiento radica en que ofrece una alternativa de 300 millones de parámetros, con licencia Apache 2.0 y distribución en safetensors para la librería `transformers`, lo que permite desplegar transcripción multilingüe en infraestructura moderada sin depender de APIs cerradas. Al ser una cuantización a bfloat16 del modelo base, conserva la arquitectura y el vocabulario originales mientras reduce el peso del repositorio a aproximadamente 0,7 GB.

El problema que resuelve es la necesidad de un ASR en cascada/compatible con el ecosistema `transformers` que cubra cientos de idiomas con un único conjunto de pesos y una huella de memoria contenida, útil para aplicaciones de transcripción, subtitulado y análisis de audio en contextos donde no es viable servir modelos de varios gigabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio tipo transformer con cabeza de salida CTC (pipeline `automatic-speech-recognition`, tipo `omniasr_ctc`) |
| Parametros totales | 325.982.768 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (este repositorio); otros formatos no disponibles en la información proporcionada |
| Idiomas soportados | Más de un millar de códigos ISO 639-3 (entre ellos `spa`, `eng`, `fra`, `deu`, `cat`, `eus`, `glg`, `por`, `ita`, y cientos de lenguas de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia OmniASR: un codificador de audio (encoder) transformado en representaciones que alimenta una cabeza CTC (Connectionist Temporal Classification) que emite la secuencia de caracteres/tokens directamente, sin decodificador autorregresivo. Esta elección implica inferencia en un único paso hacia adelante y hace que la decodificación sea más rápida y sencilla de integrar que en modelos seq2seq. El modelo base indicado es `hf-audio/omniasr-ctc-300m-v2`, y esta versión concreta es su conversión a `bfloat16` publicada por el usuario `voicewell`.

El entrenamiento se realizó sobre el corpus `facebook/omnilingual-asr-corpus`, según las etiquetas del modelo, con una cobertura declarada de más de un millar de lenguas ISO 639-3. La información disponible no detalla el número exacto de horas de audio, la composición por idioma ni si hubo etapas de ajuste fino supervisado adicionales; el paper asociado es `arxiv:2511.09690`. No consta información sobre RLHF/DPO (no aplica de forma habitual en un modelo CTC puro). Tampoco se dispone de detalles sobre innovaciones específicas del encoder (tipo de atención, normalización, tokenizador) más allá del pipeline `omniasr_ctc`.

## Capacidades

- Reconocimiento automático del habla (ASR) en un único paso mediante decodificación CTC.
- Cobertura multilingüe masiva: más de un millar de códigos ISO 639-3, incluyendo variedades regionales y lenguas de bajos recursos.
- Transcripción de audio en idiomas con escritura latina, cirílica, árabe, índica y otras, según el repertorio de códigos declarado.
- Integración nativa con la librería `transformers` (etiqueta `transformers`, pipeline `automatic-speech-recognition`).
- Compatible con `endpoints_compatible`, es decir, desplegable en Inference Endpoints del Hub.
- Soporte de audio de entrada mediante el procesador del pipeline ASR.
- No se declaran capacidades de visión, generación de texto libre, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción multilingüe en servicios de atención al cliente: un único modelo de 300 M de parámetros puede transcribir llamadas en español, inglés, catalán, euskera, gallego y decenas de lenguas adicionales sin mantener varios modelos especializados, lo que simplifica el enrutamiento y el despliegue.
- Subtitulado y accesibilidad en plataformas de vídeo: el pipeline `automatic-speech-recognition` de `transformers` permite generar subtítulos por lotes en entornos con GPU modesta, y la licencia Apache 2.0 facilita su incorporación en productos comerciales.
- Archivado y búsqueda de audio histórico en museos y bibliotecas: al cubrir cientos de lenguas y variedades regionales, resulta adecuado para digitalizar grabaciones de campo o entrevistas en lenguas minoritarias y hacerlas buscables mediante transcripción.
- Análisis de contenido en plataformas sociales y medios: transcripción de audio en múltiples idiomas para moderación, indexación y detección de temas, con la ventaja de que un único checkpoint evita la fragmentación por idioma.
- Pipelines de investigación en lingüística computacional: evaluación comparativa de calidad ASR en lenguas subrepresentadas, ya que el modelo expone los códigos ISO 639-3 de forma explícita en su configuración.
- Transcripción on-premise con requisitos de privacidad: al pesar ~0,7 GB en bfloat16, puede servirse en una GPU de gama media o incluso en CPU con `transformers`, manteniendo los datos de audio dentro de la infraestructura propia.
- Generación de datasets etiquetados para entrenar modelos posteriores: transcripción automática de grandes volúmenes de audio multilingüe como paso previo a filtrado y curación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas (WER/CER, MMLU ni similares) para esta versión bfloat16 ni para el modelo base dentro de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,65 GB para los pesos, más el estado de activaciones y el procesador de audio; en la práctica, entre 1 y 2 GB de VRAM para audio de duración moderada.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o superior), como RTX 3090, RTX 4090, A100, H100 o L4. En GPUs sin bfloat16 nativo, conviene cargar el modelo en float32 o convertir a float16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y también en CPU para cargas por lotes pequeñas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Inference Endpoints del Hub (`endpoints_compatible`), servidores propios basados en PyTorch; no se documenta soporte específico para llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `voicewell/omniasr-ctc-300m-v2-bfloat16` | 325.982.768 | Más de 1000 códigos ISO 639-3 | Apache 2.0 | safetensors (bfloat16) | Conversión bfloat16 del modelo base OmniASR CTC 300M v2 |
| `hf-audio/omniasr-ctc-300m-v2` | No disponible en la información | Mismo repertorio multilingüe | No disponible | No disponible | Modelo base del repositorio analizado |
| Whisper large-v3 (referencia de la categoría) | No disponible en la información proporcionada | ~100 idiomas | No disponible | No disponible | No se dispone de datos comparativos de benchmarks |
| MMS / wav2vec2 multilingüe (referencia de la categoría) | No disponible en la información proporcionada | Variable | No disponible | No disponible | No se dispone de datos comparativos de benchmarks |

La información disponible no permite comparar métricas de rendimiento frente a alternativas; la comparativa se limita a parámetros, licencia y formato declarados.

## Limitaciones y advertencias

- El modelo es una conversión bfloat16 del original; puede haber diferencias numéricas menores frente al modelo base en float32, especialmente en pasajes de audio ruidosos.
- La cobertura de más de 1000 idiomas no implica calidad homogénea: las lenguas con pocos datos de entrenamiento pueden presentar tasas de error elevadas. La información disponible no detalla métricas por idioma.
- Riesgo de alucinación en ASR: como cualquier modelo CTC, puede emitir transcripciones plausibles pero incorrectas en segmentos con ruido, música o cambio de idioma dentro del mismo audio.
- No dispone de puntuación ni normalización garantizada: al ser un CTC puro, la salida tiende a carecer de puntuación, mayúsculas consistentes y normalización ortográfica, dependiendo del tokenizador.
- El repositorio no documenta la duración máxima de audio soportada ni la longitud de contexto; conviene segmentar audios largos.
- No se declaran mecanismos de detección de idioma automática a partir del checkpoint; el código de idioma debe gestionarse desde el pipeline o la aplicación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento (`facebook/omnilingual-asr-corpus`) y del paper asociado por si impusieran restricciones adicionales de uso justo o atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicewell/omniasr-ctc-300m-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Paper asociado: https://arxiv.org/abs/2511.09690
