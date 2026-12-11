# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

gemma-4-E2B-NVFP4 es una cuantización de precisión NVFP4 (FP4 de 4 bits) del modelo multimodal google/gemma-4-E2B, desarrollada por Xylolabs. El modelo base pertenece a la familia Gemma 4 de Google y, según la nomenclatura "E2B", corresponde a una variante de la familia con parámetros efectivos reducidos, aunque el checkpoint cuantizado declara 5.123.178.051 parámetros totales en sus safetensors. Se trata de un modelo image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto.

El objetivo de esta publicación es ofrecer una versión de 4 bits del modelo original que reduzca el espacio en disco y el ancho de banda de memoria manteniendo una fidelidad alta respecto al BF16 de referencia. El autor reporta una divergencia KL media de 0,033725 en la variante W4A16 y de 0,082891 en W4A4 sobre tres conjuntos de evaluación (WikiText-2, chat y texto reservado), con una tasa de respuestas greedy idénticas de 21 sobre 28.

Es relevante porque combina un modelo multimodal de la familia Gemma 4 con un esquema de cuantización moderno (ModelOpt NVFP4) orientado a GPUs NVIDIA Blackwell, e incluye una comparación explícita frente a llama.cpp Q4_K_M. El repositorio ocupa 8,0 GB y se publica bajo licencia Apache 2.0 heredada de la revisión fijada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas no disponibles |
| Parametros totales | 5.123.178.051 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 W4A16 y W4A4 (ModelOpt); pesos de visión y proyector en BF16; proyecciones de atención en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantización NVFP4 empaquetada) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento desde cero. Se construye sobre la revisión fijada `433813a66963` de google/gemma-4-E2B mediante ModelOpt NVFP4, con un procedimiento de Full-Hessian Block-OBS combinado con GPTQ intra-bloque y grupos de 16 pesos. Las proyecciones de atención, los pesos de visión y el proyector se mantienen en BF16, de modo que la cuantización afecta principalmente a las capas lineales del decoder de lenguaje.

La inferencia se validó con vLLM 0.34.0 sobre hardware NVIDIA Hopper usando el kernel `HummingNvFp4LinearKernel` para GEMM FP4 con activaciones BF16 (weight-only). La aceleración nativa W4A4 requiere NVIDIA Blackwell. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card upstream, no incluida en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el decoder de lenguaje del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de visión y proyector preservados en BF16.
- Cuantización de pesos en 4 bits con fidelidad medida frente a BF16 (KL media 0,033725 en W4A16).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema transformers.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal en GPUs Blackwell con aceleración W4A4: el esquema NVFP4 está pensado para explotar la aceleración nativa de FP4 en Blackwell, lo que permite servir el modelo con menor huella de memoria que el BF16 equivalente.
- Inferencia en memoria reducida con vLLM: el checkpoint se sirve con `--quantization modelopt_fp4`, adecuado para entornos donde el presupuesto de VRAM es ajustado pero se dispone de Hopper o superior.
- Procesamiento de documentos con imagen y texto: al conservar visión y proyector en BF16, el modelo puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con métricas de KL y top-1 frente a llama.cpp Q4_K_M, útil para equipos que comparan esquemas de compresión antes de adoptar uno.
- Prototipado de asistentes conversacionales: con el ejemplo de servicio a 1024 tokens de contexto máximo, sirve para pruebas de conversación multi-turno de ventana corta.
- Integración en pipelines con transformers: al ser compatible con la librería transformers y con endpoints, puede incorporarse en flujos de generación de texto existentes sin reescribir la infraestructura.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (KL y top-1 frente a BF16; respuestas greedy idénticas sobre 28):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 7,969 GB | 0,032452 | 92,21% | 0,031859 | 92,10% | 0,036862 | 91,68% | 0,033725 | 21/28 |
| Xylolabs NVFP4-W4A4 | 7,969 GB | 0,079591 | 87,64% | 0,080679 | 87,74% | 0,088403 | 87,39% | 0,082891 | 21/28 |

Comparación declarada: W4A16 obtuvo 21/28 con KL media 0,033725, frente a llama.cpp Q4_K_M con 20/28 y KL media 0,098845. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 7,969 GB en disco; la VRAM de inferencia será superior al incluir activaciones, caché KV y pesos en BF16 de visión, proyector y atención.
- Aceleración nativa W4A4: requiere NVIDIA Blackwell. En Hopper se ejecuta con el kernel weight-only FP4 GEMM y activaciones BF16.
- GPU recomendadas: NVIDIA Hopper (validado con vLLM 0.34.0) y Blackwell para W4A4 nativo. No hay datos de funcionamiento en GPUs consumer.
- Despliegue: vLLM (`vllm serve Xylolabs/gemma-4-E2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`); también transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL media | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/gemma-4-E2B-NVFP4 (W4A16) | 5.123.178.051 | no disponible | NVFP4 W4A16 | 0,033725 | apache-2.0 |
| Xylolabs/gemma-4-E2B-NVFP4 (W4A4) | 5.123.178.051 | no disponible | NVFP4 W4A4 | 0,082891 | apache-2.0 |
| llama.cpp Q4_K_M (referencia del autor) | no disponible | no disponible | Q4_K_M | 0,098845 | no disponible |
| google/gemma-4-E2B (BF16 upstream) | no disponible | no disponible | BF16 | referencia | no disponible |

## Limitaciones y advertencias

- Es una cuantización de 4 bits: introduce degradación medible (KL media 0,033725 en W4A16 y 0,082891 en W4A4; top-1 del 92,21% y 87,64% respectivamente), por lo que no es equivalente bit a bit al BF16.
- La aceleración nativa W4A4 solo está disponible en NVIDIA Blackwell; en otras arquitecturas se ejecuta como weight-only, con menor ventaja de rendimiento.
- El ejemplo de servicio limita el contexto a 1024 tokens; la longitud de contexto real del modelo base no se especifica en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin consultar la model card upstream.
- Riesgo de alucinación y sesgos: inherentes al modelo base; no se documentan mitigaciones específicas en esta publicación.
- Licencia Apache 2.0 heredada de la revisión fijada; conviene verificar los términos del modelo upstream antes de uso comercial.
- El repositorio tiene pocas descargas (73) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E2B-NVFP4](https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4)
- [Modelo base: google/gemma-4-E2B (revisión fijada)](https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53)
- [Model card upstream](https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md)
- [BENCHMARKS.md del repositorio](./BENCHMARKS.md)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
