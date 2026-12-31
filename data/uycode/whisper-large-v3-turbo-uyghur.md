# UyCode/whisper-large-v3-turbo-uyghur

## Resumen

Whisper large-v3-turbo for Uyghur es un modelo de reconocimiento automático del habla (ASR) desarrollado por UyCode, obtenido mediante ajuste fino completo de todos los parámetros de openai/whisper-large-v3-turbo sobre aproximadamente 286 horas de audio en uigur. Su objetivo es transcribir voz en uigur a escritura árabe uigur, un idioma de bajos recursos que los modelos multilingües generales de Whisper cubren de forma deficiente.

El checkpoint publicado corresponde al paso 4.500 de un entrenamiento de 8.094 pasos, seleccionado por presentar la tasa de error de caracteres (CER) de validación más baja. Se distribuye en tres formatos derivados del mismo checkpoint: Transformers BF16 (1,62 GB), CTranslate2 FP16 para GPU con faster-whisper (1,62 GB) y CTranslate2 INT8/FP16 para CPU (0,81 GB), lo que cubre tanto evaluación e investigación como despliegue en producción en hardware modesto.

El modelo se publica bajo licencia MIT, con notebooks de entrenamiento y evaluación incluidos en el repositorio, y soporte de etiquetas de idioma para uigur, uzbeko, turco y kazajo en el script de transcripción (aunque solo el uigur ha sido ajustado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, modelo openai/whisper-large-v3-turbo) |
| Parametros totales | 808.879.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento en el ejemplo de Transformers; los modos CTranslate2 procesan grabaciones largas por segmentos |
| Tipos de cuantizacion | BF16 (Transformers), FP16 (CTranslate2), INT8/FP16 (CTranslate2) |
| Idiomas soportados | ug (ajustado), uz, tr, kk (soportados por el script, con pesos multilingües originales de OpenAI) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers BF16), CTranslate2 (FP16 e INT8/FP16) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder de 808.879.360 parámetros diseñado para ASR, y aplica un ajuste fino completo de todos los parámetros sobre aproximadamente 286 horas de audio en uigur. Los datos provienen de los conjuntos anke01/thuyg20-uyghur y anke01/uyghur-whisper-finetune, según los metadatos de la model card. El proceso de entrenamiento consta de 8.094 pasos; de ellos se seleccionó el checkpoint del paso 4.500 por obtener el CER de validación más bajo.

La salida del modelo es texto en escritura árabe uigur. Se añade un prompt dedicado para `ug` en Transformers, de modo que `model.generate(..., language="ug", task="transcribe")` funciona directamente. En los dos paquetes CTranslate2 el modelo es exclusivo de uigur y el script de transcripción mapea internamente `ug` al prompt heredado `uz`. Las métricas declaradas son CER y WER, calculadas tras una normalización de texto uigur que elimina puntuación (cumulative: sustituciones, inserciones y borrados). No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Transcripción de voz en uigur a escritura árabe uigur con alta especialización, gracias al ajuste fino completo sobre 286 horas de audio.
- Reconocimiento automático del habla en el pipeline `automatic-speech-recognition`.
- Soporte de cuatro etiquetas de idioma en el script `transcribe.py`: uigur (`ug`, por defecto), uzbeko (`uz`), turco (`tr`) y kazajo (`kk`); solo el uigur está ajustado y los otros tres usan los pesos multilingües originales de OpenAI Whisper large-v3-turbo.
- Ejecución en tres formatos: Transformers BF16 (evaluación y ajuste posterior), CTranslate2 FP16 (inferencia GPU con faster-whisper) e INT8/FP16 (descarga reducida e inferencia CPU).
- Procesamiento de grabaciones largas por segmentos en los modos CTranslate2, con desactivación del condicionamiento de texto previo.
- Suministro de checksums SHA-256 de pesos, archivos de configuración y código para verificación de integridad.
- No dispone de tool calling, capacitación de agentes ni multi-step reasoning: es un modelo específico de ASR.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual en uigur: el modelo transcribe grabaciones de audio a texto con normalización de puntuación, apto para generar subtítulos o archivos de texto indexables en plataformas de vídeo y archivos de medios en uigur.
- Archivo y digitalización de patrimonio oral: grabaciones de entrevistas, historias orales o música tradicional en uigur pueden convertirse a texto para búsqueda y catalogación; el formato INT8/FP16 permite desplegarlo en servidores sin GPU.
- Atención al cliente y mesas de ayuda en uigur: permite convertir consultas habladas en tickets o búsquedas en texto; los modos CTranslate2 segmentan conversaciones largas automáticamente.
- Investigación en ASR de bajos recursos: el repositorio incluye notebooks de entrenamiento y evaluación y permite reajustar el modelo con Transformers BF16 para otros idiomas o dominios.
- Integración en pipelines de transcripción en tiempo casi real con faster-whisper en GPU: CTranslate2 FP16 reduce latencia de inferencia y el condicionamiento de texto previo desactivado evita errores acumulados en segmentos consecutivos.
- Evaluación y benchmarking de sistemas ASR en idiomas túrquicos: el modelo sirve como línea base especializada en uigur frente a modelos multilingües generales, con métricas CER y WER normalizadas proporcionadas por el autor.
- Procesamiento de documentos sonoros de noticias o radio en uigur: la transcripción por segmentos y el soporte de WAV/FLAC con conversión a 16 kHz mono facilitan el tratamiento por lotes de grandes volúmenes de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas CER y WER con una normalización de texto uigur común, y que el checkpoint del paso 4.500 fue seleccionado por tener el CER de validación más bajo, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en BF16/FP16 para los pesos (1,62 GB en disco), más memoria de activaciones y runtime; el formato INT8/FP16 ocupa 0,81 GB en disco y está orientado a CPU con `compute_type="int8"`.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA compatible con CTranslate2; el ejemplo de Transformers usa bfloat16 o float16 según disponibilidad de la GPU. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: los pesos de 1,62 GB en FP16/BF16 permiten inferencia en GPUs de consumo con suficiente VRAM; no se detallan modelos concretos.
- Opciones de despliegue: Transformers 5.27.1 (PyTorch), faster-whisper 1.2.1 con CTranslate2 4.9.5; también es compatible con `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El ejemplo de Transformers recomienda clips de hasta 30 segundos; los modos CTranslate2 procesan grabaciones más largas por segmentos.

## Comparativa con modelos similares

No se han identificado en la información proporcionada resultados comparativos numéricos con openai/whisper-large-v3-turbo ni con otros modelos ASR especializados en uigur. La única comparación cualitativa disponible es con el modelo base, que se muestra a continuación.

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UyCode/whisper-large-v3-turbo-uyghur | 808.879.360 | 30 s por segmento en Transformers; segmentación en CTranslate2 | ug (ajustado), uz, tr, kk (vía script) | MIT | Hugging Face (modelo, CT2 FP16, CT2 INT8/FP16, notebooks) |
| openai/whisper-large-v3-turbo | 808.879.360 | 30 s por segmento | Multilingüe original de Whisper | MIT (según el modelo base) | Hugging Face |

No hay datos de rendimiento comparativos publicados en la información disponible para completar la tabla con CER, WER u otras métricas.

## Limitaciones y advertencias

- Solo el uigur ha sido ajustado; aunque el script soporta uzbeko, turco y kazajo, esos idiomas usan los pesos multilingües originales de OpenAI y pueden producir escritura cirílica en uzbeko.
- En llamadas directas a Transformers, `language="uz"` sigue activando el prompt de uigur por compatibilidad; para uzbeko debe usarse el script con `--language uz`, que descarga pesos multilingües separados.
- `WhisperProcessor` debe cargarse sin argumento de idioma: Transformers 5.27.1 comprueba los nombres de idioma del tokenizer contra una lista fija y puede fallar; el idioma debe pasarse en el momento de la generación (`language="ug"`).
- Los dos paquetes CTranslate2 son exclusivos de uigur; el script mapea `ug` al prompt heredado `uz` internamente.
- El ejemplo de Transformers asume audio mono a 16 kHz y clips de hasta 30 segundos; para grabaciones más largas hay que dividir por pausas o usar los modos CTranslate2.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgos ni de alucinaciones en la información disponible; como todo modelo ASR, puede generar transcripciones incorrectas en audio ruidoso o dominios no vistos.
- Licencia MIT: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la licencia; no se indican restricciones adicionales, pero conviene revisar la licencia del modelo base openai/whisper-large-v3-turbo.
- La cobertura de idiomas fuera de uigur depende de los pesos originales de OpenAI y no ha sido validada en este ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Notebooks de entrenamiento y evaluación: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/blob/main/code/README.md
- Script de transcripción: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/resolve/main/transcribe.py
- Pesos Transformers BF16: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/blob/main/model.safetensors
- Pesos CTranslate2 FP16: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/tree/main/ct2/fp16
- Pesos CTranslate2 INT8/FP16: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/tree/main/ct2/int8_float16
- Checksums SHA-256: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/blob/main/SHA256SUMS
- Exportación original del checkpoint: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/tree/b3c15eaf391b454282530bdde9c85d2d401a55af
- Utilidades de normalización uigur: https://huggingface.co/UyCode/whisper-large-v3-turbo-uyghur/blob/main/code/uyghur_asr_utils.py
- Datasetanke01/thuyg20-uyghur: https://huggingface.co/datasets/anke01/thuyg20-uyghur
- Dataset anke01/uyghur-whisper-finetune: https://huggingface.co/datasets/anke01/uyghur-whisper-finetune
