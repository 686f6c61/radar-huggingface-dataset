# The-freezer/Dark-Frost-35B-RCO-Imatrix-GGUF

## Resumen

Dark-Frost-35B RCO-Imatrix GGUF es un conjunto de cuantizaciones de precisión mixta publicadas por el usuario The-freezer sobre el checkpoint experimental Blackfrost-AI/Dark-Frost-35B, un modelo de arquitectura MoE (mezcla de expertos) construido a partir de Qwen/Qwen4-35B-A3B. El modelo base está afinado para investigación de seguridad autorizada, OSINT y flujos forenses, con un sesgo declarado hacia menor fricción de rechazo en contextos legítimos. Esta ficha describe la versión cuantizada en formato GGUF, pensada para su ejecución en llama.cpp.

El interés de esta publicación reside en el método de cuantización: reproduce el mapa de precisión por tensor de 911 tensores publicado por ISTA-DASLab mediante optimización restringida de Riemann (RCO), y aplica después una cuantización escalar guiada por una matriz de importancia (imatrix) específica del modelo, calculada sobre 515 fragmentos. El resultado son cuatro niveles entre 2,75 y 3,50 bits por peso, con una huella en GPU de entre 11,87 y 15,10 GB, lo que permite ejecutar un modelo de 35B totales y 3B activos en GPUs de consumo de 16 a 24 GB.

La relevancia actual es doble: por un lado, demuestra que las técnicas de asignación no uniforme de bits por sensibilidad pueden llevar modelos MoE grandes a hardware asequible sin colapso en 2 bits; por otro, conserva el contexto nativo de 1M tokens, el proyector de visión multimodal y la cabeza de predicción multi-token (MTP) actualizada el 7 de diciembre de 2026, lo que la convierte en una opción poco habitual para despliegue local de un modelo multimodal de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención densa, expertos compartidos, hyper-connections, proyector de visión y cabeza MTP |
| Parametros totales | 20.480.458.752 según safetensors del repo; la model card declara 35B totales (discrepancia no resuelta) |
| Parametros activos | 3B (según la model card, arquitectura 35B-A3B) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | IQ2_S, y niveles intermedios hasta 3,4983 bpw; mapa RCO de 911 tensores con Q8_0 en atención densa, expertos compartidos y hyper-connections, BF16 en token_embd, Q5_K/Q6_K en output, Q4_K/BF16/F32 en blk.40 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 separado para visión y tabla n-gram en directorio ngram/ |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen4_moe con 35B parámetros totales y 3B activos, atención densa, expertos compartidos y hyper-connections. Incorpora un proyector de visión multimodal (mmproj-Dark-Frost-35B-BF16.gguf) y una cabeza de predicción multi-token (mtp.* / blk.40) que el modelo base ya integra en la actualización de pesos del 7 de diciembre de 2026 (commit e45bb95). La model card lo describe como un checkpoint de investigación «Layer-1 PLE-tuned», hermano de Cyber-Frost-35B, afinado para reducir la fricción de rechazo en investigación de seguridad autorizada, OSINT y análisis forense. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación de esta publicación está en la cuantización. Primero se replica el mapa de precisión por tensor de 911 asignaciones GGML publicado por ISTA-DASLab mediante RCO (arXiv:2605.00649), con cero discrepancias verificadas contra los metadatos de cabecera: las proyecciones de expertos enrutados (ffn_gate_exps, ffn_up_exps, ffn_down_exps) reciben asignaciones de bits no uniformes por capa según sensibilidad, mientras que las partes críticas quedan protegidas en precisión alta. Como ISTA-DASLab no ha liberado su refinador IQuant, cada tensor se cuantiza con llama-quantize guiado por una imatrix específica del modelo de 515 fragmentos (con --nextn --parse-special, cubriendo los 652 tensores cuantizables incluido blk.40). La tabla de embeddings n-gram de 20,5B parámetros se almacena una sola vez en ngram/ y se mapea en memoria desde SSD, sin ocupar VRAM.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) según las etiquetas del repo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión BF16.
- Contexto largo de hasta 1M tokens nativo, útil para análisis de documentos extensos y correlación de evidencias.
- Decodificación especulativa mediante la cabeza MTP (blk.40), ignorada por defecto por llama.cpp salvo que se active.
- Capacidades orientadas a OSINT, investigación de seguridad autorizada y análisis forense digital.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis forense de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes, registros y transcripciones completas en una sola ventana y correlacionar entidades sin fragmentación.
- Investigación OSINT asistida: agregación y resumen de fuentes abiertas heterogéneas, con menor fricción de rechazo en consultas legítimas de investigación, siempre bajo revisión humana.
- Triaje de imágenes en flujos de seguridad: el proyector de visión permite describir y clasificar capturas o documentos escaneados dentro de un pipeline de análisis.
- Despliegue local en estación de trabajo: las cuantizaciones de 11,87 a 15,10 GB caben en GPUs de consumo de 16 a 24 GB, lo que facilita entornos air-gapped para datos sensibles.
- Evaluación de técnicas de cuantización: útil como referencia práctica para estudiar el impacto de RCO e imatrix en perplejidad y calidad de generación sobre arquitecturas MoE.
- Prototipado de asistentes con contexto largo: la ventana de 1M y la decodificación especulativa opcional permiten experimentar con agentes que mantienen estado extenso, con la salvedad de que es un checkpoint experimental.

## Benchmarks y rendimiento

La model card publica mediciones de perplejidad en WikiText-2 (580 fragmentos, n_ctx=512, batch_size=512) y velocidad de decodificación en llama-server con -ngl 99 y -c 16384. La tabla siguiente recoge los datos disponibles; el resto de niveles no aparece completo en la información proporcionada.

| Modelo / fichero | bpw | Pesos en GPU | Tamano de fichero | PPL WikiText-2 | VRAM medida (-c 16384) |
|---|---:|---:|---:|---:|---:|
| BF16 maestro (Dark-Frost-35B) | 16,00 | 69,06 GB | no disponible | 7,7354 ± 0,0550 | no disponible |
| IQ2_S RCO-Imatrix | 2,7505 | 11,87 GB | 13,39 GB | 8,6158 ± 0,0616 (+11,38 %) | 12,55 GiB |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad para estos ficheros.

## Requisitos de hardware

- VRAM estimada: 12,55 GiB medidos para IQ2_S con contexto de 16K; el rango declarado de pesos en GPU va de 11,87 a 15,10 GB según nivel de cuantización.
- GPUs recomendadas: tarjetas de consumo de 16 a 24 GB (por ejemplo, RTX 4080/4090 o equivalentes) y Apple Silicon; también GPUs de 8 a 12 GB si se descargan expertos MoE a CPU.
- Cabe en GPU de consumo: sí, en el rango de 16 a 24 GB con -ngl 99; en 8-12 GB requiere offload de expertos a CPU.
- Despliegue: llama.cpp (llama-server, llama-quantize, llama-perplexity); compatible con endpoints según las etiquetas del repo. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: la model card incluye una columna de velocidad de decodificación, pero los valores no están completos en la información disponible.
- Almacenamiento: el repo ocupa 123,6 GB; conviene reservar espacio para la tabla n-gram mapeada desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B RCO-Imatrix (esta ficha) | 35B totales / 3B activos | 1M | Apache 2.0 | GGUF | Cuantización RCO + imatrix, visión y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | safetensors | Modelo original sin el afinado PLE |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | no disponible | GGUF | Mapa RCO de referencia; sin refinador IQuant público |
| Blackfrost-AI/Dark-Frost-35B (BF16 maestro) | 35B / 3B activos | 1M | Apache 2.0 | safetensors | Checkpoint experimental PLE-tuned, 69,06 GB |

## Limitaciones y advertencias

- Checkpoint 100 % experimental: el propio autor advierte de que el modelo base es un research checkpoint y debe evaluarse con cuidado antes de producción.
- Sesgo de rechazo reducido: el afinado PLE busca menor fricción de rechazo para investigación autorizada; en usos no previstos puede producir respuestas que requieran filtrado y supervisión adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; la perplejidad no mide factualidad.
- Discrepancia de parámetros: el repo safetensors declara 20,48B parámetros frente a los 35B de la model card; conviene verificar el conteo real antes de dimensionar el despliegue.
- Idiomas soportados no documentados: no hay garantía de calidad fuera de los idiomas del modelo base.
- Dependencia de llama.cpp: el formato GGUF y la tabla n-gram requieren el layout específico de dos shards; otros runtimes no están soportados según la información disponible.
- La cabeza MTP solo aporta velocidad si se activa la decodificación especulativa; por defecto se ignora.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y el dominio de seguridad aconsejan revisión legal y de cumplimiento propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/The-freezer/Dark-Frost-35B-RCO-Imatrix-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Issue del refinador IQuant en GSQ: https://github.com/IST-DASLab/GSQ/issues/9
