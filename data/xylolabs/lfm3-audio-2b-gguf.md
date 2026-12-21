# Xylolabs/LFM3-Audio-2B-GGUF

## Resumen

LFM3-Audio-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal any-to-any LiquidAI/LFM3-Audio-2B, publicada por el usuario Xylolabs. El modelo base, desarrollado por Liquid AI, procesa y genera contenido en modalidades de audio y texto, con un total de 1.728.801.600 parametros (aproximadamente 1,7B). Esta version GGUF emplea cuantizacion con imatrix (importance matrix) para preservar la fidelidad numerica respecto al modelo original en BF16, ofreciendo ficheros desde 0,97 GB (Q3_K_M) hasta 1,85 GB (Q8_0), lo que permite ejecutarlo en hardware de consumo.

La relevancia de esta publicacion radica en que habilita la inferencia local de un modelo de audio y texto de ~1,7B parametros mediante llama.cpp, con un proyector de audio separado (mmproj, 0,30 GB en Q8_0) y metricas de divergencia KL documentadas frente a BF16. Esto facilita casos de uso como transcripcion, comprension de audio y conversacion multimodal sin depender de APIs externas. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base any-to-any de Liquid AI; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | GGUF (con proyector de audio mmproj en GGUF Q8_0) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Audio-2B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Se sabe que el pipeline es any-to-any, lo que implica soporte de entrada y salida multimodal (audio y texto), y que existe un proyector de audio independiente (`mmproj-LFM3-Audio-2B-Q8_0.gguf`, 0,30 GB) que se carga junto al modelo principal en llama.cpp.

La contribucion tecnica destacable de esta publicacion es la cuantizacion con imatrix por parte de Xylolabs, con mediciones de divergencia KL frente a BF16 en WikiText-2, chat y texto held-out, ademas de un porcentaje de acuerdo Top-1. La evaluacion se realizo con llama.cpp build b13270 y `-ngl 99` (todas las capas en GPU). No se dispone de mas informacion sobre innovaciones del modelo base (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Procesamiento any-to-any: entrada de audio y texto, con generacion de texto (transcripcion, comprension de audio, conversacion multimodal).
- Transcripcion de audio: el ejemplo de la model card muestra transcripcion directa de un fichero WAV mediante `llama-mtmd-cli`.
- Conversacion multimodal: etiqueta `conversational` en los metadatos del Hub.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no disponibles).
- Capacidades especiales (modo thinking, vision, audio): audio confirmado; vision y modo thinking no disponibles.

## Casos de uso

- Transcripcion de audio local: usar `llama-mtmd-cli` con el fichero Q4_K_M (1,19 GB) y el proyector mmproj Q8_0 para transcribir grabaciones WAV sin conexion, adecuado por el bajo peso en disco y la fidelidad documentada (KL medio 0,02327).
- Comprension y resumen de audio en aplicaciones de consumo: con Q4_K_M o Q5_K_S (1,28 GB) el modelo cabe en GPU de consumo, permitiendo resumir reuniones o notas de voz en local.
- Asistentes conversacionales con entrada de voz: la combinacion de pipeline any-to-any y etiqueta `conversational` permite construir dialogos multi-turno donde el usuario habla y el modelo responde en texto.
- Despliegue en entornos con memoria limitada: las variantes IQ4_XS (1,07 GB) y Q3_K_M (0,97 GB) estan pensadas explicitamente para configuraciones con poca memoria, manteniendo Top-1 de 90,88% y 86,16% respectivamente.
- Integracion en pipelines de inferencia con llama.cpp: al ser GGUF compatible con llama.cpp, puede integrarse en servidores locales o contenedores sin GPU de gama alta.
- Evaluacion y prototipado de modelos de audio de ~1,7B: la tabla de divergencia KL por cuantizacion permite elegir el compromiso tamano/precision adecuado antes de pasar a produccion.
- Clasificacion o etiquetado de contenido de audio: el modelo puede recibir audio y emitir texto descriptivo, util para catalogar archivos de audio en un pipeline automatizado.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL frente a BF16 y acuerdo Top-1), no benchmarks de tareas estandar como MMLU o HumanEval. Se reproducen los datos disponibles:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | LFM3-Audio-2B-Q8_0.gguf | 1,85 GB | 0,00163 | 0,00153 | 0,00168 | 0,00161 | 97,91% | 5/7 |
| Q6_K | LFM3-Audio-2B-Q6_K.gguf | 1,43 GB | 0,00604 | 0,00460 | 0,00781 | 0,00615 | 96,15% | 5/7 |
| Q5_K_S | LFM3-Audio-2B-Q5_K_S.gguf | 1,28 GB | 0,00992 | 0,00956 | 0,01168 | 0,01039 | 95,22% | 4/7 |
| Q4_K_M | LFM3-Audio-2B-Q4_K_M.gguf | 1,19 GB | 0,02215 | 0,02151 | 0,02614 | 0,02327 | 92,66% | 4/7 |
| Q4_K_S | LFM3-Audio-2B-Q4_K_S.gguf | 1,12 GB | 0,02721 | 0,02518 | 0,03097 | 0,02779 | 92,07% | 4/7 |
| IQ4_XS | LFM3-Audio-2B-IQ4_XS.gguf | 1,07 GB | 0,03515 | 0,02970 | 0,03877 | 0,03454 | 90,88% | 5/7 |
| Q3_K_M | LFM3-Audio-2B-Q3_K_M.gguf | 0,97 GB | 0,08524 | 0,07423 | 0,10566 | 0,08838 | 86,16% | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 1,85 GB y Q4_K_M 1,19 GB; a estos hay que sumar el proyector de audio mmproj Q8_0 (0,30 GB) y la memoria de contexto y activaciones. La model card indica que IQ4_XS y Q3_K_M estan pensados para configuraciones con memoria limitada.
- GPU recomendadas: no se especifican modelos concretos; la evaluacion se hizo con `-ngl 99` (descarga completa de capas a GPU) en llama.cpp build b13270.
- GPU de consumo: por tamano (menos de 2 GB de pesos), cabe en practicamente cualquier GPU consumer moderna; no se da una lista concreta en la informacion disponible.
- Opciones de despliegue: llama.cpp, concretamente `llama-mtmd-cli` con `--mmproj` para audio. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. La model card menciona una "full rival table" en `BENCHMARKS.md`, pero su contenido no esta incluido en la informacion suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-Audio-2B-GGUF (esta ficha) | ~1,7B | no disponible | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-Audio-2B (base) | ~1,7B | no disponible | LFM Open License v1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de ~1,7B, debe validarse en tareas sensibles.
- El fichero Q3_K_M presenta una divergencia KL notablemente mayor (Mean KL 0,08838, Top-1 86,16%) que Q8_0 (Mean KL 0,00161, Top-1 97,91%); para produccion conviene evitar cuantizaciones por debajo de 4,5 bpw salvo restricciones de memoria.
- El proyector de audio (mmproj) es un fichero separado que debe cargarse junto al modelo; no incluido en el fichero GGUF principal.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible; no se puede planificar el uso con entradas largas sin verificar el modelo base.
- Restricciones de licencia: LFM Open License v1.0 ("other"); es necesario revisar los terminos del fichero LICENSE antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.
- La evaluacion de precision se realizo con una configuracion concreta (llama.cpp b13270, `-ngl 99`); el rendimiento puede variar con otras versiones o backends.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF/blob/main/LICENSE
- Blog de LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/talk
- Referencia arXiv: arxiv:2612.00514 (segun tags del Hub)
