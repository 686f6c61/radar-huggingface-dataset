# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es una cuantización en formato NVFP4 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos por token, perteneciente a la familia Mistral 5 Preview y desarrollado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. Acepta texto e imagen como entrada y genera texto como salida.

El modelo base está pensado para ofrecer capacidades de nivel frontera con un coste de inferencia reducido gracias a sus 6.700 millones de parámetros activos, y una ventana de contexto de 1 millón de tokens que habilita flujos agénticos extensos y procesamiento de documentos largos. La versión NVFP4 de Xylolabs comprime los pesos de los expertos MoE a FP4 E2M1 con escalas de bloque FP8 E4M3 (group_size=16) y escalas globales calibradas, reduciendo el repositorio a 65,62 GB en 4 shards de safetensors y permitiendo el despliegue en una única GPU Blackwell (H200, B200 o DGX Spark de 128 GB).

Es relevante ahora porque combina tres factores poco habituales en un mismo paquete: contexto de 1M tokens, entrada multimodal y una cuantización NVFP4 lista para producción en GPUs Blackwell, con metadatos de `compressed-tensors` en el `params.json` nativo para que vLLM no requiera flag de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas densas y capa MTP; bloques de atención GDP y DSA |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (compressed-tensors `nvfp4-pack-quantized`, group_size=16); pesos FP4 E2M1 con escalas de bloque FP8 E4M3; resto en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card upstream); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (4 shards, 65,62 GB); también GGUF, MLX-4bit, MLX-3bit, MLX-2bit y Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos. La cuantización NVFP4 de Xylolabs aplica FP4 E2M1 a todos los expertos MoE enrutados: 28 capas MoE del tronco, la capa MTP (512 expertos por capa) y 4 bloques FFN densos. Las escalas son FP8 E4M3 por bloque de 16 elementos, con escalas globales de pesos y activaciones calibradas. Permanecen en BF16 el tower de visión, los embeddings de tokens, la cabeza de salida, los bloques de atención (GDP y DSA), los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no-expertos de la capa MTP.

El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition, siendo el primer modelo de esa colaboración. El checkpoint upstream nativo emplea precisión MXFP4. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262.000 tokens. El modelo incorpora un mecanismo de esfuerzo de razonamiento configurable (low, high, max; por defecto high) que permite ajustar el tiempo de respuesta frente a la precisión por petición.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Capacidades multilingües en aproximadamente 50 idiomas.
- Generación de código y tareas de resumen y traducción, según el uso previsto declarado en la model card upstream.
- Soporte de tool calling y function calling no documentado explícitamente en la información disponible.
- Modo de razonamiento multi-paso con esfuerzo ajustable, orientado a tareas complejas.
- Capacidades de agente y flujos multi-paso habilitadas por el contexto de 1M tokens (mencionadas en la model card upstream).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncar y con un coste de inferencia reducido por los 6,7B parámetros activos.
- Generación de código en producción: puede integrarse en pipelines de CI/CD y asistentes de desarrollo, aprovechando el modo de esfuerzo de razonamiento configurable para equilibrar latencia y precisión según la tarea.
- Procesamiento de documentos largos: análisis, resumen y extracción de información de contratos, informes o libros completos de hasta 1M tokens en una sola pasada, sin necesidad de chunking agresivo.
- Copilotos multimodales: interpretación de capturas de pantalla, diagramas o imágenes junto con texto de contexto, útil en herramientas de soporte técnico o análisis de interfaces.
- Flujos agénticos multi-paso: sesiones extensas de agentes que requieren mantener estado y contexto a lo largo de muchas iteraciones, facilitado por la ventana de 1M tokens y el razonamiento multi-paso.
- Traducción y localización: cobertura de aproximadamente 50 idiomas para traducción de contenido y localización de productos en entornos de alto volumen.
- Investigación y fine-tuning local: desarrolladores e investigadores pueden ejecutar y ajustar un modelo de nivel frontera en una única GPU Blackwell (H200, B200 o DGX Spark de 128 GB).

## Benchmarks y rendimiento

Evaluación medida en NVIDIA H200 frente al checkpoint upstream nativo MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto inglés/coreano reservado (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 65,62 GB | 0,003309 | 0,002268 | 0,003373 | 0,002984 | 97,20% | 97,66% | 7/7 |
| Xylolabs W4A4_NVFP4 | 65,62 GB | 0,026479 | 0,017560 | 0,033938 | 0,025992 | 92,34% | 92,86% | 6/7 |

La variante W4A16_NVFP4 presenta una divergencia KL media de 0,002984 y un Top-1 del 97,20% en WikiText-2, mientras que W4A4_NVFP4 muestra una divergencia mayor (Mean KL 0,025992) y un Top-1 del 92,34%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 65,62 GB en 4 shards; se recomienda una GPU con al menos 80 GB de VRAM para cargar los pesos en memoria.
- GPU recomendadas: 1x NVIDIA H200, 1x B200 o 1x DGX Spark de 128 GB (GPUs Blackwell). El modelo base requiere 1x H100 o 1x H200 en FP8.
- Cabe en GPU consumer: no disponible; el tamaño de 65,62 GB supera la VRAM de las GPUs consumer habituales (RTX 4090 con 24 GB).
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview en GPUs Blackwell. El comando de servicio es `vllm serve Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4 --tokenizer-mode mistral`; los metadatos de cuantización residen en el `params.json` nativo (`compressed-tensors`), por lo que no se requiere flag `--quantization`. También hay formatos GGUF, MLX-4bit, MLX-3bit, MLX-2bit y Strata publicados por el mismo autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B / 6,7B | 1M tokens | Texto e imagen entrada, texto salida | Mistral 5 Ecosystem Open-Weight License | Hugging Face (NVFP4, GGUF, MLX, Strata) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (upstream) | 95,2B / 6,7B | 1M tokens | Texto e imagen entrada, texto salida | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MXFP4 + BF16) |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B / 6,7B | 1M tokens | Texto e imagen entrada, texto salida | Mistral 5 Ecosystem Open-Weight License | Hugging Face (GGUF) |

La comparativa se limita a variantes de cuantización del mismo modelo base; no se dispone de información sobre modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; la model card upstream advierte que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Limitaciones de contexto o idioma: la lista concreta de idiomas no está disponible; se indica aproximadamente 50 idiomas soportados.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (license: other); es necesario revisar el archivo LICENSE.md y la atribución en NOTICE antes de uso comercial.
- Caveats para producción: la cuantización NVFP4 requiere GPUs Blackwell (H200, B200 o DGX Spark de 128 GB) y el fork de vLLM Mistral5-NemoChonk-Preview; la variante W4A4_NVFP4 presenta mayor degradación de precisión (Mean KL 0,025992) frente a W4A16_NVFP4 (Mean KL 0,002984). El modelo es una versión Preview, por lo que su estabilidad y soporte a largo plazo pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Fork de vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
