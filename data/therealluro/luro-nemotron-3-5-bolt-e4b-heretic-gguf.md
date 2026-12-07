# therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF es una cuantización en formato GGUF del modelo Nemotron 3.5 Bolt E4B de NVIDIA, publicada por el usuario therealluro. Se trata de una versión "abliterated" (decensurada) del modelo original, en la que se ha aplicado la técnica Heretic para reducir drásticamente los rechazos a peticiones potencialmente dañinas, pasando de 98/100 a 7/100 en el conjunto de prompts de evaluación de Heretic, con una divergencia KL de 0,228 respecto al original en prompts inofensivos.

El modelo subyacente es la adaptación de NVIDIA de Gemma 4 E4B de Google: 8.000 millones de parámetros totales, de los cuales aproximadamente 4.000 millones se activan por token (arquitectura con tabla de búsqueda por capas y embeddings de tokens que llama.cpp mantiene en RAM del sistema). Está orientado a asistentes locales rápidos: voz, personajes, tool calling y seguimiento de instrucciones, con capacidades de visión y audio mediante el proyector multimodal incluido.

La relevancia de esta ficha radica en que ofrece 9 cuantizaciones desde BF16 hasta IQ2_M, más un híbrido NVFP4, todas probadas en una única RTX 5070 de 12 GB. La versión Q4_K_M requiere solo 3,0 GB de VRAM y alcanza 131 tok/s en esa GPU, lo que la hace desplegable en hardware de consumo muy modesto. La licencia es OpenMDW-1.1 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de búsqueda por capas (estilo Gemma 4 E4B), multimodal (texto, imagen, audio) |
| Parametros totales | 7.518.069.290 (≈8B declarados) |
| Parametros activos | Aproximadamente 4B por token (el resto es tabla de búsqueda) |
| Longitud de contexto | No disponible (la model card menciona conversaciones de 4096 tokens en las pruebas) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, NVFP4 hybrid, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj separado para imagen y audio |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Bolt E4B BF16, una adaptación de Gemma 4 E4B de Google. La arquitectura emplea una tabla de búsqueda por capas de gran tamaño y embeddings de tokens que llama.cpp mantiene en RAM del sistema (2,2 a 3,5 GB según cuantización, 6,5 GB en BF16), lo que reduce el consumo de VRAM. Aproximadamente la mitad de los parámetros totales se activan por token, de ahí la denominación E4B (efectivos 4B).

El proceso de "abliteration" con Heretic modifica únicamente las salidas de atención y MLP del modelo de lenguaje; las partes de imagen y audio son las originales de NVIDIA, sin cambios. Según la model card, la edición reduce los rechazos de 98/100 a 7/100 en los prompts dañinos de Heretic, mantiene 261/300 en GSM8K frente a 263/300 del original (ambos en Q8_0), y responde igual a 20 preguntas cotidianas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con buen rendimiento en chat cotidiano, redacción y matemáticas de nivel escolar (87% en GSM8K según la model card).
- Razonamiento multi-paso limitado: la propia model card advierte que falla en matemáticas difíciles, puzles lógicos y tareas largas de varios pasos.
- Tool calling y seguimiento de instrucciones, orientado a asistentes locales.
- Capacidades multimodales: lectura de imágenes y transcripción de audio mediante el archivo mmproj incluido (probado con Q4_K_M y Q8_0).
- Modo "thinking" (etiquetas think) que se mantiene funcional tras la abliteración.
- Sin censura: la versión Heretic reduce los rechazos a 7/100 en prompts dañinos y a 2 rechazos sobre 20 prompts dañinos no vistos durante el proceso.
- Soporte multilingüe: solo inglés declarado.

## Casos de uso

- Asistente local de voz y dispositivo: el modelo puede gestionar conversaciones multi-turno en inglés con un consumo de VRAM de 3,0 GB en Q4_K_M, adecuado para integrarse en asistentes de escritorio o domóticos que corran en una GPU de consumo.
- Personajes y personas conversacionales: la abliteración permite mantener角色 sin rechazos en contextos de rol, con una divergencia KL de 0,228 que preserva el comportamiento original en prompts inofensivos.
- Tool calling en pipelines de automatización: su soporte de function calling y su velocidad (131 tok/s en RTX 5070 con Q4_K_M) lo hacen apto para agentes locales que invocan APIs o scripts en tareas cotidianas.
- Transcripción de audio y descripción de imágenes: con el proyector mmproj, puede transcribir voz y leer imágenes en aplicaciones de accesibilidad o archivado documental, siempre en inglés.
- Prototipado rápido en hardware modesto: las 9 cuantizaciones permiten desplegar desde una IQ2_M de 2,1 GB de VRAM hasta BF16 de 9,0 GB, facilitando pruebas en portátiles con GPU integrada o tarjetas de gama baja.
- Evaluación de técnicas de abliteración: investigadores pueden comparar el comportamiento del modelo original frente a la versión Heretic en las mismas tareas, ya que la model card documenta GSM8K (261/300 frente a 263/300) y respuestas a 20 preguntas cotidianas.

## Benchmarks y rendimiento

| Benchmark | Luro Heretic (Q8_0) | Original NVIDIA (Q8_0) |
|---|---|---|
| GSM8K | 261/300 (87,0%) | 263/300 (87,7%) |
| Rechazos en prompts dañinos de Heretic | 7/100 | 98/100 |
| Rechazos en 20 prompts dañinos no vistos | 2/20 | 20/20 |
| Divergencia KL (prompts inofensivos) | 0,228 | — |
| Velocidad en RTX 5070 (Q4_K_M) | 131 tok/s | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada por cuantización (conversación de 4096 tokens, todas las capas en GPU): BF16 9,0 GB; Q8_0 4,9 GB; Q6_K 3,8 GB; NVFP4 3,1 GB; Q5_K_M 3,4 GB; Q4_K_M 3,0 GB; IQ4_XS 2,8 GB; Q3_K_M 2,6 GB; IQ2_M 2,1 GB.
- RAM del sistema adicional: 2,2 a 3,5 GB según cuantización (6,5 GB en BF16), correspondiente a la tabla de búsqueda por capas y embeddings de tokens que llama.cpp mantiene en CPU.
- GPU recomendadas: RTX 5070 de 12 GB (probada por el autor), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 3 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, desde tarjetas de 4 GB (IQ2_M, Q3_K_M) hasta 12 GB (BF16).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier herramienta construida sobre ellos; el formato NVFP4 está orientado a GPUs de la serie RTX 50.
- Latencia y throughput: 131 tok/s con Q4_K_M en RTX 5070; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic (este) | ≈8B totales, ≈4B activos | No disponible | 87,0% | OpenMDW-1.1 | GGUF en Hugging Face |
| NVIDIA Nemotron 3.5 Bolt E4B (original) | ≈8B totales, ≈4B activos | No disponible | 87,7% | OpenMDW-1.1 | BF16 en Hugging Face |
| Gemma 4 E4B (Google) | ≈8B totales, ≈4B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni especificaciones de contexto para otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño y rápido, no un razonador potente: la model card advierte explícitamente de fallos en matemáticas difíciles, puzles lógicos y tareas largas de varios pasos.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La abliteración elimina salvaguardas: los rechazos caen a 7/100 en prompts dañinos, lo que implica riesgo de generar contenido inapropiado o dañino sin filtros. No es apto para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a modelos de este tamaño; la model card no documenta tasas de alucinación específicas.
- La cuantización IQ2_M degrada la calidad: según el autor, aproximadamente 1 de cada 20 respuestas cotidianas falla.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; la model card la etiqueta como "other" y enlaza al archivo LICENSE del repositorio.
- El híbrido NVFP4 se desvía más del BF16 que Q4_K_M y está orientado a GPUs RTX 50; en otras arquitecturas puede no ser la mejor opción.
- El contexto máximo no está documentado; las pruebas se realizaron con 4096 tokens y conversaciones más largas requieren más VRAM.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Hugging Face (pesos completos para Transformers): https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Apoyo al autor: https://buymeacoffee.com/therealluro
