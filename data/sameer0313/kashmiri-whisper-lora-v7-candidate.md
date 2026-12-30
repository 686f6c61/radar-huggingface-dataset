# Sameer0313/kashmiri-whisper-lora-v7-candidate

## Resumen

`Sameer0313/kashmiri-whisper-lora-v7-candidate` es un adaptador LoRA de reconocimiento automático del habla (ASR) para cachemirí (`ks`, escritura perso-árabe), desarrollado por el usuario Sameer0313 y publicado en Hugging Face. Se construye sobre el modelo base `openai/whisper-large-v3-turbo` mediante PEFT y se obtiene por fine-tuning con repetición balanceada conservadora a partir de la iteración previa `kashmiri-whisper-lora-v4-candidate`.

El adaptador resuelve un problema muy concreto: el cachemirí es un idioma de bajos recursos con una cobertura pobre en Whisper; este LoRA ajusta el modelo base con unos pocos miles de clips de fuentes abiertas (Meta Omnilingual `kas_Arab`, GAASH-Lab Bolbosh y OpenSLR-122). Es relevante porque demuestra un flujo de trabajo reproducible de adaptación ligera (0,2 GB de pesos) sobre un ASR multilingüe grande, útil para desarrolladores que necesitan transcripción en idiomas minorizados sin reentrenar un modelo completo.

La propia model card es explícita: el resultado es un sistema de partida para transcripción asistida por humano o con corrección posterior mediante LLM, no un ASR listo para producción. El WER medido ronda el 76 % sobre IndicVoices, lo que sitúa al adaptador en una fase experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptadores LoRA sobre `openai/whisper-large-v3-turbo` |
| Parámetros totales | No disponible (los del adaptador LoRA no se detallan; el repo pesa 0,2 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors/PEFT; la cuantización depende del modelo base) |
| Idiomas soportados | Cachemirí (`ks`, escritura perso-árabe `ks-Arab`); el modelo base es multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de ASR de la familia Whisper en su variante "turbo". El ajuste se realiza con LoRA vía la librería PEFT, de modo que solo se entrenan los parámetros de los adaptadores y no el modelo base completo.

El entrenamiento parte de `Sameer0313/kashmiri-whisper-lora-v4-candidate` como warm start y aplica un recetario "balanced replay" conservador: 1 época, `lr=2e-6`, tamaño de batch efectivo 16, con un 35 % de perturbación acústica ligera y un 35 % de SpecAugment. Las fuentes de datos son Meta Omnilingual `kas_Arab`, GAASH-Lab Bolbosh y OpenSLR-122, con un límite de 1.000 clips aceptados por fuente. No se reporta número total de tokens, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en cachemirí en escritura perso-árabe.
- Transcripción de audio de hasta la ventana estándar de Whisper (no confirmada explícitamente).
- Hereda las capacidades multilingües del modelo base `whisper-large-v3-turbo`, aunque el adaptador está especializado en cachemirí.
- Integración directa con el ecosistema Transformers/PEFT.
- La model card contempla su uso combinado con corrección posterior por LLM (menciona el Space `Sameer0313/cipher-kashmiri-stt` con `Uqab 1.2`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción asistida de audio en cachemirí: generar borradores de texto que un revisor humano corrige, dado que el WER de ~76 % lo hace inadecuado para transcripción sin supervisión.
- Pipeline de STT + LLM de corrección: usar la salida del adaptador como entrada para un modelo de lenguaje que limpie errores, tal como propone la propia model card.
- Investigación en ASR de bajos recursos: servir como punto de partida reproducible para experimentos de fine-tuning LoRA en idiomas minorizados.
- Prototipado de interfaces de transcripción: evaluar la calidad de la adaptación antes de invertir en modelos completos o datos propios.
- Corpus y anotación: apoyar la generación de transcripciones iniciales para etiquetado posterior en proyectos lingüísticos sobre cachemirí.
- Evaluación comparativa de adaptadores: usar `v4` y `v7` como referencias para estudiar el efecto de la repetición balanceada (WER frente a CER).

## Benchmarks y rendimiento

Evaluación controlada sobre `ai4bharat/IndicVoices` (validación cachemirí, 150 clips, `num_beams=5`):

| Checkpoint | WER | CER |
|---|---:|---:|
| `v4` (`kashmiri-whisper-lora-v4-candidate`) | **75,21 %** | 38,12 % |
| `v7` (`kashmiri-whisper-lora-v7-candidate`) | 76,46 % | **37,68 %** |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible. El adaptador `v7` mejora ligeramente el CER respecto a `v4` pero empeora el WER, por lo que la elección entre ambos depende del objetivo (exactitud de caracteres frente a exactitud de palabra).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,2 GB y el modelo base `whisper-large-v3-turbo` requiere memoria adicional (no cuantificada en la ficha).
- GPU recomendadas: no disponible. La model card muestra un ejemplo con `torch.float16` y `device="cuda"`.
- Cabida en GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Transformers + PEFT (ejemplo en la model card); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kashmiri-whisper-lora-v7-candidate` | Adaptador LoRA sobre whisper-large-v3-turbo (no detallado) | No disponible | WER 76,46 % / CER 37,68 % (IndicVoices ks, 150 clips) | Apache-2.0 | Hugging Face (28 descargas) |
| `kashmiri-whisper-lora-v4-candidate` | Adaptador LoRA sobre el mismo base | No disponible | WER 75,21 % / CER 38,12 % | Apache-2.0 | Hugging Face |
| `openai/whisper-large-v3-turbo` (base) | No disponible en esta ficha | No disponible | No disponible para cachemirí | No indicada en esta ficha | Hugging Face |

No se identifican otros adaptadores comparables de cachemirí en la información proporcionada.

## Limitaciones y advertencias

- Calidad baja: WER superior al 75 % sobre IndicVoices; la model card advierte de que la salida es automática y está pensada para revisión humana o corrección con LLM.
- Riesgo alto de errores de transcripción, especialmente de palabras (WER) frente a caracteres (CER).
- Sesgos conocidos: no documentados, pero la limitación de 1.000 clips por fuente condiciona la cobertura de variedades y acentos.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar también las condiciones del modelo base `whisper-large-v3-turbo`.
- Depende estrictamente del modelo base: requiere cargar `openai/whisper-large-v3-turbo` junto con el adaptador PEFT.
- Uso del token de idioma `urdu` en el `WhisperProcessor` del ejemplo, lo que puede introducir sesgo de escritura/idioma en la decodificación.
- Recomendado únicamente en entornos de investigación y prototipado, no en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/kashmiri-whisper-lora-v7-candidate
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Adaptador precedente `v4`: https://huggingface.co/Sameer0313/kashmiri-whisper-lora-v4-candidate
- Space asociado (STT + Uqab 1.2): https://huggingface.co/spaces/Sameer0313/cipher-kashmiri-stt
- Dataset de evaluación: `ai4bharat/IndicVoices`
