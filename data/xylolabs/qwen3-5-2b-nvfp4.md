# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Qwen3.5-2B-NVFP4 es una cuantización de precisión NVFP4 (FP4 de 4 bits con escalas de bloque, formato de NVIDIA) del modelo multimodal Qwen/Qwen3.5-2B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 de Alibaba Qwen y, según los tags del repositorio, es un modelo image-text-to-text, es decir, acepta entradas de imagen y texto. La cuantización reduce el peso del checkpoint a 2,575 GB frente a los aproximadamente 4,5 GB que ocuparía en BF16, manteniendo la visión y el proyector en BF16.

El interés de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de 2.274 millones de parámetros en hardware con memoria limitada; por otro, ilustra el estado del arte en cuantización de pesos con GPTQ por bloques y escalas de 16 pesos. La licencia Apache 2.0 del modelo base se hereda en esta revisión cuantizada.

No se dispone de información sobre el proceso de entrenamiento del modelo base, sus datos, su longitud de contexto nativa ni sus benchmarks originales en la información proporcionada. Los datos de precisión que sí se aportan son métricas de divergencia respecto a BF16, no benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa max-model-len 1024) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada); pesos de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 con capacidad de procesar imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de esta revisión es la cuantización: Xylolabs aplica Full-Hessian Block-OBS junto con GPTQ intra-bloque con grupos de 16 pesos, generando pesos NVFP4 mediante ModelOpt. La visión y el proyector se mantienen en BF16 para preservar la calidad multimodal. En vLLM 0.34.0 sobre NVIDIA Hopper se ejecuta con `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16; la aceleración nativa W4A4 requiere NVIDIA Blackwell. La model card advierte que, en dos prompts greedy, el número de tokens coincidentes antes de divergir respecto a BF16 fue de 1 y 4 respectivamente, lo que indica una fidelidad de generación limitada en esa prueba concreta.

## Capacidades

- Generación de texto conversacional y continuaciones de texto.
- Procesamiento de imagen y texto (pipeline image-text-to-text según los tags).
- Cuantización FP4 con dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 simulada (activaciones FP4 con escalas calibradas).
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un modelo multimodal de 2B en GPUs con poca memoria: el checkpoint de 2,575 GB permite cargar el modelo completo en tarjetas de 8 GB o incluso menos con overhead de activaciones reducido, útil para prototipos de visión-lenguaje.
- Servicio de inferencia con vLLM: el comando documentado `vllm serve Xylolabs/Qwen3.5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024` permite levantar un endpoint compatible con la API de OpenAI para pruebas de integración.
- Evaluación de cuantización en pipelines de investigación: sirve como caso de estudio para medir la divergencia KL y la coincidencia top-1 frente a BF16 en WikiText-2, chat y texto held-out.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 2B con licencia Apache 2.0, se puede integrar en demos de chat sin coste de licencia y con requisitos de hardware modestos.
- Experimentación con aceleración FP4 en Blackwell: la variante W4A4 permite probar kernels nativos de 4 bits en GPUs de nueva generación para medir throughput frente a W4A16.
- Fine-tuning o destilación sobre el modelo base: al publicarse el modelo base Qwen3.5-2B por separado, se puede usar esta versión cuantizada como referencia de calidad para comparar adaptaciones posteriores.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización respecto a BF16 (self-KL y coincidencia top-1), no benchmarks de capacidad como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 2,575 GB | 0,022088 | 92,66% | 0,026934 | 91,99% | 0,030744 | 91,41% | 0,026589 | 23/33 + 5/7 |
| NVFP4-W4A4 | 2,575 GB | 0,076977 | 86,19% | 0,081912 | 86,47% | 0,099339 | 83,92% | 0,086076 | 23/33 + 3/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,575 GB; con overhead de activaciones y caché KV, se puede estimar un consumo de 3-4 GB en W4A16 y algo menos en W4A4.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; no se confirma compatibilidad con GPUs de consumo en la información disponible.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | 2,27B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de 2B cuantizadas en FP4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base sin cuantizar, que ofrece mayor fidelidad pero mayor huella de memoria. No se dispone de información sobre otras cuantizaciones NVFP4 del mismo modelo para comparar.

## Limitaciones y advertencias

- La model card reporta divergencia temprana en generación greedy respecto a BF16 (1 y 4 tokens coincidentes en dos prompts), lo que sugiere que la fidelidad de generación puede ser baja en algunos casos pese a los buenos valores de KL y top-1.
- La aceleración nativa W4A4 solo está disponible en NVIDIA Blackwell; en Hopper se ejecuta W4A16 con activaciones BF16.
- El ejemplo de despliegue limita la longitud de contexto a 1024 tokens; no se confirma la longitud de contexto nativa del modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia de la revisión upstream fijada (commit 15852e8c1636).
- Al ser una cuantización de un modelo multimodal, las capacidades de visión pueden degradarse de forma distinta a las de texto; la model card indica que visión y proyector se mantienen en BF16, pero no aporta métricas específicas de visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión upstream fijada: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/BENCHMARKS.md
