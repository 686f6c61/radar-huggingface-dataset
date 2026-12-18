# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es un modelo de lenguaje de tipo transformer desarrollado por CrowdGPT, un proyecto comunitario de entrenamiento distribuido de IA. Se trata de la tercera arquitectura oficial del proyecto y se distribuye con pesos parcialmente entrenados: el objetivo de la publicacion no es ofrecer un modelo listo para produccion, sino proporcionar una definicion de arquitectura y un formato de pesos comunes que los clientes de CrowdGPT puedan descargar y entrenar de forma colectiva.

El modelo ronda los 1.000 millones de parametros (1.007.787.392 exactamente), con una longitud de contexto maxima de 2048 tokens, vocabulario de 151.669 tokens y arquitectura transformer con Grouped-Query Attention, RoPE y SwiGLU. Hasta la fecha de la model card se han entrenado 62,5 mil millones de tokens sobre datasets como openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT.

Es relevante ahora porque representa un enfoque poco habitual: un modelo abierto cuyo proposito principal es servir de base para entrenamiento distribuido comunitario, con un mecanismo adicional de memoria denominado Engram que se ejecuta en CPU (350 millones de parametros en CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Grouped-Query Attention, RoPE y SwiGLU |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16: `model_bf16.safetensors` y `engram_bf16.safetensors`) |
| Idiomas soportados | "ia" (codigo de idioma declarado en la model card; no se especifica mas) |
| Licencia | GPL-3.0 (la model card menciona MIT en el cuerpo, pero el campo de licencia y los tags indican GPL-3.0) |
| Formato de pesos | safetensors (bf16) |
| Vocabulario | 151.669 tokens |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion | 16 (4 KV heads, head dim 96) |
| Dimension MLP | 2560 |
| Weight tying | Si |
| Engram (memoria) | 350M parametros en CPU, 227.865 buckets |
| Inicializacion | Distribucion normal, sigma = 0.02 |
| Tamano del repo | 925,2 GB |

## Arquitectura y entrenamiento

Crowd-v1.6 es un transformer decoder-only de ~1B parametros con atencion causal y chunked, Grouped-Query Attention (16 cabezas de query y 4 de key/value, head dimension de 96), codificacion posicional rotatoria (RoPE con theta 10000) y MLP SwiGLU con dimension intermedia de 2560. Incluye weight tying entre la capa de embedding y la de salida. La innovacion mas destacable es el modulo EngramMemory: una tabla de embeddings dispersa de 227.865 buckets y dimension 1536 (aproximadamente 350 millones de parametros) que se mantiene en CPU y se consulta mediante hashing de pares de tokens consecutivos, lo que reduce la presion de memoria en GPU.

El entrenamiento es de tipo pretraining y sigue en curso: la model card indica 62,5 mil millones de tokens procesados hasta la fecha, sobre los datasets openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, ni se detalla la composicion exacta del dataset. Los pesos se inicializan con una normal de sigma 0.02 y se distribuyen parcialmente entrenados para que los clientes de CrowdGPT contribuyan computo al entrenamiento colectivo.

## Capacidades

- Generacion de texto autoregresiva basica (modelo en fase de pretraining).
- Razonamiento y coherencia limitados: la propia model card advierte que no debe esperarse texto muy coherente en el estado actual.
- Soporte de conversacion (tag `conversational`), aunque sin datos de calidad reportados.
- Capacidad multilingue no documentada (idioma declarado: "ia").
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de pensamiento.
- Mecanismo Engram de memoria asociativa por hashing de pares de tokens en CPU.

## Casos de uso

- Entrenamiento distribuido comunitario: el caso de uso principal es servir como punto de partida para que los clientes de CrowdGPT descarguen los pesos y contribuyan computo al entrenamiento colectivo de la siguiente version.
- Investigacion sobre arquitecturas con memoria externa: el modulo Engram (350M parametros en CPU con hashing de pares de tokens) permite estudiar tecnicas de memoria asociativa y su impacto en modelos de ~1B.
- Experimentacion academica con pretraining parcial: util para estudiar la evolucion de las capacidades linguisticas a lo largo de un entrenamiento (checkpoints intermedios de 62,5B tokens).
- Prototipado de infraestructura de inferencia: el codigo de inferencia incluido (PyTorch puro con `scaled_dot_product_attention` y carga de safetensors) sirve para validar pipelines antes de usar modelos mayores.
- Pruebas de cuantizacion y despliegue en CPU/GPU: al ser un modelo de ~1B con pesos bf16 y un modulo CPU, es un banco de pruebas para tecnicas de offload y cuantizacion.
- Base para fine-tuning experimental: aunque los pesos son parciales, pueden usarse como inicializacion para experimentos de ajuste en dominios concretos.
- Evaluacion de licencias y distribucion comunitaria: caso de estudio sobre modelos GPL-3.0 en ecosistemas abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 2 GB para el transformer (~1B parametros); el modulo Engram (350M parametros) se ejecuta en CPU y no consume VRAM.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para el transformer en bf16; se puede ejecutar en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: el codigo de inferencia publicado es PyTorch puro con `safetensors` y `transformers` (solo tokenizer); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el tamano del repo es de 925,2 GB, por lo que el almacenamiento en disco para descargar el repositorio completo es considerable; conviene descargar solo los archivos de pesos necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.6 | ~1B | 2048 | GPL-3.0 | Pretraining en curso | Hugging Face |
| Llama 3.2 1B | 1,24B | 8192 | Llama 3.2 Community License | Entrenado y alineado | Hugging Face |
| Gemma 2 2B | 2,6B | 8192 | Gemma Terms of Use | Entrenado y alineado | Hugging Face |
| Qwen2.5 1.5B | 1,54B | 32768 | Apache 2.0 | Entrenado y alineado | Hugging Face |

La comparativa directa de rendimiento no es posible porque Crowd-v1.6 no publica benchmarks y se encuentra en pretraining parcial. Frente a los modelos de su misma categoria (~1-2B), Crowd-v1.6 tiene un contexto mas corto (2048 frente a 8192 o 32768) y carece de alineacion documentada, pero su enfoque de entrenamiento distribuido y su modulo Engram lo diferencian.

## Limitaciones y advertencias

- Estado de entrenamiento: los pesos estan parcialmente entrenados; la model card advierte explicitamente que no debe esperarse texto muy coherente.
- Contexto limitado a 2048 tokens, inferior a modelos comparables de ~1B.
- Sin datos de benchmarks ni evaluaciones publicadas.
- Idioma declarado "ia", sin documentacion sobre cobertura multilingue real.
- Inconsistencia de licencia: la model card menciona MIT en el cuerpo, pero el campo de licencia y los tags indican GPL-3.0; para uso comercial hay que verificar y asumir la GPL-3.0, que impone obligaciones de copyleft.
- Sin documentacion de alineacion (RLHF/DPO), por lo que el riesgo de alucinacion y salidas incoherentes es alto.
- Codigo de inferencia marcado como "for testing only" y sujeto a deprecacion.
- Tamano del repositorio de 925,2 GB, con posible impacto en almacenamiento y ancho de banda.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Vxtzq/CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
