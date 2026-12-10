# PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria

## Resumen

El modelo `PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria` es un checkpoint fusionado (merged) de reconocimiento automatico del habla (ASR) para coreano, especializado en habla disartrica. Lo publica el usuario PL-HFT partiendo del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA, sobre el que se aplico un adaptador LoRA entrenado con datos coreanos de disartria (AI-Hub 013) y habla tipica (AI-Hub 109), y cuyo resultado se fusiono de vuelta en los pesos del modelo base. El repositorio distribuye tanto un archivo NeMo (`.nemo`) como un checkpoint de `transformers` (`model.safetensors`), sin necesidad de inyectar PEFT en inferencia.

La arquitectura es una FastConformer cache-aware de 24 capas con decodificador RNNT (transducer), pensada para ASR en streaming con un contexto de atencion `[56, 13]` (13 tokens de lookahead). El modelo tiene unos 638 millones de parametros totales, audio de entrada a 16 kHz mono y segmentos de hasta 29,5 segundos. Su relevancia actual radica en que aborda un nicho poco cubierto: el reconocimiento de habla con disartria en coreano, una tarea en la que los ASR genericos rinden notablemente peor que en habla tipica.

El entrenamiento LoRA fue conservador: una sola epoca con `min_lr = 1.0e-06` tras el warmup, lo que produjo una mejora modesta sobre el baseline zero-shot (CER del 7,11 % al 6,82 % en el test combinado). El propio autor lo reconoce como aviso de convergencia en la model card. Aun asi, el modelo mantiene un rendimiento razonable en habla tipica coreana y mejora en el conjunto disartrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (24 capas) + decodificador RNNT (transducer) |
| Parametros totales | 637.997.088 (aprox. 638 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto de atencion `[56, 13]`; segmentos de audio de hasta 29,5 s |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | coreano (ko, `target_lang="ko-KR"`) |
| Licencia | openmdw-1.1 (heredada de NVIDIA Nemotron) |
| Formato de pesos | safetensors (`float32`, 655 tensores) y archivo NeMo `.nemo` |

## Arquitectura y entrenamiento

El modelo base es una FastConformer cache-aware de 24 capas con decodificador RNNT, disenada para ASR en streaming. El contexto de atencion es `[56, 13]`, es decir, 56 frames de contexto a la izquierda y 13 tokens de lookahead, lo que permite una latencia baja en modo streaming. La entrada es audio de 16 kHz mono y los segmentos deben ser de 29,5 segundos o menos. El checkpoint fusionado se genero combinando el adaptador LoRA (`r=64`, `lora_alpha=128`) sobre 96 proyecciones `self_attn` del encoder (`linear_q`, `linear_k`, `linear_v`, `linear_out`) en las 24 capas, con modulos objetivo configurados como `linear_q`, `linear_k`, `linear_v`, `linear_out`, `linear_fc1`, `linear_fc2`. La fusion se verifico bit a bit (`max_diff = 0.0`) en las 96 proyecciones fusionadas.

El entrenamiento LoRA se realizo durante una sola epoca sobre datos coreanos de disartria (AI-Hub 013) y habla tipica (AI-Hub 109). Segun la model card, el scheduler de NeMo mantuvo la tasa de aprendizaje en `min_lr = 1.0e-06` tras el warmup, lo que produjo actualizaciones conservadoras y una mejora modesta sobre el baseline zero-shot (CER del 7,11 % al 6,82 % en el test combinado). No se documentan datos sobre volumen total de tokens de audio, composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo ASR). No se mencionan innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano, con soporte de streaming gracias a la arquitectura cache-aware y al lookahead configurable.
- Reconocimiento de habla disartrica en coreano, que es el objetivo principal del ajuste.
- Reconocimiento de habla tipica coreana, con rendimiento mantenido tras la fusion.
- Configuracion de idioma objetivo mediante `target_lang="ko-KR"`.
- Control del numero de tokens de lookahead (`set_num_lookahead_tokens(13)`) para equilibrar latencia y precision.
- Inferencia sin necesidad de PEFT: el checkpoint fusionado se carga directamente con `Nemotron3_5AsrForRNNT` de `transformers` (>= 5.20) o con NeMo.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues: limitadas al coreano (unico idioma declarado).

## Casos de uso

- Subtitulado y transcripcion de habla disartrica en coreano: el modelo se emplea para transcribir grabaciones de personas con disartria, un escenario donde los ASR genericos fallan con mas frecuencia; su CER del 7,22 % en el test de disartria (AI-Hub 013) lo hace adecuado para este nicho.
- Accesibilidad y comunicacion asistida: integrado en aplicaciones de dictado o comunicacion aumentativa para usuarios con trastornos del habla, aprovechando el ajuste especifico sobre disartria.
- Transcripcion de habla tipica coreana en produccion: con un CER del 6,57 % en el test de habla tipica (AI-Hub 109), sirve para dictado, notas de voz y transcripcion de reuniones en coreano.
- ASR en streaming de baja latencia: gracias al contexto `[56, 13]` y al lookahead de 13 tokens, se puede desplegar en pipelines de reconocimiento en tiempo real (por ejemplo, subtitulado en directo) con segmentos de hasta 29,5 s.
- Procesamiento por lotes de corpus de audio coreano: el checkpoint de `transformers` permite ejecutar inferencia por lotes sobre grandes colecciones de audio (entrevistas, clases, conferencias) sin necesidad de inyectar PEFT.
- Investigacion en ASR para habla atipica: sirve como punto de partida o baseline para experimentos de ajuste fino en disartria y otras condiciones del habla, dado que el autor publica tanto el adaptador LoRA como el modelo fusionado.
- Integracion en entornos NeMo: el archivo `.nemo` permite usar el modelo dentro del ecosistema NVIDIA NeMo para pipelines de ASR existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset de test | Metrica | Valor | N |
|---|---|---|---|
| Combined Dysarthria + Typical (AI-Hub 013 + 109) | CER (%) | 6,82 | 38.599 |
| Combined Dysarthria + Typical (AI-Hub 013 + 109) | WER (%) | 23,75 | 38.599 |
| Dysarthria (AI-Hub 013) | CER (%) | 7,22 | 15.495 |
| Dysarthria (AI-Hub 013) | WER (%) | 24,25 | 15.495 |
| Typical (AI-Hub 109) | CER (%) | 6,57 | 23.104 |
| Typical (AI-Hub 109) | WER (%) | 23,42 | 23.104 |
| External Korean Lecture (AI-Hub 71627) | CER (%) | 14,08 | 10.000 |
| External Korean Lecture (AI-Hub 71627) | WER (%) | 34,97 | 10.000 |

El autor indica que el baseline zero-shot obtenia un 7,11 % de CER en el test combinado, frente al 6,82 % del modelo fusionado. No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: al publicarse en `float32` con unos 638 M de parametros, el checkpoint ocupa aproximadamente 2,55 GB en disco; en GPU, la inferencia en float32 requiere del orden de 3-4 GB de VRAM incluyendo activaciones y buffers de streaming. En float16 o bfloat16, el peso se reduce a unos 1,3 GB y la VRAM total estimada baja a 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente para inferencia en tiempo real. Para procesamiento por lotes de alto throughput, se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en Apple Silicon via MPS, segun el codigo de ejemplo de la model card.
- Opciones de despliegue: `transformers` >= 5.20 con `Nemotron3_5AsrForRNNT` y `AutoProcessor`; NVIDIA NeMo con el archivo `.nemo`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modo streaming con 13 tokens de lookahead sugiere latencia baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria | 638 M | `[56, 13]`, segmentos <= 29,5 s | ASR coreano + disartria, streaming | openmdw-1.1 | Hugging Face (safetensors + `.nemo`) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 638 M | `[56, 13]`, segmentos <= 29,5 s | ASR multilingue generico, streaming | openmdw-1.1 | Hugging Face |
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA | 638 M + adaptador | `[56, 13]` | ASR coreano + disartria (adaptador PEFT) | openmdw-1.1 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de la misma categoria (por ejemplo, otros ASR coreanos especializados en disartria) para una comparacion cuantitativa.

## Limitaciones y advertencias

- Aviso de convergencia: el entrenamiento LoRA se realizo durante una sola epoca con `min_lr = 1.0e-06` tras el warmup, lo que produjo una mejora modesta (CER del 7,11 % al 6,82 % en el test combinado). El margen de mejora sobre el baseline es limitado.
- Rendimiento degradado en dominio externo: en el test externo de clases magistrales coreanas (AI-Hub 71627) el CER sube al 14,08 % y el WER al 34,97 %, lo que indica peor generalizacion fuera del dominio de entrenamiento.
- WER elevado en todos los conjuntos (23-35 %), aunque el CER es bajo; esto sugiere que el modelo comete errores en palabras concretas pese a acertar la mayoria de caracteres, algo relevante si se evalua por palabra.
- Idioma unico: solo coreano; no soporta otros idiomas.
- Restricciones de audio: requiere 16 kHz mono y segmentos de hasta 29,5 segundos; audios mas largos deben trocearse.
- Licencia openmdw-1.1: conviene revisar los terminos de la licencia de NVIDIA Nemotron antes de un uso comercial, ya que se hereda del modelo base.
- Benchmarks no verificados: los resultados del model-index estan marcados como `verified: false`; proceden del autor y no han sido auditados de forma independiente.
- Riesgo de sesgo: al entrenarse sobre corpus coreanos especificos (AI-Hub 013 y 109), puede presentar sesgos hacia las caracteristicas de esos hablantes y dominios, con posible peor rendimiento en acentos, edades o condiciones no representadas.
- Riesgo de alucinacion en la transcripcion: como todo ASR, puede generar texto plausible en segmentos con ruido o habla muy degradada; no debe usarse sin revision en contextos criticos (medicos, legales).
- No apto para tareas fuera de ASR: no soporta generacion de texto, codigo, vision ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Adaptador LoRA: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA
- Coleccion "Korean Dysarthria Speech Recognition (ASR)": https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria/blob/main/README.ko.md
- Licencia openmdw-1.1 (referencia en el modelo base): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
