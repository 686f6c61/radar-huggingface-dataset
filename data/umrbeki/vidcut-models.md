# umrbeki/vidcut-models

## Resumen

`umrbeki/vidcut-models` es un repositorio de modelos preentrenados convertidos y empaquetados para su uso offline en VidCut, un editor de video de escritorio. No se trata de un modelo propio: el autor, umrbeki, ha recopilado y convertido a CTranslate2 (int8) y ONNX varios modelos abiertos de terceros para reconocimiento automático del habla (ASR), alineación forzada y traducción automática, con foco en uzbeko, ruso e inglés.

El repositorio incluye dos variantes de Whisper ajustadas al uzbeko (medium y small), un alineador CTC de 300 millones de parámetros basado en OmniASR, y cuatro modelos de traducción Opus-MT de la Universidad de Helsinki orientados a lenguas túrquicas y eslavas. El tamaño total del repositorio es de 2,4 GB y la licencia se gestiona por carpeta, con Apache-2.0 para los Whisper y el alineador, y CC-BY-4.0 para los Opus-MT.

Su relevancia es práctica: ofrece un paquete listo para desplegar en local (sin conexión) que cubre el pipeline típico de un editor de video con subtitulado y doblaje para uzbeko, un idioma con pocos recursos y escasa cobertura en modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) para ASR; OmniASR CTC (wav2vec2/CTC) para alineacion; Opus-MT (transformer seq2seq) para traduccion |
| Parametros totales | Whisper medium (~769 M), Whisper small (~244 M), alineador OmniASR CTC 300 M; Opus-MT: no disponible |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de 30 s de audio) |
| Tipos de cuantizacion | int8 (CTranslate2) en los modelos convertidos; ONNX sin cuantizacion especificada |
| Idiomas soportados | uz (uzbeko), ru (ruso), en (ingles) |
| Licencia | per-folder: Apache-2.0 (Whisper y alineador), CC-BY-4.0 (Opus-MT) |
| Formato de pesos | CTranslate2 (int8), ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: redistribuye pesos de terceros. Los dos modelos Whisper (`whisper-medium-uzbek-ct2-int8` y `whisper-small-uzbek-ct2-int8`) proceden de Mannon/whisper-medium-uzbek y Mannon/whisper-small-uzbek, que a su vez son ajustes finos de OpenAI Whisper sobre uzbeko, y se han convertido a CTranslate2 en int8. El alineador `omniasr-ctc-300m-aligner` es una copia sin cambios de SajayR/omniasr-ctc-300m-forced-aligner, con pesos originales de Meta, orientado a alineación forzada (timestamps a nivel de palabra o segmento).

Los cuatro modelos Opus-MT (`opus-mt/turkic-west`, `opus-mt/west-turkic`, `opus-mt/english-slavic`, `opus-mt/slavic-english`) provienen de los modelos multilingües de la Universidad de Helsinki (`opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa` y su inverso, y `opus-mt-tc-big-en-zle` / `zle-en`), convertidos también a CTranslate2 int8. La composición exacta de los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en uzbeko con Whisper medium y small, con transcripción de audio en ventanas de 30 segundos.
- Alineación forzada de transcripciones a audio (timestamps por palabra/segmento) mediante el alineador CTC OmniASR de 300 M.
- Traducción automática entre lenguas túrquicas (incluido uzbeko) y lenguas occidentales (alemán, inglés, francés, portugués, español) con los modelos `turkic-west` y `west-turkic`.
- Traducción inglés-eslavo y eslavo-inglés con `english-slavic` y `slavic-english`.
- Ejecución offline: todos los modelos están convertidos a CTranslate2/ONNX para inferencia local sin conexión.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Subtitulado automático de video en uzbeko: Whisper medium-uzbek transcribe la pista de audio y el alineador OmniASR CTC genera marcas temporales precisas por palabra para exportar SRT/VTT en un editor offline.
- Doblaje y traducción de subtítulos: los modelos Opus-MT `turkic-west`/`west-turkic` traducen la transcripción uzbeka a inglés, alemán, francés, portugués o español para generar pistas de subtítulos multilingües.
- Edición de video con corte basado en transcripción: el alineador permite localizar palabras concretas en la línea de tiempo y cortar o silenciar segmentos por texto.
- Transcripción de reuniones o entrevistas en uzbeko con Whisper small en equipos modestos, priorizando velocidad sobre precisión.
- Traducción de contenido eslavo (ruso, polaco, checo, etc.) a inglés mediante `slavic-english` para documentación o subtítulos en un pipeline local.
- Procesamiento por lotes en servidor sin GPU dedicada: al estar en CTranslate2 int8, los modelos pueden ejecutarse en CPU con requisitos moderados para transcripción y traducción de archivos de video.
- Integración en aplicaciones de escritorio: al distribuirse como pesos CTranslate2/ONNX, se pueden empaquetar dentro de un instalador de VidCut para funcionar sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Whisper medium int8 ronda ~1-1,5 GB; Whisper small int8 ~0,5-0,8 GB; alineador OmniASR CTC 300 M ~0,5-1 GB; los modelos Opus-MT son pequeños (decenas de millones de parámetros) y caben en menos de 1 GB. El total del repo es de 2,4 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; en entornos de servidor, A100, H100 o L4 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM para ejecutar los modelos por separado; los modelos Opus-MT y Whisper small pueden correr incluso en CPU.
- Opciones de despliegue: CTranslate2 (Python o C++), ONNX Runtime, y servidores compatibles con CTranslate2 como faster-whisper para los Whisper. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umrbeki/vidcut-models (Whisper medium-uzbek int8) | ~769 M | ventanas de 30 s de audio | uz, ru, en | Apache-2.0 (por carpeta) | Hugging Face, CTranslate2/ONNX |
| openai/whisper-medium | ~769 M | ventanas de 30 s de audio | multilingüe (99) | MIT | Hugging Face, ampliamente soportado |
| Mannon/whisper-medium-uzbek (original) | ~769 M | ventanas de 30 s de audio | uz | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-bible-big-trk-deu_eng_fra_por_spa | no disponible | no disponible | túrquicas + occidentales | CC-BY-4.0 | Hugging Face |

La ventaja de este repositorio frente a los originales es el empaquetado en CTranslate2 int8 y la curaduría de un pipeline completo (ASR + alineación + traducción) para uzbeko; la desventaja es que no añade mejoras de entrenamiento y depende de las licencias por carpeta.

## Limitaciones y advertencias

- No es un modelo propio: el autor no ha entrenado ni evaluado los pesos, por lo que la calidad depende íntegramente de los modelos originales.
- Licencia por carpeta: es imprescindible revisar `LICENSES.md` antes de uso comercial; los Opus-MT son CC-BY-4.0 y exigen atribución.
- Cobertura lingüística limitada a uz, ru y en según los tags; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en ASR y en traducción, especialmente en audio ruidoso o con acentos no representados en el ajuste fino de Mannon.
- Los modelos Whisper están limitados a ventanas de 30 segundos de audio por inferencia; audio más largo requiere segmentación externa.
- No hay benchmarks ni métricas publicadas (WER, BLEU) en la información disponible, lo que impide comparar objetivamente con alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/umrbeki/vidcut-models
- Licencias por carpeta: https://huggingface.co/umrbeki/vidcut-models/blob/main/LICENSES.md
- Whisper medium uzbeko original: https://huggingface.co/Mannon/whisper-medium-uzbek
- Whisper small uzbeko original: https://huggingface.co/Mannon/whisper-small-uzbek
- Alineador OmniASR CTC 300 M: https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner
- Proyecto Opus-MT: https://github.com/Helsinki-NLP/Opus-MT
