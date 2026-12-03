# Vxtzq/Crowd-v2

## Resumen

Crowd-v2 es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Vxtzq dentro del proyecto comunitario CrowdGPT, una iniciativa de entrenamiento distribuido en la que distintos participantes aportan cómputo para entrenar un modelo compartido. El modelo cuenta con aproximadamente 1.000 millones de parámetros y una ventana de contexto de 2048 tokens, y se distribuye con pesos parcialmente entrenados como parte de la infraestructura de entrenamiento colectivo.

La relevancia de esta ficha radica en su carácter experimental: no se trata de un modelo listo para producción, sino de una definición de arquitectura y un formato de pesos pensados para que los clientes de CrowdGPT los descarguen y continúen entrenando. La model card indica explícitamente que el modelo está en fase de preentrenamiento (con 11.000 millones de tokens procesados según la información publicada) y que no debe esperarse una generación de texto plenamente coherente.

El repositorio ocupa 387 GB y utiliza licencia MIT, lo que facilita su inspección y reutilización. Su interés principal es técnico: documenta una arquitectura con Grouped-Query Attention, RoPE, SwiGLU y un módulo de memoria llamado Engram, además de servir como banco de pruebas para pipelines de entrenamiento distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, con Grouped-Query Attention, RoPE y SwiGLU |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16: `model_bf16.safetensors`, `engram_bf16.safetensors`) |
| Idiomas soportados | `ia` (interlingua, segun metadatos de Hugging Face) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), con `custom_code` |
| Vocabulario | 151.669 tokens |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion | 16 (4 cabezas KV) |
| Dimension de cabeza | 96 |
| Dimension MLP | 2560 |
| Weight tying | Si |
| Modulo Engram | 350M parametros en CPU, 227.865 buckets |
| Inicializacion | Distribucion normal, sigma = 0,02 |

## Arquitectura y entrenamiento

Crowd-v2 es un transformer decoder-only de 24 capas y 1536 dimensiones ocultas, con 16 cabezas de atencion y 4 cabezas KV (ratio de repeticion 4:1), atencion causal con `scaled_dot_product_attention`, codificacion posicional rotatoria (RoPE con theta 10.000) y capas MLP con activacion SwiGLU. Emplea LayerNorm y weight tying entre la capa de embedding y la de salida. La innovacion mas destacable es el modulo Engram, una tabla de embeddings dispersa de 227.865 buckets y 350 millones de parametros que reside en CPU y actua como memoria asociativa de n-gramas, calculando indices hash a partir de tokens previos y actuales.

El entrenamiento es de tipo comunitario y distribuido: la model card indica 11.000 millones de tokens procesados hasta la fecha y un estado de "training in progress". Los datasets declarados son openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documentan fases de RLHF, DPO ni ajuste fino supervisado, ni se detalla la composicion exacta del corpus ni la mezcla de idiomas.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial del preentrenamiento.
- Modelo base sin ajuste instructivo: no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues no verificadas; los metadatos solo declaran el idioma `ia` (interlingua).
- Memoria asociativa Engram para modelado de secuencias locales.
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Investigacion en entrenamiento distribuido: el modelo sirve como definicion de referencia y formato de pesos para que los clientes de CrowdGPT descarguen y continuen el entrenamiento de forma colectiva.
- Experimentacion con arquitecturas de memoria: el modulo Engram permite estudiar el impacto de memorias asociativas en CPU sobre el modelado de lenguaje en modelos de ~1B.
- Reproduccion de pipelines de preentrenamiento: util para validar infraestructura de datos con Ultra-FineWeb-L3 y fineweb antes de escalar a modelos mayores.
- Benchmarking de eficiencia: su tamano de 1B y contexto de 2048 lo hacen adecuado para medir throughput y latencia en configuraciones de una sola GPU.
- Docencia y formacion: el codigo de inferencia autocontenido en la model card facilita explicar atencion GQA, RoPE y SwiGLU paso a paso.
- Pruebas de integracion de `custom_code` en Hugging Face Transformers: sirve para validar la carga de pesos safetensors con arquitecturas no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (~1B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- El modulo Engram (350M parametros) reside en CPU, por lo que requiere RAM del sistema adicional (del orden de 1,4 GB en bf16 o mas si se mantiene en fp32).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) deberia ser suficiente para el transformer en bf16; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, con margen amplio para el transformer; la memoria Engram en CPU es el principal condicionante.
- Opciones de despliegue: el codigo de inferencia publicado es PyTorch nativo con `custom_code`; no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v2 | ~1B | 2048 | MIT | Preentrenamiento en curso | Hugging Face (pesos parciales) |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Entrenado (3T tokens) | Hugging Face, amplio ecosistema |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Entrenado e instructivo | Hugging Face, vLLM, Ollama |
| SmolLM2-1.7B | 1,7B | 8192 | Apache 2.0 | Entrenado e instructivo | Hugging Face, llama.cpp |

La comparacion se limita a parametros, contexto y licencia: no hay datos de benchmarks publicados para Crowd-v2 que permitan contrastar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Modelo en preentrenamiento parcial: la propia model card advierte que no debe esperarse texto coherente.
- No es un modelo instructivo: no ha pasado por RLHF, DPO ni SFT, por lo que no sigue instrucciones de forma fiable.
- Contexto limitado a 2048 tokens, muy por debajo de los estandares actuales.
- Idiomas: los metadatos solo declaran `ia`; el soporte real de castellano u otros idiomas no esta verificado.
- Riesgo elevado de alucinacion y de generar contenido sin sentido dada la fase de entrenamiento.
- El codigo de inferencia publicado se marca como obsoleto y solo para pruebas.
- El modulo Engram depende de CPU y de un esquema de hashing propio, lo que complica el despliegue en stacks estandar.
- Licencia MIT permite uso comercial, pero el estado del modelo hace inviable su uso en produccion.
- Repositorio de 387 GB: requiere espacio de almacenamiento considerable y descarga lenta.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v2
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
