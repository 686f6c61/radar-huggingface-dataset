# netprojects/Inkling-2-Mini-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-4bit es una cuantización en 4 bits del modelo multimodal Inkling-2-Mini de Thinking Machines, optimizada específicamente para Apple Silicon mediante la librería MLX. El modelo base es una arquitectura looped mixture-of-experts (MoE) de 26,4 mil millones de parámetros totales con aproximadamente 3,4 mil millones activos por token, 24 capas (las doce centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token), entrada de texto e imagen y hasta 1M de tokens de contexto. Esta build concreta ha sido generada por netprojects aplicando lo que denominan LayerFit, una receta de cuantización de precisión mixta por capas que mantiene los expertos enrutados NVFP4 originales de las capas 0-19 y aplica 5 o 6 bits affine a los expertos MXFP8 de las capas 20-23, mientras que atención, embeddings y capa de salida quedan en 8 bits y el codificador visual en 4 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 26,4B parámetros en Macs de 32 GB y 48 GB con una fidelidad del 98,6 % de coincidencia en el siguiente token respecto a la implementación de referencia en Transformers. Incluye además el borrador de decodificación especulativa DSpark (mtp.safetensors, 0,64 GB) y el codificador de visión, y es compatible con MLX-VLM 0.8.1+ estándar y con LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped mixture-of-experts (MoE) multimodal texto-imagen, 24 capas con 12 capas centrales repetidas 3 veces (48 pasadas de capa por token) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | ~3,4 mil millones por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | LayerFit de precisión mixta por capas: expertos enrutados NVFP4 nativos sin error (capas 0-19), 5/6 bits affine group 64 para los expertos de capas 20-23, 8 bits affine group 64 para atención, embeddings y capa de salida, y 4 bits affine group 64 para el codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`), más `mtp.safetensors` para el borrador especulativo DSpark |
| Tamaño del repositorio | 17,2 GB (16,5 GB de pesos + 0,64 GB de borrador, según la model card) |
| Pipeline | image-text-to-text |
| Base | thinkingmachines/Inkling-2-Mini (revisión `6e7c824`) |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped" de Thinking Machines: 24 capas de las cuales las doce del medio se reutilizan tres veces (48 pasadas de capa por token), con 26,4B parámetros totales y unos 3,4B activos por token. La build MLX preserva intactos los expertos enrutados en NVFP4 de las capas 0-19 en el formato nativo `nvfp4` de MLX (sin error de cuantización) y aplica 5 o 6 bits affine con grupo 64 a los expertos MXFP8 de las capas 20-23. La atención, los embeddings y la capa de salida se mantienen en 8 bits affine con grupo 64, y el codificador visual en 4 bits affine con grupo 64. La receta completa por capas está en `quant-recipe.json`.

El autor indica que el modelo base fue entrenado por Thinking Machines y cuantizado por netprojects mediante su búsqueda LayerFit, que mide el impacto individual de cada elección de bits por capa y busca la receta que minimiza la divergencia KL con el modelo original a tamaño fijo. En el mismo tamaño de 16,5 GB, LayerFit reduce el KL medio de 0,0291 (build 4-bit plano) a 0,0023 (92 % menos). Se incluye un borrador de decodificación especulativa DSpark (0,64 GB) para acelerar la generación y un codificador de visión para entrada de imagen. No se ofrecen en la información disponible detalles sobre los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte explícito de tool calling/function calling según la model card ("tool calls included").
- Entrada multimodal: texto e imagen (pipeline `image-text-to-text`, codificador visual incluido).
- Razonamiento matemático: la model card reporta 48/50 en GSM8K con 50 preguntas.
- Ventana de contexto de hasta 1M tokens.
- Compatible con decodificación especulativa mediante el borrador DSpark (`mtp.safetensors`).
- Utilizable con agentes y pipelines multi-paso por el soporte de tool calling y contexto largo.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac de 32 GB o 48 GB: ejecutar un MoE de 26,4B con calidad cercana al original (98,6 % de coincidencia en el siguiente token) sin infraestructura de GPU, ideal para desarrollo, prototipado y privacidad de datos.
- Procesamiento de documentos largos y pipelines RAG: gracias a la ventana de 1M tokens, encajar libros completos, contratos o informes extensos en una sola llamada para extracción y resumen.
- Agentes con tool calling en local: usar el modelo como planificador y ejecutor de funciones dentro de un flujo agentic sobre macOS, con soporte de tool calls verificado por el autor.
- Análisis de imágenes y documentos escaneados: el codificador de visión a 4 bits permite incorporar tickets, capturas de pantalla o PDFs rasterizados en flujos OCR/razonamiento sin servicios externos.
- Banca de pruebas y evaluación de cuantizaciones: el repositorio expone la receta por capas y varias builds (2, 2.5, 3 y 4 bits) con métricas KL y GSM8K, útiles como referencia reproducible para estudiar el impacto de la precisión por capa.
- Despliegue en LM Studio para productividad personal: el modelo está etiquetado para LM Studio y MLX-VLM 0.8.1+, lo que permite cargarlo directamente sin escribir código de inferencia.
- Tutor matemático y resolución de problemas paso a paso: los 48/50 en GSM8K sugieren buena capacidad aritmética en conversación con formato think, útil para asistencia educativa local.

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor de la cuantización respecto a la implementación de referencia de Thinking Machines en Transformers (pesos originales):

| Build | Tamaño | Coincidencia siguiente token | KL vs referencia | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit | 19,5 GB + 0,64 GB borrador | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| Inkling-2-Mini-LayerFit-MLX-3bit | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| Inkling-2-Mini-LayerFit-MLX-2bit | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| **Inkling-2-Mini-LayerFit-MLX-4bit (esta build)** | 16,5 GB + 0,64 GB | **98,6 %** | **0,0023** | 48/50 | 23,6 GB |

Comparativa con un 4-bit plano al mismo tamaño de 16,5 GB: 95,9 % de coincidencia y KL 0,0291, frente al 98,6 % y KL 0,0023 de LayerFit. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El autor recomienda esta build para Macs de 32 GB y 48 GB como opción más rápida; en 32 GB es la build "recomendada".
- Memoria pico medida con un prompt de 8K tokens: 23,6 GB. La build está pensada para que la descarga no supere el 60 % de la memoria del equipo, dejando margen para macOS y prompts largos.
- Alternativas por tamaño de máquina: 16 GB (build 2-bit, 9,5 GB, considerada "stretch" con `iogpu.wired_limit_mb=12800`), 24 GB (2,5 bits, 10,8 GB), 32 GB (3 bits, 14,1 GB), 32/48 GB (esta 4-bit, 16,5 GB) y 64 GB o más (4/8 bits, 19,5 GB, menor error).
- Despliegue: MLX-VLM 0.8.1+ estándar desde PyPI, LM Studio, y la librería opcional `inkling2-mlx` v0.2.9 del autor para una decodificación más rápida. No está soportado en vLLM, llama.cpp, Ollama ni TGI porque los pesos son exclusivamente MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada, aunque se espera mejora al usar el borrador especulativo DSpark opcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | 16,5 GB + 0,64 GB borrador, solo Apple Silicon, multimodal |
| Inkling-2-Mini-MLX-4-8bit (misma familia) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | 19,5 GB, KL 0,0018, requiere 64 GB de memoria |
| Inkling-2-Mini-LayerFit-MLX-3bit (misma familia) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | Apache 2.0 | 14,1 GB, KL 0,0157, para Macs de 32 GB |
| Otros MoE multimodales de tamaño similar | No disponible | No disponible | No disponible | No se ofrecen comparativas con modelos de otros fabricantes en la información disponible |

## Limitaciones y advertencias

- La build es específica de Apple Silicon y de la librería MLX: no es portable a CUDA, ROCm ni a runtimes basados en GGUF.
- Aunque la pérdida en quality es pequeña (KL 0,0023,GSM8K 48/50), sigue siendo un modelo cuantizado; para trabajo crítico conviene validar con una evaluación propia sobre datos del dominio.
- La model card no documenta idiomas soportados ni evaluaciones de sesgo o alucinación, por lo que se recomienda asumir sesgos propios del corpus de entrenamiento original y supervisar las salidas en producción.
- La ventana publicitada de 1M tokens no viene con benchmarks de recuperación en el extremo de la ventana; la memoria pico medida corresponde a 8K tokens, no a contextos máximos.
- La licencia Apache 2.0 permite uso comercial sin restricciones si se conservan los avisos de copyright y licencia, pero los términos del modelo base de Thinking Machines deben verificarse por separado (en la model card el modelo base no aparece con licencia distinta, aunque conviene confirmarlo en su repositorio).
- El repositorio se actualizó el 29 de noviembre de 2026 reemplazando los archivos por una nueva versión de LayerFit v0.7; versiones anteriores pueden no ser reproducibles a partir de la versión actual.
- La decodificación especulativa requiere cargar el borrador DSpark (0,64 GB adicionales), lo que incrementa la memoria total en uso.
- Advertencia de la propia model card para Macs de 16 GB: la build 2-bit recomendada para ese caso requiere cerrar aplicaciones y limitar los prompts a pocos miles de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería opcional `inkling2-mlx` v0.2.9: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Otras builds LayerFit de Inkling 2 Mini: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit · https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit · https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8-bit de menor error: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio de netprojects: https://huggingface.co/netprojects
