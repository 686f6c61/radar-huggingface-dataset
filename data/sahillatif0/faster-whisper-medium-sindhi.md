# sahillatif0/faster-whisper-medium-sindhi

## Resumen

faster-whisper-medium-sindhi es un modelo de reconocimiento automático del habla (ASR) para sindhi en escritura perso-árabe, desarrollado por sahillatif0 a partir de openai/whisper-medium (769 millones de parámetros). El problema que resuelve es la práctica ausencia de cobertura de Whisper para sindhi: el modelo base de OpenAI supera el 100 % de WER en los benchmarks de sindhi y con frecuencia alucina texto en devanagari, jemer o inglés. Este ajuste fino reduce el WER en google/fleurs (sd_in, test) hasta el 19,97 % (CER del 8,60 %).

El repositorio distribuye los pesos en formato CTranslate2 FP16 (1,46 GB) para su uso con la librería faster-whisper, con soporte de inferencia en GPU (float16 / int8_float16) y en CPU (int8). Es relevante ahora porque cubre un idioma de bajos recursos con licencia permisiva (CC-BY-4.0) y un formato listo para producción, sin necesidad de infraestructura GPU para casos de uso moderados. El contexto es de audio: Whisper procesa ventanas de 30 segundos por segmento y el modelo no expone una ventana de contexto textual extensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), exportado a CTranslate2 |
| Parametros totales | 769 millones (base openai/whisper-medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por segmento (arquitectura Whisper); no aplica contexto textual |
| Tipos de cuantizacion | float16 (CTranslate2 FP16) e int8 (repositorio separado faster-whisper-medium-sindhi-int8) |
| Idiomas soportados | Sindhi (sd), salida en escritura perso-árabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (float16); el modelo base en PyTorch safetensors se publica en otro repositorio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-medium, un transformer encoder-decoder de 769 millones de parámetros diseñado para transcripción de voz. El ajuste se realizó con LoRA (r=32, lora_alpha=64) sobre los módulos q_proj, v_proj, k_proj, out_proj, fc1 y fc2, y los adaptadores se fusionaron en pesos independientes. Los datos de entrenamiento fueron google/fleurs (sd_in, 3.443 clips de entrenamiento) y ai4bharat/Rasa (4.500 clips de sindhi transliterados a escritura perso-árabe).

La exportación a CTranslate2 FP16 permite ejecutar el modelo con faster-whisper, con paridad de cuantización verificada: el CER de PyTorch FP16 frente a CTranslate2 INT8 es del 5,42 %, y el de CTranslate2 FP16 frente a CTranslate2 INT8 es del 5,47 %, con una inferencia en CPU aproximadamente dos veces más rápida y la mitad de tamaño de descarga en la variante INT8. La model card recomienda guardrails de decodificación: language="sd", without_timestamps=True, no_repeat_ngram_size=6 y repetition_penalty=1.05.

## Capacidades

- Transcripción de voz a texto en sindhi con salida en escritura perso-árabe (سنڌي), preservando caracteres específicos como ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ y ڱ.
- Reconocimiento automático del habla con detección de idioma forzada a sindhi (language="sd" o "sindhi").
- Decodificación con beam search (evaluado con 5 beams).
- Filtrado VAD (vad_filter=True) para segmentar audio con silencios.
- Inferencia en GPU (float16, int8_float16) y en CPU (int8).
- No dispone de soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento; es un modelo estrictamente ASR.

## Casos de uso

- Transcripción de radio y boletines en sindhi: el modelo se ha evaluado en audio de radio de difusión no visto con un CER del 5,42 % en FP16, lo que lo hace adecuado para digitalizar archivos sonoros de medios pakistaníes.
- Subtitulado y accesibilidad de vídeo en sindhi: con faster-whisper y sin timestamps (without_timestamps=True) se obtiene texto plano por segmento; para subtítulos con marcas temporales habría que desactivar esa opción y validar la estabilidad.
- Atención al cliente y centros de llamadas en sindhi: la transcripción de grabaciones de llamadas permite análisis de calidad y búsqueda de texto; el modelo funciona en CPU con la variante INT8 (738 MB) para despliegues sin GPU.
- Investigación lingüística y corpus de bajos recursos: la salida fiel en perso-árabe con caracteres sindhi específicos facilita la construcción de corpus anotados y estudios fonéticos.
- Integración en pipelines de datos de voz: faster-whisper expone una API Python que permite procesar lotes de audio en servidores con GPU o CPU, con control de repeticiones mediante no_repeat_ngram_size=6.
- Aplicaciones de voz en el borde (edge): la variante INT8 cabe en aproximadamente 1,5–2 GB de RAM, lo que permite transcripción local en dispositivos con recursos limitados.
- Evaluación comparativa de ASR multilingüe: sirve como referencia para medir la brecha de Whisper en idiomas de bajos recursos frente a modelos ajustados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) con decodificación de 5 beams y texto normalizado en perso-árabe:

| Conjunto de evaluacion | Clips | Base openai/whisper-medium (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| google/fleurs (sd_in, test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| google/fleurs (sd_in, test, solo sindhi puro) | 737 | no disponible | 16,17 % / 5,56 % |
| ai4bharat/Rasa (validación retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| SaUrSiSynth (voces no vistas, zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| FLEURS 100 clips, barrido de ruido (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización en 25 s de radio sindhi no vista: CER del 5,42 % entre PyTorch FP16 y CTranslate2 INT8, y del 5,47 % entre CTranslate2 FP16 e INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5–2 GB en FP16 en GPU (pesos de 1,46 GB más overhead); la variante INT8 reduce la huella a unos 0,74 GB de pesos.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2–4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo no requiere GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: faster-whisper (CTranslate2) en GPU o CPU; la variante INT8 para CPU con aproximadamente 1,5–2 GB de RAM; el repositorio base en safetensors para transformers y ajuste fino adicional.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la variante INT8 es aproximadamente dos veces más rápida en CPU que la FP16, a mitad de tamaño de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento en sindhi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-medium-sindhi (este modelo) | 769 M | Ventanas de 30 s | 19,97 % WER / 8,60 % CER en FLEURS sd_in | CC-BY-4.0 | Hugging Face (CTranslate2 FP16 e INT8) |
| openai/whisper-medium | 769 M | Ventanas de 30 s | >100 % WER en FLEURS sd_in; alucina devanagari, jemer o inglés | MIT (según el modelo original de OpenAI) | Hugging Face / OpenAI |
| whisper-medium-sindhi (PyTorch safetensors) | 769 M | Ventanas de 30 s | Mismo ajuste, en formato PyTorch FP16 | CC-BY-4.0 | Hugging Face |

No se dispone de datos de otros modelos ASR específicos para sindhi en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión se degrada con ruido de fondo intenso (5 dB SNR, WER del 40,50 %) y con cambio de código rápido entre inglés y sindhi.
- Los acrónimos en latín incrustados pueden provocar repeticiones si no se aplican los guardrails de decodificación; se recomienda mantener no_repeat_ngram_size=6 y without_timestamps=True.
- Al forzar la decodificación en sindhi, el habla en otros idiomas (hindi, urdu) se transcribe fonéticamente en perso-árabe.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio o audio de baja calidad; el filtrado VAD mitiga parte del problema.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- Licencia CC-BY-4.0: permite uso comercial y no comercial con atribución; es necesario citar al autor y respetar los términos de atribución.
- El modelo solo cubre sindhi; no es multilingüe ni admite otras tareas distintas de ASR.

## Enlaces

- Repositorio principal (CTranslate2 FP16): https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Variante INT8 para CPU: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo base en PyTorch safetensors: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-medium
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
