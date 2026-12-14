# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NVIDIA, distribuido en este repositorio por Xylolabs en formato GGUF cuantizado a Q4_K_M para su uso con llama.cpp. El modelo combina una arquitectura híbrida que integra capas Mamba-2, mezcla de expertos y atención, con 30 mil millones de parámetros totales de los cuales solo 3 mil millones están activos por token, lo que reduce drásticamente el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo de 30B.

La relevancia de esta ficha concreta radica en que se trata de una cuantización práctica: el repositorio ofrece un único archivo GGUF de 25,266 GB que permite ejecutar el modelo en GPUs de consumo como la RTX 5090 (32 GB) o mediante offload parcial de expertos en tarjetas de 24 GB como la RTX 4090 o la RTX 3090. El modelo base soporta hasta 1 millón de tokens de contexto en despliegues de una sola H100, aunque la configuración recomendada en esta cuantización trabaja con 32K tokens.

El modelo está orientado a generación de texto conversacional y soporta inglés y coreano según los metadatos del Hub, si bien la model card original de NVIDIA declara soporte para inglés, español, francés, alemán, italiano y japonés, además de lenguajes de programación. La licencia es OpenMDW-1.1, una licencia abierta de pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Mamba-2 + MoE + Attention |
| Parametros totales | 30B (32.913.266.240 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens en el modelo base; 32K recomendado en esta cuantización GGUF |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | Inglés y coreano (metadatos del Hub); la model card base declara inglés, español, francés, alemán, italiano y japonés |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas Mamba-2 (modelos de espacio de estados) con capas de mezcla de expertos y capas de atención tradicional. Esta combinación busca aprovechar la eficiencia de Mamba-2 en el procesamiento de secuencias largas, reduciendo el coste de atención cuadrática, mientras que la mezcla de expertos permite escalar la capacidad total del modelo hasta 30B parámetros manteniendo solo 3B activos por token. El resultado es un modelo con un coste de inferencia comparable a un modelo denso de 3B pero con la calidad de representación de uno de 30B.

La información proporcionada no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original menciona decodificación especulativa mediante DSpark para despliegues de baja concurrencia en centros de datos, lo que sugiere optimizaciones orientadas a latencia en entornos de producción. El modelo base se distribuye en BF16 como referencia de precisión completa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 32K tokens en esta cuantización, 1M en el modelo base).
- Razonamiento y comprensión de lenguaje natural en inglés y coreano según los metadatos, con soporte adicional declarado para español, francés, alemán, italiano y japonés en la model card base.
- Generación de código y soporte de lenguajes de programación, según la model card original de NVIDIA.
- Capacidad de ejecución eficiente gracias a la arquitectura MoE con solo 3B parámetros activos.
- Decodificación especulativa DSpark en el modelo base para reducir latencia en despliegues de baja concurrencia.
- Compatibilidad con endpoints y plantilla de chat original preservada en la cuantización GGUF.
- No se especifica en la información disponible soporte explícito de tool calling, function calling, agentes, visión o audio.

## Casos de uso

- Asistente conversacional en local para desarrolladores: el archivo Q4_K_M de 25,3 GB cabe en una RTX 5090 o en una RTX 4090 mediante offload de expertos, permitiendo ejecutar un modelo de 30B en hardware de consumo con 32K de contexto para tareas de chat y asistencia técnica diaria.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse con llama.cpp de forma local, el modelo puede integrarse en flujos de trabajo de desarrollo donde el código no debe salir de la máquina, aprovechando el soporte de lenguajes de programación declarado por NVIDIA.
- Procesamiento de documentos largos: con 32K tokens de contexto en esta cuantización (y hasta 1M en el modelo base), es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos en una sola pasada.
- Despliegue en servidores con una sola GPU: la model card indica que el modelo base cabe en una H100 80GB o A100 80GB, por lo que esta cuantización de 25,3 GB deja margen amplio para caché KV y permite servir múltiples peticiones concurrentes con llama-server.
- Aplicaciones multilingües en inglés y coreano: los metadatos del Hub declaran soporte para ambos idiomas, lo que lo hace útil para atención al cliente o traducción en pares inglés-coreano, con cobertura adicional declarada para lenguas europeas y japonés.
- Prototipado e investigación en arquitecturas híbridas: al ser un modelo MoE con Mamba-2, sirve para experimentar con técnicas de decodificación especulativa, offload de expertos (`--n-cpu-moe 52`) y comparación de arquitecturas híbridas frente a transformers densos.
- Inferencia en estaciones de trabajo Apple Silicon: la model card lista Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 GB o más, donde el GGUF de 25,3 GB se ejecuta íntegramente en memoria unificada sin GPU dedicada.

## Benchmarks y rendimiento

La información disponible incluye únicamente métricas de fidelidad de la cuantización respecto a los pesos BF16, medidas con WikiText-2 en llama.cpp:

| Metrica | Valor |
|---|---|
| Tamano del archivo Q4_K_M | 25,266 GB |
| WikiText-2 KL | 0,006790 |
| WikiText-2 top-1 | 96,598% |
| Held-out KL | 0,011575 |
| Held-out top-1 | 95,618% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este repositorio. El autor remite a un archivo BENCHMARKS.md para comparaciones completas con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: 25,3 GB para el archivo Q4_K_M completo; con contexto de 32K es necesario margen adicional para la caché KV.
- GPU de consumo: cabe en RTX 5090 (32 GB) de forma completa; en RTX 4090 o RTX 3090 (24 GB) requiere offload de expertos a CPU (`--n-cpu-moe 52`).
- GPU profesionales: RTX 6000 Ada (48 GB), H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB) y RTX PRO 6000 Blackwell (96 GB) según la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB).
- Opciones de despliegue: llama.cpp (versión cd959ba o posterior), llama-cli y llama-server con flag `--jinja`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo base menciona decodificación especulativa DSpark para baja concurrencia, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad ni de modelos comparables explícitos en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos MoE de tamaño similar, pero sin cifras de rendimiento verificadas no es posible establecer una comparativa rigurosa.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B (este) | 30B | 3B | 1M (base) / 32K (GGUF) | OpenMDW-1.1 | GGUF Q4_K_M, BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se distribuye una cuantización Q4_K_M; no hay archivos Q2, Q3, Q5, Q6 u Q8 en este repositorio, lo que limita el ajuste fino entre calidad y tamaño.
- El contexto práctico en esta cuantización se limita a 32K tokens según la tabla del autor, muy por debajo del 1M declarado para el modelo base en una H100.
- Los metadatos del Hub declaran solo inglés y coreano, mientras que la model card base declara seis idiomas; existe una discrepancia que conviene verificar antes de desplegar en español, francés, alemán, italiano o japonés.
- No se han publicado benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan en la información disponible medidas específicas de mitigación.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar el archivo NOTICE y los términos completos antes de un despliegue en producción.
- El uso en GPUs de 24 GB requiere offload de expertos a CPU, lo que incrementa la latencia; no se proporcionan cifras de throughput para ese escenario.
- La cuantización Q4_K_M introduce una divergencia respecto a BF16 (KL de 0,006790 en WikiText-2), aceptable para la mayoría de usos pero no despreciable en tareas de alta precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Model card del modelo base (commit a9904d24bcc1): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/README.md
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Página de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
