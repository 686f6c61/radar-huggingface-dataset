# sil-ai/wav2vec2-bloom-speech-snk

## Resumen

wav2vec2-bloom-speech-snk es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI, la division de inteligencia artificial de SIL International, una organizacion dedicada al estudio y preservacion de lenguas minoritarias. El modelo esta especializado en la transcripcion de soninke (codigo ISO 639-3: snk), una lengua mande hablada en Mali, Senegal, Mauritania, Gambia y Guinea-Bissau. Se trata de un ajuste fino de un modelo wav2vec2 sobre el corpus Bloom Speech, un conjunto de datos multilingue disenado para ampliar la cobertura del ASR a lenguas de bajos recursos.

La relevancia de este modelo radica en su enfoque: frente a los grandes sistemas ASR multilingues entrenados con miles de horas de audio, aqui se prioriza la cobertura de una lengua con escasisimos recursos digitales. El modelo se distribuye con licencia "other" y acceso restringido en Hugging Face, lo que condiciona su uso en produccion. Su tamano de repositorio (2,5 GB) es coherente con un modelo wav2vec2 base o large con pesos en formato PyTorch.

Con solo 2 descargas y 1 "me gusta" en el momento de la consulta, se trata de un modelo de nicho, orientado a investigadores y organizaciones que trabajan en documentacion linguistica y tecnologias del lenguaje para lenguas africanas. No esta pensado como un ASR generalista, sino como una herramienta especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana tipica wav2vec2 de ~10 s por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | soninke (snk) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | PyTorch (safetensors/bin segun repo; no confirmado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un modelo auto-supervisado para representaciones del habla que combina un extractor de caracteristicas convolucional con un encoder Transformer. En la fase de ajuste fino para ASR se anade una cabeza de clasificacion CTC (Connectionist Temporal Classification) que permite alinear secuencias de audio con transcripciones sin necesidad de segmentacion previa.

El entrenamiento se realizo sobre el subconjunto snk del corpus Bloom Speech, un dataset multilingue promovido por SIL AI para lenguas de bajos recursos. El modelo fue generado con la libreria `transformers` y la infraestructura `Trainer` (tag `generated_from_trainer`), con registro en TensorBoard. No se dispone de informacion publica sobre el numero exacto de horas de audio, el numero de tokens de texto ni la composicion detallada del dataset. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo ASR. La innovacion principal no es arquitectonica, sino de cobertura linguistica: aplicar un paradigma estandar a una lengua practicamente ausente de los sistemas comerciales.

## Capacidades

- Reconocimiento automatico del habla (ASR) para soninke, transcribiendo audio a texto en esta lengua.
- Salida compatible con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Modelo mono-idioma: no se declara soporte para otras lenguas.
- No se declaran capacidades de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- No se declaran capacidades de vision, audio generativo ni modo "thinking".
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Entrenado con CTC, lo que permite transcripcion sin alineamientos forzados.

## Casos de uso

- Documentacion linguistica de campo: investigadores que recogen grabaciones de hablantes de soninke pueden transcribir automaticamente entrevistas y corpus orales, reduciendo el trabajo manual de transcripcion, que en lenguas de bajos recursos suele ser el cuello de botella.
- Preservacion del patrimonio oral: archivos y bibliotecas pueden digitalizar y transcribir grabaciones historicas en soninke para crear corpus consultables.
- Subtitulado y transcripcion de medios locales: radios comunitarias y productores de contenido en soninke pueden generar subtitulos o transcripciones de emisiones.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de adaptacion (fine-tuning, data augmentation, modelos multilingues) sobre la misma lengua.
- Educacion y alfabetizacion: herramientas que conviertan audio en texto pueden apoyar materiales didacticos en soninke, aunque el WER de 28,88 % limita su uso sin revision humana.
- Desarrollo de asistentes de voz de nicho: integracion en prototipos de dictado o busqueda por voz para comunidades soninke, siempre con supervision y validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Test WER | Bloom Speech snk | 28,88 % |
| Test CER | Bloom Speech snk | 5,76 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (2,5 GB) y la arquitectura wav2vec2, es plausible ejecutarlo en GPUs consumer con 4-8 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no declaradas; para inferencia en produccion se sugiere una GPU con al menos 8 GB (p. ej., RTX 3060/4070) como punto de partida, sujeto a validacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo, pero sin confirmacion oficial.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`); no se confirma soporte de vLLM, llama.cpp u Ollama (no aplicables a wav2vec2).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idioma | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-snk | no disponible | soninke | 28,88 % | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-base-960h (Meta) | ~95 M | ingles | ~3-5 % (LibriSpeech, referencia) | Apache 2.0 | publico |
| whisper-small (OpenAI) | ~244 M | multilingue (99 idiomas) | variable; no cubre snk de forma fiable | MIT | publico |

No se dispone de comparativas directas publicadas para soninke en la informacion proporcionada; los valores de referencia de otros modelos corresponden a sus propios benchmarks y no son directamente comparables.

## Limitaciones y advertencias

- WER elevado (28,88 %) y CER de 5,76 %: el modelo comete errores sustanciales; requiere revision humana en cualquier flujo de produccion.
- Resultados no verificados (`verified: false`): los benchmarks son declarados por el autor y no han sido auditados de forma independiente.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; la licencia "other" puede imponer restricciones adicionales al uso comercial, no detalladas en la informacion disponible.
- Modelo mono-idioma: no transcribe otras lenguas; no debe usarse como ASR generalista.
- Sesgos: al entrenarse con un corpus limitado, puede presentar sesgos hacia el vocabulario, acentos y variedades dialectales representadas en Bloom Speech snk.
- Riesgo de alucinacion en ASR: con senales de baja calidad o fuera de dominio, la salida CTC puede producir transcripciones incorrectas o fragmentos sin sentido.
- Sin informacion sobre robustez ante ruido, acentos o habla espontanea.
- Sin datos publicos sobre numero de parametros, horas de entrenamiento ni composicion del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-snk
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Documentacion de wav2vec2 en Transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Paper original de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
