# SonoJot/sonojot-ultra-multi-v1

## Resumen

SonoJot Ultra Multilingual v1 (`sonojot-ultra-multi-v1`) es un modelo de reconocimiento automatico del habla (ASR) multilingue derivado de `Qwen/Qwen3-ASR-1.7B-hf` mediante cuantizacion GPTQ de 4 bits con vocabulario completo. Lo desarrolla SonoJot y se distribuye bajo licencia Apache-2.0. Resuelve el problema de desplegar un ASR multilingue de calidad cercana al modelo original en un espacio de almacenamiento y memoria mucho menor: pasa de 3,8 GB en BF16 a 1,518 GB empaquetados en safetensors.

El modelo conserva el vocabulario completo de 151.936 tokens del modelo base y fue calibrado de forma equilibrada entre ingles y cinco lenguas europeas (espanol, aleman, frances, italiano y portugues) usando 1.152 clips publicos estrictamente permisivos. La cuantizacion introduce una degradacion minima en la tasa de error de palabras (WER): +0,133 puntos porcentuales en la macro de FLEURS EU5 y ligeras mejoras en algunos conjuntos en ingles.

Es relevante ahora porque demuestra que la cuantizacion de 4 bits con GPTQ aplicada a un ASR de 1.700 millones de parametros mantiene un rendimiento practicamente identico al original, lo que abarata el despliegue en produccion y en hardware de consumo sin renunciar a la cobertura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivada de Qwen3-ASR) |
| Parametros totales | 1.421.863.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (Gram-GPTQ), vocabulario completo; pesos empaquetados de 1,518 GB |
| Idiomas soportados | en, es, de, fr, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ 4 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del ASR Qwen3-ASR-1.7B, un transformer de aproximadamente 1.700 millones de parametros orientado a reconocimiento automatico del habla. Sobre los pesos originales en BF16 se aplica una cuantizacion GPTQ de 4 bits con vocabulario completo (151.936 tokens), lo que reduce el tamano empaquetado de 3,8 GB a 1,518 GB.

El proceso de calibracion emplea 192 clips por idioma en seis idiomas (1.152 clips en total), todos ellos de conjuntos publicos estrictamente permisivos: LibriSpeech, AMI y Loquacious (CC-BY-4.0) y VoxPopuli (CC0) para ingles; VoxPopuli (CC0) y MLS (CC-BY-4.0) para espanol, aleman, frances e italiano; y CML-TTS (CC-BY-4.0) y MLS (CC-BY-4.0) para portugues. La model card declara explicitamente cero uso de FLEURS, cero conjuntos de test y cero datos privados en la calibracion, lo que evita contaminacion de las evaluaciones reportadas. No se detalla el numero de tokens de entrenamiento original del modelo base ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en seis idiomas: ingles, espanol, aleman, frances, italiano y portugues.
- Transcripcion con vocabulario completo (151.936 tokens), sin recorte del vocabulario del modelo base.
- Rendimiento cercano al modelo original en BF16 con menos de la mitad del almacenamiento.
- Calibracion equilibrada entre idiomas, lo que evita sesgos fuertes hacia el ingles en la cuantizacion.
- Capacidad de ejecutarse en entornos con restricciones de memoria gracias a su formato de 4 bits.
- Soporte de tool calling, agentes, vision, audio de entrada distinto de voz o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones multilingues: el modelo puede transcribir audio en espanol, aleman o frances con una WER cercana al 3-7 % en FLEURS, adecuada para actas automaticas y busqueda sobre grabaciones.
- Subtitulado de contenido audiovisual: al cubrir seis idiomas europeos con un unico modelo de 1,5 GB, se puede desplegar en un solo servidor para generar subtitulos en varios idiomas sin multiplicar la infraestructura.
- Atencion al cliente por voz: la transcripcion en tiempo casi real de llamadas en ingles y lenguas europeas permite alimentar sistemas de analitica y enrutamiento con un coste de memoria reducido.
- Despliegue en hardware de consumo: con 1,518 GB de pesos, el modelo cabe en GPU de consumo con 4-8 GB de VRAM, lo que habilita prototipos de ASR en estaciones de trabajo locales.
- Investigacion en ASR multilingue: su licencia Apache-2.0 y su calibracion documentada permiten reproducir experimentos de cuantizacion y comparar contra el modelo base.
- Procesamiento por lotes de archivos de audio: la reduccion de memoria permite aumentar el tamano de lote en GPUs como la RTX 4090 o la A100, mejorando el throughput en pipelines de transcripcion masiva.
- Sistemas de accesibilidad: transcripcion de voz a texto en varios idiomas para aplicaciones de subtitulado en vivo o dictado, con un modelo ligero que se puede integrar en servicios de borde.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER, menor es mejor):

| Benchmark | BF16 original (3,8 GB) | sonojot-ultra-multi-v1 (1,518 GB) | Delta |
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

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para los pesos en 4 bits, mas memoria para activaciones y buffers de audio; un margen practico de 3-4 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Para mayor throughput, A100 y H100 permiten lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo GPTQ de 4 bits en safetensors, es compatible con frameworks de inferencia que soporten GPTQ (por ejemplo, variantes de vLLM o TGI con soporte GPTQ) y con el ecosistema de transformers; la compatibilidad con llama.cpp u Ollama no esta confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS EU5 macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sonojot-ultra-multi-v1 | 1,42 B (4 bits) | no disponible | 4,340 % | Apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B (base, BF16) | ~1,7 B | no disponible | 4,207 % | Apache-2.0 | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |
| Whisper small | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

La comparativa con Whisper u otros ASR se limita a la disponibilidad y licencia, ya que no se han proporcionado resultados de benchmarks de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion pequena pero medible: +0,133 pp en la macro de FLEURS EU5 y hasta +0,242 pp en espanol; en produccion con dominios alejados de la calibracion el impacto podria ser mayor.
- La calibracion se realizo con solo 192 clips por idioma, lo que puede no representar toda la variabilidad acustica (acentos, ruido, canales telefonicos).
- No hay datos publicados sobre sesgos demograficos, de acento o de genero.
- Riesgo de alucinacion en audio con ruido o silencios: los modelos ASR pueden generar texto no presente en la senal.
- Cobertura limitada a seis idiomas; otros idiomas no estan soportados ni evaluados.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion correspondiente y verificar las licencias de los datos de calibracion si se redistribuye.
- No se dispone de informacion sobre longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues en tiempo real.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-multi-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
