# sahillatif0/whisper-medium-sindhi

## Resumen

Whisper Medium Sindhi es un modelo de reconocimiento automático del habla (ASR) especializado en sindhi, desarrollado por sahillatif0 mediante ajuste fino de `openai/whisper-medium`. Convierte audio hablado en sindhi a texto en escritura perso-arábiga (سنڌي), preservando caracteres específicos del sindhi como ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ y ڱ. El modelo parte de los 769 millones de parámetros de Whisper Medium y se ha entrenado con LoRA (r=32, alpha=64) fusionado posteriormente en pesos independientes.

El problema que resuelve es la práctica inexistencia de ASR funcional para sindhi en modelos generalistas: el Whisper Medium original obtiene más del 100 % de WER en sindhi y alucina texto en devanagari, jemer o inglés. Este ajuste reduce el WER en FLEURS sd_in al 19,97 % y en voces no vistas de SaUrSiSynth al 17,50 %. Es relevante porque el sindhi es un idioma de bajos recursos con decenas de millones de hablantes en Pakistán e India, y este modelo ofrece una alternativa abierta (CC-BY-4.0) con exportaciones en safetensors FP16 y CTranslate2 (FP16 e INT8) para distintos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.857.920 (~769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper: 30 s) |
| Tipos de cuantizacion | FP16 (safetensors y CTranslate2) e INT8 (CTranslate2) |
| Idiomas soportados | Sindhi (sd) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (PyTorch FP16), CTranslate2 (float16 e int8) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura encoder-decoder de Whisper Medium, con codificador de audio y decodificador de texto, y ha sido ajustado mediante LoRA con rango 32, alpha 64 y módulos objetivo q_proj, v_proj, k_proj, out_proj, fc1 y fc2. Los adaptadores se fusionaron en pesos independientes, por lo que el repositorio principal contiene un checkpoint completo en safetensors FP16 de 1,46 GB.

El entrenamiento utilizó `google/fleurs` (configuración sd_in, 3.443 clips de entrenamiento) y `ai4bharat/Rasa` (4.500 clips de sindhi transliterados a escritura perso-arábiga). La decodificación recomendada incluye language="sd" o "sindhi", without_timestamps=True, no_repeat_ngram_size=6 y repetition_penalty=1.05 para evitar bucles de repetición. El autor indica que no se empleó RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en sindhi con salida en escritura perso-arábiga (سنڌي).
- Preservación de caracteres sindhi específicos (ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ, ڱ) frente a la normalización árabe genérica.
- Decodificación con haz de búsqueda (5-beam) y parámetros de control de repetición.
- Compatibilidad con Hugging Face `transformers` mediante pipeline `automatic-speech-recognition`.
- Exportaciones en CTranslate2 para `faster-whisper` en GPU (float16, int8_float16) y CPU (int8).
- No soporta tool calling, function calling, razonamiento multi-paso ni visión; es un modelo exclusivamente ASR.
- No es multilingüe: solo sindhi, aunque el decodificador puede transcribir fonéticamente otros idiomas en escritura perso-arábiga.

## Casos de uso

- Transcripción de radio y boletines en sindhi: el modelo procesa audio de emisión continua con un CER del 5,42 % en una emisión de radio no vista de 25 s, adecuado para archivo y subtitulado de contenido informativo.
- Subtitulado y documentación de medios en sindhi: integrable en pipelines de `transformers` o `faster-whisper` para generar transcripciones de entrevistas y programas.
- Atención al cliente en sindhi: permite transcribir llamadas o mensajes de voz para su posterior análisis o enrutamiento, con la ventaja de una licencia CC-BY-4.0 que permite uso comercial con atribución.
- Investigación en ASR de bajos recursos: punto de partida para ajustes posteriores o para evaluación comparativa en sindhi, con pesos abiertos en safetensors.
- Despliegue en CPU o dispositivos con poca memoria: la exportación INT8 de 738 MB funciona en ~1,5–2 GB de RAM, apta para servidores sin GPU o entornos edge.
- Accesibilidad y transcripción de contenido educativo en sindhi: conversión de clases o materiales hablados a texto para búsqueda y reutilización.
- Archivado de patrimonio oral: transcripción de grabaciones de campo en sindhi, aunque con la advertencia de que el rendimiento cae con ruido de fondo intenso.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub). Métricas con decodificación de 5 haces y texto normalizado en sindhi perso-arábigo:

| Conjunto de evaluación | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (sd_in test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (sd_in test, sindhi puro sin latino/dígitos) | 737 | No disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validación reservada) | 500 | No disponible | 8,22 % / 2,35 % |
| SaUrSiSynth Test (voces no vistas, zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS 100 clips (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización en CTranslate2 (radio sindhi no vista de 25 s): CER de 5,42 % entre PyTorch FP16 y CTranslate2 INT8; CER de 5,47 % entre CTranslate2 FP16 e INT8, con inferencia en CPU 2× más rápida y la mitad de tamaño de descarga.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,5–2 GB de pesos más overhead de activaciones y decodificación; en la práctica, 3–4 GB de VRAM en GPU son suficientes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPU de consumo.
- Ejecución en CPU: viable con la exportación INT8 de 738 MB, que funciona en ~1,5–2 GB de RAM según el autor.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` con CTranslate2 (float16, int8_float16, int8). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; el autor indica que CTranslate2 INT8 es 2× más rápido en CPU que FP16 con paridad de CER.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER en sindhi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sahillatif0/whisper-medium-sindhi` | ~769 M | 30 s (estándar Whisper) | 19,97 % (FLEURS sd_in) | CC-BY-4.0 | Hugging Face, safetensors y CTranslate2 |
| `openai/whisper-medium` (base) | ~769 M | 30 s | >100 % en FLEURS sd_in | MIT (según el modelo original) | Hugging Face |
| `openai/whisper-large-v3` | ~1.550 M | 30 s | No disponible en la información | MIT (según el modelo original) | Hugging Face |

No se dispone de datos de otros modelos ASR específicos para sindhi en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión cae con ruido de fondo intenso (5 dB SNR: WER del 40,50 %) y con cambio de código rápido inglés-sindhi.
- Los acrónimos latinos incrustados pueden provocar repeticiones si no se aplican las guardas de decodificación; mantener no_repeat_ngram_size=6 y without_timestamps=True.
- Al forzar la decodificación en sindhi, el habla en otros idiomas (hindi, urdu) se transcribe fonéticamente en escritura perso-arábiga.
- Riesgo de alucinación en segmentos de audio no sindhi o de baja calidad, aunque reducido frente al modelo base.
- Licencia CC-BY-4.0: permite uso comercial y no comercial con atribución; es necesario citar al autor y respetar los términos de los datasets de origen (FLEURS y Rasa).
- Los benchmarks son declarados por el autor y no están verificados por el Hub.
- El modelo solo cubre sindhi; no debe esperarse soporte multilingüe.

## Enlaces

- Repositorio principal: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Exportación CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Exportación CTranslate2 INT8: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
