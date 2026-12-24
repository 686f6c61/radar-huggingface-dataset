# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen
Nemotron-3-Nano-30B-A3B en GGUF es una cuantización Q4_K_M, distribuida por Xylolabs, del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, un LLM entrenado desde cero por NVIDIA como modelo unificado para tareas de razonamiento y no razonamiento. La base es un MoE híbrido con 23 capas Mamba-2/MoE y 6 capas de atención, con 31.570 millones de parámetros totales de los que aproximadamente 3.000 millones están activos (denominación A3B).

Esta ficha permite ejecutar el modelo con llama.cpp en hardware de consumo, mediante un archivo de 22,42 GB (Q4_K_M) y un sidecar imatrix de 55 MB. Según la model card del cuantizador, soporta 32K de contexto con 24 GB de memoria (con offload) y 32 GB sin él, y su acuerdo top-1 con los pesos BF16 medido en WikiText-2 es del 95,53 %.

Es relevante ahora porque combina inferencia de bajo coste por token (3B activos) con un contexto de 131K en el modelo original y capacidades de razonamiento configurable mediante plantilla de chat; además, NVIDIA publica los datasets de preentrenamiento y postentrenamiento, algo inusual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 23 capas Mamba-2/MoE + 6 capas de atención; 128 expertos + 1 compartido por capa MoE |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3.000 M (aprox., según denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens (modelo base); 32K recomendado en este GGUF según su model card |
| Tipos de cuantizacion | GGUF Q4_K_M (22,42 GB); sidecar imatrix de 55,326 MB |
| Idiomas soportados | Inglés (en) y coreano (ko) según los metadatos del Hub |
| Licencia | NVIDIA Nemotron Open Model License (tag Hub: `other`) |
| Formato de pesos | GGUF (`llama.cpp`), con tokenizer original y plantilla de chat |

## Arquitectura y entrenamiento
El modelo es un LLM híbrido: mezcla capas de espacio de estado Mamba-2 con capas de self-attention clásica, y sustituye las capas MLP por bloques de mezcla de expertos (128 expertos + 1 compartido por capa) en las 23 capas MoE. Este diseño reduce el coste de inferencia por token (solo ~3B parámetros activos) manteniendo la capacidad de un modelo de 30B, y aporta un coste lineal de atención para secuencias largas gracias a Mamba-2.

NVIDIA lo entrenó desde cero con una fecha de corte de datos de preentrenamiento de junio de 2025 y de postentrenamiento de noviembre de 2025. Está diseñado como modelo unificado: genera una traza de razonamiento y luego la respuesta final, y el razonamiento puede desactivarse mediante un flag en la plantilla de chat, con una ligera pérdida de precisión en prompts complejos. La model card del cuantizador menciona "etiquetas think" en la plantilla de chat. No se dispone del número de tokens de entrenamiento, la composición exacta del dataset ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional y tareas de razonamiento multi-paso, con control opcional de la traza de razonamiento mediante plantilla de chat.
- Mezcla de expertos con activación dispersa: menor cálculo por token para un modelo de 31,6B parámetros.
- Contexto largo: el modelo base declara 131.072 tokens; esta cuantización está probada hasta 32K.
- Idiomas: inglés y coreano según los metadatos del Hub.
- Compatibilidad con `llama.cpp` (build cd959ba o superior) y cliente CLI con `--jinja` para aplicar la plantilla de chat.
- Endpoints compatibles según el tag `endpoints_compatible`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es exclusivamente text-generation.

## Casos de uso
- Asistente local en GPU de 24 GB (p. ej., RTX 4090): ejecutar el GGUF Q4_K_M con `-ngl 99` y contexto de 32K permite un asistente personal privado sin depender de API.
- Atención al cliente multi-turno: con 32K tokens de ventana se pueden mantener conversaciones largas con histórico extenso y documentación adjunta, y el modo sin razonamiento reduce latencia en consultas simples.
- Agente de automatización de tareas: los 128 expertos y la mezcla dispersa reducen el coste por paso en flujos con muchas llamadas y prompts largos, adecuado para bucles de agente con contexto creciente.
- Generación y revisión de código en local: el modo razonamiento mejora la planificación en tareas de depuración; al desactivarlo se obtiene una respuesta más rápida para autocompletado.
- Traducción y asistencia bilingüe inglés-coreano: el modelo declara soporte de `en` y `ko`, útil para pipelines de traducción y documentación en esos idiomas.
- Procesamiento de documentos largos: resúmenes y extracción de información sobre contratos o informes de hasta 32K tokens en un único prompt, con cuantización que cabe en 32 GB.
- Razonamiento configurable por caso de uso: usar el flag de la plantilla de chat para activar trazas de razonamiento solo en consultas complejas y ahorrar tokens y latencia en las sencillas.
- Despliegue en entornos con `llama.cpp`: integración mediante el binario `llama-cli` o `llama-server` con `--jinja`, lo que facilita servir la API a aplicaciones internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para el modelo base. Los únicos datos de rendimiento son la fidelidad de la cuantización frente a los pesos BF16, evaluada con WikiText-2 en `llama.cpp`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 22,422 GB | 0,009271 | 95,534 % | 0,011444 | 95,363 % |

## Requisitos de hardware
- VRAM estimada: 22,4 GB de pesos en Q4_K_M; ~24 GB con la caché KV y el sidecar imatrix.
- Con 24 GB de memoria: el archivo completo entra con offload parcial de capas y contexto de 32K, según la model card del cuantizador.
- Con 32 GB: el archivo entra completo (`-ngl 99`) y contexto de 32K.
- GPU recomendadas: RTX 4090 (24 GB) con offload, RTX 5090 (32 GB) o superiores; A100/H100 disponen de margen sobrado y contexto mayor.
- Opciones de despliegue: `llama.cpp` (build cd959ba o superior) mediante `llama-cli` o `llama-server`, y el entorno de Model Zoo de Xylolabs; otros motores GGUF como Ollama no se mencionan en la información proporcionada.
- Latencia y throughput: no disponibles; el uso de 3B parámetros activos sitúa el modelo en el rango de velocidad de modelos densos de ~3B, con un coste de memoria de ~22 GB.

## Comparativa con modelos similares
No se dispone de modelos comparables con la misma arquitectura híbrida Mamba-2/MoE en la información proporcionada. La comparación se limita a la fidelidad de cuantización entre el original y la versión GGUF:

| Modelo | Parametros | Contexto | Licencia | formato |
|---|---|---:|---|---|
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,6B totales (~3B activos) | 131.072 | NVIDIA Nemotron Open Model License | safetensors (BF16) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF | 31,6B totales (~3B activos) | 32K recomendado en esta cuantización | NVIDIA Nemotron Open Model License | GGUF Q4_K_M |
| Otros modelos de 30B densos | ~30B | variable | variable | GGUF/safetensors |

## Limitaciones y advertencias
- Es una cuantización Q4_K_M: introduce una divergencia medible frente a BF16 (KL 0,009271 en WikiText-2, top-1 95,53 %), por lo que tareas sensibles a precisión (matemáticas, código exacto) pueden degradarse.
- Contexto efectivo limitado a 32K en esta cuantización, frente a los 131.072 tokens del modelo original.
- Solo inglés y coreano declarados como idiomas; no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinación habitual en modelos generativos; no se documentan mitigaciones específicas en la información proporcionada.
- Sesgos: no se documentan en la información disponible.
- Licencia "other" (NVIDIA Nemotron Open Model License): no equivale a Apache 2.0; hay que revisar el texto de la licencia y el NOTICE antes de uso comercial.
- La cuantización fue publicada por un tercero (Xylolabs) y no por NVIDIA; los datos de fidelidad son del cuantizador y no están auditados por NVIDIA.
- La model card del cuantizador cita el commit bf77c3174f68 del modelo base; conviene verificar que el GGUF corresponde a esa revisión.
- Uso de tool calling, agentes y modo de razonamiento: la documentación del cuantizador es escasa; las capacidades de agente no están verificadas en esta información.

## Enlaces
- GGUF en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Revisión del modelo base citada: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/bf77c3174f68ad409e1c2aa60daeb46e32d1c606/README.md
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-gguf/
- `llama.cpp` (build cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Paper (arXiv:2512.20848): https://arxiv.org/abs/2512.20848
- Paper (arXiv:2512.20856): https://arxiv.org/abs/2512.20856
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Página del desarrollador: https://developer.nvidia.com/nemotron
- Chat en build.nvidia.com: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Comunidad Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Ficheros de benchmark del cuantizador (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF/blob/main/BENCHMARKS.md
