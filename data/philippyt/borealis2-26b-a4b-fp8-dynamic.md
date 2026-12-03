# philippyt/borealis2-26b-a4b-FP8-Dynamic

## Resumen

Borealis 2 (26B-A4B) FP8-Dynamic es una cuantizacion de precision mixta del modelo base NbAiLab/borealis2-26b-a4b-preview, desarrollado por el Nasjonalbiblioteket AI Lab (NbAiLab) de la Biblioteca Nacional de Noruega. El modelo original es un transformer de arquitectura Mixture-of-Experts (MoE) basado en Google Gemma 4, especializado en noruego (bokmal y nynorsk), con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, de ahi la denominacion A4B.

Esta version concreta, publicada por el usuario philippyt, aplica una cuantizacion FP8_DYNAMIC por canal mediante la libreria compressed-tensors y la herramienta llm-compressor, con el objetivo de servir el modelo directamente en vLLM sin codigo personalizado ni flags de cuantizacion. El resultado reduce el peso en disco de 48,07 GiB (BF16) a 26,37 GiB manteniendo un 98,9 % del rendimiento del modelo original en la suite NorEval v1.3.

La relevancia de esta ficha radica en que demuestra un patron de despliegue habitual en el ecosistema open source: tomar un modelo base de una institucion publica, cuantizarlo a FP8 con un metodo estandar y publicar los resultados de evaluacion con una comparacion honesta frente a BF16 y W4A16-GPTQ. Es un caso util para quienes necesitan servir modelos noruegos en GPUs de 32-80 GiB sin sacrificar calidad apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) basado en Google Gemma 4; 128 expertos enrutados; self_attn en 30 capas |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | ~4 B por token (denominacion A4B) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | FP8_DYNAMIC por canal (compressed-tensors); embeddings, lm_head, routers MoE, torres de vision/audio y todas las capas de atencion en BF16 |
| Idiomas soportados | Noruego (bokmal y nynorsk) segun los tags; otros idiomas no especificados |
| Licencia | nb-license-1.0 (Apache 2.0 con restricciones de uso para prensa y datos noruegos) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de tipo Gemma 4 con 128 expertos enrutados. El detalle tecnico relevante que menciona la model card es que el tamano intermedio de los expertos (moe_intermediate_size) es de 704, un valor que no es divisible por 128 y que complica las estrategias de cuantizacion por bloques. Por eso esta version opta por FP8 por canal (per-channel FP8_DYNAMIC) en lugar de block-128, evitando problemas de divisibilidad. Los expertos enrutados y los MLP densos se cuantizan a FP8, mientras que embeddings, lm_head, routers MoE, torres de vision y audio, y las 30 capas de atencion se mantienen en BF16 para preservar precision.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que el modelo base es una version preview y que no esta alineado en seguridad (not safety-aligned). La cuantizacion se realizo con llm-compressor y compressed-tensors, y el resultado se sirve en vLLM 0.34.0 sin necesidad de flags adicionales.

## Capacidades

- Generacion de texto en noruego bokmal y nynorsk, con evaluacion especifica en tareas de comprension lectora y conocimiento (NorCSQA, NorOBQA, NRK Quiz, NorTruthfulQA).
- Razonamiento y respuesta a preguntas de opcion multiple en el dominio noruego.
- Capacidad multimodal potencial: la model card menciona torres de vision y audio que se mantienen en BF16, lo que sugiere que el modelo base Gemma 4 soporta entrada de imagen y audio, aunque no se detalla el alcance en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al noruego segun los tags; no se documentan otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en noruego: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales de soporte largos y consultas en bokmal o nynorsk. Su evaluacion en NorCSQA (76,0 en bokmal) sugiere buena comprension de contexto conversacional.
- Procesamiento de documentos de la Biblioteca Nacional: dado su origen en NbAiLab, encaja en tareas de indexacion, resumen y respuesta sobre corpus noruegos, con la ventaja de que el FP8 reduce el coste de servir el modelo en produccion.
- Busqueda aumentada (RAG) en noruego: con 32k de contexto y buen rendimiento en NorOBQA (81,6 en bokmal), es util para responder preguntas sobre bases documentales extensas.
- Despliegue en infraestructura con GPUs de 32-80 GiB: la version FP8-Dynamic esta pensada para servir en RTX 5090, L40S o H100 con vLLM, lo que permite montar un endpoint de inferencia con un solo acelerador.
- Evaluacion de modelos noruegos: sirve como referencia cuantizada para comparar retencion de calidad frente a BF16 y W4A16-GPTQ en pipelines de evaluacion con NorEval v1.3.
- Investigacion en cuantizacion: el caso documenta el impacto de FP8 por canal frente a block-128 en arquitecturas con dimensiones no divisibles, util para quienes trabajan con llm-compressor y compressed-tensors.
- Generacion de contenido editorial en noruego: con conocimiento factual razonable (NorTruthfulQA 74,8 en bokmal), puede asistir en redaccion y verificacion de borradores, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NorEval v1.3, vLLM 0.34.0, una NVIDIA H100 80GB, apply_chat_template=True, add_bos_token=True y --limit 250 por tarea. El error estandar global es de aproximadamente +-1,37 puntos.

| Modelo (vLLM 0.34.0) | Tamano en disco | NRK Quiz (NB / NN) | NorCSQA (NB / NN) | NorOBQA (NB / NN) | NorTruthfulQA (NB / NN) | Media bokmal | Media nynorsk | Global (stderr) | Retencion | H100 BS=1 / BS=8 |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 (base) | 48,07 GiB | 62,0 / 54,4 | 76,8 / 70,5 | 83,2 / 71,1 | 75,6 / 75,4 | 74,40 % | 67,87 % | 71,14 % (+-1,36) | 100,0 % | 201,6 / 1.126,3 tok/s |
| FP8-Dynamic (este repo) | 26,37 GiB | 62,4 / 55,6 | 76,0 / 70,5 | 81,6 / 66,7 | 74,8 / 75,4 | 73,70 % | 67,06 % | 70,38 % (+-1,37) | 98,9 % | 183,7 / 1.196,3 tok/s |
| W4A16-GPTQ (g=64) | 17,51 GiB | 63,2 / 54,8 | 71,2 / 68,4 | 78,4 / 65,6 | 75,6 / 79,0 | 72,10 % | 66,93 % | 69,52 % (+-1,37) | 97,7 % | 208,7 / 1.396,5 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 26,37 GiB de pesos en disco para FP8-Dynamic; en vLLM se recomienda reservar memoria adicional para KV cache. Con --max-model-len 32768 y batch pequeno, el consumo total puede superar los 30 GiB.
- GPUs recomendadas: NVIDIA H100 80GB (usada en la evaluacion), L40S, RTX 5090 (32 GiB) para la version FP8. Para GPUs de 24 GiB (RTX 3090, RTX 4090, L4) la model card recomienda la variante W4A16-GPTQ (17,51 GiB).
- Cabe en GPU de consumo: si, en RTX 5090 (32 GiB) con FP8; en RTX 4090 o 3090 (24 GiB) se debe usar W4A16-GPTQ o la version GGUF oficial.
- Opciones de despliegue: vLLM (stock, sin flags de cuantizacion, con --dtype bfloat16 --max-model-len 32768); llama.cpp, Ollama y LM Studio mediante la version GGUF oficial de NbAiLab.
- Latencia y throughput: en H100 80GB, BS=1 183,7 tok/s y BS=8 1.196,3 tok/s para FP8-Dynamic; el modelo BF16 alcanza 201,6 y 1.126,3 tok/s respectivamente. El throughput en batch 8 es ligeramente superior en FP8, mientras que en batch 1 el BF16 es algo mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NorEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Borealis 2 26B-A4B FP8-Dynamic (este repo) | 25,8 B (MoE, ~4 B activos) | 32.768 | 70,38 % (global) | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B BF16 (base) | 25,8 B (MoE, ~4 B activos) | 32.768 | 71,14 % (global) | nb-license-1.0 | Hugging Face |
| Borealis 2 26B-A4B W4A16-GPTQ | 25,8 B (MoE, ~4 B activos) | 32.768 | 69,52 % (global) | nb-license-1.0 | Hugging Face, vLLM |
| Borealis 2 26B-A4B GGUF (oficial NbAiLab) | 25,8 B (MoE, ~4 B activos) | no disponible | no disponible | nb-license-1.0 | Hugging Face, llama.cpp/Ollama |

No se dispone de comparacion con modelos noruegos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una version preview y no esta alineado en seguridad (not safety-aligned), segun advierte la model card; puede generar contenido inapropiado sin filtros adicionales.
- Riesgo de alucinacion: NorTruthfulQA en bokmal es 74,8, lo que indica margen de mejora en veracidad factual; no debe usarse como fuente unica en dominios sensibles.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: el modelo esta orientado a noruego (bokmal y nynorsk); su rendimiento en castellano u otros idiomas no esta evaluado.
- Restricciones de licencia: nb-license-1.0 es Apache 2.0 con restricciones adicionales para uso de prensa y datos noruegos; es necesario revisar la model card del modelo base antes de un uso comercial.
- La cuantizacion FP8 introduce una perdida de retencion del 1,1 % respecto a BF16; en tareas de nynorsk con pocos ejemplos (57-95 en algunos splits) el error estandar es de +-1,37 puntos, por lo que diferencias pequenas entre variantes no son concluyentes.
- El rendimiento en batch 1 es ligeramente inferior al BF16 (183,7 frente a 201,6 tok/s), lo que puede importar en escenarios de baja concurrencia.
- El tag pipeline aparece como no disponible; la libreria declarada es compressed-tensors y el despliegue recomendado es vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philippyt/borealis2-26b-a4b-FP8-Dynamic
- Modelo base: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview
- Version GGUF oficial: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview-gguf
- NorEval v1.3 (University of Oslo / LTG): https://github.com/ltgoslo/noreval/releases/tag/v1.3
- Repositorio NorEval: https://github.com/ltgoslo/noreval
- Licencia nb-license-1.0: https://huggingface.co/NbAiLab/borealis2-26b-a4b-preview
