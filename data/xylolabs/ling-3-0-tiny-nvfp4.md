# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas de grupo FP8 E4M3 de tamano 16) del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. El modelo base es un transformer hibrido con arquitectura bailing_hybrid que combina capas MoE (128 expertos enrutados en las capas 1 a 23) con proyecciones de atencion KDA/MLA. La cuantizacion afecta exclusivamente a las 8.832 proyecciones lineales de los expertos MoE enrutados (gate_proj, up_proj y down_proj), mientras que la capa densa 0, las proyecciones de atencion, los expertos compartidos, los routers, los embeddings y lm_head permanecen en BF16 sin perdida.

El artefacto ocupa 5,81 GB en safetensors y esta pensado para servirse con vLLM y SGLang mediante compressed-tensors (nvfp4-pack-quantized). Su relevancia radica en que reduce el peso del checkpoint a la mitad o menos respecto a BF16 manteniendo una fidelidad alta frente al checkpoint original: KL media de 0,0688 en W4A16 y 0,1327 en W4A4, con una tasa de coincidencia top-1 del 93,97 % y 91,54 % respectivamente sobre textos de evaluacion. La calibracion se realizo con OBS/GPTQ sobre un corpus bilingue, lo que mejora de forma consistente frente a la cuantizacion RTN del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido bailing_hybrid con capas MoE (128 expertos enrutados, capas 1-23) y atencion KDA/MLA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de grupo FP8 E4M3 de tamano 16, escalas globales por experto); W4A16 y W4A4; resto de capas en BF16 |
| Idiomas soportados | No disponible (calibrado con corpus bilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized) |
| Tamano del repo | 5,81 GB |
| Libreria | transformers (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny emplea una arquitectura hibrida denominada bailing_hybrid, con capas MoE de 128 expertos enrutados repartidos entre las capas 1 y 23, una capa densa en la posicion 0 y proyecciones de atencion de tipo KDA/MLA. La cuantizacion de Xylolabs convierte las 8.832 proyecciones lineales de los expertos enrutados (gate_proj, up_proj y down_proj) a FP4 E2M1, usando escalas de bloque FP8 E4M3 de grupo 16 y escalas globales unificadas de gate/up por experto. El resto de componentes se mantiene en BF16.

La calibracion se realizo con OBS/GPTQ sobre un corpus bilingue, lo que permite ajustar los pesos cuantizados frente a la perdida de precision. La evaluacion compara el checkpoint cuantizado con el BF16 original en WikiText-2, conversacion y textos reservados, midiendo divergencia KL y coincidencia top-1. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y generacion de codigo, heredados del modelo base; no hay evaluacion especifica publicada en la informacion disponible.
- Soporte de cuantizacion NVFP4 para inferencia de alto rendimiento en vLLM y SGLang.
- Capacidades multilingues: no disponibles de forma explicita; la calibracion uso un corpus bilingue.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el checkpoint se carga con `vllm serve Xylolabs/Ling-3.0-tiny-NVFP4 --trust-remote-code` y aprovecha el formato nvfp4-pack-quantized para reducir el peso en memoria a 5,81 GB, lo que permite desplegar el modelo en GPUs de gama media con mayor concurrencia.
- Despliegue en SGLang para cargas conversacionales de baja latencia: el formato compressed-tensors nvfp4 esta soportado por SGLang, adecuado para endpoints de chat con requisitos de throughput.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de KL y top-1 publicados (W4A16 y W4A4 frente a RTN) permiten usar el checkpoint como referencia en estudios de compresion de modelos MoE.
- Inferencia en entornos con VRAM limitada: al mantener en BF16 solo atencion, routers, embeddings y lm_head, el ahorro se concentra en los expertos MoE, lo que facilita servir el modelo en GPUs consumer de 24 GB o menos.
- Prototipado de aplicaciones conversacionales: el pipeline text-generation y la licencia MIT facilitan la integracion en demos y pruebas internas sin restricciones comerciales.
- Benchmark de fidelidad de cuantizacion en produccion: la comparativa W4A16 frente a W4A4 permite elegir el modo de activacion segun el equilibrio entre precision (KL 0,0688 frente a 0,1327) y velocidad.

## Benchmarks y rendimiento

Resultados de fidelidad frente al checkpoint BF16, medidos en posiciones 256..510:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83 % | 0,036230 | 95,27 % | 0,063466 | 93,97 % | 0,068815 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77 % | 0,076437 | 93,17 % | 0,131580 | 91,54 % | 0,132677 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 5,81 GB | 0,145944 | 92,76 % | 0,057845 | 93,99 % | 0,100962 | 92,66 % | 0,101584 | - |
| RTN NVFP4 mismo tamano (W4A4) | 5,81 GB | 0,230691 | 90,94 % | 0,094270 | 92,24 % | 0,158297 | 91,09 % | 0,161086 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 5,81 GB en safetensors; con overhead de activaciones, cache KV y buffers de ejecucion, se estima un consumo en torno a 8-12 GB en W4A16, aunque no hay mediciones publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. El formato NVFP4 esta orientado a GPUs con soporte de FP4 (generaciones recientes de NVIDIA), pero no se especifican modelos concretos.
- GPU consumer: por el tamano del checkpoint (5,81 GB) es probable que quepa en GPUs de 24 GB como la RTX 4090, siempre que el runtime soporte NVFP4; no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`) y SGLang. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-NVFP4 | No disponible | No disponible | NVFP4 (compressed-tensors), 5,81 GB | MIT | Cuantizacion OBS/GPTQ de Ling-3.0-tiny |
| inclusionAI/Ling-3.0-tiny | No disponible | No disponible | BF16 (original) | MIT (segun modelo base) | Checkpoint de referencia sin cuantizar |
| Xylolabs/Ling-3.0-tiny-MLX-8bit | No disponible | No disponible | MLX 8-bit | MIT | Variante para Apple Silicon |
| Xylolabs/Ling-3.0-tiny-MLX-4bit | No disponible | No disponible | MLX 4-bit | MIT | Variante para Apple Silicon |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | No disponible | No disponible | Tenstorrent Tensix | MIT | Variante para aceleradores Tenstorrent |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: KL media de 0,0688 en W4A16 y 0,1327 en W4A4 frente al BF16, con top-1 de 93,97 % y 91,54 % respectivamente.
- El modo W4A4 degrada mas la fidelidad que W4A16; para tareas sensibles a la precision conviene usar W4A16.
- Requiere `trust_remote_code` y la libreria transformers con soporte de compressed-tensors; no es compatible con runtimes que no implementen nvfp4-pack-quantized.
- El recuento de parametros del repo no esta verificado, por lo que no se debe inferir tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- El checkpoint esta calibrado con un corpus bilingue; el rendimiento en idiomas distintos del castellano o el ingles no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision upstream: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
