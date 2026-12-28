# Xylolabs/Nemotron-3-Nano-4B-NVFP4

## Resumen

Nemotron-3-Nano-4B-NVFP4 es una cuantización en NVFP4 (formato de 4 bits de NVIDIA) del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. Se trata de un SLM (small language model) de 4.000 millones de parámetros entrenado desde cero por NVIDIA, diseñado como modelo unificado para tareas de razonamiento y no razonamiento, con la particularidad de que puede generar una traza de razonamiento antes de la respuesta final, controlable mediante prompt de sistema.

La versión NVFP4 reduce el peso de los pesos de 7,95 GB (BF16) a 4,09 GB, manteniendo en BF16 las capas de atención y Mamba (11, 12, 16, 17, 23, 24, 31 y 32), todas las convoluciones, los embeddings y el `lm_head`. Está pensada para servirse en vLLM con `--quantization modelopt_fp4` y ocupa un nicho claro: despliegue de un modelo con arquitectura híbrida Mamba-attention en GPUs de 8 GB o en dispositivos como DGX Spark con pérdidas mínimas de calidad.

Su relevancia actual radica en que combina una arquitectura híbrida (tag `nemotron_h`), cuantización de 4 bits nativa con aceleración en hardware Blackwell/Hopper y una licencia abierta de NVIDIA que permite uso comercial bajo condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + atención (`nemotron_h`), transformer con capas SSM Mamba |
| Parametros totales | 4B (modelo base: NVIDIA-Nemotron-3-Nano-4B-BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (según nota de hardware de la model card; caché de 0,5 GB para 32K) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), con capas críticas en BF16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (4,1 GB en repo) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3-Nano-4B-BF16, un SLM entrenado desde cero por NVIDIA entre diciembre de 2025 y enero de 2026, con fecha de corte de datos de septiembre de 2024. La arquitectura es híbrida: combina capas de atención con capas Mamba (state space models), según el tag `nemotron_h` y la mención explícita a "attention and Mamba layers" en la model card. El modelo base fue comprimido desde NVIDIA-Nemotron-Nano-9B-v2.

La cuantización NVFP4 de Xylolabs aplica 4 bits a la mayoría de matrices de pesos, dejando en BF16 las capas de atención y Mamba 11, 12, 16, 17, 23, 24, 31 y 32, todas las convoluciones, los embeddings y el `lm_head`, para preservar la calidad en las partes más sensibles de la red. No se detalla en la información disponible la composición del dataset de entrenamiento, si hubo RLHF o DPO, ni innovaciones de entrenamiento específicas.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento controlable: puede generar traza de razonamiento antes de la respuesta final, o responder directamente si se configura así, con ligera pérdida de precisión en prompts difíciles.
- Razonamiento multi-paso y tareas que requieren planificación intermedia.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: la model card incluye un quickstart orientado a agentes de código que lanzan el modelo en vLLM, pero no se detallan capacidades de agente específicas.
- Capacidades de visión o audio: no disponible.
- Servido optimizado en vLLM con cuantización `modelopt_fp4`.

## Casos de uso

- Asistente conversacional de bajo coste en GPU de 8 GB: el modelo cuantizado ocupa 4,1 GB de pesos más 0,5 GB de caché para 32K de contexto, lo que permite servir un chatbot multi-turno en tarjetas consumer.
- Razonamiento con traza auditable: activando el modo de razonamiento vía system prompt, puede usarse en tareas de análisis donde se requiere inspeccionar el proceso intermedio antes de la respuesta final.
- Generación de código en pipelines de CI/CD: al servirse en vLLM con API compatible con OpenAI, se integra en flujos automatizados de revisión o generación de código con contexto de hasta 32K tokens.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer información de manuales, contratos o informes extensos sin troceado agresivo.
- Despliegue en edge o dispositivos NVIDIA DGX Spark: la model card reporta funcionamiento en DGX Spark con cuantización de pesos y activaciones (W4A4) con perplejidad de 18,6 en WikiText-2 frente a 18,0 en BF16, lo que lo hace viable en hardware compacto.
- Evaluación de cuantizaciones y benchmarking interno: útil como referencia para comparar pérdidas de calidad entre W4A16, W4A4 y BF16 en tareas de chat y texto general.
- Servicio de generación de texto por lotes (batch) en una H200: con `--max-num-seqs 64` se logra un despliegue con múltiples secuencias paralelas aprovechando la reducción de memoria de la cuantización.

## Benchmarks y rendimiento

La model card reporta divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,09 GB | 0,01069 | 0,01228 | 0,01463 | 0,01253 | 94,39% |
| Xylolabs NVFP4 (W4A4) | 4,09 GB | 0,03469 | 0,03355 | 0,04125 | 0,03650 | 90,17% |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 18,3 | 35,2 |
| BF16, NVIDIA H200 | - | 18,0 | 35,0 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 18,6 | 36,1 |
| BF16, NVIDIA DGX Spark | - | 18,0 | 35,0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos de 4,1 GB más caché de 0,5 GB para un contexto de 32K, más los buffers de vLLM; la model card recomienda planificar una GPU de 8 GB.
- GPU recomendadas: NVIDIA H200 (configuración validada con vLLM 0.35.0 y `--max-num-seqs 64`), NVIDIA DGX Spark con cuantización W4A4.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más (la model card indica "plan for an 8 GB GPU"), aunque el valor por defecto de 1.024 secuencias en vLLM no cabe en GPUs pequeñas porque cada secuencia paralela necesita su propio bloque de caché Mamba.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code` es la vía documentada; otros runtimes (llama.cpp, Ollama, TGI) no están mencionados en la información disponible.
- Latencia y throughput: no disponible; solo se indica que con `--max-num-seqs 64` arranca en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-NVFP4 | 4B | 32K | NVFP4 (W4A16/W4A4) | NVIDIA Nemotron Open Model License | 4,09 GB, solo vLLM |
| NVIDIA Nemotron-3-Nano-4B-BF16 | 4B | 32K | BF16 | NVIDIA Nemotron Open Model License | 7,95 GB, base de esta cuantización |
| NVIDIA-Nemotron-Nano-9B-v2 | 9B | no disponible | no disponible | NVIDIA Nemotron Open Model License | Modelo del que se comprimió el 4B |

No hay más modelos comparables detallados en la información proporcionada; las alternativas de 4B de otros fabricantes no aparecen en los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo puede heredar sesgos del dataset de entrenamiento de NVIDIA con corte en septiembre de 2024.
- Riesgo de alucinación: no cuantificado en la model card; como todo SLM de 4B con modo de razonamiento activable, los prompts complejos pueden requerir razonamiento explícito para mantener precisión.
- Limitaciones de contexto o idioma: no se especifica el conjunto de idiomas soportados; el contexto es de 32K tokens, y cada secuencia paralela adicional consume un bloque de caché Mamba.
- Restricciones de licencia: NVIDIA Nemotron Open Model License (`other`), con términos enlazados en la model card; revisar antes de uso comercial.
- Caveats de producción: la cuantización W4A4 degrada más la calidad (top-1 90,17% frente a 94,39% en W4A16), por lo que la elección de modo debe evaluarse según el caso de uso. El modelo depende de `--trust-remote-code` y de vLLM con soporte `modelopt_fp4`; no es portable a runtimes sin esa bandera sin reconversión.
- El tag de cuantización indica "8-bit" en los metadatos de Hugging Face, lo que contradice el NVFP4 (4 bits) de los pesos; verificar antes de asumir el formato real en producción.
- Los parámetros del modelo no están verificados por Hugging Face ("Alcance del recuento de parámetros sin verificar"): no inferir VRAM de ese recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Run guide de Xylolabs: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-nvfp4/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Blog/benchmarks adicionales del repo: BENCHMARKS.md, accuracy-by-size.csv (en el repositorio del modelo)
- Página de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Colección de datasets de postentrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Papers referenciados en los tags (arXiv): 2511.16664, 2504.03624, 2512.20856, 2512.20848, 2412.02595
