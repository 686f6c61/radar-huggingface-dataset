# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Qwen3.5-2B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs. El modelo base es un transformer multimodal de Qwen (familia Qwen3.5) orientado a generacion de texto y comprension de imagen y texto, con 2B parametros de escala. Esta version reduce el checkpoint a 2,575 GB mediante cuantizacion de pesos en grupos de 16 con OBS/GPTQ, manteniendo los pesos de vision y el proyector en BF16.

La relevancia de esta ficha es practica: demuestra el estado del arte en cuantizacion de 4 bits para modelos pequenos con capacidad multimodal, y ofrece una alternativa con perdida de calidad medida frente a GGUF Q4_K_M. El autor reporta una divergencia muy temprana respecto a BF16 en generacion greedy (1 y 4 tokens coincidentes en dos prompts), lo que supone una advertencia importante para uso en produccion.

La licencia es Apache 2.0, heredada de la revision upstream fijada. El modelo esta pensado para servir con vLLM y aceleracion nativa W4A4 en hardware Blackwell, aunque el autor valido el checkpoint en Hopper con un kernel weight-only FP4 y activaciones BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2B (escala del modelo base Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones BF16) y NVFP4 W4A4 (pesos y activaciones FP4 simuladas); pesos en grupos de 16 con OBS/GPTQ; vision y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tags: transformers, safetensors, modelopt) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.5-2B en la revision 15852e8c1636. No se ha reentrenado: los pesos originales se comprimen a FP4 mediante GPTQ con objetivo OBS, agrupando 16 pesos por grupo de cuantizacion. Los pesos de la torre de vision y el proyector multimodal se mantienen en BF16, de modo que la perdida de precision se concentra en las capas lineales del lenguaje.

La innovacion tecnica principal es el uso de NVFP4, el formato de 4 bits de NVIDIA, con dos variantes: W4A16 (solo pesos en FP4, activaciones BF16) y W4A4 (activaciones tambien en FP4 con escalas calibradas). El autor valido el checkpoint con vLLM 0.34.0 sobre NVIDIA Hopper usando `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16; la aceleracion nativa W4A4 requiere NVIDIA Blackwell. No se detallan datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Comprension de imagen y texto (image-text-to-text), con torre de vision y proyector conservados en BF16.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-2B, no documentadas de forma especifica en esta model card.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Despliegue de un asistente conversacional ligero en GPUs Blackwell: la variante W4A4 aprovecha la aceleracion nativa FP4 para reducir el coste por token en entornos de atencion al cliente con turnos cortos.
- Procesamiento de documentos con imagen y texto en el borde: al conservar vision en BF16, el modelo puede extraer informacion de capturas o formularios en pipelines donde el presupuesto de VRAM es reducido.
- Prototipado rapido de aplicaciones multimodales: el checkpoint cabe en 2,575 GB, lo que permite iterar en una sola GPU consumer de gama alta.
- Servicio con vLLM en infraestructura Hopper existente: el kernel weight-only FP4 permite evaluar el modelo sin migrar a Blackwell, aceptando el coste de calidad documentado.
- Comparacion de estrategias de cuantizacion: util como referencia para medir KL y acuerdo top-1 frente a GGUF Q4_K_M en tareas de chat y texto held-out.
- Generacion de texto en entornos con restricciones de memoria: la reduccion a 4 bits facilita ejecutar el modelo junto a otros servicios en la misma GPU.
- Evaluacion de robustez de cuantizacion: los datos de divergencia greedy permiten estudiar el impacto de FP4 en tareas sensibles a la precision.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. La media pondera por igual WikiText-2, chat y texto held-out. Las puntuaciones W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2,575 GB | 0,022088 | 92,66% | 0,026934 | 91,99% | 0,030744 | 91,41% | 0,026589 | 23/33 + 5/7 |
| Xylolabs NVFP4-W4A4 | 2,575 GB | 0,076977 | 86,19% | 0,081912 | 86,47% | 0,099339 | 83,92% | 0,086076 | 23/33 + 3/7 |

Comparativa adicional del autor: W4A16 obtuvo 28/40 con KL medio 0,026589, frente a llama.cpp Q4_K_M con 26/40 y KL medio 0,045358. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB solo para pesos; el total depende de la longitud de contexto y del cache KV, no documentado.
- GPU recomendadas: NVIDIA Blackwell para aceleracion nativa W4A4; NVIDIA Hopper validada por el autor con kernel weight-only FP4 y activaciones BF16.
- GPU consumer: el tamano de pesos permite ejecutarlo en GPUs consumer con al menos 6-8 GB de VRAM, aunque la aceleracion FP4 nativa depende de la generacion de la GPU.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; compatibilidad con llama.cpp, Ollama o TGI no confirmada para este formato NVFP4.
- Latencia y throughput: no disponibles; el autor solo indica que genero texto coherente en dos prompts greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | 2B (escala) | no disponible | NVFP4 W4A16 / W4A4 | Apache 2.0 | Hugging Face, 116 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| GGUF Q4_K_M del mismo base (referencia del autor) | 2B | no disponible | Q4_K_M | Apache 2.0 | no disponible |

El autor situa la variante W4A16 por encima de Q4_K_M en calidad medida (28/40 frente a 26/40 y KL medio 0,026589 frente a 0,045358). No se dispone de comparativas con otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia temprana respecto a BF16 en generacion greedy: solo 1 y 4 tokens coincidentes en los dos prompts probados, lo que indica riesgo de degradacion en tareas sensibles a la precision.
- La variante W4A4 pierde calidad de forma notable: KL medio 0,086076 frente a 0,026589 en W4A16, y top-1 de 83,92% en held-out.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper se ejecuta con kernel weight-only y activaciones BF16.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion inherente a modelos de 2B, agravado por la cuantizacion a 4 bits.
- La longitud de contexto no esta documentada en esta model card; el ejemplo de servicio limita a 1024 tokens.
- Licencia Apache 2.0 heredada de la revision upstream fijada; conviene verificar los avisos incluidos antes de uso comercial.
- Recuento de parametros sin verificar por el autor; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
