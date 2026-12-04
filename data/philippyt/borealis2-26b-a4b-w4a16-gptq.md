# philippyt/borealis2-26b-a4b-W4A16-GPTQ

## Resumen

Borealis 2 (26B-A4B) W4A16-GPTQ es una cuantización de 4 bits del modelo base NbAiLab/borealis2-26b-a4b-preview, desarrollado por el Nasjonalbiblioteket AI Lab (NbAiLab) noruego. Se trata de un modelo de arquitectura Mixture of Experts (MoE) basado en Google Gemma 4, con 26.544 millones de parámetros totales y aproximadamente 4.000 millones activos por token, especializado en noruego (bokmål y nynorsk) y con capacidad multimodal de imagen-texto y audio. La versión que nos ocupa ha sido cuantizada por el usuario philippyt mediante GPTQ simétrico W4A16 con `group_size=64`, exportada con `llm-compressor` para su uso directo en vLLM estándar.

El problema que resuelve esta build concreta es el despliegue del modelo en GPUs de 24 GiB de VRAM: reduce el peso en disco de 48,07 GiB (BF16) a 17,51 GiB, manteniendo el 97,7% del rendimiento del modelo original según la evaluación NorEval v1.3. Está pensada para servir en producción con vLLM sin necesidad de kernels personalizados ni parches.

La relevancia actual radica en que combina un modelo MoE de tamaño medio con contexto largo y capacidades multimodales, todo ello bajo una licencia específica noruega (nb-license-1.0) que combina Apache 2.0 con restricciones de uso para prensa y datos noruegos. Es una build de nicho, orientada a desarrolladores que necesitan inferencia eficiente de un modelo nórdico en hardware asequible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Google Gemma 4, transformer con torres de visión y audio |
| Parámetros totales | 26.544.133.710 (26,54 B) |
| Parámetros activos | ~4 B (A4B, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de serving usa `--max-model-len 16384`) |
| Tipos de cuantización | W4A16 GPTQ simétrico, `group_size=64`, INT4 en pesos y BF16 en activaciones; capas `embed_tokens`, `lm_head`, router MoE, las 30 capas `self_attn`, `vision_tower` y `audio_tower` se mantienen en BF16 |
| Idiomas soportados | Noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | nb-license-1.0 (Apache 2.0 + restricciones de uso para prensa y datos noruegos) |
| Formato de pesos | safetensors (compressed-tensors); repo de 18,8 GB, 17,51 GiB en disco |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 de Google, configurada como Mixture of Experts con un tamaño total de 26,54 B de parámetros y aproximadamente 4 B activos por token. La dimensión intermedia de los expertos (`moe_intermediate_size`) es de 704, valor que divide exactamente por el `group_size=64` usado en la cuantización (704/64 = 11 grupos por experto). Incorpora además una torre de visión y una torre de audio, lo que habilita la pipeline `image-text-to-text` y entrada multimodal.

La cuantización se realizó con `llm-compressor` y su `GPTQModifier` con `actorder` por defecto, usando un conjunto de calibración de 64 muestras extraídas de `wikimedia/wikipedia` (32 de bokmål y 32 de nynorsk), con un 50% de texto crudo y un 50% formateado con la plantilla de chat de Borealis 2, y `max_seq_len=512`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en noruego bokmål y nynorsk, con evaluación específica en tareas nórdicas (NorEval v1.3).
- Razonamiento y respuesta a preguntas de conocimiento (NorCSQA, NorOBQA, NorTruthfulQA).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión preservada en BF16 aunque no evaluada por el autor de la cuantización.
- Procesamiento de audio, con torre de audio preservada en BF16 aunque no evaluada.
- Arquitectura MoE con enrutamiento por token, lo que permite un coste de inferencia cercano a un modelo de ~4 B activos pese a tener 26,54 B totales.
- Soporte de plantilla de chat conversacional (aplicable con `apply_chat_template`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito (etiquetas think) en la documentación proporcionada.

## Casos de uso

- Atención al cliente en noruego: el modelo puede gestionar conversaciones multi-turno en bokmål y nynorsk con una ventana de contexto configurable (el ejemplo de serving sugiere 16.384 tokens), adecuado para empresas nórdicas que necesitan un asistente en ambas variantes escritas.
- Procesamiento de documentos de la Biblioteca Nacional: clasificación, resumen y extracción de información de textos noruegos históricos y contemporáneos, aprovechando el entrenamiento específico en el idioma y el contexto largo.
- Análisis de imágenes con texto en noruego: al conservar la torre de visión en BF16, puede emplearse para descripción de imágenes, OCR asistido o respuesta a preguntas visuales en contextos noruegos, aunque esta capacidad no está evaluada por el autor de la cuantización.
- Despliegue en GPUs de 24 GiB: la build está dimensionada explícitamente para tarjetas como la RTX 4090 o la L4, lo que permite servir el modelo en infraestructura de coste moderado sin recurrir a A100/H100.
- Evaluación lingüística y benchmarks nórdicos: útil para investigadores que necesitan reproducir resultados de NorEval o comparar variantes cuantizadas frente al modelo BF16 y FP8.
- Transcripción y análisis de audio en noruego: la torre de audio en BF16 permite experimentar con entradas de voz, aunque el autor advierte que no está probada.
- Generación de contenido editorial en nynorsk: para medios o editoriales que necesitan texto en esta variante minoritaria, donde los modelos multilingües genéricos suelen tener un rendimiento inferior.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización en NorEval v1.3, con vLLM 0.34.0 estándar sobre una NVIDIA H100 80GB, `apply_chat_template=True`, `add_bos_token=True` y `--limit 250` por tarea (los splits de nynorsk contienen entre 57 y 95 ítems; error estándar global aproximado de ±1,37 puntos).

| Modelo (vLLM 0.34.0) | Tamaño en disco | NRK Quiz (NB/NN) | NorCSQA (NB/NN) | NorOBQA (NB/NN) | NorTruthfulQA (NB/NN) | Media NB | Media NN | Global (stderr) | Retención | H100 BS=1 / BS=8 |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 (base) | 48,07 GiB | 62,0 / 54,4 | 76,8 / 70,5 | 83,2 / 71,1 | 75,6 / 75,4 | 74,40% | 67,87% | 71,14% (±1,36) | 100,0% | 201,6 / 1.126,3 tok/s |
| FP8-Dynamic | 26,37 GiB | 62,4 / 55,6 | 76,0 / 70,5 | 81,6 / 66,7 | 74,8 / 75,4 | 73,70% | 67,06% | 70,38% (±1,37) | 98,9% | 183,7 / 1.196,3 tok/s |
| W4A16-GPTQ (este repo) | 17,51 GiB | 63,2 / 54,8 | 71,2 / 68,4 | 78,4 / 65,6 | 75,6 / 79,0 | 72,10% | 66,93% | 69,52% (±1,37) | 97,7% | 208,7 / 1.396,5 tok/s |

Throughput medido con prompt de chat en nynorsk, `max_tokens=64`, greedy (`temperature=0`), batch size 1 y 8. La build W4A16 supera ligeramente al BF16 en throughput con BS=8 (1.396,5 frente a 1.126,3 tok/s) y mantiene el 97,7% del rendimiento global del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,51 GiB en disco para los pesos; con overhead de KV cache y activaciones, encaja en GPUs de 24 GiB con `--max-model-len` ajustado (el autor indica que el máximo exacto en 24 GiB no se ha medido directamente).
- GPU recomendadas: NVIDIA H100 80GB (verificado por el autor), GPUs de 24 GiB como RTX 4090 o L4 (dimensionado explícitamente para ellas), GPUs de 32-80 GiB con la variante FP8-Dynamic.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GiB como la RTX 4090, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM estándar (comando de ejemplo: `vllm serve philippyt/borealis2-26b-a4b-W4A16-GPTQ --dtype bfloat16 --max-model-len 16384`); para llama.cpp, LM Studio u Ollama existe la build GGUF oficial del modelo base; para recetas y runtime PyTorch/Triton hay un repositorio separado.
- Latencia y throughput: 208,7 tok/s con BS=1 y 1.396,5 tok/s con BS=8 en H100 80GB, prompt de chat en nynorsk, `max_tokens=64`, greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento NorEval global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Borealis 2 26B-A4B W4A16-GPTQ (este repo) | 26,54 B totales / ~4 B activos | No disponible (ejemplo con 16.384) | 69,52% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B FP8-Dynamic | 26,54 B totales / ~4 B activos | No disponible | 70,38% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B BF16 (base) | 26,54 B totales / ~4 B activos | No disponible | 71,14% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B GGUF | 26,54 B totales / ~4 B activos | No disponible | No disponible | nb-license-1.0 | Hugging Face, llama.cpp/Ollama |

Las tres variantes comparten arquitectura y licencia; la diferencia principal es el equilibrio entre tamaño en disco, retención de rendimiento y compatibilidad de runtime. No se dispone de comparación con modelos noruegos alternativos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es una versión preview y no está alineado en seguridad; no se han aplicado fases de RLHF o DPO documentadas en la información disponible.
- Las torres de visión y audio se conservan en BF16 pero no han sido evaluadas por el autor de la cuantización; su comportamiento en producción es incierto.
- La licencia nb-license-1.0 combina Apache 2.0 con restricciones específicas para prensa y datos noruegos; es imprescindible revisar `LICENSE` y `LICENSE_FAQ.pdf` antes de un uso comercial.
- El rendimiento en nynorsk es sistemáticamente inferior al de bokmål (media NN de 66,93% frente a 72,10% en NB), coherente con la menor disponibilidad de datos en esa variante.
- La cuantización W4A16 introduce una pérdida del 2,3% del rendimiento global respecto al BF16 y del 0,86% respecto al FP8-Dynamic; en NorCSQA la caída es más acusada (de 76,8 a 71,2 en bokmål).
- El tamaño máximo de contexto en GPUs de 24 GiB no está medido; el valor de 16.384 del ejemplo de serving es una recomendación, no un límite verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; la evaluación NorTruthfulQA muestra resultados variables entre variantes (mejora en nynorsk, estable en bokmål).
- El modelo está especializado en noruego; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una build reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/philippyt/borealis2-26b-a4b-W4A16-GPTQ
- Modelo base: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview
- Variante FP8-Dynamic: https://huggingface.co/philippyt/borealis2-26b-a4b-FP8-Dynamic
- Build GGUF oficial: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview-gguf
- Repositorio de recetas y runtime PyTorch/Triton: https://github.com/philippyt/borealis2-triton
- NorEval v1.3 (University of Oslo / LTG): https://github.com/ltgoslo/noreval/releases/tag/v1.3
- Licencia nb-license-1.0: incluida en el repositorio como `LICENSE` y `LICENSE_FAQ.pdf`
