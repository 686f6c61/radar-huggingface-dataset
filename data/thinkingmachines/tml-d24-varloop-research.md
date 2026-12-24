# thinkingmachines/TML-d24-varloop-research

## Resumen
TML-d24-varloop-research es un modelo multimodal de investigación desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se trata de la variante con bucle variable (variable-looped) de Inkling 2 Mini: mientras que Inkling 2 Mini ejecuta sus capas con bucle un número fijo de veces, este modelo permite elegir en tiempo de inferencia cuántas veces se repiten esas capas sobre un único conjunto de pesos.

La arquitectura es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos (MoE) dispersa, 26,4B de parámetros totales y 3,4B activos en un pase. Las 12 capas centrales se ejecutan un número variable de veces con pesos compartidos, con un rango de entrenamiento de 1 a 5 pases. Soporta una ventana de contexto de hasta 1M de tokens y entrada de imagen mediante un vision transformer.

Su relevancia ahora radica en que hace posible comparar de forma limpia cómo el cómputo adicional por bucle afecta al razonamiento interno y a las capacidades del modelo con los mismos pesos, algo poco habitual en modelos abiertos. Se publica bajo licencia Apache 2.0 con pesos abiertos y 20,2 GB de tamaño de repositorio.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con bucle variable y capas MoE dispersas |
| Parámetros totales | 26,4B |
| Parámetros activos | 3,4B (1 pase); aproximadamente +1,0B efectivos por pase adicional (5,4B a 3 pases, 7,4B a 5 pases) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | NVFP4 (capas de expertos), MXFP8 (últimas cuatro capas), BF16 (resto); precisiones nativas mixtas, sin cuantización adicional requerida |
| Idiomas soportados | Inglés y soporte multilingüe general (se indica "English, general multilingual support"; no se detallan idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB); versiones GGUF cuantizadas disponibles en llama.cpp y Unsloth |

## Arquitectura y entrenamiento
El modelo es un transformer autoregresivo multimodal de 24 capas decoder-only con capas feed-forward de mezcla de expertos (MoE) dispersa. Las 12 capas centrales se ejecutan un número variable de veces compartiendo pesos, con un número de pases seleccionable en inferencia; el entrenamiento cubrió el rango de 1 a 5 pases. La atención combina capas locales y globales (atención híbrida), y en cada capa cada token se enruta a 8 de 128 expertos. La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y se proyectan junto al texto a un espacio oculto compartido que procesa el decoder.

En cuanto al entrenamiento, comparte preentrenamiento y la primera etapa de midtraining con Inkling 2 Mini. Para el resto del midtraining se entrenó con 1 a 5 pases por las capas con bucle, muestreados con una proporción de 1:2:6:2:1, y después se post-entrenó con 3 pases. Los datos incluyen texto, imágenes y vídeo procedentes de internet público, repositorios accesibles, datos generados internamente y datos sintéticos o aumentados, con procesos de deduplicación y filtrado. Al haberse dominado 3 pases durante el entrenamiento con bucle, el rendimiento en otros conteos de pases puede infravalorar lo que lograrían modelos entrenados específicamente para esos conteos. La precisión nativa de entrenamiento es una mezcla de NVFP4 y MXFP8.

## Capacidades
- Generación de texto autorregresiva a partir de entradas de texto e imagen (image-text-to-text).
- Razonamiento multimodal con imágenes combinadas con texto en un espacio latente compartido.
- Control dinámico del cómputo por token mediante el número de pases (1 a 5) por las capas con bucle, seleccionable en inferencia.
- Ventana de contexto de hasta 1M tokens para documentos largos y conversaciones extendidas.
- Modo conversacional (etiqueta "conversational").
- Soporte multilingüe general con base en inglés.
- Perfil de investigación: orientado a estudiar el efecto del bucle en el cómputo interno y las capacidades.
- Despliegue compatible con endpoints y ecosistema transformers, SGLang, vLLM, NVIDIA NIM/Dynamo, Unsloth, llama.cpp y Ollama.

## Casos de uso
- Investigación sobre modelos con bucle: comparar con los mismos pesos cómo 1, 3 o 5 pases afectan al razonamiento y a la coherencia, usando la variable de pases como control experimental.
- Análisis de documentos largos con imágenes: aprovechar la ventana de 1M tokens para procesar informes extensos, capturas o gráficos y texto asociado en una sola pasada.
- Asistente conversacional multimodal: gestionar diálogos multi-turno que combinan preguntas de texto y referencias visuales, con contexto extendido.
- Evaluación de eficiencia de cómputo variable: medir el compromiso entre latencia y calidad ajustando los pases según la carga de trabajo en producción.
- Integración en pipelines de visión-lenguaje: prototipar sistemas image-text-to-text con despliegue en vLLM o SGLang y comparar frente a modelos de tamaño similar.
- Experimentación de post-entrenamiento: afinar el modelo con Miles o SkyRL para estudiar familias de modelos MoE con bucle variable.
- Prototipado en hardware de gama alta con memoria unificada: ejecutar en NVIDIA DGX Spark o Apple silicon con 32 GB de memoria como banco de pruebas local.

## Benchmarks y rendimiento
La model card menciona evaluaciones con resultados por número de pases (1 a 5) frente a Inkling 2 Mini (siempre 3 pases), incluyendo una métrica denominada PMPP-Hard (área bajo la curva). Sin embargo, la información proporcionada no incluye las cifras concretas de esos benchmarks. Por tanto:

No se han publicado resultados de benchmarks cuantificables en la información disponible.

## Requisitos de hardware
- VRAM/unified memory: al menos 32 GB en una sola máquina para el checkpoint nativo de ~20 GB.
- GPU recomendadas: NVIDIA DGX Spark, GeForce RTX 5090 o RTX PRO 6000 Blackwell (32 GB o más de VRAM).
- Apple silicon: Mac con 32 GB o más de memoria unificada, por ejemplo Mac mini.
- Cabe en GPU de consumo de gama alta: sí, en RTX 5090 (32 GB) al ser precisión nativa NVFP4/MXFP8; versiones GGUF cuantizadas disponibles para ejecución más ligera.
- Opciones de despliegue: transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas GGUF), llama.cpp, Llama App, Ollama y Exo Labs en Apple silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research | 26,4B total, 3,4B activos (1 pase) | 1M tokens | Variable (1-5 pases, elegible en inferencia) | Apache 2.0 | Pesos abiertos en Hugging Face (~20 GB) |
| Inkling 2 Mini | 26,4B total, 3,4B activos (dato heredado del modelo base) | No disponible en la información suministrada | Fijo, 3 pases | No disponible en la información suministrada | Disponible en Hugging Face y ecosistema (SGLang, vLLM, NIM, Unsloth) |
| Otras alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con Inkling 2 Mini debe tomarse con cautela: las etapas posteriores de entrenamiento difieren y la model card advierte expresamente contra la comparación directa. Respecto a otras alternativas de la misma categoría, no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias
- Las etapas de entrenamiento posteriores difieren de las de Inkling 2 Mini, por lo que no conviene comparar ambos modelos directamente.
- El rendimiento en conteos de pases distintos de 3 puede infravalorar lo que lograría un modelo entrenado específicamente para ese conteo, dado que 3 pases dominó el post-entrenamiento.
- No está disponible mediante API (incluida Tinker); solo se distribuye como pesos abiertos.
- Sesgos: los datos provienen de internet público, repositorios y fuentes sintéticas; no se detalla mitigación de sesgos específica.
- Riesgo de alucinación: inherente a modelos generativos; no se aporta información sobre tasas.
- Idiomas: soporte indicado como "English, general multilingual support", pero sin lista de idiomas verificados; conviene validar en el idioma objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Model Acceptable Use Policy de Thinking Machines Lab que debe revisarse.
- Contexto de 1M tokens: aunque se soporta, no se documenta la degradación esperable en contextos muy largos.
- Precisión nativa NVFP4/MXFP8: el despliegue fuera del ecosistema NVIDIA puede requerir conversión a GGUF u otra cuantización, con posible pérdida de calidad.
- Imágenes: para un rendimiento óptimo cada dimensión debe estar entre 40 y 4096 px.

## Enlaces
- Hugging Face: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Versiones GGUF: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Blog Hugging Face (Inkling 2 Mini): https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Llama App: https://llama.app/
- Miles (post-entrenamiento): https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL (post-entrenamiento): https://docs.skyrl.ai/docs/models/inkling2
