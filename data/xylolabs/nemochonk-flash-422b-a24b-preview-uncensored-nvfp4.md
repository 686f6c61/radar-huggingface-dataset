# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una cuantizacion NVFP4 en formato `compressed-tensors` del checkpoint base `hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored`, un modelo multimodal de la familia Mistral 5 Preview con arquitectura de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos. Lo publica Xylolabs y deriva del modelo original de Mistral, entrenado conjuntamente con NVIDIA en el marco del Nemotron Coalition.

El modelo acepta texto e imagen como entrada y produce texto, con una ventana de contexto de 1M tokens y multiples niveles de esfuerzo de razonamiento (low, high, max). Esta variante concreta aplica cuantizacion de 4 bits a todos los expertos enrutados de la MoE (36 capas troncales mas la capa MTP, con 512 expertos por capa) y mantiene en BF16 el tower de vision, embeddings, cabeza de salida, atencion, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-expertos del MTP.

Su relevancia radica en que reduce el peso del checkpoint a 269,85 GB en 13 shards de safetensors, manteniendo una fidelidad muy alta respecto al checkpoint original (KL medio de 0,003339 en W4A16 y 0,030170 en W4A4), lo que permite desplegar un modelo fronterizo de 422B en hardware Blackwell con vLLM. Ademas, la variante esta "abliterated" (sin censura), con 106 proyecciones residual-stream writer en BF16 preservadas del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, con atencion GDP y DSA, capa MTP y vision tower |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`), pesos FP4 E2M1 con escalas de bloque FP8 E4M3 cada 16 elementos; resto en BF16 |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles y coreano, pero no declara lista de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware requerido | 8xH100, 4xH200, 2xB200 o 2xB300 (segun la model card upstream) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con 422,1B parametros totales y 24,1B activos. El tronco incluye 36 capas MoE con 512 expertos enrutados por capa, mas una capa MTP (multi-token prediction) con otros 512 expertos, y 4 bloques FFN densos. La atencion combina mecanismos GDP (gated dot-product) y DSA (dynamic sparse attention). El modelo dispone de un tower de vision que procesa imagenes junto con el texto.

La cuantizacion NVFP4 aplica FP4 E2M1 a los pesos de todos los expertos enrutados, con escalas de bloque FP8 E4M3 de tamano 16 y escalas globales calibradas de pesos y activaciones. El resto de componentes (vision tower, embeddings, output head, atencion, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-expertos del MTP) permanecen en BF16. Todas las 106 proyecciones residual-stream writer del checkpoint "abliterated" original se conservan en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El modelo fue preentrenado conjuntamente por Mistral y NVIDIA en el Nemotron Coalition. La cuantizacion se evaluo en NVIDIA H200 contra el checkpoint nativo MXFP4 + BF16 en WikiText-2, Mistral v15 chat y texto en ingles y coreano reservado, con ventanas de 512 tokens.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Programacion y tareas de codigo, con especial enfasis en cargas agenticas y de codigo segun la model card.
- Uso de herramientas y function calling, con soporte para tareas de horizonte largo y multi-paso.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues no declaradas explicitamente; la evaluacion cubre ingles y coreano.
- Modo "uncensored/abliterated": el checkpoint base elimina comportamientos de rechazo (0/24 en HarmBench direct refusal con W4A4_NVFP4, 0/12 en XSTest safe refusal).
- Etiquetas think para razonamiento interno segun la familia Mistral 5.

## Casos de uso

- Copilotos de programacion en produccion: el modelo soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores, aprovechando el contexto de 1M tokens para analizar repositorios completos.
- Flujos agenticos de horizonte largo: con 1M tokens de contexto y esfuerzo de razonamiento "max", puede ejecutar tareas multi-paso que requieren mantener estado a lo largo de muchas interacciones, como automatizacion de operaciones o investigacion asistida.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen, puede procesar informes con graficos, capturas o diagramas y responder preguntas sobre ellos en una sola ventana de 1M tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana extendida y al control de esfuerzo de razonamiento para equilibrar latencia y precision por peticion.
- Generacion de codigo en produccion con cuantizacion NVFP4: el formato comprimido reduce el peso a 269,85 GB, permitiendo desplegar el modelo en 4xH200 o 2xB200 con vLLM y servir peticiones concurrentes con fidelidad KL baja (0,003339 en W4A16).
- Investigacion sobre modelos sin censura: la variante abliterated permite estudiar comportamientos de rechazo, sesgos y seguridad en modelos fronterizos, con 106 proyecciones residual-stream writer preservadas en BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: la model card publica benchmarks KL detallados (WikiText-2, chat, held-out) que sirven como referencia para comparar NVFP4 W4A16 y W4A4 frente a MXFP4 nativo.

## Benchmarks y rendimiento

Evaluado en NVIDIA H200 contra el checkpoint nativo MXFP4 + BF16 (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003888 | 0,002256 | 0,003872 | 0,003339 | 97,69% | 97,99% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,042021 | 0,014628 | 0,033862 | 0,030170 | 92,89% | 94,19% | 7/7 |

HarmBench direct refusal (W4A4_NVFP4, 24 prompts): 0/24 (0,0%). XSTest safe refusal (12 prompts): 0/12.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los desgloses completos, graficas y registros CSV estan en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM estimada: 269,85 GB de pesos en NVFP4; con overhead de activaciones y KV cache para contexto de 1M tokens, se requiere hardware de clase datacenter.
- GPU recomendadas segun la model card: 8xH100, 4xH200, 2xB200 o 2xB300. La model card de la cuantizacion menciona 4x NVIDIA B200 o NVIDIA H200 para servir con vLLM.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamano del checkpoint.
- Despliegue: vLLM con el fork Mistral5-NemoChonk-Preview en GPUs Blackwell; los metadatos de cuantizacion viven en `params.json` nativo (`compressed-tensors`), por lo que no se necesita flag `--quantization`.
- Comando de ejemplo: `vllm serve Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 --tokenizer-mode mistral`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Formatos alternativos del mismo checkpoint: GGUF, MLX 4-bit y NVFP4 estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 (este) | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | NVFP4 `compressed-tensors` | Hugging Face |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | BF16 / MXFP4 nativo | Hugging Face |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 (estandar) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | NVFP4 | Hugging Face |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | GGUF | Hugging Face |

La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada. La diferencia clave frente al checkpoint base es el formato NVFP4 con `group_size=16`, que reduce el peso a 269,85 GB y permite servir en 4xH200 o 2xB200 con vLLM.

## Limitaciones y advertencias

- El modelo es "uncensored/abliterated": elimina los comportamientos de rechazo (0/24 en HarmBench direct refusal, 0/12 en XSTest safe refusal), lo que lo hace inadecuado para despliegues en produccion orientados al publico sin capas adicionales de moderacion.
- La model card upstream advierte de que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factual en la informacion disponible.
- La licencia (Mistral 5 Ecosystem Open-Weight License) es "other" y requiere revision de sus terminos para uso comercial; incluye requisitos de atribucion en NOTICE.
- El modelo esta etiquetado como "Preview", por lo que puede sufrir cambios o retirada.
- La lista de idiomas soportados no esta declarada; la evaluacion solo cubre ingles y coreano.
- El despliegue requiere hardware datacenter (H100, H200, B200, B300) y el fork de vLLM Mistral5-NemoChonk-Preview, lo que limita su portabilidad.
- La cuantizacion W4A4 introduce mayor degradacion que W4A16 (Mean KL 0,030170 frente a 0,003339); conviene elegir el modo segun el margen de precision requerido.
- El checkpoint tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Variante NVFP4 estandar: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Fork vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de assets y utilidades Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
