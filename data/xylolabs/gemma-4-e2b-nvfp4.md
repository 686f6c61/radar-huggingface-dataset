# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

gemma-4-E2B-NVFP4 es una cuantizacion de precision NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo google/gemma-4-E2B, publicada por Xylolabs. El objetivo es reducir el peso en memoria del checkpoint original manteniendo una fidelidad alta respecto al modelo en BF16, de modo que pueda servirse en GPUs NVIDIA con soporte para kernels FP4. El checkpoint resultante ocupa unos 7,97 GB y conserva el pipeline de generacion de texto multimodal (image-text-to-text) del modelo base.

La cuantizacion se ha construido con ModelOpt, empleando Full-Hessian Block-OBS e GPTQ intra-bloque con grupos de 16 pesos. Las proyecciones de atencion y los pesos de vision y del proyector se mantienen en BF16, por lo que la perdida de precision se concentra en las capas lineales del transformer. El modelo base declara 5.123.178.051 parametros en el repo, aunque el nombre "E2B" sugiere una variante con parametros activos reducidos; no se dispone de datos adicionales sobre su arquitectura interna.

La relevancia practica de esta ficha es que documenta un checkpoint cuantizado de una familia reciente (Gemma 4) con licencia Apache 2.0, lo que permite uso comercial sin las restricciones de la licencia Gemma original. No obstante, el autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) y la unica metrica de calidad disponible es la divergencia KL frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa max-model-len 1024) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); vision, proyector y proyecciones de atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un modelo multimodal de la familia Gemma 4 que acepta imagen y texto como entrada y genera texto. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) sobre el checkpoint en el commit 433813a66963. La build aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque, usando grupos de 16 pesos, y conserva en BF16 los pesos de vision, el proyector y las proyecciones de atencion. El resultado son pesos NVFP4 empaquetados en safetensors compatibles con ModelOpt.

La innovacion tecnica principal es el uso de NVFP4, un formato de 4 bits con escalas por bloque pensado para aceleracion nativa en Blackwell. En Hopper, el autor indica que vLLM 0.34.0 ejecuto el checkpoint con el kernel `HummingNvFp4LinearKernel` en modo weight-only (W4A16, activaciones BF16); la aceleracion W4A4 real requiere NVIDIA Blackwell. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Gemma 4.
- Entrada multimodal imagen-texto: el checkpoint mantiene los pesos de vision y el proyector en BF16.
- Razonamiento y codigo: capacidades propias del modelo base; no se documentan resultados especificos.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas del repo esta vacio.
- Modo thinking: no documentado en esta ficha.

## Casos de uso

- Despliegue multimodal en produccion con requisitos de memoria ajustados: el checkpoint de 7,97 GB permite servir un modelo imagen-texto en una sola GPU con menos VRAM que la version BF16, usando vLLM con `--quantization modelopt_fp4`.
- Inferencia de bajo coste en Blackwell: en GPUs con soporte W4A4 nativo se puede aprovechar la aceleracion FP4 para aumentar el throughput en tareas de generacion de texto a gran escala.
- Procesamiento de documentos con imagen: al conservar vision en BF16, el modelo puede extraer texto y describir contenido de imagenes en pipelines de digitalizacion.
- Prototipado e investigacion: al ser Apache 2.0, sirve para experimentar con cuantizacion FP4 y comparar fidelidad frente al modelo original.
- Asistentes conversacionales de contexto corto: el ejemplo de servicio con `max-model-len 1024` encaja en chatbots de turnos breves donde prima el ahorro de memoria.
- Evaluacion de tecnicas de cuantizacion: util como referencia para medir divergencia KL y acuerdo top-1 frente a BF16 en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad frente al modelo BF16 (self-KL), no benchmarks de tarea.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Media KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 7,969 GB | 0,032452 | 92,21% | 0,031859 | 92,10% | 0,036862 | 91,68% | 0,033725 | 21/28 |
| NVFP4-W4A4 | 7,969 GB | 0,079591 | 87,64% | 0,080679 | 87,74% | 0,088403 | 87,39% | 0,082891 | 21/28 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 8 GB solo para pesos; con cache KV y overhead de servicio, se recomienda al menos 12-16 GB para contextos cortos.
- GPUs recomendadas: NVIDIA Hopper (H100) para W4A16 con vLLM 0.34.0; NVIDIA Blackwell para aceleracion W4A4 nativa.
- GPU de consumo: cabe en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090) para inferencia basica, aunque la aceleracion FP4 nativa no esta disponible en Ada.
- Despliegue: vLLM con `--quantization modelopt_fp4`; compatibilidad con llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 | 5.123 M | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (BF16) | 5.123 M | no disponible | BF16 | licencia Gemma | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 5.123 M | no disponible | GGUF (Q4, Q5...) | Apache 2.0 segun release GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la media KL de 0,0337 (W4A16) y 0,0829 (W4A4) implica divergencia respecto a BF16, con acuerdo top-1 del 91,7% y 87,4% respectivamente.
- Solo 21 de 28 respuestas greedy coinciden con el modelo BF16, lo que puede afectar a tareas sensibles a la precision.
- La aceleracion W4A4 requiere Blackwell; en Hopper solo hay modo weight-only.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base en esta ficha.
- El campo de idiomas esta vacio en el repo; no se puede confirmar cobertura multilingue.
- Aunque la licencia declarada es Apache 2.0, el autor indica que proviene del release GGUF de Xylolabs; conviene verificar los terminos del modelo base google/gemma-4-E2B antes de uso comercial.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del checkpoint.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir estas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Commit del modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Model card upstream: https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
