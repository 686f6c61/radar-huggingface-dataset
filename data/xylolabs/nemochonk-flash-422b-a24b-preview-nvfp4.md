# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-NVFP4 es una cuantizacion en NVFP4 del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, realizada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de la familia Mistral 5 Preview, con 422,1B de parametros totales y 24,1B activos, disenado para cargas de trabajo agenticas y de programacion en produccion. El modelo original fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

La version cuantizada reduce el peso del checkpoint a 269,85 GB repartidos en 13 shards de safetensors, aplicando FP4 E2M1 a los expertos MoE enrutados (36 capas troncales MoE, la capa MTP con 512 expertos por capa y 4 bloques FFN densos) con escalas de bloque FP8 E4M3 de grupo 16, mientras que la torre de vision, embeddings, cabeza de salida, bloques de atencion, routers, proyecciones latentes, layer norms y expertos compartidos permanecen en BF16. Su relevancia radica en que permite servir un modelo frontera de 422B en hardware Blackwell con una degradacion de calidad medida y documentada (KL medio de 0,0033 en W4A16 y 0,0302 en W4A4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atencion GDP y DSA; incluye capa MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, group_size=16); variantes W4A16_NVFP4 y W4A4_NVFP4; tambien disponible en GGUF, MLX 4-bit y Tenstorrent Strata |
| Idiomas soportados | no disponible (evaluacion en ingles y coreano segun la model card) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

El modelo original es un transformer de mezcla de expertos con 422,1B de parametros totales y 24,1B activos, lo que reduce el coste de inferencia frente a modelos densos de tamano comparable. Incorpora bloques de atencion GDP y DSA, una capa MTP (multi-token prediction) con 512 expertos por capa, 36 capas MoE troncales y 4 bloques FFN densos. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens. Soporta entrada multimodal de texto e imagen con salida de texto.

El preentrenamiento se realizo conjuntamente con NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea FP4 E2M1 para los pesos de los expertos enrutados con escalas de bloque FP8 E4M3 de grupo 16 y escalas globales calibradas de pesos y activaciones; el resto de componentes permanece en BF16. Se ofrecen dos variantes: W4A16_NVFP4 (pesos en 4 bits, activaciones en 16 bits) y W4A4_NVFP4 (pesos y activaciones en 4 bits).

## Capacidades

- Generacion de texto y razonamiento con multiples niveles de esfuerzo (low, high, max; por defecto high).
- Programacion y tareas de codigo, con especial enfasis en cargas agenticas segun la model card.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Soporte de tool calling y uso de herramientas en flujos multi-paso.
- Razonamiento agentico de largo horizonte y tareas multi-paso.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no detalladas en la informacion disponible; la evaluacion de la cuantizacion incluye texto en ingles y coreano.

## Casos de uso

- Copilotos de programacion: el modelo puede integrarse en entornos de desarrollo para autocompletado, refactorizacion y generacion de pruebas, aprovechando su rendimiento en codigo y su soporte de tool calling para invocar herramientas del IDE.
- Flujos agenticos multi-paso: con 1M tokens de contexto y niveles de esfuerzo configurables, es adecuado para agentes que mantienen sesiones largas, descomponen tareas y llaman a herramientas externas.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas sin fragmentacion agresiva.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar APIs de consulta de pedidos o cuentas mediante function calling.
- Procesamiento de imagenes con salida textual: extraccion de informacion de capturas, diagramas o documentos escaneados combinada con razonamiento textual.
- Automatizacion de pipelines de CI/CD: generacion y revision de codigo con invocacion de herramientas para ejecutar pruebas, consultar registros o abrir pull requests.
- Investigacion y prototipado: evaluacion de modelos frontera en entornos con GPU Blackwell, con la ventaja de un checkpoint cuantizado de menor huella.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta evaluaciones medidas en NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16, sobre WikiText-2, Mistral v15 chat y texto reservado en ingles y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003742 | 0,002165 | 0,003993 | 0,003300 | 97,43% | 97,87% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,040011 | 0,013878 | 0,036830 | 0,030240 | 92,61% | 93,90% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card upstream menciona el Artificial Analysis Intelligence Index como seccion, pero sin valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 269,85 GB en pesos, por lo que se requiere un minimo de esa capacidad mas margen para KV cache y activaciones; con 1M de contexto el KV cache puede ser considerable.
- GPU recomendadas segun la model card upstream: 8x H100, 4x H200, 2x B200 o 2x B300. La cuantizacion NVFP4 esta pensada para GPU Blackwell (4x NVIDIA B200 o NVIDIA H200 segun la seccion de uso).
- No cabe en GPU de consumo (RTX 4090 o similares) debido al tamano del checkpoint.
- Opciones de despliegue: vLLM con la imagen Mistral5-NemoChonk-Preview (comando `vllm serve Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 --tokenizer-mode mistral`); los metadatos de cuantizacion estan en `params.json` nativo, sin necesidad de flag `--quantization`. Existen formatos GGUF, MLX 4-bit y Tenstorrent Strata para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-NVFP4 (esta ficha) | 422,1B | 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (safetensors NVFP4, GGUF, MLX 4-bit, Strata) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (upstream) | 422,1B | 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otros modelos frontera open-weight de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion de calidad medible: el Mean KL pasa de 0,0033 (W4A16) a 0,0302 (W4A4), con caida de Top-1 de 97,43% a 92,61% en WikiText-2. Para tareas sensibles a la precision, la variante W4A16 es preferible.
- La model card upstream indica que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el caveat general de modelos generativos.
- Idiomas soportados: no detallados; la evaluacion de la cuantizacion solo cubre ingles y coreano.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (license: other), con atribucion requerida en NOTICE; es necesario revisar los terminos del archivo LICENSE.md para uso comercial.
- El despliegue requiere hardware de datacenter (H100, H200, B200, B300) y no es viable en GPU de consumo.
- El contexto de 1M tokens implica un KV cache elevado que debe dimensionarse en produccion.

## Enlaces

- Hugging Face (cuantizacion NVFP4): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Formato GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Formato MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Formato Tenstorrent Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Repositorio de serving vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
