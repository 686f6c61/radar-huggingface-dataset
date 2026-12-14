# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound-Strata es una cuantización en formato Strata del modelo Qwen4-35B-A3B-Unbound v1.4, un fine-tune sin censura (abliterated) del Qwen4-35B-A3B de Alibaba, desarrollado por nokeep labs. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el nombre A3B. Esta variante Strata empaqueta los pesos en un formato propietario del motor strata-q4-lite, con tablas de embeddings por capa (PLE, per-layer embedding) separadas y opcionales.

El paquete está pensado para ejecución local en hardware de consumo y profesional, con tres niveles de compresión (Compact, Balanced, Ultra) y dos tablas de cuantización (Q4 y Q8_0) que se pueden combinar libremente. Incluye además un pack MTP (multi-token prediction) opcional de 0,38 GB que actúa como drafter para decodificación especulativa. El modelo está orientado a roleplay, escritura creativa, tool calling y programación multilingüe, y mantiene capacidades de entrada de imagen (pipeline image-text-to-text), aunque el autor indica que no ha probado la entrada de imagen en estos packs concretos.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0, soporte de tool calling con un rendimiento declarado del 91,7% en Tool-Eval-Bench sobre el checkpoint BF16 de referencia, y la posibilidad de desplegarlo en GPUs como la L4 con el pack Compact y la tabla Q4 (23,01 GB). El autor advierte explícitamente de que el modelo puede responder a peticiones dañinas, por lo que requiere moderación externa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado según nombre); metadatos del Hub: 20.480.395.008 |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens verificados en el ejemplo de arranque; contexto máximo no especificado en la información disponible |
| Tipos de cuantizacion | Formato Strata con packs Compact, Balanced y Ultra; tablas PLE en Q4 y Q8_0; también existen variantes GGUF, FP8, NVFP4, MLX-4bit/6bit/8bit y Basalt en repos separados |
| Idiomas soportados | No disponible (verificados inglés, alemán y japonés en las pruebas del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (.strata) con PLE en GGUF; MTP en .strata |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La variante Unbound v1.4 aplica un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) sobre el Qwen4-35B-A3B original, y según el autor corrige problemas del modelo base: respuestas en idioma incorrecto, tool calls inestables y falta de espacio para responder tras el razonamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica principal de esta ficha es el formato Strata: separa los pesos del modelo en packs de tamaño variable y las tablas de embeddings por capa (PLE) en archivos GGUF independientes que se pueden reutilizar al cambiar de pack. El pack MTP opcional permite decodificación especulativa con profundidad 2, y el motor strata-q4-lite soporta KV cache en int8. El autor verificó las 18 combinaciones de pack y tabla en una A100 80 GB, y probó Compact con Q4 y el drafter MTP en una L4. Los checksums internos de los packs de modelo y MTP pasaron la verificación; los archivos PLE y de visión mantienen los hashes de la versión 1.3.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable; el ejemplo del autor usa greedy decoding con thinking desactivado.
- Tool calling y function calling, con un rendimiento declarado del 91,7% en Tool-Eval-Bench sobre el checkpoint BF16 de referencia (frente al 87,0% de la versión 1.3).
- Programación y generación de código, según los tags del repositorio (coding).
- Escritura creativa y roleplay, incluyendo contenido sin censura (abliterated, uncensored).
- Capacidades multilingües; el autor verificó respuestas correctas en inglés, alemán y japonés.
- Entrada de imagen (pipeline image-text-to-text), aunque el autor no ha probado la entrada de imagen en estos packs Strata.
- Decodificación especulativa mediante el pack MTP opcional.
- Capacidad de agentes y razonamiento multi-paso, implícita en el soporte de tool calling y el modo thinking.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está afinado específicamente para roleplay y escritura creativa sin censura, con contexto de 8K tokens suficiente para mantener escenas multi-turno y fichas de personaje extensas.
- Asistente de programación en local: con tool calling estable (91,7% en Tool-Eval-Bench) y pack Compact de 11,49 GB, se puede desplegar en una estación de trabajo con GPU de 24 GB para autocompletado, generación de tests y refactorización.
- Automatización de agentes con herramientas: el soporte de function calling y el drafter MTP permiten construir pipelines de agente con latencia reducida por decodificación especulativa, útil en tareas de extracción de datos y orquestación de APIs.
- Atención al cliente multilingüe: las pruebas del autor confirman respuestas correctas en inglés, alemán y japonés, lo que permite atender usuarios en varios idiomas desde un único despliegue con el pack Balanced (22,64 GB).
- Generación de contenido creativo y marketing: la variante sin censura permite explorar tonos y registros que los modelos alineados rechazan, con la advertencia de que requiere moderación externa.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas y documentos escaneados, aunque el autor no ha validado esta capacidad en los packs Strata y conviene probarla antes de producción.
- Inferencia en hardware de consumo: el pack Compact con tabla Q4 (23,01 GB) y el motor strata-q4-lite permiten ejecutar el modelo en una GPU de 24 GB o en una L4, con KV cache int8 para ampliar el contexto efectivo.

## Benchmarks y rendimiento

| Benchmark | v1.3 (BF16) | v1.4 (BF16) | Notas |
|---|---:|---:|---|
| Tool-Eval-Bench | 87,0% | 91,7% | Media de tres ejecuciones emparejadas |
| MMLU (300 preguntas) | 233 aciertos | 244 aciertos | Sobre el checkpoint BF16 de referencia |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la información disponible. El autor separa los resultados BF16 de las comprobaciones de runtime en su informe de benchmarks.

## Requisitos de hardware

- VRAM estimada según pack y tabla PLE (sin contar MTP, visión ni tokenizer):
  - Compact: 11,49 GB solo; 23,01 GB con Q4; 33,25 GB con Q8_0.
  - Balanced: 22,64 GB solo; 34,16 GB con Q4; 44,40 GB con Q8_0.
  - Ultra: 28,08 GB solo; 39,60 GB con Q4; 49,84 GB con Q8_0.
- Pack MTP opcional: 0,38 GB adicionales.
- GPU verificadas por el autor: A100 80 GB (las 18 combinaciones de pack y tabla) y L4 (Compact con Q4 y MTP a profundidad 2).
- GPU de consumo: el pack Compact con Q4 (23,01 GB) encaja en GPUs de 24 GB como la RTX 4090; el pack Compact solo (11,49 GB) cabe en GPUs de 16 GB.
- Opciones de despliegue: motor strata-q4-lite 0.1.76 (protocolo Strata, modo --serve), helper strata_prompt.py; también existen variantes GGUF para llama.cpp/Ollama y MLX para Apple Silicon en repos separados.
- Contexto verificado en el arranque: 8.192 tokens con KV cache int8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-Eval-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Strata (este) | 35B totales / ~3B activos | 8K verificado | 91,7% (BF16 v1.4) | Apache 2.0 | Strata, GGUF, FP8, NVFP4, MLX, Basalt, LoRA |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / ~3B activos | No disponible | 91,7% (BF16 v1.4) | Apache 2.0 | BF16, GGUF, FP8, NVFP4, MLX, Basalt, LoRA |
| Qwen4-35B-A3B (original, sin fine-tune) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 (según upstream) | Repositorio oficial de Qwen |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: puede responder a peticiones dañinas. El autor exige moderación independiente y aprobación explícita para efectos secundarios fuera del modelo.
- Riesgo de alucinación no cuantificado: no se han publicado tasas de alucinación en la información disponible.
- Contexto verificado de solo 8.192 tokens; el contexto máximo real no está documentado, lo que limita casos de uso con documentos muy largos.
- Idiomas soportados no documentados formalmente; solo se verificaron inglés, alemán y japonés en las pruebas del autor.
- Entrada de imagen no probada en los packs Strata: aunque el pipeline es image-text-to-text, el autor no ha validado esta capacidad en estas cuantizaciones.
- Formato Strata propietario: requiere el motor strata-q4-lite, lo que añade dependencia de un runtime específico frente a GGUF o safetensors estándar.
- Licencia Apache 2.0, pero el archivo NOTICE incluye un término de atribución para uso alojado que debe revisarse antes de ofrecer el modelo como servicio.
- El modelo base Qwen4-35B-A3B puede tener sus propias restricciones de uso upstream; conviene revisar la licencia del modelo original.
- El proceso de abliteration puede degradar capacidades de razonamiento o seguridad en comparación con el modelo alineado original; no hay benchmarks que cuantifiquen esta posible pérdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Plantillas Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/be0314cb8e869650794a139c336a62af475ec561
- Motor strata-q4-lite: https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Página del proyecto en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
