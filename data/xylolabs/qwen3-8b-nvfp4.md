# Xylolabs/Qwen3-8B-NVFP4

## Resumen

Qwen3-8B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs. El checkpoint conserva la arquitectura y los pesos del modelo base (8.190.735.360 parametros) pero comprime las proyecciones lineales a FP4 con escalas globales compartidas entre proyecciones fusionadas por vLLM, reduciendo el repositorio a 6,4 GB frente a los aproximadamente 16 GB del modelo en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 8B con calidad cercana al original en GPUs NVIDIA Hopper y, con aceleracion nativa W4A4, en Blackwell. El autor documenta una divergencia de solo 0,030 de KL media frente a BF16 en WikiText-2, chat y texto reservado, con un 93-94 % de coincidencia top-1, lo que sitúa la cuantizacion por delante de un GGUF Q4_K_M estandar en su propia evaluacion.

El modelo hereda la licencia Apache 2.0 del upstream y esta pensado para despliegue en produccion con vLLM mediante el flag `--quantization modelopt_fp4`. No es un modelo nuevo: es un artefacto de compresion, por lo que sus capacidades son las del Qwen3-8B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos cuantizados NVFP4 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones BF16) y NVFP4 W4A4 (pesos y activaciones FP4 simuladas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt), integrable en transformers y vLLM |

## Arquitectura y entrenamiento

El checkpoint parte de la revision `b968826d9c46` de Qwen/Qwen3-8B y aplica cuantizacion post-entrenamiento con ModelOpt. El build emplea Full-Hessian Block-OBS combinado con GPTQ intra-bloque en grupos de 16 pesos; las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, lo que evita desalineaciones al ejecutar kernels fusionados. No hay reentrenamiento ni ajuste fino: es una compresion calibrada sobre el modelo original.

El autor reporta que vLLM 0.34.0 ejecuto el checkpoint en NVIDIA Hopper usando `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16. La aceleracion nativa W4A4 (pesos y activaciones en FP4) requiere hardware NVIDIA Blackwell. En las pruebas de generacion greedy, el modelo produjo texto coherente en dos prompts, con 8 y 0 tokens coincidentes respectivamente antes de divergir del BF16, un dato que conviene interpretar con cautela.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del Qwen3-8B base.
- Razonamiento y matematicas: el modelo upstream soporta modos de razonamiento; esta cuantizacion no altera esa capacidad mas alla de la perdida por compresion.
- Generacion de codigo: capacidad del modelo base, sin garantias adicionales por parte del cuantizador.
- Tool calling y function calling: disponible en la medida en que lo soporte el Qwen3-8B original.
- Capacidades multilingues: no documentadas en la informacion proporcionada para esta cuantizacion.
- Modo thinking: el modelo base emplea etiquetas think; esta ficha no verifica su comportamiento tras la cuantizacion.
- Sin vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue de un asistente conversacional en produccion con vLLM: el checkpoint se sirve con `--quantization modelopt_fp4` y reduce el footprint de pesos a 6,4 GB, lo que permite alojar el modelo en una GPU de 24 GB con margen para cache KV.
- Servicio de inferencia de bajo coste en Hopper: el kernel `HummingNvFp4LinearKernel` con activaciones BF16 ofrece una via de ejecucion estable sin necesidad de hardware Blackwell.
- Evaluacion de pipelines de cuantizacion: util como referencia para comparar NVFP4 frente a GGUF Q4_K_M en tareas de generacion, dado que el autor publica metricas de KL y coincidencia top-1.
- Prototipado rapido en una sola GPU consumer: los 6,4 GB de pesos caben en tarjetas de 16 GB o 24 GB, lo que facilita entornos de desarrollo sin clústeres multi-GPU.
- Generacion de texto por lotes con contexto moderado: el ejemplo de servicio limita a 1024 tokens, adecuado para resumenes, clasificacion y respuestas cortas donde la fidelidad al BF16 es alta (93-94 % top-1).
- Base para experimentos de aceleracion W4A4: en Blackwell permite probar kernels de activaciones FP4 con una penalizacion de KL documentada (0,083 media) frente a W4A16 (0,030).
- Integracion en stacks compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere uso en plataformas de inferencia gestionada que acepten checkpoints ModelOpt.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las metricas W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 6,397 GB | 0,028690 | 93,18 % | 0,029141 | 94,80 % | 0,033022 | 93,20 % | 0,030284 | 31/33 + 7/7 |
| Xylolabs NVFP4-W4A4 | 6,397 GB | 0,079699 | 88,52 % | 0,081698 | 91,04 % | 0,088966 | 88,53 % | 0,083454 | 30/33 + 7/7 |

El autor indica que W4A16 obtuvo 38/40 en su criterio de evaluacion con KL media de 0,030284, frente a 38/40 y 0,043833 de un llama.cpp Q4_K_M estandar. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 6,4 GB solo de pesos; con cache KV y overhead de vLLM, se recomienda al menos 12-16 GB para contextos moderados.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU consumer: los pesos caben en tarjetas de 16 GB (RTX 4080, RTX 5070 Ti) y 24 GB (RTX 4090, RTX 5090), siempre que el soporte de NVFP4 en el runtime sea compatible.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` es la via documentada; transformers como libreria declarada. No se menciona soporte en llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8,19B | no disponible | NVFP4 W4A16 / W4A4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (BF16) | 8,19B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| GGUF Q4_K_M de Qwen3-8B (referencia del autor) | 8,19B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. En la evaluacion del autor, el NVFP4 W4A16 supera al Q4_K_M en KL media (0,030 frente a 0,044) con el mismo criterio de respuestas greedy (38/40).

## Limitaciones y advertencias

- Perdida de fidelidad medible: la KL media de 0,030 en W4A16 y 0,083 en W4A4 implica divergencia respecto al BF16, especialmente en generaciones largas; el autor reporta solo 8 y 0 tokens coincidentes en dos prompts greedy antes de divergir.
- Aceleracion nativa W4A4 limitada a Blackwell: en Hopper se ejecuta W4A16 con activaciones BF16, con menor ganancia de rendimiento.
- Dependencia de runtime: requiere vLLM 0.34.0 o superior con soporte `modelopt_fp4`; otros motores no estan documentados para este checkpoint.
- Contexto no verificado: el ejemplo de servicio usa 1024 tokens; no se confirma el comportamiento a contextos largos tras la cuantizacion.
- Idiomas no documentados: la model card no especifica cobertura linguistica para esta cuantizacion.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la compresion; no hay evaluacion de factualidad en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo para esta cuantizacion; se heredan los del Qwen3-8B original.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar los avisos incluidos que acreditan al modelo upstream y a Xylolabs.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion independiente es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio del modelo: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4/blob/main/BENCHMARKS.md
