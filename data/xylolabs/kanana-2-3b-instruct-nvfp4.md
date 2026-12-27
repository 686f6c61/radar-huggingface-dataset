# Xylolabs/kanana-2-3b-instruct-NVFP4

## Resumen

Kanana-2-3B-Instruct-NVFP4 es una versión cuantizada a NVFP4 (4 bits) del modelo instructivo Kanana-2-3B-Instruct de Kakao, publicada por Xylolabs. El modelo original es un SLM de 3.000 millones de parámetros con arquitectura de atención híbrida con ventana deslizante (SWA), entrenado desde cero en clústeres de TPU y afinado con supervisión y aprendizaje por refuerzo para tareas de seguimiento de instrucciones y razonamiento.

La relevancia de esta versión reside en que comprime un modelo de 3B a un archivo de 2,92 GB (pesos W4A16) con una pérdida medida de calidad: KL media de 0,07047 frente a BF16 y un 87,65 % de acuerdo top-1 sobre 154 ventanas de 512 tokens (80 de WikiText-2, 35 de chat y 39 de validación), con perplejidad de 18,1 en WikiText-2 frente a 17,2 en BF16. El modelo mantiene un contexto nativo de hasta 32.768 tokens y está pensado para despliegue eficiente en GPUs NVIDIA con soporte de FP4.

La licencia sigue siendo la Kanana Open License, heredada del checkpoint original de Kakao. El repositorio está preparado para su uso con vLLM mediante el backend de cuantización `modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención híbrida: 3:1 de capas con ventana deslizante (tamaño 1024) y capas de atención completa; YaRN en capas de atención completa y RoPE en capas SWA |
| Parametros totales | 3B (según el modelo base kanana-2-3b-instruct; no verificado en la cuantización) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (W4A16), pesos cuantizados a 4 bits con escalas aplicadas por vLLM; sin escalas de activación en los ficheros; etiquetado 8-bit en los tags del repositorio |
| Idiomas soportados | No disponible; el modelo base destaca una eficiencia de tokenización en coreano un 30 % superior a la generación anterior |
| Licencia | Kanana Open License (licencia "other", heredada del modelo base de Kakao) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct fue preentrenado desde cero en clústeres de TPU y posteriormente sometido a post-entrenamiento con fine-tuning supervisado (SFT) y aprendizaje por refuerzo (RL), lo que le confiere capacidades de seguimiento de instrucciones y razonamiento. La arquitectura emplea un diseño híbrido de atención con ventana deslizante de 1024 tokens y un reparto 3:1 entre capas SWA y capas de atención completa; YaRN se aplica a las capas de atención completa para conservar el contexto largo, mientras que las capas SWA mantienen RoPE. Según la documentación del modelo, este diseño reduce hasta un 72,7 % el uso de KV-cache a 32.768 tokens respecto a un modelo con atención completa.

Esta versión concreta, publicada por Xylolabs, no redefine la arquitectura: aplica una cuantización de pesos a NVFP4 con el backend `modelopt_fp4`, redondeando únicamente los pesos (las activaciones se mantienen en 16 bits, W4A16). Los ficheros se actualizaron el 23 de diciembre de 2026 para que las capas que vLLM fusiona compartan una única escala y para eliminar las escalas de activación; la model card advierte de que las descargas anteriores a esa fecha deben repetirse. Según las mediciones del autor, usar activaciones de 4 bits adicionalmente empeora la perplejidad (30,2 y 46,5) frente a la cuantización solo de pesos (18,1 y 27,6).

## Capacidades

- Generación de texto conversacional con seguimiento de instrucciones tras el post-entrenamiento con SFT y RL.
- Razonamiento de varios pasos orientado a tareas instructivas.
- Contexto nativo de hasta 32.768 tokens, con gestión eficiente de KV-cache gracias al patrón de atención con ventana deslizante.
- Tokenización optimizada para coreano (más de un 30 % de mejora frente a la generación anterior del tokenizador Kanana).
- Compatibilidad con transformers y con Text Generation Inference / endpoints compatibles, según los tags del repositorio.
- Servicio en vLLM con el backend de cuantización `modelopt_fp4`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso explícitas: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente multilingüe en producción**: el modelo puede gestionar conversaciones multi-turno de hasta 32.768 tokens, suficiente para incluir historial extenso, políticas y contexto de cliente en una misma ventana sin recortes agresivos.
- **Asistentes conversacionales en local o edge con GPU NVIDIA**: con 2,92 GB de pesos, la cuantización NVFP4 permite servir el modelo en dispositivos con poca VRAM y decodificación FP4, reduciendo el coste frente a la versión BF16 de 3B.
- **Procesamiento de documentos largos para resúmenes y extracción**: la ventana de 32K tokens combinada con la atención híbrida SWA permite procesar contratos, informes o transcripciones completas con un consumo de memoria inferior al de un modelo de atención completa equivalente.
- **Aplicaciones en coreano**: el tokenizador de Kanana-2 mejora más de un 30 % la eficiencia de tokenización en coreano, lo que se traduce en menos tokens por documento y menor coste de inferencia en aplicaciones orientadas al mercado coreano.
- **Despliegue en entornos con vLLM y DGX Spark**: el modelo está validado en vLLM 0.35.0rc1.dev499 sobre una NVIDIA DGX Spark con `--quantization modelopt_fp4 --max-model-len 32768`, por lo que encaja en equipos con memoria compartida CPU/GPU ajustando `--gpu-memory-utilization 0.8`.
- **Generación de texto en pipelines batch para clasificación, resumen o reescritura**: el modelo instructivo, cuantizado a 4 bits en pesos, ofrece una alternativa con menor huella de memoria para tareas de inferencia masiva donde no se requiere el estado del arte en razonamiento.
- **Investigación sobre cuantización de SLM**: el repositorio incluye métricas de KL, acuerdo top-1, perplejidad y comparativas por tamaño (`BENCHMARKS.md`, `accuracy-by-size.csv`), útiles para estudiar el compromiso precisión-eficiencia en cuantización NVFP4.

## Benchmarks y rendimiento

Los datos disponibles comparan esta cuantización con el modelo en BF16 sobre 80 ventanas de WikiText-2, 35 de chat y 39 de validación (512 tokens cada una), con las escalas de peso aplicadas por vLLM.

| Métrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---|---|
| Tamaño | 2,92 GB | No disponible en la tabla |
| KL WikiText-2 | 0,05636 | Referencia |
| KL chat | 0,08108 | Referencia |
| KL validación | 0,07397 | Referencia |
| KL media | 0,07047 | Referencia |
| Acuerdo top-1 | 87,65 % | Referencia |
| Respuestas correctas | 6/7 | 7/7 |
| Perplejidad WikiText-2 (servido en DGX Spark) | 18,1 | 17,2 |
| Perplejidad validación (servido en DGX Spark) | 27,6 | 26,0 |

Con cuantización adicional de activaciones a 4 bits, la perplejidad medida en DGX Spark sube a 30,2 (WikiText-2) y 46,5 (validación), por lo que la model card recomienda limitar la cuantización a los pesos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **Tamaño de pesos**: el repositorio ocupa 2,9 GB; los pesos NVFP4 W4A16 suman 2,92 GB. La VRAM necesaria para inferencia depende además de la caché KV; con contexto de 32K y atención híbrida SWA, la reducción estimada por la documentación del modelo base es de hasta un 72,7 % de KV-cache frente a atención completa.
- **GPU NVIDIA con soporte de FP4**: el backend `modelopt_fp4` y las instrucciones de vLLM apuntan a GPUs NVIDIA con soporte de decodificación FP4. La model card reporta validación en una NVIDIA DGX Spark (memoria compartida CPU/GPU).
- **GPU de consumo**: no se especifican modelos concretos; el tamaño de 2,92 GB de pesos es compatible con GPUs de 8 GB o más antes de contar la KV-cache, pero la disponibilidad de FP4 en GPUs de consumo no está confirmada en la información proporcionada.
- **Opciones de despliegue**: vLLM con `--quantization modelopt_fp4` y `--max-model-len 32768`; compatible con transformers según la librería declarada; Text Generation Inference está indicado en los tags (`text-generation-inference`, `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama ni GGUF.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización / formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-NVFP4 | 3B (modelo base) | 32.768 tokens | Kanana Open License | NVFP4 W4A16, safetensors | Hugging Face, vLLM |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 tokens | Kanana Open License | BF16, safetensors | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | 1.3B (podado y destilado de 3B) | 32.768 tokens | Kanana Open License | safetensors | Hugging Face |

No hay datos de benchmarks en la información proporcionada para comparar el rendimiento frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- **Degradación por cuantización**: la model card documenta una pérdida medible de precisión respecto a BF16 (KL media 0,07047, 87,65 % de acuerdo top-1, 6/7 respuestas correctas frente a 7/7 en BF16). No se debe asumir equivalencia funcional con el checkpoint original.
- **Cuantización de pesos únicamente**: usar activaciones de 4 bits empeora notablemente la perplejidad (30,2 y 46,5 frente a 18,1 y 27,6), por lo que conviene mantener W4A16.
- **Ficheros actualizados**: el 23 de diciembre de 2026 se reemplazó `model.safetensors` para unificar escalas entre capas fusionadas y eliminar escalas de activación. Las descargas anteriores a esa fecha pueden ser incorrectas.
- **Licencia**: la Kanana Open License, etiquetada como "other" en Hugging Face, puede imponer restricciones al uso comercial no reflejadas en la información disponible; es necesario revisar `LICENSE` antes de desplegar en producción.
- **Idiomas**: no se detalla la lista de idiomas soportados; el modelo base enfatiza el coreano y no se garantiza un rendimiento equivalente en otras lenguas.
- **Riesgo de alucinación**: el modelo es un SLM de 3B; no hay evaluaciones publicadas de tasas de alucinación ni de robustez en dominios especializados.
- **Capacidades asistidas no verificadas**: no consta soporte documentado de tool calling, función de agentes ni modo de pensamiento explícito en la información proporcionada.
- **Dependencia de vLLM y del backend modelopt_fp4**: la ejecución verificada se limita a una versión concreta de vLLM (0.35.0rc1.dev499) y a una NVIDIA DGX Spark; otros backends no están validados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog técnico de Kakao: https://tech.kakao.com/posts/826
- Documentación de rendimiento del repo: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamaño: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/accuracy-by-size.csv
