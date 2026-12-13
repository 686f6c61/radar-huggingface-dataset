# vasanth009/gemma4-e4b-diar-v25-halo-candidate

## Resumen

Gemma 4 E4B Overlapping Diarization + ASR (identificador interno `e4b_halo_v25` · `v25_s15_sc100`) es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` orientado a dos tareas de audio: reconocimiento automatico del habla (ASR) y diarizacion de hablantes con solapamiento. Lo desarrolla el usuario `vasanth009` (equipo `@vasanthsreeram`) en el marco de la White Circle Halo Competition, pista `ft-gemma`, y se publica bajo licencia Gemma.

El modelo parte de una arquitectura Gemma 4 de aproximadamente 7.941 millones de parametros totales, con un repositorio de 15,9 GB en formato safetensors. El ajuste se realizo en dos etapas: un SFT con FSDP2 sobre 4 GPU H200 partiendo de un dataset propio de 138.105 filas sin fugas, seguido de un entrenamiento RLVR de 40 pasos con tecnicas anti-bucle y de deriva cero. El resultado es un candidato de competicion centrado en transcripcion con atribucion de hablante en conversaciones solapadas.

Su relevancia es acotada pero concreta: no es un modelo generalista de produccion, sino un candidato experimental de investigacion para diarizacion en audio real, con metricas publicadas sobre conjuntos propios (Halo-300, RealWorld-Bench-100, Audio Lab-11) y una tasa de alucinacion declarada del 3,0 % en el benchmark real. No hay descargas ni likes en el Hub, lo que indica que es un artefacto de competicion, no un modelo adoptado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), ajuste fino para ASR y diarizacion; detalles internos no disponibles |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E4B-it`, un transformer multimodal de Gemma 4 con unos 7.941 millones de parametros totales. No se detalla en la model card si emplea mezcla de expertos, atencion lineal u otra variante; esa informacion figura como no disponible. El ajuste se orienta a la entrada de audio y a la salida de transcripcion con marcas de hablante, incluyendo casos de habla solapada.

El entrenamiento se articula en dos etapas documentadas. La primera es un SFT con FSDP2 sobre 4 GPU H200 usando el contenedor `public.ecr.aws/whitecircle/halo:hopper-1.3.0` y la bandera `HALO_WRAPPER_FLCE=1`, partiendo del dataset `vasanth009/halo-gemma4-e4b-v24-mega-train` con 138.105 filas declaradas sin fuga de datos. La segunda es un RLVR de 40 pasos con estrategias anti-bucle y de deriva cero sobre `vasanth009/halo-gemma4-e4b-v25-rlvr-bank`, con resultado declarado de `0/790` de deriva en el test Frozen Fortress. No se especifican la composicion exacta del dataset, el numero de tokens de entrenamiento ni los detalles del proceso de RLVR.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio a texto.
- Diarizacion de hablantes, incluyendo escenarios con solapamiento de voces.
- Atribucion de hablante por segmento y conteo estimado de hablantes por clip.
- Salida con mayusculas y puntuacion reales (truecasing y puntuacion), declarada al 100 % en el benchmark RealWorld-Bench-100.
- Rechazo ante silencio (silence refusal), declarado al 100 % en el mismo benchmark.
- Razonamiento matematico basico, con un 78 % de acierto en GSM8K (n=50) segun la model card.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo genera texto con atribucion de hablante y puede separar intervenciones solapadas, lo que resulta util para actas automaticas en entornos de investigación y equipos distribuidos.
- Analisis de llamadas de atencion al cliente: permite transcribir y separar agente y cliente para auditar calidad, detectar incidencias y calcular tiempos de intervencion por hablante.
- Investigacion en diarizacion: sirve como candidato de referencia para comparar tecnicas de SFT y RLVR en tareas de solapamiento, dado que publica metricas DER y WER sobre conjuntos propios.
- Subtitulado y postproduccion de audio: la salida con puntuacion y mayusculas al 100 % facilita la generacion de subtitulos legibles sin postprocesado adicional.
- Monitorizacion de medios y podcasts: transcripcion con identificacion de locutores para indexar contenido, buscar citas por hablante y generar resumenes por participante.
- Evaluacion de pipelines de ASR: el modelo puede actuar como componente de referencia en pruebas comparativas frente a Whisper u otros sistemas, usando las metricas whisper-agnostic WER y cpWER publicadas.
- Filtrado de silencio en grabaciones largas: la tasa de rechazo del 100 % ante silencio evita transcripciones fantasma en archivos con pausas prolongadas.

## Benchmarks y rendimiento

Resultados declarados en la model card del autor:

| Benchmark | Metrica | Valor |
|---|---|---|
| Halo-300 (3 semillas, rp=1.05) | cp_wer_pct | 55,85 |
| Halo-300 | cp_wer_std | 1,15 |
| Halo-300 | word_acc_pct | 44,15 |
| Halo-300 | tcp_wer_pct | 56,23 |
| Halo-300 | der_pct | 46,84 |
| Halo-300 | der_std | 0,39 |
| Halo-300 | count_acc_pct | 39,22 |
| RealWorld-Bench-100 | whisper_agnostic_wer_pct | 45,8 |
| RealWorld-Bench-100 | whisper_cpwer_pct | 51,98 |
| RealWorld-Bench-100 | spk_attr_gap_pct | 6,18 |
| RealWorld-Bench-100 | quiet_far_spk_recall_pct | 35,3 |
| RealWorld-Bench-100 | der_pct | 30,11 |
| RealWorld-Bench-100 | miss_pct | 20,14 |
| RealWorld-Bench-100 | fa_pct | 3,34 |
| RealWorld-Bench-100 | conf_pct | 6,64 |
| RealWorld-Bench-100 | exact_spk_cnt_acc_pct | 72,0 |
| RealWorld-Bench-100 | hallucination_rate_pct | 3,0 |
| RealWorld-Bench-100 | truecase_punct_pct | 100,0 |
| RealWorld-Bench-100 | silence_refusal_pct | 100,0 |
| RealWorld-Bench-100 | long_gt30s_cnt_acc_pct | 60,0 |
| RealWorld-Bench-100 | avg_rtf | 0,0534 |
| RealWorld-Bench-100 | elapsed_sec | 78,3 |
| Audio Lab-11 | cp_wer_pct | 66,93 |
| Audio Lab-11 | der_pct | 45,03 |
| Audio Lab-11 | count_acc_pct | 54,5 |
| GSM8K (n=50) | accuracy_pct | 78,0 |
| GSM8K (n=50) | elapsed_sec | 38,1 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 7.941 millones de parametros, una estimacion orientativa en FP16 ronda los 16 GB de pesos, pero la model card no publica requisitos oficiales.
- GPU recomendadas: el entrenamiento se realizo sobre 4 GPU H200; para inferencia no se especifican modelos recomendados.
- Cabe en GPU de consumo: no confirmado. Por tamano, seria viable en GPUs con 24 GB o mas en precision reducida, pero no hay datos oficiales de cuantizacion ni de soporte.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el benchmark RealWorld-Bench-100 declara un RTF medio de 0,0534 y un tiempo total de 78,3 s para 100 clips; GSM8K (n=50) tardo 38,1 s. No se detalla el hardware usado para estas mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos alternativos en la informacion proporcionada. Como referencia de categoria, el modelo se situa en el espacio de ASR con diarizacion sobre arquitecturas multimodales de aproximadamente 8.000 millones de parametros, pero no hay datos de rendimiento frente a Whisper, Pyannote u otros sistemas que permitan una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E4B diar v25 (este modelo) | 7.941.100.874 | no disponible | gemma | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de competicion: sin descargas ni validacion externa en el Hub, no debe tratarse como un modelo de produccion estable.
- Metricas de error elevadas: DER del 46,84 % en Halo-300 y cpWER del 55,85 %, lo que indica un rendimiento limitado en diarizacion y transcripcion comparado con sistemas especializados.
- Baja recuperacion de hablantes lejanos y silenciosos: `quiet_far_spk_recall_pct` del 35,3 % en RealWorld-Bench-100.
- Alucinacion declarada del 3,0 % en el benchmark real; puede generar texto no presente en el audio en condiciones adversas.
- Conteo de hablantes impreciso: `count_acc_pct` del 39,22 % en Halo-300 y 54,5 % en Audio Lab-11; el conteo exacto de hablantes no es fiable.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribucion.
- Sin informacion sobre cuantizacion, contexto maximo ni soporte de tool calling, lo que limita su integracion en pipelines de agentes.
- Fecha de creacion futura (2026-12-13) en los metadatos del Hub, lo que sugiere un artefacto de competicion con trazabilidad limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vasanth009/gemma4-e4b-diar-v25-halo-candidate
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento SFT: https://huggingface.co/vasanth009/halo-gemma4-e4b-v24-mega-train
- Dataset de RLVR: https://huggingface.co/vasanth009/halo-gemma4-e4b-v25-rlvr-bank
- Contenedor de entrenamiento: public.ecr.aws/whitecircle/halo:hopper-1.3.0 (no es una URL web publica)
