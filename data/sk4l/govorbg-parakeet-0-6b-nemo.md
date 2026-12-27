# sk4l/GovorBG-Parakeet-0.6B-NeMo

## Resumen
GovorBG-Parakeet-0.6B-NeMo es un modelo de reconocimiento automatico del habla (ASR) en espanol para búlgaro, publicado por el usuario sk4l en Hugging Face y empaquetado en formato nativo de NVIDIA NeMo. Se trata de un fine-tuning de `nvidia/parakeet-tdt-0.6b-v3`, una arquitectura FastConformer-TDT de 0,6 mil millones de parametros y licencia CC-BY-4.0, especializada en búlgaro hablado moderno con alternancia de codigo búlgaro-ingles (code-switching).

El problema que aborda es concreto: la mayoria de los modelos ASR abiertos en búlgaro se entrenan sobre habla limpia o de locutor, y fallan ante el habla coloquial real (contracciones, particulas discursivas) y, sobre todo, ante terminos tecnicos en ingles incrustados en frases en búlgaro, que el modelo base transcribe transliterados de forma defectuosa al cirilico. El autor declara una reduccion del 42,5 % de errores en su benchmark propio `gold_v0_5` frente al modelo base.

Es relevante ahora porque la licencia CC-BY-4.0 permite uso comercial, el tamano de 0,6 B hace viable la inferencia en GPU de consumo y existe un repositorio hermano en formato MLX (1,2 GB) para Mac con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer de prediccion temporal, encoder Conformer) |
| Parametros totales | ~0,6 mil millones (600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio en tramos según NeMo) |
| Tipos de cuantizacion | no disponible de forma explicita; se menciona exportacion a `bf16` en MLX y soporte de exportacion a ONNX y TensorRT desde el archivo `.nemo` |
| Idiomas soportados | búlgaro (bg) e ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo nativo (`.nemo`, 2,5 GB); existe variante MLX (1,2 GB) |

## Arquitectura y entrenamiento
El modelo parte de `nvidia/parakeet-tdt-0.6b-v3`, un FastConformer-TDT de aproximadamente 600 millones de parametros con vocabulario SentencePiece de 8.192 tokens. La arquitectura FastConformer combina capas Conformer con submuestreo tipo FastEncDec para reducir la longitud de la secuencia de audio, y el decodificador TDT (Token-and-Duration Transducer) predice de forma conjunta tokens y duraciones, lo que acelera la decodificacion frente a un transducer RNN-T clasico.

El fine-tuning se orienta a búlgaro hablado moderno con mezcla de ingles: terminos tecnicos, nombres de producto y sufijos gramaticales búlgaros aplicados a raices inglesas (por ejemplo, `deploy-на`, `developer-ски`, `data center-а`). El autor menciona pesos resultantes de un proceso de "Top-3 Model Soup", es decir, promediado de tres checkpoints finetuneados. No se detallan en la informacion disponible el volumen de tokens de audio, la composicion exacta del dataset, el uso de RLHF/DPO (no aplica en la categoria ASR) ni la receta de hiperparametros. El dataset de referencia declarado en la model card es `google/fleurs`. En la model card se cita ademas un modelo "teacher" de 90B en un ensemble multi-etapa de GPU, frente al cual este estudiante de 0,6B se compara favorablemente en el benchmark `gold_v0_5`.

## Capacidades
- Transcripcion de voz a texto (ASR) para búlgaro, con manejo del habla coloquial: contracciones (`ше`, `кво`, `тва`) y particulas discursivas (`нали`, `ами`, `такова`).
- Deteccion y transcripcion correcta de terminos tecnicos en ingles insertados en frases búlgaras, evitando la transliteracion defectuosa al cirilico.
- Tratamiento de sufijos morfologicos búlgaros unidos a raices inglesas (`data center-а`, `developer-ски`, `meeting-а`, `feature-ите`).
- Modo de decodificacion greedy y decodificacion con busqueda por haz (`tsbeam4`), esta ultima combinada con "IT Hotwords" para sesgar el vocabulario hacia terminos tecnicos.
- Salida con marcas de tiempo a nivel de token o segmento (capacidad heredada de NeMo/Parakeet; no se detallan opciones en la informacion disponible).
- Transcripcion por lotes en GPU mediante NeMo.
- Exportacion a ONNX y TensorRT desde el archivo `.nemo`.
- Variante optimizada para Apple Silicon mediante MLX, con rendimiento declarado de 51x a 77x tiempo real.
- No soporta: generacion de texto generativa, razonamiento multi-paso, tool calling, agentes, vision ni audio multitarea. Es un modelo exclusivamente ASR.

## Casos de uso
- Transcripcion de podcasts tecnicos en búlgaro con ingles intercalado: el modelo esta afinado especificamente para este dominio y reduce la transliteracion defectuosa de terminos como `Claude`, `real time` o `data center`, algo critico en contenido tecnico donde los nombres de producto son relevantes.
- Actas y notas de reuniones de ingenieria: en equipos búlgaros que trabajan en ingles, las reuniones mezclan ambos idiomas; la ventana de contexto del modelo (gestionada por NeMo en tramos) permite procesar grabaciones largas y mantener los terminos tecnicos en su forma original.
- Subtitulado de charlas y meetups en directo: el modelo tiene latencia baja al usar TDT y es viable en GPU de consumo; la variante MLX permite incluso subtitulado local en Mac.
- Analisis de contenido para accesibilidad: transcripcion de videos corporativos o educativos en búlgaro con terminologia en ingles para generar subtitulos y busquedas indexables.
- Pipeline de datos para entrenamiento de modelos búlgaros: generacion de transcripciones de alta calidad en habla real (no de locutor) para construir corpus de ASR o TTS; se complementa con el modelo TTS hermano `sk4l/GovorBG-TTS-ZONOS3-Mini`.
- Sistemas de dictado en entornos tecnicos: desarrolladores búlgaros que dictan mezclando terminos en ingles obtienen transcripciones coherentes en lugar de palabras inventadas en cirilico.
- Investigacion linguistica sobre code-switching: el modelo facilita la extraccion de corpus anotados de alternancia de codigo con F1 en tokens latinos superior al 74 %.
- Atencion al cliente con grabaciones mixtas: analitica de calidad sobre llamadas en las que se mezclan ambos idiomas, usando esta variante en lugar del modelo base.

## Benchmarks y rendimiento

El autor publica dos evaluaciones, ambas sobre datos no vistos en entrenamiento: `gold_v0_5` (84 clips verificados manualmente, 21,8 minutos de podcasts y meetups tecnicos) y `google/fleurs` `bg_bg/test` (658 clips, 111,4 minutos de búlgaro estandar).

| Benchmark y metrica | Stock `parakeet-tdt-0.6b-v3` | GovorBG (greedy) | GovorBG (`tsbeam4` + IT Hotwords) | Mejora frente a stock |
|---|---|---|---|---|
| `gold_v0_5` WER limpio | 17,47 % | 10,36 % | 10,04 % | −7,43 pts (42,5 % menos errores) |
| `gold_v0_5` CER limpio | 8,50 % | 4,93 % | 4,72 % | −3,78 pts (44,5 % menos errores de caracter) |
| `gold_v0_5` F1 de tokens latinos | 43,48 % | 74,81 % | 77,27 % | +33,79 pts |
| Tasa de terminos ingleses cirilizados (menor es mejor) | 25,95 % | 3,05 % | 2,29 % | −91 % de palabras inglesas dañadas |
| Recuperacion de muletillas discursivas (`нали`, `ами`) | 28,12 % | 46,88 % | 50,00 % | +21,88 pts |
| Falsos tokens latinos en búlgaro puro | 0 | 0 | 0 | Sin regresiones |
| `FLEURS bg_bg/test` WER estricto | 13,73 % | 10,77 % | 10,66 % | −3,07 pts (22,4 % menos errores) |
| `FLEURS bg_bg/test` CER estricto | 3,94 % | 3,05 % | 3,00 % | −23,9 % menos errores de caracter |

El autor señala ademas que este modelo de 0,6B supera en mas de 2,2 puntos de WER a un ensemble teacher multi-etapa de 90B en `gold_v0_5` (12,28 % de WER limpio). No se proporcionan resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K, etc.), que no son aplicables a un modelo ASR.

## Requisitos de hardware
- VRAM orientativa para inferencia: al ser un modelo de ~0,6B, en `bf16`/`fp16` ronda los 1,2-1,5 GB de pesos mas los estados intermedios; con precision completa (fp32) aproximadamente 2,5-3 GB. Los valores exactos de VRAM pico para audio largo no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA 11.8/12.x. Se menciona el soporte de exportacion a ONNX y TensorRT, lo que permite optimizar sobre A100, H100, L4, T4 y GPUs consumer.
- Cabe en GPU de consumo: si, dado el tamano de 0,6B es compatible con RTX 3060, RTX 4060, RTX 4090 y similares con margen amplio para procesar audio por lotes.
- Apple Silicon: la variante `sk4l/GovorBG-Parakeet-0.6B-MLX` ocupa 1,2 GB y se ejecuta a 51x-77x tiempo real en Macs M1-M5, incluyendo inferencia local sin GPU dedicada.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`) sobre Linux/CUDA; exportacion a ONNX Runtime y TensorRT; variante MLX para macOS; no se indica soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma desagregada, salvo el dato de 51x-77x tiempo real en MLX y la indicacion de que NeMo soporta transcripcion por lotes en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GovorBG-Parakeet-0.6B-NeMo | ~0,6B | bg, en | CC-BY-4.0 | NeMo `.nemo` (2,5 GB) y MLX (1,2 GB) | Fine-tuning orientado a code-switching y habla coloquial; 42,5 % menos errores que la base en `gold_v0_5` |
| `nvidia/parakeet-tdt-0.6b-v3` (base) | ~0,6B | multilingue (incluye bg) | CC-BY-4.0 | NeMo | Modelo base del que deriva; sufre transliteracion de terminos ingleses en búlgaro (tasa de cirilizacion del 25,95 %) |
| Ensemble teacher de 90B (citado por el autor) | ~90B | no detallado | no disponible | no disponible | WER limpio de 12,28 % en `gold_v0_5`, superado por este modelo de 0,6B en 2,2 pts |
| ASR búlgaros abiertos predominantes | no disponible | bg | no disponible | no disponible | El autor senala que la mayoria estan entrenados sobre habla limpia o de locutor y fallan en code-switching |

No se dispone de datos de comparativas con Whisper, Canary ni otros modelos ASR búlgaros en la informacion proporcionada.

## Limitaciones y advertencias
- Dominio y pares de idiomas limitados: el modelo esta afinado para búlgaro e ingles. El comportamiento con otros idiomas, o con búlgaro puro sin ingles, no esta documentado al detalle mas alla de `FLEURS bg_bg/test`.
- Sesgos: al provenir de `nvidia/parakeet-tdt-0.6b-v3` y de los datos de fine-tuning con podcasts tecnicos, puede estar sesgado hacia terminologia tecnologica y estilo de podcast/meetup.
- Alucinacion: en modelos ASR se manifiesta como inserciones o sustituciones; la model card declara 0 falsos tokens latinos en pruebas de búlgaro puro, pero no se reportan tasas de insercion generales para habla ruidosa.
- Formato de entrada: requiere audio a 16 kHz mono (WAV/FLAC). Otros formatos deben preprocesarse.
- Ecosistema de despliegue restringido: no consta soporte de vLLM, llama.cpp, Ollama ni TGI; la via oficial es NeMo en Linux/CUDA o MLX en Apple Silicon.
- Repositorio con pocas interacciones (19 descargas, 0 likes en el momento de la ficha) y recien creado (21 de diciembre de 2026): el mantenimiento a largo plazo no esta garantizado.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribucion al modelo y a la obra derivada; es importante incluir aviso de licencia al redistribuir pesos o derivados.
- Reproducibilidad de benchmarks: las cifras de `gold_v0_5` provienen del benchmark del propio autor sobre 84 clips; no existe una evaluacion independiente publicada, por lo que los resultados deben interpretarse con esa cautela.
- No es un modelo generativo: no sirve para tareas de razonamiento, agentes, chat, vision ni tool calling.

## Enlaces
- Repositorio principal: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-NeMo
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante MLX para Apple Silicon: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-MLX
- Modelo TTS complementario: https://huggingface.co/sk4l/GovorBG-TTS-ZONOS3-Mini
- Coleccion "GovorBG Voice Stack": https://huggingface.co/collections/sk4l/govorbg-open-source-bulgarian-voice-stack-stt-tts-6b304092036a54bfc0f29b6a
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
