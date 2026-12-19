# OSMIA/OSM-IA-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

OSM-IA-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una redistribución de cuantizaciones GGUF realizada por el usuario OSMIA sobre el modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. Se trata de un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) derivado de la familia Qwen3.5, con etiquetas que indican destilación desde DeepSeek, entrenamiento mediante SFT y RL (GSPO), soporte de razonamiento, matemáticas, STEM y tool calling, y una variante "uncensored/abliterated" que elimina las capas de rechazo del modelo original.

El modelo está pensado para despliegue local en entornos con recursos limitados, ya que las cuantizaciones GGUF permiten ejecutarlo desde 4,0 GB (Q2_K) hasta 18,5 GB (f16). Su relevancia radica en combinar un tamaño de 9B con capacidades de razonamiento y function calling en seis idiomas (inglés, chino, coreano, japonés, español y ruso), todo bajo licencia Apache 2.0.

La model card disponible es exclusivamente la plantilla estándar de cuantización de mradermacher, sin documentación técnica detallada sobre el entrenamiento del modelo base ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas del repositorio); detalles concretos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes ponderadas i1 disponibles en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para multimodal) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a la familia Qwen3.5 con técnicas de destilación desde DeepSeek, SFT, RL con GSPO (Group Sequence Policy Optimization) y MTP (Multi-Token Prediction). El modelo base fue modificado mediante técnicas de "abliteration" o "decensoring" para eliminar los mecanismos de rechazo, lo que explica las etiquetas `heretic`, `uncensored` y `abliterated`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO más allá de las etiquetas GSPO y RL mencionadas. La presencia de archivos `mmproj` (multi-modal projection) sugiere capacidad de procesamiento de imágenes, pero no se documenta en la información proporcionada.

## Capacidades

- Generación de texto conversacional con soporte multi-turno (etiqueta `conversational`).
- Razonamiento explícito mediante modo de pensamiento (etiqueta `reasoning`; la model card no detalla el formato de las etiquetas think).
- Razonamiento matemático y resolución de problemas STEM (etiquetas `math`, `stem`).
- Soporte de tool calling y function calling (etiquetas `tool-use`, `function-calling`).
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Capacidad multimodal aparente por la presencia de archivos `mmproj` (proyección multimodal), aunque no se documenta el tipo de modalidad.
- Comportamiento sin filtros de rechazo (variante uncensored/abliterated).

## Casos de uso

- Asistente de código local en estaciones de trabajo: con cuantización Q4_K_M (5,9 GB) puede ejecutarse en GPU de consumo y utilizarse como copiloto de programación con tool calling para invocar APIs o ejecutar comandos.
- Atención al cliente multilingüe: el soporte de seis idiomas y conversación multi-turno permite desplegar un chatbot en español, inglés o japonés sin modelos adicionales.
- Investigación en seguridad de LLMs: la variante abliterated es útil para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base alineado.
- Generación de contenido sin restricciones editoriales: aplicaciones creativas o periodísticas donde los filtros estándar resultan limitados, siempre bajo responsabilidad del operador.
- Razonamiento matemático y STEM en entornos educativos o de análisis técnico, aprovechando las etiquetas de entrenamiento específicas.
- Automatización de agentes con function calling: pipelines que requieren invocar herramientas externas (APIs, bases de datos) con un modelo pequeño desplegable en local.
- Procesamiento de documentos con entrada de imagen (si se confirma la capacidad multimodal mediante los archivos mmproj) para tareas de extracción de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,0 GB (Q2_K) y 18,5 GB (f16), pasando por 5,9 GB en Q4_K_M, la opción recomendada por el cuantizador.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca f16 o alto throughput.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB con Q4_K_M o superior; incluso GPUs de 8 GB pueden ejecutar Q3_K_M o Q4_K_S con offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (para versiones no GGUF), TGI (etiqueta `text-generation-inference` en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSM-IA-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9,2B | No disponible | Apache 2.0 | GGUF en HF |
| Modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2B | No disponible | Apache 2.0 (segun este repo) | Pesos completos en HF |
| Qwen3-8B (familia Qwen3.5) | ~8B | No disponible en esta ficha | Apache 2.0 | Múltiples formatos |
| DeepSeek-R1-Distill-Qwen-7B | ~7B | No disponible en esta ficha | MIT/Apache 2.0 | Múltiples formatos |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina los mecanismos de rechazo del modelo original, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; no es adecuada para despliegues públicos sin moderación adicional.
- Riesgo de alucinación presente como en cualquier LLM de 9B; no se han publicado evaluaciones de fidelidad.
- No se documenta la longitud de contexto, lo que impide garantizar el rendimiento en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por la variante sin filtros.
- La model card no proporciona información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una redistribución reciente sin validación comunitaria.
- El tamaño del repositorio (85,1 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Repositorio original de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Cuantizaciones ponderadas i1: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Discord del autor: https://discord.gg/hKrYsatX9X
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
