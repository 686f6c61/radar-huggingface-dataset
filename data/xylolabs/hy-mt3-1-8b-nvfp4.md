# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo Tencent Hy-MT3-1.8B, publicada por Xylolabs. El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`) y está orientado a generación de texto conversacional. Esta versión cuantizada reduce el peso del checkpoint a 1,363 GB, lo que facilita su despliegue en GPUs con poca memoria.

La cuantización se ha realizado con ModelOpt empleando OBS/GPTQ en grupos de 16 pesos, con escalas globales FP4 compartidas en las proyecciones fusionadas por vLLM. El resultado es un checkpoint de pesos FP4 que, en configuraciones W4A16 (activaciones en BF16), mantiene una calidad cercana al modelo original, mientras que la variante W4A4 (activaciones FP4 simuladas) presenta mayor degradación.

Es relevante para quienes necesitan servir un modelo de 1,8B en hardware limitado con vLLM, ya que permite aceleración nativa W4A4 en NVIDIA Blackwell y ejecución weight-only FP4 en Hopper. La licencia Apache 2.0 del modelo base se mantiene en esta revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1,8B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la config de ejemplo usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada), grupos de 16 pesos, ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt FP4 para transformers/vLLM) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de aproximadamente 1,8B parámetros. Esta revisión no reentrena el modelo: aplica cuantización post-entrenamiento con ModelOpt usando OBS/GPTQ sobre grupos de 16 pesos, generando pesos FP4 con escalas compartidas en las proyecciones fusionadas por vLLM. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni procesos de RLHF/DPO en la información proporcionada.

La innovación técnica destacable es el uso de NVFP4 con kernel `HummingNvFp4LinearKernel` en vLLM 0.34.0 sobre NVIDIA Hopper para GEMM weight-only FP4 con activaciones BF16, y la posibilidad de aceleración nativa W4A4 en Blackwell. La model card reporta coherencia de texto en dos prompts greedy, con 3 y 7 tokens coincidentes antes de divergir respecto a BF16.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno (tag `conversational`).
- Inferencia cuantizada en FP4 con vLLM mediante `--quantization modelopt_fp4`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes o multi-step reasoning: no disponible.
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Servicio de chat de bajo coste en GPU Hopper: desplegar con `vllm serve Xylolabs/Hy-MT3-1.8B-NVFP4 --quantization modelopt_fp4` para conversaciones multi-turno con un checkpoint de 1,363 GB, reduciendo huella de memoria frente al modelo BF16.
- Prototipado en estaciones con poca VRAM: al ocupar menos de 1,4 GB en pesos, permite iterar sobre prompts y flujos conversacionales en GPUs modestas antes de escalar.
- Evaluación de pipelines de cuantización: útil como referencia para comparar W4A16 frente a W4A4 (KL y top-1 reportados) en tareas de generación.
- Integración en endpoints compatibles: el tag `endpoints_compatible` facilita exponer el modelo detrás de APIs tipo OpenAI para aplicaciones internas.
- Aceleración en Blackwell: en hardware NVIDIA Blackwell se puede aprovechar la ruta W4A4 nativa para mayor throughput, aceptando la degradación de calidad documentada.
- Baseline de investigación en cuantización FP4: sirve para estudiar el impacto de grupos de 16 pesos y escalas globales en proyecciones fusionadas sobre la calidad de un transformer denso de 1,8B.

## Benchmarks y rendimiento

Datos reportados en la model card (KL y top-1 frente a BF16; media con igual peso para WikiText-2, chat y texto held-out):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 1,363 GB | 0,046486 | 88,48% | 0,046118 | 89,36% | 0,079130 | 86,68% | 0,057245 | 18/33 |
| NVFP4-W4A4 | 1,363 GB | 0,139770 | 80,06% | 0,139092 | 82,09% | 0,217663 | 78,52% | 0,165509 | 19/33 |
| llama.cpp Q4_K_M (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 0,066252 | 19/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 1,363 GB; con activaciones BF16 y overhead de vLLM, se recomienda al menos 4-6 GB de VRAM para contexto corto.
- GPU recomendadas: NVIDIA Hopper (H100/H200) para weight-only FP4 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer en la información disponible; el soporte documentado se limita a Hopper y Blackwell.
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; no se documenta soporte para llama.cpp, Ollama o TGI en esta revisión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1,8B | no disponible | NVFP4 (safetensors) | apache-2.0 | Cuantización FP4 para vLLM |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base sin cuantizar |
| llama.cpp Q4_K_M del mismo base | 1,8B | no disponible | GGUF | apache-2.0 | Referencia de cuantización 4 bits en la model card (KL medio 0,066252) |

## Limitaciones y advertencias

- La variante W4A4 presenta degradación notable de calidad (KL medio 0,165509 frente a 0,057245 en W4A16); usar W4A16 si la fidelidad es crítica.
- La aceleración nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo se dispone de weight-only FP4.
- El ejemplo de despliegue limita `--max-model-len 1024`; no se confirma la longitud de contexto real del modelo base.
- Solo se documenta coherencia en dos prompts greedy (3 y 7 tokens coincidentes antes de divergir de BF16), lo que es una validación muy limitada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados no documentados; no asumir multilingüismo sin verificar el modelo base.
- Licencia Apache 2.0 heredada del modelo base, pero conviene revisar los avisos incluidos en el repositorio antes de uso comercial.
- El recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: no disponible como enlace directo en la información proporcionada.
