# SonoJot/sonojot-ultra-multi-v1

## Resumen

SonoJot Ultra Multilingual v1 (`sonojot-ultra-multi-v1`) es un modelo de reconocimiento automatico del habla (ASR) multilingue derivado por fine-tuning del modelo `Qwen/Qwen3-ASR-1.7B-hf` de Alibaba. Lo desarrolla el usuario independiente SonoJot y su principal aportacion es la compresion del modelo original en BF16 (3,8 GB) a una version cuantizada en 4 bits mediante Gram-GPTQ que ocupa 1,518 GB, manteniendo practicamente intacta la calidad de transcripcion.

El modelo conserva el vocabulario completo de 151.936 tokens del modelo base, lo que evita los problemas tipicos de las cuantizaciones que recortan el vocabulario. Esta calibrado de forma equilibrada en seis idiomas: ingles, espanol, aleman, frances, italiano y portugues, usando 192 clips por idioma (1.152 en total) procedentes exclusivamente de corpus publicos con licencias permisivas (VoxPopuli, MLS, LibriSpeech, AMI, CML-TTS).

Con 1.421.863.936 parametros reales en safetensors y licencia Apache-2.0, es relevante para despliegues de ASR en produccion donde el ahorro de memoria (mas del 60 % frente al BF16) permite ejecutar el modelo en GPUs de consumo o en instancias mas pequenas sin sacrificar precision de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (derivada de Qwen3-ASR) |
| Parametros totales | 1.421.863.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (Gram-GPTQ), vocabulario completo de 151.936 tokens |
| Idiomas soportados | en, es, de, fr, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,518 GB empaquetado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-1.7B, un sistema de reconocimiento del habla basado en transformer que procesa audio y genera transcripciones de texto. Sobre esa base, SonoJot aplica una cuantizacion post-entrenamiento Gram-GPTQ a 4 bits, calibrada con 1.152 clips de audio (192 por idioma) distribuidos equitativamente entre ingles y las cinco lenguas europeas objetivo: espanol, aleman, frances, italiano y portugues.

El dataset de calibracion combina fuentes publicas con licencias permisivas: VoxPopuli (CC0), MLS (CC BY 4.0), LibriSpeech (CC BY 4.0), AMI (CC BY 4.0) y CML-TTS (CC BY 4.0) para portugues. Las transcripciones de referencia del conjunto `train_mini` se generaron con `nvidia/parakeet-tdt-0.6b-v2` y se filtraron por umbral de error frente a la referencia humana. No se usaron datos de FLEURS, conjuntos de test ni datos privados en la calibracion. La innovacion principal es mantener el vocabulario completo durante la cuantizacion, algo que muchas tecnicas de compresion agresiva recortan y que degrada la cobertura lexica.

## Capacidades

- Transcripcion de voz a texto (ASR) en seis idiomas: ingles, espanol, aleman, frances, italiano y portugues.
- Manejo de vocabulario completo de 151.936 tokens, lo que favorece la cobertura de terminos poco frecuentes y nombres propios.
- Reconocimiento sobre audio de conversacion espontanea y de reuniones (evaluado en AMI-SDM).
- Buen comportamiento en audio de dominio publico y parlamento (evaluado en VoxPopuli).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un LLM generativo general).
- Capacidades multilingues: si, con cobertura equilibrada de las seis lenguas indicadas.
- Capacidades especiales (vision, audio generativo, thinking mode): no disponible.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo rinde bien en el corpus AMI (WER del 28,671 % en AMI-SDM-500), lo que lo hace util para diarizacion y actas automaticas en entornos de habla inglesa con audio de sala.
- Subtitulado multilingue de contenido audiovisual: al cubrir seis idiomas con WER entre el 3,1 % y el 7,0 % en FLEURS, se puede integrar en pipelines de generacion de subtitulos para plataformas de video con audiencia europea.
- Atencion al cliente por voz: la transcripcion en tiempo real de llamadas en espanol, frances, italiano, aleman o portugues permite alimentar sistemas de analitica y clasificacion de intenciones sin depender de servicios en la nube.
- Investigacion en linguistica computacional: el modelo sirve como base reproducible (licencia Apache-2.0) para experimentos de ASR multilingue y para comparar el efecto de la cuantizacion 4 bits frente al BF16.
- Despliegue en hardware modesto: con 1,518 GB de pesos, cabe en GPUs de consumo de 8 GB o menos, lo que permite montar un servidor de transcripcion local en una estacion de trabajo o en el borde (edge) sin GPU de datacenter.
- Archivado y busqueda de audio historico: la transcripcion de grabaciones parlamentarias o de dominio publico (VoxPopuli) facilita la indexacion y busqueda textual de archivos de audio.
- Generacion de actas para administracion publica: el soporte de las cinco lenguas europeas principales y la licencia permisiva encajan con requisitos de soberania de datos en organismos publicos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (WER, menor es mejor):

| Benchmark | Stock BF16 (3,8 GB) | sonojot-ultra-multi-v1 (1,518 GB) | Delta |
|---|---:|---:|---:|
| FLEURS EU5 macro | 4,207 % | 4,340 % | +0,133 pp |
| FLEURS EU5 agrupado | 4,092 % | 4,231 % | +0,139 pp |
| FLEURS espanol (`es_419`) | 2,935 % | 3,177 % | +0,242 pp |
| FLEURS aleman (`de_de`) | 4,106 % | 4,106 % | 0,000 pp |
| FLEURS frances (`fr_fr`) | 6,810 % | 6,997 % | +0,187 pp |
| FLEURS italiano (`it_it`) | 3,078 % | 3,133 % | +0,055 pp |
| FLEURS portugues (`pt_br`) | 4,105 % | 4,287 % | +0,182 pp |
| EN Fast-5 (sub200 macro) | 6,816 % | 6,795 % | -0,021 pp |
| EN EDACC-500 | 12,649 % | 12,493 % | -0,156 pp |
| EN AMI-SDM-500 | 29,045 % | 28,671 % | -0,374 pp |

La degradacion media en las lenguas europeas es de apenas 0,13 puntos porcentuales, y en los conjuntos en ingles el modelo cuantizado incluso mejora ligeramente al BF16 en tres de las cuatro metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos en 4 bits, mas el overhead de activaciones y buffers de audio (estimacion orientativa de 2-4 GB en total).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo GPTQ, requiere un runtime compatible con cuantizacion GPTQ (por ejemplo, librerias basadas en transformers con soporte GPTQ, vLLM o TGI con kernels adecuados). llama.cpp y Ollama no soportan GPTQ de forma nativa, por lo que no se recomiendan para estos pesos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sonojot-ultra-multi-v1 | 1,42 B | no disponible | 6 | Apache-2.0 | safetensors GPTQ 4 bits |
| Qwen/Qwen3-ASR-1.7B-hf (base) | 1,7 B | no disponible | no disponible | Apache-2.0 | safetensors BF16 |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | en | CC BY 4.0 | no disponible |

El modelo base Qwen3-ASR-1.7B es la referencia directa: mismo rendimiento con casi el triple de peso. Parakeet-TDT-0.6b-v2 es una alternativa mas ligera pero solo en ingles y con licencia CC BY 4.0, mas restrictiva que Apache-2.0. No se dispone de datos de benchmarks comparativos adicionales entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre seis idiomas; el rendimiento en lenguas no incluidas en la calibracion puede degradarse de forma notable.
- El WER en audio de reunion (AMI-SDM, 28,671 %) es alto, por lo que no es adecuado para transcripcion de conversaciones solapadas o con ruido intenso sin post-procesado.
- Riesgo de alucinacion y de errores en nombres propios, siglas y terminos tecnicos, comun en modelos ASR.
- La cuantizacion 4 bits introduce una degradacion pequena pero medible (hasta +0,24 pp en espanol) frente al BF16.
- Requiere runtime compatible con GPTQ; no funciona directamente en llama.cpp u Ollama.
- Aunque la licencia es Apache-2.0, el autor recomienda verificar la procedencia de los datos de calibracion si se va a usar en entornos con requisitos estrictos de compliance.
- No se han publicado datos de sesgo demografico ni de robustez ante acentos no nativos.
- El modelo no soporta tool calling ni razonamiento multi-paso, por lo que no debe plantearse como sustituto de un LLM generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-multi-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Modelo usado para generar transcripciones de calibracion: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Paper de LoquaciousSet: T. Parcollet et al., "Loquacious Set: 25,000 Hours of Transcribed and Diverse English Speech Recognition Data for Research and Commercial Use", Interspeech 2025.
