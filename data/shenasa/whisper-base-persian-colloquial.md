# shenasa/whisper-base-persian-colloquial

## Resumen

whisper-base-persian-colloquial es un ajuste fino completo de openai/whisper-base orientado al reconocimiento automatico del habla (ASR) en persa coloquial. Lo desarrolla el usuario shenasa (Akhavanpour y Mahdi) como modelo complementario del articulo "Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian", actualmente en preparacion. El modelo parte de la arquitectura Whisper base de OpenAI, un transformer encoder-decoder de 72,6 millones de parametros, y se especializa en un registro del persa poco cubierto por los corpus estandar: el habla leida coloquial y el habla de radio.

La relevancia del modelo esta en su enfoque de datos: combina 130 enunciados leidos coloquiales (con prompts no vistos, repetidos cinco veces) con habla de radio verificada por consenso procedente del corpus Hamtech, publicado como shenasa/persian-radio-verified-asr. El autor ofrece dos revisiones: la rama main, con 15,8 horas de radio, y la rama ours-plus-5h, con 5 horas. Es una publicacion de investigacion, con licencia Apache 2.0 y sin garantias para produccion.

El modelo no cubre vision ni audio generativo: es exclusivamente ASR de audio a texto en persa. Su interes practico esta en evaluar como el ajuste fino con datos verificados y ortografia controlada mejora la transcripcion de un registro oral informal, y en servir de base reproducible para experimentos de adaptacion de modelos multilingues a variedades dialectales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | int8 (via CTranslate2, usado en la evaluacion del autor); otras no documentadas |
| Idiomas soportados | persa (fa) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper base de OpenAI: un transformer encoder-decoder entrenado originalmente para ASR multilingue y traduccion de voz, con 72,6 millones de parametros y procesamiento de audio en ventanas de 30 segundos. El ajuste fino es completo (full fine-tuning) sobre openai/whisper-base, no un adaptador ni un LoRA.

Los datos de entrenamiento combinan 130 enunciados leidos coloquiales del propio autor (split de prompts no vistos, repetidos cinco veces) con habla de radio verificada por consenso del corpus Hamtech. La rama main incorpora 15,8 horas de radio; la rama ours-plus-5h, 5 horas. Las etiquetas de radio son verificadas automaticamente (6,9 % de WER frente a correccion humana en 300 clips), no transcripciones humanas. El articulo asociado aborda tres cuestiones: fuga de prompts, datos de radio verificados y ortografia. La decodificacion recomendada es greedy con `no_repeat_ngram_size=6` y `max_new_tokens=440`, y el audio largo requiere troceado manual.

## Capacidades

- Transcripcion de voz a texto en persa (farsi), con enfasis en registro coloquial y habla de radio.
- Reconocimiento de habla leida y de conversacion espontanea (con rendimiento degradado en esta ultima).
- Salida de texto plano con normalizacion ortografica basica o estandar (el articulo evalua ambas).
- Soporte de la pipeline `automatic-speech-recognition` de transformers.
- Compatible con despliegue via CTranslate2 en int8 (usado por el autor para medir RTF en CPU).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidad multilingue limitada: solo persa; no se documenta transferencia a otros idiomas.

## Casos de uso

- Transcripcion de entrevistas y programas de radio en persa: el modelo se entreno especificamente con habla de radio verificada, por lo que es adecuado para archivos de emisoras con locucion clara y registro informal.
- Subtitulado de contenido oral coloquial: util para videos, podcasts o material docente en persa informal, con la advertencia de revisar la salida por el WER del 32-34 % en lectura y radio.
- Investigacion en ASR de variedades dialectales: sirve como linea base reproducible para estudiar el efecto de datos verificados y normalizacion ortografica en modelos Whisper pequenos.
- Prototipado de asistentes de voz en persa: al ser un modelo de 72,6 M de parametros, cabe en CPU y permite iterar rapidamente en fases de prueba antes de escalar a modelos mayores.
- Transcripcion de notas de voz y grabaciones telefonicas: aunque el WER en habla espontanea es alto (49,5 %), puede usarse para indexacion aproximada o busqueda por palabras clave con revision humana.
- Generacion de corpus pseudo-etiquetados: las transcripciones del modelo pueden servir como preetiquetado para anotacion humana en proyectos de datos en persa.
- Evaluacion comparativa de tecnicas de adaptacion: permite medir el impacto de la cantidad de datos de radio (5 h frente a 15,8 h) en el rendimiento final.

## Benchmarks y rendimiento

WER en % (normalizacion basica / estandar), segun la model card. Test de lectura: 30 enunciados de hablantes y prompts no vistos; test de radio: 300 clips; espontaneo: 40 grabaciones telefonicas (46 min); Common Voice: 200 enunciados de test (solo WER basico).

| Revision | Lectura | Radio | Espontaneo | Common Voice | RTF en CPU (CTranslate2 int8, 2 vCPU) |
|---|---|---|---|---|---|
| main (ours + 15,8 h) | 32,1 / 32,4 | 33,8 / 33,4 | 49,5 / 49,6 | 59,0 | 0,24 |
| ours-plus-5h | 40,5 / 40,0 | 43,6 / 43,2 | no disponible | 67,2 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 72,6 M de parametros; en int8, aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) y en hardware integrado.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), CTranslate2 (int8, usado por el autor), y potencialmente llama.cpp/Ollama no aplican por ser un modelo de audio.
- Latencia y throughput: RTF de 0,24 en CPU con CTranslate2 int8 sobre 2 vCPU (aproximadamente 4 veces mas rapido que tiempo real); en GPU el RTF seria considerablemente menor, aunque no se documenta.
- El audio largo debe trocearse manualmente; Whisper base procesa ventanas de 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shenasa/whisper-base-persian-colloquial | 72,6 M | ventanas de 30 s | persa | apache-2.0 | Hugging Face |
| openai/whisper-base | 72,6 M | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |

La comparativa de rendimiento frente a estos modelos en persa no esta disponible en la informacion proporcionada. El autor senala que, en habla espontanea, el modelo queda por detras de sistemas entrenados con corpus persas mucho mayores.

## Limitaciones y advertencias

- Entrenado con aproximadamente 16 horas de radio y 130 enunciados leidos; en conversacion espontanea rinde por debajo de modelos con corpus persas mayores (WER del 49,5 %).
- El conjunto de test de lectura es pequeno (30 enunciados); los intervalos de confianza estan en el articulo.
- Las etiquetas de radio son verificadas automaticamente (6,9 % de WER frente a correccion humana en 300 clips), no transcripciones humanas, lo que introduce ruido en el entrenamiento.
- Publicacion de investigacion sin garantias para uso en produccion.
- Solo persa; no se documenta soporte para otros idiomas ni capacidades multilingues.
- Riesgo de alucinacion en audio con ruido o fuera de dominio, comun en modelos Whisper pequenos.
- La decodificacion requiere parametros especificos (`no_repeat_ngram_size=6`, `max_new_tokens=440`) y troceado manual para audio largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se han documentado sesgos especificos; al entrenarse con habla de radio y lectura, puede tener sesgo hacia registros formales de locucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/whisper-base-persian-colloquial
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Modelo base: https://huggingface.co/openai/whisper-base
- Articulo asociado: "Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian" (Akhavanpour y Mahdi, en preparacion; sin enlace disponible)
