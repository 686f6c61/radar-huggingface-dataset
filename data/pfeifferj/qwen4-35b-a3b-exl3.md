# pfeifferj/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantización comunitaria del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario pfeifferj en Hugging Face. Se trata de una conversión al formato EXL3 (ExLlamaV3) de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B. El objetivo es hacer viable la inferencia de un modelo de este tamaño en hardware de consumo, concretamente en una única GPU de 24 GB como la RTX 3090 o la RTX 4090 para conversaciones cortas.

La relevancia de esta ficha radica en que demuestra el estado del arte en cuantización de modelos MoE: el autor publica cinco variantes con distintos niveles de precisión en los expertos enrutados (4 y 6 bits) y distintas estrategias de calibración, acompañadas de benchmarks comparativos contra la referencia en BF16. Los resultados muestran una degradación mínima en tareas de razonamiento (ARC-Challenge) y matemáticas (GSM8K) a cambio de una reducción drástica del espacio en disco y de los requisitos de VRAM.

El repositorio ocupa 140,5 GB en total, pero cada variante individual pesa entre 43,17 GB (E4) y 51,22 GB (E6), y el autor indica que la variante E4 puede ejecutarse en una GPU de 24 GB para contextos cortos, con posibilidad de descargar expertos a RAM para contextos más largos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), etiqueta `qwen4_moe` |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible en la información proporcionada; el autor recomienda empezar con 1.024 tokens y usar múltiplos de 256 |
| Tipos de cuantización | EXL3: expertos enrutados a 4 o 6 bits (`mul1`), expertos compartidos y proyecciones densas a 6 bits, cabeza de salida y tabla n-gram PLE a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La model card de esta cuantización no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería al modelo base Qwen/Qwen4-35B-A3B y no se incluye en la información disponible. La etiqueta `qwen4_moe` y la mención a una tabla n-gram PLE (probablemente una tabla de embeddings n-gram para predicción) sugieren innovaciones específicas de la familia Qwen4, pero no se aportan detalles técnicos adicionales.

El proceso de cuantización sí está documentado con precisión. El autor generó cinco variantes: las originales E4 y E6 usan 845.445 tokens Qwen sin relleno para calibración, mientras que las tres variantes de calibración alternativa (`interaction-long`, `prose-matched`, `interaction-2048`) usan 98.344 tokens cada una. La variante `interaction-2048` procesa el flujo de tokens en ventanas y limpia las kvs acumuladas. La asignación de precisión es granular: expertos enrutados a 4 o 6 bits con `mul1` de EXL3, expertos compartidos y proyecciones densas a 6 bits, y cabeza de salida más tabla n-gram PLE a 8 bits. Se incluye un archivo `ngram_embedding.safetensors` de 20,80 GB que debe mantenerse en disco o en RAM.

## Capacidades

- Generación de texto y razonamiento general, con resultados medidos en ARC-Challenge (56,5% para E4 frente a 57,2% en BF16).
- Razonamiento matemático y resolución de problemas, con GSM8K exacto del 87,5% para E4 y 92,2% para E6 frente al 93,8% en BF16.
- Soporte de tool calling / function calling nativo: la model card incluye un ejemplo de llamada a herramienta con esquema JSON y el runtime `chat.py` acepta un array `tools`.
- Soporte de modo de razonamiento configurable mediante `reasoning_effort` (el ejemplo usa `"off"`).
- Capacidades de agente y razonamiento multi-paso, evidenciadas por la variante de calibración `interaction-long` basada en trazas de interacción agéntica.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en GPU de consumo: la variante E4 cabe en una RTX 3090 o 4090 de 24 GB para conversaciones cortas (contexto de 1.024 tokens), lo que permite desplegar un modelo de 35B en estaciones de trabajo sin GPU de datacenter.
- Servicio de atención al cliente multi-turno: con la variante `interaction-long`, calibrada sobre trazas de interacción, el modelo mantiene coherencia en diálogos encadenados y puede gestionar tool calling para consultas de pedidos o direcciones, como muestra el ejemplo de código postal.
- Generación de código asistida en local: el soporte de function calling y el formato EXL3 permiten integrar el modelo en editores o pipelines de CI/CD que necesiten un modelo de razonamiento ejecutándose en hardware propio sin depender de APIs externas.
- Razonamiento matemático y educativo: los resultados de GSM8K (87,5-92,2% exacto) lo hacen adecuado para tutores automáticos que resuelven problemas paso a paso, con la ventaja de ejecutarse en una sola GPU.
- Prototipado de agentes autónomos: la variante `interaction-2048` obtiene el mejor rendimiento por hora-dispositivo en GSM8K (2.295,1 respuestas correctas por GB300-hora), lo que la hace idónea para entornos de evaluación de agentes donde el throughput importa.
- Investigación en cuantización: las cinco variantes con distintas calibraciones permiten a investigadores comparar el impacto de la estrategia de calibración (trazas de interacción frente a prosa) sobre la precisión final, con checksums SHA256 publicados para reproducibilidad.
- Despliegue con descarga de expertos a RAM: para contextos largos en máquinas con poca VRAM, el autor indica que se puede descargar parte de los expertos a RAM, lo que permite servir el modelo en equipos con 24 GB de VRAM y suficiente memoria del sistema.

## Benchmarks y rendimiento

| Modelo | ARC-Challenge | GSM8K exacto | GSM8K correctas / GB300-hora |
|---|---:|---:|---:|
| BF16 referencia | 171/299 (57,2%) | 60/64 (93,8%) | 127,8 |
| E4 | 169/299 (56,5%) | 56/64 (87,5%) | 2.278,7 |
| E4 interaction-2048 | 167/299 (55,9%) | 58/64 (90,6%) | 2.295,1 |
| E6 | 167/299 (55,9%) | 59/64 (92,2%) | 2.189,3 |

Los benchmarks se ejecutaron en una GB300 con driver 620.70.06, Python 3.12.3, CUDA 13.0, PyTorch 2.9.0a0 y Triton 3.4.0. BF16 se ejecutó en HF Transformers, y E4/E6 en ExLlamaV3. El autor publica además resultados de velocidad nativos en LlamaBench y tiempos de prompt largo en archivos separados del repositorio. En tareas de texto corto, E4 usó 21,9 GiB de VRAM de proceso y E6 usó 29,4 GiB.

## Requisitos de hardware

- VRAM estimada: E4 usa 21,9 GiB de VRAM de proceso en tareas de texto corto; E6 usa 29,4 GiB. La estimación "desktop" del autor se basa en E4.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para E4 en contextos cortos; GB300 para E6 y para benchmarks de referencia.
- Cabe en GPU de consumo: sí, la variante E4 en una RTX 3090 o 4090 para contextos de 1.024 tokens; para contextos más largos el autor sugiere descargar expertos a RAM.
- Opciones de despliegue: ExLlamaV3 (runtime incluido en el repositorio, con `runtime/chat.py` y modo `--mode encode` para verificar tokenización en CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Contenedores recomendados: `nvcr.io/nvidia/pytorch` 25.10-py3, con imagen específica para x86-64 (Intel/AMD) y otra para Arm64 (RTX/DGX Spark, GB300, móvil).
- Almacenamiento: cada variante ocupa 43,17 GB (E4) o 51,22 GB (E6), más 20,80 GB del archivo `ngram_embedding.safetensors` que debe residir en disco o RAM.
- Latencia y throughput: el autor reporta 2.295,1 respuestas correctas de GSM8K por GB300-hora para `interaction-2048`, frente a 127,8 del BF16, lo que supone una mejora de aproximadamente 18 veces en eficiencia por hora-dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (E4) | 35B / ~3B | no disponible | 87,5% | Apache 2.0 | EXL3 safetensors |
| Qwen4-35B-A3B-EXL3 (E6) | 35B / ~3B | no disponible | 92,2% | Apache 2.0 | EXL3 safetensors |
| Qwen4-35B-A3B (BF16) | 35B / ~3B | no disponible | 93,8% | Apache 2.0 | safetensors BF16 |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría (por ejemplo, otras cuantizaciones GGUF o AWQ del mismo modelo base, o modelos MoE de tamaño similar de otros desarrolladores). La comparativa se limita, por tanto, a las variantes del propio repositorio y a la referencia BF16.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: E4 pierde 0,7 puntos en ARC-Challenge y 6,3 puntos en GSM8K respecto a BF16; E6 pierde 1,3 y 1,6 puntos respectivamente. Para tareas matemáticas sensibles, E6 es preferible.
- La información sobre idiomas soportados no está disponible en la model card de esta cuantización; debe consultarse la del modelo base.
- La longitud de contexto máxima no se especifica; el autor solo recomienda empezar con 1.024 tokens y usar múltiplos de 256, lo que sugiere que contextos muy largos requieren descarga de expertos a RAM y pueden degradar el rendimiento.
- El repositorio completo ocupa 140,5 GB y requiere descargar selectivamente una variante; el archivo `ngram_embedding.safetensors` de 20,80 GB debe mantenerse accesible, lo que eleva los requisitos de almacenamiento.
- El runtime depende de versiones muy concretas de PyTorch, CUDA, Triton y Transformers (5.26.0), y de un commit específico de ExLlamaV3; la reproducibilidad exige respetar esas versiones.
- Riesgo de alucinación: no se documenta en la información proporcionada, pero es inherente a los modelos de lenguaje; no hay datos específicos de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización comunitaria conviene verificar los términos del modelo base Qwen/Qwen4-35B-A3B.
- Solo se han publicado benchmarks en ARC-Challenge y GSM8K; no hay datos de MMLU, HumanEval ni otras tareas en la información disponible.
- El modelo tiene solo 57 descargas y 3 likes en el momento de la ficha, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pfeifferj/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Código ExLlamaV3 (commit fijado): https://github.com/turboderp-org/exllamav3/tree/ba4019097d2b117145d1830500af6686980c48e5
- Resultados emparejados GB300 vs BF16: benchmarks/gb300-bf16-reference-20261205.md (dentro del repositorio)
- Tiempos de prompt largo: benchmarks/gb300-20261205.md (dentro del repositorio)
- Velocidad nativa LlamaBench: benchmarks/llamabench-native-speed-20261205.md (dentro del repositorio)
- DOI: 10.57967/hf/12186
