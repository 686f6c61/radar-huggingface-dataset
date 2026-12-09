# philippyt/borealis2-26b-a4b-FP8-Dynamic

## Resumen

Borealis 2 (26B-A4B) FP8-Dynamic es una cuantizacion del modelo base NbAiLab/borealis2-26b-a4b-preview, desarrollado por el Nasjonalbiblioteket AI Lab (NbAiLab) de Noruega. El modelo original es un transformer de tipo mezcla de expertos (MoE) construido sobre la arquitectura Gemma 4 de Google, con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, orientado especificamente al noruego en sus dos estandarares escritos (bokmal y nynorsk). Esta version concreta, publicada por el usuario philippyt, aplica una cuantizacion FP8 dinamica por canal mediante compressed-tensors y llm-compressor, reduciendo el peso en disco de 48,07 GiB (BF16) a 26,37 GiB.

El modelo resuelve el problema de desplegar un modelo linguistico noruego de gran tamano en GPUs de 32 a 80 GiB con vLLM estandar, sin necesidad de kernels personalizados ni de divisibilidad por bloques de 128, algo problematico en Gemma 4 por su moe_intermediate_size=704. La cuantizacion mantiene en BF16 las capas mas sensibles (embed_tokens, lm_head, router del MoE, las 30 capas de self_attn, vision_tower y audio_tower), de modo que la perdida de precision se limita a las proyecciones lineales de los expertos y del MLP.

Es relevante ahora porque demuestra que una cuantizacion FP8 dinamica puede preservar el rendimiento del modelo original dentro del margen estadistico (98,9% de retencion en NorEval v1.3) y, ademas, mejorar el throughput en lote (1.196,3 tok/s a BS=8 frente a 1.126,3 tok/s en BF16) sobre una H100. El modelo base es una version preview y no esta alineada en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), con vision_tower y audio_tower |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | Aproximadamente 4 B por token (denominacion A4B) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de servicio; maximo nativo no disponible) |
| Tipos de cuantizacion | FP8_DYNAMIC por canal (compressed-tensors); pesos en FP8, activaciones dinamicas; capas criticas en BF16 |
| Idiomas soportados | Noruego: bokmal (nb) y nynorsk (nn); etiqueta generica "no" |
| Licencia | nb-license-1.0 (Apache 2.0 con restricciones para prensa y datos noruegos) |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 28,3 GB (26,37 GiB de pesos) |
| Libreria de inferencia | compressed-tensors, vLLM |
| Modalidad | image-text-to-text (torres de vision y audio preservadas en BF16, no evaluadas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 de Google en configuracion MoE, con 30 capas de atencion (self_attn) preservadas en BF16 tras la cuantizacion y un moe_intermediate_size de 704, valor que impide el uso de esquemas de cuantizacion por bloques de 128 y motiva la eleccion de FP8_DYNAMIC por canal. La cuantizacion se realizo sin datos (data-free) con llm-compressor, exportando el checkpoint en formato compressed-tensors para vLLM estandar. Se mantienen en BF16 embed_tokens, lm_head, el router del MoE, las 30 capas de self_attn, vision_tower y audio_tower; solo las proyecciones lineales de los expertos y del MLP se almacenan en FP8.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El modelo base es una version preview de NbAiLab y, segun la model card, no esta alineada en seguridad. La innovacion tecnica destacable de esta ficha es la propia receta de cuantizacion: FP8 dinamico por canal que evita la division por bloques, preserva las capas sensibles en BF16 y se sirve con vLLM sin modificar.

## Capacidades

- Generacion de texto y conversacion multi-turno en noruego bokmal y nynorsk.
- Razonamiento y respuesta a preguntas de conocimiento general y cultural noruego (evaluado en NorEval v1.3: NRK Quiz, NorCSQA, NorOBQA, NorTruthfulQA).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque las torres de vision y audio se conservan en BF16 y no han sido evaluadas segun la model card.
- Procesamiento de audio potencial a traves de audio_tower, preservado en BF16 y no evaluado.
- Soporte de plantilla de chat (apply_chat_template=True) y de BOS token.
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al noruego segun los tags; otros idiomas no disponibles.

## Casos de uso

- Atencion al cliente en noruego: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, adecuado para historiales largos de soporte en bokmal y nynorsk, con un coste de memoria de 26,37 GiB que permite desplegarlo en una sola GPU de 32 GiB.
- Procesamiento de documentos de la biblioteca nacional: resumen, extraccion y clasificacion de textos noruegos, aprovechando la especializacion linguistica del modelo base y el rendimiento en NorOBQA y NorCSQA.
- Generacion de contenido editorial en noruego: redaccion asistida en bokmal y nynorsk con plantilla de chat, usando vLLM para servir peticiones concurrentes con throughput de 1.196,3 tok/s a BS=8 en H100.
- Evaluacion y moderacion linguistica: deteccion de calidad y coherencia en textos noruegos, apoyandose en las capacidades de razonamiento medidas en NorTruthfulQA (74,8/75,4 en NB/NN).
- Despliegue en infraestructura con GPUs Ada o Hopper (L40S, H100): la version FP8 aprovecha los Tensor Cores FP8 nativos y reduce el footprint a 26,37 GiB, permitiendo servir el modelo en una sola tarjeta de 32 GiB sin kernels personalizados.
- Investigacion en cuantizacion: servir como referencia reproducible de FP8_DYNAMIC por canal en arquitecturas MoE con dimensiones no divisibles por 128, comparando contra la variante W4A16-GPTQ (17,51 GiB) y el BF16 original (48,07 GiB).
- Escenarios multimodales experimentales: al conservar vision_tower y audio_tower en BF16, permite experimentar con entradas de imagen y audio, aunque sin garantias de calidad al no estar evaluadas.

## Benchmarks y rendimiento

Resultados en NorEval v1.3 con vLLM 0.34.0 sobre una NVIDIA H100 80GB, limite de 250 elementos por tarea, plantilla de chat activada y BOS token. El error estandar global es de aproximadamente +-1,37 puntos.

| Modelo (vLLM 0.34.0) | Tamano en disco | NRK Quiz (NB/NN) | NorCSQA (NB/NN) | NorOBQA (NB/NN) | NorTruthfulQA (NB/NN) | Media NB | Media NN | Global (stderr) | Retencion | H100 BS=1 / BS=8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (base) | 48,07 GiB | 62,0 / 54,4 | 76,8 / 70,5 | 83,2 / 71,1 | 75,6 / 75,4 | 74,40% | 67,87% | 71,14% (+-1,36) | 100,0% | 201,6 / 1.126,3 tok/s |
| FP8-Dynamic (este repo) | 26,37 GiB | 62,4 / 55,6 | 76,0 / 70,5 | 81,6 / 66,7 | 74,8 / 75,4 | 73,70% | 67,06% | 70,38% (+-1,37) | 98,9% | 183,7 / 1.196,3 tok/s |
| W4A16-GPTQ (g=64) | 17,51 GiB | 63,2 / 54,8 | 71,2 / 68,4 | 78,4 / 65,6 | 75,6 / 79,0 | 72,10% | 66,93% | 69,52% (+-1,37) | 97,7% | 208,7 / 1.396,5 tok/s |

La precision de FP8-Dynamic queda dentro de un error estandar del BF16 (estadisticamente indistinguible). La decodificacion a BS=1 es ligeramente mas lenta que BF16 (183,7 frente a 201,6 tok/s) por la cuantizacion dinamica de activaciones por token, mientras que el throughput en lote mejora (1.196,3 frente a 1.126,3 tok/s a BS=8).

## Requisitos de hardware

- VRAM estimada para inferencia: 26,37 GiB de pesos en FP8; con cache KV y overhead de vLLM, se recomienda un minimo de 32 GiB.
- GPUs recomendadas con Tensor Cores FP8 nativos: NVIDIA H100 (Hopper), L40S (Ada), RTX 5090 (Blackwell).
- GPUs Ampere (A100, RTX 3090): vLLM ejecuta los pesos FP8 en modo weight-only, sin aceleracion por Tensor Cores FP8.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GiB); en GPUs de 24 GiB se recomienda la variante W4A16-GPTQ (17,51 GiB).
- Opciones de despliegue: vLLM estandar (comando `vllm serve philippyt/borealis2-26b-a4b-FP8-Dynamic --dtype bfloat16 --max-model-len 32768`); para llama.cpp, LM Studio u Ollama existe la variante GGUF del modelo base.
- Latencia y throughput medidos en H100 80GB: 183,7 tok/s a BS=1 y 1.196,3 tok/s a BS=8 (prompt de chat en nynorsk, max_tokens=64, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NorEval global | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Borealis 2 26B-A4B FP8-Dynamic (este repo) | 25,8 B (aprox. 4 B activos) | 32.768 | 70,38% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B BF16 (base) | 25,8 B (aprox. 4 B activos) | 32.768 | 71,14% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B W4A16-GPTQ | 25,8 B (aprox. 4 B activos) | 32.768 | 69,52% | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B GGUF | 25,8 B (aprox. 4 B activos) | no disponible | no disponible | nb-license-1.0 | Hugging Face, llama.cpp/Ollama |

No se dispone en la informacion proporcionada de comparaciones con modelos noruegos de otros desarrolladores ni con modelos multilingues genericos.

## Limitaciones y advertencias

- El modelo base es una version preview y no esta alineada en seguridad; puede producir contenido inapropiado o sesgado sin filtros adicionales.
- Riesgo de alucinacion inherente a un modelo de lenguaje; NorTruthfulQA mide 74,8/75,4 (NB/NN), sin garantia de veracidad en dominios abiertos.
- Cobertura linguistica limitada al noruego (bokmal y nynorsk); el rendimiento en otros idiomas no esta documentado.
- Las torres de vision y audio se conservan en BF16 pero no han sido evaluadas; el uso multimodal no esta validado.
- La licencia nb-license-1.0 parte de Apache 2.0 pero anade restricciones para prensa y datos noruegos; es necesario revisar LICENSE y LICENSE_FAQ.pdf antes de un uso comercial.
- En GPUs Ampere (A100, RTX 3090) no hay aceleracion por Tensor Cores FP8; el rendimiento sera weight-only.
- La decodificacion a BS=1 es ligeramente mas lenta que BF16 por la cuantizacion dinamica de activaciones; conviene evaluar el throughput segun el patron de carga.
- El limite de contexto usado en el servicio es de 32.768 tokens; el maximo nativo del modelo base no esta confirmado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philippyt/borealis2-26b-a4b-FP8-Dynamic
- Modelo base: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview
- Variante W4A16-GPTQ: https://huggingface.co/philippyt/borealis2-26b-a4b-W4A16-GPTQ
- Variante GGUF: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview-gguf
- Recetas y runtime PyTorch/Triton: https://github.com/philippyt/borealis2-triton
- NorEval v1.3: https://github.com/ltgoslo/noreval/releases/tag/v1.3
- NorEval (repositorio): https://github.com/ltgoslo/noreval
