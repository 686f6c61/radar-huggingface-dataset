# yuanhau/Inkling-2-Mini-S

## Resumen

Inkling-2-Mini-S es una versión cuantizada a 2 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yuanhau. Se trata de una compresión agresiva basada en cuantización trellis con codificación de desplazamiento de 16 bits (estilo QTIP) y rotaciones Kronecker Hadamard, siguiendo el enfoque del modelo trymirai/Qwen4-35B-A3B-S. El resultado reduce el peso de 19,53 GB a 8,92 GB, un factor de 2,19 veces, manteniendo el codificador visual para conservar la capacidad image-text-to-text.

El modelo conserva la arquitectura MoE del original, con expertos enrutados cuantizados a 2,0 bpw en las capas 0-19 y a 2,5 bpw en las capas 20-23, mientras que los embeddings y la cabeza de salida se mantienen a 4,0 bpw. El backbone y el codificador visual ocupan solo 2,00 GB del total. La verificación de decodificación round-trip reporta una SNR de 11,25 dB para w13 y 11,74 dB para w2.

Su relevancia radica en permitir el despliegue de un modelo multimodal MoE de aproximadamente 19,5 GB en formato original dentro de GPUs con menos VRAM, gracias a los 8,92 GB del checkpoint cuantizado. Incluye un plugin de vLLM empaquetado (inkling2_s-0.1.0) que permite servirlo directamente con `vllm serve`, lo que simplifica la puesta en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible (modelo base de ~19,53 GB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit (2,0 bpw capas 0-19, 2,5 bpw capas 20-23, 4,0 bpw embed/unembed) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis (libreria `trellis`), plugin vLLM `.whl` incluido |
| Tamano del repo | 8,92 GB (frente a 19,53 GB del original) |
| SNR de decodificacion | w13 = 11,25 dB, w2 = 11,74 dB |
| Hardware minimo | NVIDIA Ampere o superior (`sm_80+`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE multimodal de Thinking Machines, con un codificador visual (`model.visual.*`) que se preserva intacto en esta cuantizacion para mantener el soporte de imagen. La versión -S no reentrena el modelo: aplica un pipeline de cuantizacion post-entrenamiento con codificacion trellis de 16 bits tipo QTIP, combinada con rotaciones Kronecker Hadamard (`H_256 ⊗ Q_9` y `H_128 ⊗ Q_9`) para redistribuir la energia de los pesos antes de la cuantizacion.

La innovacion tecnica principal es el uso de un encoder trellis beam-Viterbi con kernels CUDA personalizados, que permite alcanzar 2 bits por peso en los expertos enrutados con una SNR verificada de decodificacion superior a 11 dB. El proceso se ejecuto en Modal con 8 GPU L40S en paralelo y un tiempo total de 2,3 minutos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text` y `conversational`).
- Comprension de imagenes: el codificador visual se conserva sin cuantizar en el backbone.
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Capacidad MoE con expertos enrutados, lo que reduce el coste de computo por token activo.
- Servido mediante vLLM con plugin dedicado (`inkling2_s`), lo que habilita inferencia batcheada y de alta concurrencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal en GPUs de gama media: los 8,92 GB del checkpoint permiten cargar el modelo en una RTX 4090 (24 GB) o A10G (24 GB) con margen para el contexto y el codificador visual, algo inviable con el original de 19,53 GB en BF16.
- Asistentes de analisis de documentos con imagenes: el modelo acepta pares imagen-texto, por lo que puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Servicio de chat conversacional con vLLM: el plugin `inkling2_s` permite `vllm serve` directo, con soporte de batching continuo para atender multiples sesiones concurrentes.
- Prototipado e investigacion en cuantizacion extrema: sirve como referencia reproducible de cuantizacion trellis 2-bit sobre un MoE multimodal, con SNR documentada y pipeline abierto.
- Evaluacion de degradacion por cuantizacion: al comparar contra el modelo base de 19,53 GB se puede medir el impacto de 2 bpw en tareas de vision y lenguaje.
- Inferencia en entornos con VRAM limitada u on-premise: el menor footprint permite ejecutar el modelo en servidores con una sola GPU Ampere o superior sin recurrir a offloading a CPU.
- Fine-tuning ligero o adaptadores sobre la version cuantizada: util para experimentar con LoRA sobre un modelo multimodal de bajo coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de fidelidad de la cuantizacion (SNR de decodificacion round-trip: 11,25 dB para w13 y 11,74 dB para w2), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para los pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 16 GB para contextos moderados y 24 GB para contextos largos o batching.
- GPU recomendadas: NVIDIA Ampere o superior (`sm_80+`), como A100, H100, L40S, A10G, RTX 3090 y RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y RTX 4090 (24 GB); en GPUs de 16 GB puede requerir ajuste de contexto o cuantizacion adicional del KV cache.
- Opciones de despliegue: vLLM con el plugin incluido `inkling2_s-0.1.0-py3-none-any.whl`; no se mencionan soportes para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuanhau/Inkling-2-Mini-S | MoE multimodal (~19,53 GB en BF16) | no disponible | Trellis 2-bit (8,92 GB) | Apache 2.0 | Hugging Face + plugin vLLM |
| thinkingmachines/Inkling-2-Mini | MoE multimodal (~19,53 GB en BF16) | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| trymirai/Qwen4-35B-A3B-S | MoE (35B totales, 3B activos) | no disponible | Trellis 2-bit | no disponible | Hugging Face |

La comparativa se limita a estos tres modelos porque son los referenciados en la informacion disponible. El modelo de trymirai sirve como inspiracion del formato trellis, pero pertenece a otra familia (Qwen4) y tiene un tamano distinto.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de fidelidad; aunque la SNR reportada supera 11 dB, no se han publicado evaluaciones de tareas que cuantifiquen la degradacion real en razonamiento, vision o codigo.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion agresiva puede amplificarlo en tareas de precision numerica o extraccion literal.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue homogeneo.
- Longitud de contexto no disponible, lo que dificulta planificar despliegues con ventanas largas.
- Requiere GPU NVIDIA Ampere o superior (`sm_80+`); no funciona en GPUs anteriores ni en aceleradores no NVIDIA.
- El plugin vLLM es una version 0.1.0 empaquetada por un tercero; conviene verificar compatibilidad con la version de vLLM instalada antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria independiente.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor de la cuantizacion no ofrece garantias adicionales sobre el artefacto derivado.

## Enlaces

- Modelo cuantizado: https://huggingface.co/yuanhau/Inkling-2-Mini-S
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de formato trellis: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
