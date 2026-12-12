# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de Qwen/Qwen3.5-27B, el modelo multimodal de la familia Qwen3.5 desarrollado por el equipo Qwen de Alibaba. La cuantización la firma Xylolabs y está específicamente optimizada para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), no para GPU convencionales. Emplea un esquema de coma flotante por bloques (block-floating-point) en formato bfloat4_b para las capas DeltaNet, de atención y MLP, manteniendo el resto de pesos en bf16 o float32.

El modelo resuelve un problema de despliegue concreto: llevar un LLM multimodal de 27.781 millones de parámetros (unos 27,8 B) a hardware de inferencia de Tenstorrent con un tamaño empaquetado de 20,6 GB y una divergencia media de KL de 0,0254 respecto al checkpoint BF16 de referencia. Es relevante para equipos que trabajan con aceleradores Tensix y necesitan un modelo de razonamiento y visión de gama media-alta sin depender de CUDA.

La información disponible es limitada: la model card se centra en el proceso de cuantización y el formato de pesos, y no detalla el entrenamiento original del modelo base ni publica resultados de benchmarks de tareas en esta ficha. Los datos de arquitectura del modelo base (contexto, composición del dataset, técnicas de alineación) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, con capas DeltaNet); pesos cuantizados en formato Tensix tile |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en capas DeltaNet, atención y MLP; resto en bf16/float32; empaquetado en tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`tensix_pack.json`, `quant4.json`); descomprimible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal de la familia Qwen3.5, orientado a agentes multimodales nativos según la cita del blog oficial. La model card de esta cuantización menciona capas DeltaNet junto con atención y MLP, lo que sugiere una arquitectura híbrida con componentes de atención lineal o de estado recurrente, aunque la información proporcionada no detalla la proporción ni la disposición exacta de esas capas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica de esta ficha es la cuantización BFP4 para Tensix: los pesos de DeltaNet, atención y MLP se almacenan como bfloat4_b (bloque de coma flotante de 4 bits) en tiles nativos de la NPU, mientras que el resto de tensores se mantienen en bf16 o float32. El resultado es un checkpoint de 20,6 GB con una divergencia media de KL de 0,0254 frente al BF16. El formato empaquetado conserva los valores del grid sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0). Requiere tensix-runner e4361257 o posterior; también puede descomprimirse a bf16 con `tensix_bfp.packed` para su uso en Transformers.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5-27B.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): acepta imágenes junto con instrucciones textuales.
- Capacidades de código y matemáticas propias de la familia Qwen3.5, aunque no se detallan en esta ficha.
- Soporte multilingüe limitado a inglés y coreano según los metadatos de la model card.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Posibilidad de descomprimir a bf16 para ejecución en Transformers con GPU convencionales.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en aceleradores Tenstorrent: despliegue de un modelo de 27,8 B en NPU Wormhole o Blackhole usando tensix-runner, adecuado para entornos que ya operan hardware Tensix y quieren evitar CUDA.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o formularios combinados con instrucciones en inglés o coreano.
- Prototipado de asistentes visuales en laboratorio: al ocupar 20,6 GB empaquetados, cabe en configuraciones de memoria moderadas de NPU y sirve para validar flujos de visión-lenguaje antes de escalar.
- Evaluación de cuantización BFP4: útil como referencia para medir el impacto de bfloat4_b (KL media 0,0254 frente a BF16) en tareas propias antes de adoptar el formato en producción.
- Investigación en eficiencia de hardware: permite comparar el rendimiento de un mismo modelo en Tensix frente a GPU, descomprimiendo a bf16 y ejecutándolo en Transformers.
- Generación de texto en inglés y coreano: tareas de redacción, resumen o respuesta a preguntas en esos dos idiomas, con la ventaja del bajo coste de memoria del formato empaquetado.
- Integración en pipelines de agentes multimodales: el modelo base está orientado a agentes nativos, por lo que puede encadenar pasos de percepción visual y razonamiento, siempre que el runtime Tensix lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la divergencia de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia media KL frente a BF16 | 0,0254 |
| Tamano empaquetado | 20,616 GB |
| Parametros totales | 27.781.427.952 |

## Requisitos de hardware

- VRAM o memoria de NPU estimada: 20,6 GB para el checkpoint BFP4 empaquetado; la descompresión a bf16 requiere aproximadamente el doble (unos 55 GB en bf16 para 27,8 B de parámetros).
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- GPU consumer: no es el destino de este checkpoint; para GPU convencionales habría que descomprimir a bf16 y usar Transformers, lo que excede la VRAM de la mayoría de tarjetas consumer (una RTX 4090 de 24 GB no basta para bf16 completo).
- GPU de datacenter para la versión descomprimida: A100 80 GB o H100 80 GB en bf16; no confirmado en la información disponible.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; Transformers tras descomprimir con `tensix_bfp.packed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | 27,8 B | no disponible | BFP4 empaquetado Tensix | apache-2.0 | NPU Tensix |
| Qwen/Qwen3.5-27B (base) | 27,8 B | no disponible | safetensors bf16 | apache-2.0 | GPU/CPU |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 27,8 B | no disponible | 4-8 bits | apache-2.0 | GPU/CPU |

La comparación con alternativas de otros fabricantes (Llama, Mistral, Gemma de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está empaquetado para Tensix y no carga directamente en Transformers sin descomprimir; requiere tensix-runner e4361257 o posterior.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0254 frente a BF16, lo que puede degradar tareas sensibles a precisión fina.
- Idiomas soportados limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado.
- No se publican benchmarks de tareas, por lo que no hay evidencia cuantitativa de calidad en MMLU, código o matemáticas para esta versión cuantizada.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; no se detallan mitigaciones en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos respecto al modelo base.
- El signo del cero no se preserva en el empaquetado (-0.0 se carga como +0.0), detalle menor pero relevante para reproducibilidad exacta.
- Actualizaciones recientes eliminaron la carpeta desempaquetada `bfp4/`; solo queda `bfp4-packed/`, lo que obliga a descomprimir si se necesita bf16.
- El modelo tiene solo 111 descargas y 0 likes en el momento de la consulta, con adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/LICENSE
