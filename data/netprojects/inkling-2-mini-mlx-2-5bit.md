# netprojects/Inkling-2-Mini-MLX-2.5bit

## Resumen

Inkling-2-Mini-MLX-2.5bit es una cuantización mixta en formato MLX del modelo Thinking Machines Inkling-2-Mini, preparada por NetProjects para su ejecución en Apple Silicon. El modelo original es un mixture-of-experts con 26,4B de parámetros totales y unos 3,4B activos por token, 24 capas (las doce centrales se ejecutan tres veces, lo que suma 48 pasadas de capa por token), entrada de texto e imagen y hasta 1M de tokens de contexto.

La build aplica una receta de cuantización afín de MLX por capas denominada LayerFit: cada grupo de capas recibe su propio número de bits y tamaño de grupo, elegidos midiendo el impacto de cada opción sobre la salida del modelo. El resultado pesa 10,8 GB más 0,64 GB de draft de decodificación especulativa DSpark, y está pensado para Macs de 24 GB de memoria unificada.

Es relevante porque permite ejecutar un MoE multimodal de 26,4B con contexto de 1M en hardware de consumo Apple, manteniendo tool calling en MLX-VLM 0.8.1+ estándar y con una fidelidad frente a la implementación original de Transformers del 91,0% en coincidencia del siguiente token y una KL media de 0,0656.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura en bucle (looped MoE), transformer con capas repetidas; codificador de visión incluido |
| Parámetros totales | 26,4B (modelo base) |
| Parámetros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | Afín MLX mixta (LayerFit): 2,5 bits nominales; expertos enrutados a 3 bits (grupo 128) en capas 0-17 y 20-23 y 2 bits (grupo 128) en capas 18-19; atención a 6 bits (grupo 64) en 6-8 y 12, 5 bits (grupo 64) en el resto de 0-17 y 4 bits (grupo 128) en 18-23; embeddings a 3 bits (grupo 128), capa de salida a 4 bits (grupo 64) y codificador de visión a 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el draft especulativo |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas en el que las doce capas centrales se ejecutan tres veces, alcanzando 48 pasadas de capa por token. Activa aproximadamente 3,4B de sus 26,4B parámetros por token y acepta entrada de texto e imagen. La build distribuye la precisión de forma no uniforme: los expertos enrutados se recuantizan desde los valores NVFP4/MXFP8 publicados por el autor original, y las proyecciones gate de la capa 14 quedan en 2 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card incluye el draft DSpark de decodificación especulativa para acelerar la generación y el codificador de visión, y detalla la receta completa por capa en `quant-recipe.json`.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de texto e imagen.
- Soporte de tool calling y function calling en MLX-VLM 0.8.1+ estándar.
- Decodificación especulativa mediante el draft DSpark incluido (`mtp.safetensors`) con el runtime opcional `inkling2-mlx` v0.2.9.
- Capacidades de agente y razonamiento multi-paso, según los tags del repositorio (speculative-decoding, tool calls).
- Contexto de hasta 1M de tokens para tareas de contexto largo.
- Cuantización mixta por capas que reduce el error frente a cuantizaciones uniformes del mismo tamaño (KL 0,0656 frente a 0,1899).

## Casos de uso

- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1M de tokens, útil para historiales largos y documentos de referencia extensos.
- Generación de código en producción: soporta tool calling en MLX-VLM y puede integrarse en pipelines de CI/CD en entornos Apple Silicon.
- Análisis de documentos e imágenes: el codificador de visión incluido permite responder preguntas sobre imágenes, aunque con menor exactitud por su cuantización a 2 bits.
- Prototipado de agentes locales en macOS: el modelo cabe en Macs de 24 GB y se ejecuta en LM Studio o MLX-VLM, lo que facilita probar flujos de agente sin infraestructura de nube.
- Evaluación de modelos MoE de gran tamaño en hardware de consumo: permite estudiar el comportamiento de un MoE de 26,4B con 3,4B activos en un portátil Apple.
- Investigación sobre cuantización mixta: la receta LayerFit y su KL frente a la implementación de referencia ofrecen un caso comparativo reproducible.
- Inferencia especulativa experimental: el draft DSpark incluido permite medir el impacto de la decodificación especulativa en throughput local.

## Benchmarks y rendimiento

| Build | Tamaño | Coincidencia del siguiente token | KL vs código original | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| MLX-4-8bit | 19,5 GB + 0,64 GB draft | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB draft | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| **LayerFit-MLX-2.5bit (esta build)** | **10,8 GB + 0,64 GB draft** | **91,0%** | **0,0656** | **46/50** | **18,25 GB** |
| LayerFit-MLX-2bit | 9,5 GB + 0,64 GB draft | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| LayerFit-MLX-4bit (recomendada) | 16,5 GB + 0,64 GB draft | 98,6% | 0,0023 | 48/50 | 23,6 GB |

Comparación a igual tamaño (10,8 GB): la cuantización uniforme de 2,5 bits obtiene 87,5% de coincidencia y KL 0,1899, frente al 91,0% y KL 0,0656 de esta build LayerFit (un 65% menos de KL). Los datos proceden de la model card del autor de la cuantización; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 10,8 GB de pesos más 0,64 GB de draft; 18,25 GB de memoria pico con un prompt de 8K tokens.
- Diseñada para Mac con 24 GB de memoria unificada; en 16 GB funciona la build de 2 bits (9,5 GB).
- Recomendaciones por memoria: 16 GB con la build de 2 bits, 24 GB con esta de 2,5 bits, 32 GB con 3 bits, 32-48 GB con 4 bits y 64 GB o más con la 4/8 bits.
- Opciones de despliegue: MLX-VLM 0.8.1+ desde PyPI, LM Studio, `inkling2-mlx` v0.2.9 (opcional, decodificación más rápida).
- No hay datos de latencia ni throughput en la información disponible.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` en Macs estirados de 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-2.5bit (esta build) | 26,4B totales, ~3,4B activos | 1M tokens | 2,5 bits MLX LayerFit | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio |
| Inkling-2-Mini original (thinkingmachines) | 26,4B totales, ~3,4B activos | 1M tokens | Pesos originales NVFP4/MXFP8 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini LayerFit-MLX-4bit (netprojects) | 26,4B totales, ~3,4B activos | 1M tokens | 4 bits MLX LayerFit | Apache 2.0 | Hugging Face |
| Inkling-2-Mini LayerFit-MLX-2bit (netprojects) | 26,4B totales, ~3,4B activos | 1M tokens | 2 bits MLX LayerFit | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 2,5 bits introduce pérdida frente al modelo original: 91,0% de coincidencia en el siguiente token y KL media de 0,0656.
- El codificador de visión está a 2 bits, por lo que las respuestas sobre imágenes son menos exactas; en la verificación de visión el modelo acertó colores y posiciones pero llamó óvalo a un círculo.
- La memoria pico con prompts de 8K tokens es de 18,25 GB, lo que limita el uso simultáneo de otras aplicaciones en Macs de 24 GB.
- No se dispone de información sobre sesgos conocidos ni sobre riesgos de alucinación específicos del modelo.
- Los idiomas soportados no están documentados; la ficha del repositorio los marca como no disponibles.
- El recuento de parámetros de Hugging Face no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero conviene revisar la licencia del modelo base y las condiciones del runtime opcional `inkling2-mlx`.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2.5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Builds de NetProjects: https://huggingface.co/netprojects
- Build de 2 bits para 16 GB: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
