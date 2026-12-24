# turkishai/turkish

## Resumen

Turkish AI (turcos) es un modelo de reconocimiento automático del habla (ASR) monolingüe para turco, desarrollado por el grupo BuzzASR y redistribuido como réplica comunitaria con atribución por la organización turkishai. Se trata de un ajuste fino de openai/whisper-large-v3 con el tokenizador original de Whisper y únicamente entrenamiento de ASR (sin modificaciones arquitectónicas), pensado para transcribir audio en turco con mayor precisión que el Whisper base en modo zero-shot.

El modelo forma parte de la suite BuzzASR, un conjunto de 102 modelos ASR especializados por idioma presentados en el paper arXiv:2609.09554 (Findings de EMNLP 2026). Con unos 1.543 millones de parámetros, el modelo se distribuye en formato safetensors y con licencia MIT, lo que lo hace utilizable en producción con pocas restricciones legales.

Su relevancia actual radica en la reducción de errores frente al Whisper-large-v3 de referencia: según los datos del autor, logra un CER de 2,0 % en FLEURS frente al 2,42 % del modelo base, y un CER combinado de 4,0 % frente al 4,21 %, es decir, una reducción aproximada de 1,1 veces en el conjunto combinado. Es, según la model card, el CER más bajo entre los sistemas abiertos comparados en su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (ventana de audio de Whisper-large-v3: 30 s por segmento) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; los pesos se publican en safetensors) |
| Idiomas soportados | Turco (tr), monolingue |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-large-v3: un transformer encoder-decoder entrenado originalmente por OpenAI para transcripción y traducción multilingüe. El ajuste realizado por BuzzASR es un fine-tuning estándar de ASR que conserva el tokenizador de Whisper y no introduce cambios estructurales ni módulos adicionales. El prompt de idioma y tarea está integrado en la configuración de generación, por lo que no es necesario pasar el argumento `language=` en la inferencia.

Los datos de entrenamiento combinan FLEURS y Common Voice Corpus 25.0 (Mozilla, marzo de 2025, con límite de muestras según el paper), junto con datos solo de texto del corpus Goldfish (Chang et al., 2026). La evaluación se realiza sobre los conjuntos de test de FLEURS y Common Voice. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción automática de voz en turco (ASR monolingüe).
- Generación de texto a partir de audio de 16 kHz mono.
- Inferencia con `num_beams`, `no_repeat_ngram_size` y `repetition_penalty` configurables mediante `generate`.
- Integración nativa con la librería `transformers` (`WhisperForConditionalGeneration` y `WhisperProcessor`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional, modo thinking ni multilingüismo fuera del turco.

## Casos de uso

- Transcripción de reuniones y entrevistas en turco: el modelo procesa audio de 16 kHz con ventanas de 30 segundos por segmento, adecuado para diarización posterior y generación de actas en entornos empresariales turcos.
- Subtitulado y accesibilidad: generación de subtítulos en turco para vídeo y podcast, con un CER de 2,0 % en FLEURS que reduce la necesidad de revisión manual.
- Atención al cliente telefónica: transcripción de llamadas grabadas para análisis de calidad y extracción de intenciones, aprovechando la licencia MIT para integrarlo en pipelines propietarios.
- Investigación sociolingüística: construcción de corpus de habla turca a partir de grabaciones de campo, con la ventaja de un modelo abierto y reproducible frente a APIs cerradas.
- Sistemas de búsqueda por voz: indexación de contenido hablado en turco para motores de búsqueda internos, aprovechando la integración directa con `transformers`.
- Educación y aprendizaje de idiomas: transcripción de ejercicios orales de estudiantes para evaluación automática de pronunciación a nivel de fonema/palabra.
- Archivado de patrimonio oral: digitalización y transcripción de grabaciones históricas o dialectales en turco, con la advertencia de que los dialectos no evaluados pueden degradar el rendimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (CER y WER normalizados, en %):

| Conjunto de test | CER | WER | CER de Whisper-large-v3 (zero-shot) |
|---|---|---|---|
| FLEURS | 2,0 | 7,99 | 2,42 |
| Common Voice 25 | 4,67 | 13,91 | 5,15 |
| Combinado | 4,0 | 12,44 | 4,21 |

La model card afirma que, en el conjunto combinado FLEURS + Common Voice, este modelo obtiene el CER más bajo entre los sistemas abiertos comparados (Whisper-large-v3, Omnilingual 1B/7B, MMS, Qwen3-ASR y Cohere Transcribe). No se proporcionan cifras numéricas detalladas de esos competidores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (1.543 M de parámetros a 2 bytes por parámetro, más activaciones del encoder-decoder); el tamaño del repo es de 3,1 GB.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 o RTX 3090 para inferencia individual en fp16 sin problema.
- Cabe en GPUs de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización a int8 o fp16 parcial, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: `transformers` (referencia), `vLLM` (soporte ASR limitado, verificar), `llama.cpp`/`whisper.cpp` (requiere conversión a GGUF), `Whisper` de OpenAI, `faster-whisper` y `Ollama` (no estándar para Whisper).
- Latencia y throughput: no disponible en la información proporcionada; depende del hardware, del tamaño del audio y de `num_beams`. Con `num_beams=1` la latencia es mínima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | CER FLEURS (tr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| turkishai/turkish (BuzzASR) | 1.543 M | 30 s por segmento | Turco | 2,0 | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | Multilingüe | 2,42 (zero-shot) | MIT | Hugging Face |
| Omnilingual 1B | no disponible | no disponible | Multilingüe | no disponible (comparado cualitativamente) | no disponible | no disponible |
| MMS (Meta) | no disponible | no disponible | Multilingüe | no disponible (comparado cualitativamente) | no disponible | Hugging Face |

La ventaja de este modelo frente a Whisper-large-v3 es la especialización monolingüe en turco, que reduce el CER en FLEURS y Common Voice 25. La contrapartida es que pierde las capacidades multilingües y de traducción del modelo base.

## Limitaciones y advertencias

- Monolingüe: solo transcribe turco; otros idiomas producen salidas incorrectas o degradadas.
- Evaluado solo en FLEURS y Common Voice; dominios especializados (médico, legal, técnico), dialectos y acentos regionales pueden presentar tasas de error superiores.
- Riesgo de alucinación en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible; se recomienda filtrar por duración y confianza.
- No se han documentado sesgos específicos en la información disponible, aunque los datos de Common Voice tienen sesgos demográficos conocidos.
- Licencia MIT permitida para uso comercial, con obligación de conservar la atribución; se debe citar también el trabajo original BuzzASR.
- Es una réplica comunitaria: los pesos no se han modificado respecto a `BuzzASR/turkish`, pero la procedencia debe verificarse contra el commit original (928b47596e31776dab9daf1e606ecf76234b9ecd).
- No dispone de datos publicados sobre latencia, throughput ni comportamiento con cuantizaciones agresivas.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/turkish
- Modelo original: https://huggingface.co/BuzzASR/turkish
- Commit original: https://huggingface.co/BuzzASR/turkish/tree/928b47596e31776dab9daf1e606ecf76234b9ecd
- Paper: https://arxiv.org/abs/2609.09554
- Página del proyecto: https://lemn-lab.github.io/buzz-asr/
- Todos los modelos BuzzASR: https://huggingface.co/BuzzASR
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice: https://commonvoice.mozilla.org/en/datasets
- Licencia MIT: https://opensource.org/license/mit
