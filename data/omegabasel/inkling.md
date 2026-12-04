# omegabasel/Inkling

## Resumen

Inkling es un modelo multimodal de propósito general desarrollado por Thinking Machines que acepta entradas de texto, imagen y audio, y genera texto. Se trata de un transformer autoregresivo decoder-only de 66 capas con un backbone de mezcla de expertos (MoE) dispersa: cada token se enruta a 6 de 256 expertos, más 2 expertos compartidos activos en todos los tokens. Con 975 mil millones de parámetros totales y 41 mil millones activos, se posiciona en la categoría de modelos frontera de pesos abiertos.

El modelo está diseñado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su naturaleza nativamente multimodal —con codificador jerárquico de parches para imagen y vídeo, y codificación de tokens discretos para audio— lo hace adecuado para tareas que combinan varias modalidades en un mismo flujo conversacional.

La relevancia actual de Inkling radica en su licencia Apache 2.0 sobre pesos abiertos, su compatibilidad con los principales motores de inferencia (SGLang, vLLM, TokenSpeed, Unsloth) y su rendimiento competitivo en benchmarks de razonamiento y código frente a modelos abiertos y cerrados de la misma generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo decoder-only de 66 capas con MoE dispersa (6 de 256 expertos + 2 compartidos), atención híbrida local/global, codificador multimodal nativo |
| Parametros totales | 975 mil millones (952.377.623.626 según safetensors) |
| Parametros activos | 41 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y NVFP4 |
| Idiomas soportados | Inglés, con capacidades multilingües generales en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Inkling es un transformer decoder-only de 66 capas con un backbone feed-forward de mezcla de expertos dispersa. Cada token se enruta a 6 de 256 expertos, además de 2 expertos compartidos que se activan en todos los tokens. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes y el vídeo se codifican mediante un codificador jerárquico de parches, y el audio mediante codificación de tokens discretos. Todas las modalidades se proyectan a un espacio oculto compartido y se procesan conjuntamente por el decoder.

Los datos de entrenamiento incluyen texto, imágenes, audio y vídeo, procedentes de fuentes públicas, de terceros y de generación o aumento sintético. El proceso de curación incluye limpieza, procesamiento, deduplicación y filtrado para eliminar datos de baja calidad y avanzar en objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y capacidades multilingües generales.
- Comprensión de imágenes en cualquier formato basado en píxeles (dimensiones recomendadas entre 40 px y 4096 px).
- Comprensión de audio en formato WAV a 16 kHz (duración recomendada inferior a 20 minutos).
- Comprensión de vídeo mediante el codificador jerárquico de parches.
- Razonamiento avanzado, con y sin uso de herramientas.
- Generación y razonamiento de código, incluido uso agéntico en entornos de desarrollo.
- Matemáticas de competición y razonamiento científico.
- Soporte de tool calling y function calling (implícito en los resultados de HLE con herramientas y SWEBench).
- Capacidades agénticas multi-paso (SWEBench Verified y SWEBench Pro).
- Uso conversacional e instrucciones generales.
- Integración en pipelines de RAG.

## Casos de uso

- Asistencia de código en producción: el modelo obtiene un 77,6 % en SWEBench Verified, lo que lo hace adecuado para resolver incidencias reales en repositorios y para integrarse en pipelines de CI/CD como agente de corrección automática.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno que combinen texto, capturas de pantalla o notas de voz, gracias a su entrada nativa de imagen y audio.
- Análisis de documentos con imágenes y audio: extracción de información de facturas escaneadas, informes con gráficos o transcripciones de reuniones en un único flujo.
- Razonamiento científico y matemático asistido por herramientas: con un 46,0 % en HLE con herramientas y un 97,1 % en AIME 2026, es adecuado para asistentes de investigación que consulten calculadoras, bases de datos o intérpretes de código.
- Agentes autónomos de resolución de tareas: su rendimiento en SWEBench Pro (54,3 %) y HLE con herramientas lo sitúan como candidato para orquestación multi-paso con llamadas a funciones.
- Generación aumentada por recuperación (RAG): la combinación de contexto conversacional y comprensión multimodal permite construir sistemas de preguntas y respuestas sobre corpus que incluyan texto, imágenes y audio.
- Transcripción y análisis de audio: al aceptar WAV a 16 kHz de hasta 20 minutos, puede emplearse para resumir reuniones o extraer acciones a partir de grabaciones.
- Fine-tuning e integración en productos de terceros: la licencia Apache 2.0 y los formatos BF16/NVFP4 facilitan su adaptación y despliegue en infraestructura propia.

## Benchmarks y rendimiento

Resultados reportados a effort=0.99. Las puntuaciones de comparación se generaron el 14 de julio de 2026.

| Benchmark | Inkling | Nemotron 3 Ultra | Kimi K2.5 | Kimi K2.6 | GLM 5.2 | DeepSeek V4 Pro | Gemini 3.1 Pro (high) | Claude Fable 5 (max) | GPT 5.6 Sol (xhigh) |
|---|---|---|---|---|---|---|---|---|---|
| HLE (solo texto) | 29,7 % | 26,6 % | 29,4 % | 35,9 % | 40,1 % | 35,9 % | 44,7 % | 53,3 % | 47,2 % |
| HLE (con herramientas) | 46,0 % | 37,4 % | 50,2 % | 54,0 % | 54,7 % | 48,2 % | 51,4 % | 64,5 % | 55,0 % |
| AIME 2026 | 97,1 % | 94,2 % | 95,8 % | 96,4 % | 99,2 % | 96,7 % | 98,3 % | – | 99,9 % |
| GPQA Diamond | 87,2 % | 86,7 % | 87,9 % | 91,1 % | 89,5 % | 88,8 % | 94,1 % | 92,6 % | 94,1 % |
| SWEBench Verified | 77,6 % | 70,7 % | 76,8 % | 80,2 % | – | 80,6 % | 80,6 % | 95,0 % | – |
| SWEBench Pro (Public) | 54,3 % | 46,4 % | 50,7 % | 58,6 % | 62,1 % | 55,4 % | 54,2 % | 80,0 % | 6 % (dato incompleto en la fuente) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,9 TB (975 mil millones de parámetros × 2 bytes), lo que exige múltiples aceleradores.
- VRAM estimada en NVFP4: alrededor de 500 GB, distribuible en varios nodos.
- GPU recomendadas: clústeres de H100 o H200 con interconnect de alta velocidad (NVLink/InfiniBand); A100 de 80 GB en configuraciones multi-nodo para BF16.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed, Unsloth y transformers; también disponible vía API en proveedores de inferencia de terceros y en el Tinker Playground.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HLE (tools) | SWEBench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling | 975B totales / 41B activos | no disponible | 46,0 % | 77,6 % | Apache 2.0 | Pesos abiertos |
| Kimi K2.6 | no disponible | no disponible | 54,0 % | 80,2 % | Pesos abiertos (licencia no especificada) | Pesos abiertos |
| GLM 5.2 | no disponible | no disponible | 54,7 % | no disponible | Pesos abiertos (licencia no especificada) | Pesos abiertos |
| DeepSeek V4 Pro | no disponible | no disponible | 48,2 % | 80,6 % | Pesos abiertos (licencia no especificada) | Pesos abiertos |
| Gemini 3.1 Pro (high) | no disponible | no disponible | 51,4 % | 80,6 % | Propietaria | Solo API |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de internet y sintéticos, es previsible que herede sesgos presentes en esas fuentes.
- Riesgo de alucinación: inherente a los modelos generativos; los resultados en HLE (29,7 % sin herramientas) indican que el razonamiento complejo sigue siendo un área de mejora.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible, lo que dificulta planificar su uso en tareas de contexto muy largo.
- Limitaciones de idioma: el modelo está optimizado para inglés; las capacidades multilingües se describen como generales, sin garantías de calidad equivalente en otros idiomas.
- Restricciones de audio e imagen: el audio debe ser WAV a 16 kHz y preferiblemente inferior a 20 minutos; las imágenes deben tener dimensiones entre 40 px y 4096 px para un rendimiento óptimo.
- Licencia Apache 2.0: permite uso comercial, pero el autor publica además una política de uso aceptable que conviene revisar antes de desplegar en producción.
- Requisitos de hardware extremos: el tamaño del repositorio (1904,8 GB) y los 975 mil millones de parámetros limitan el despliegue a infraestructura de clúster; no es viable en entornos de consumo.
- Madurez: el modelo se publicó el 1 de diciembre de 2026 y cuenta con 26 descargas y 0 likes, por lo que la comunidad aún no ha acumulado experiencia de producción significativa.

## Enlaces

- Hugging Face: https://huggingface.co/omegabasel/Inkling
- Pesos BF16 (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling
- Pesos NVFP4: https://huggingface.co/thinkingmachines/Inkling-NVFP4
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#Inkling
- Receta de Unsloth: https://unsloth.ai/docs/models/inkling
- Blog de Hugging Face: https://hf.co/blog/thinkingmachines-inkling
