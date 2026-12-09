# sazxt/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un modelo de lenguaje de aproximadamente 4.326 millones de parámetros (4,3B) publicado por el usuario sazxt en Hugging Face. Se trata de una versión "abliterated" o "decensored" (sin alineamiento de rechazo) derivada del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez combina la nomenclatura de DeepSeek y Qwen3.5 con técnicas de destilación y ajuste supervisado (SFT). El repositorio contiene únicamente cuantizaciones GGUF estáticas generadas por mradermacher, no los pesos originales en safetensors.

El modelo está etiquetado con los descriptores reasoning, distillation, deepseek, sft, mtp, math, stem, heretic y uncensored, lo que sugiere un enfoque en razonamiento, matemáticas y disciplinas STEM, con capacidades multimodales (se incluyen ficheros mmproj para visión). Los idiomas declarados son inglés, chino, coreano, japonés, español y ruso.

Su relevancia es limitada y debe evaluarse con cautela: el repositorio no incluye model card propia (solo la plantilla de cuantización de mradermacher), no tiene descargas ni likes, y la información sobre arquitectura, contexto y entrenamiento es prácticamente inexistente. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas qwen3_5, transformer; sin detalle en la model card) |
| Parametros totales | 4.326.350.848 (aprox. 4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parámetros del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card. Las etiquetas indican qwen3_5, reasoning, distillation, deepseek, sft y mtp, lo que sugiere una arquitectura transformer derivada de la familia Qwen3.5, con destilación desde un modelo mayor (presumiblemente de la familia DeepSeek) y ajuste supervisado. La etiqueta "mtp" podría referirse a multi-token prediction, aunque no se confirma.

El proceso de "abliteration" o "decensored" implica la eliminación o atenuación de las direcciones de rechazo en el espacio de activaciones, típicamente mediante la substracción de vectores de rechazo calculados a partir de pares de prompts. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card del repositorio es la plantilla estándar de mradermacher para cuantizaciones estáticas, sin información técnica del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno (tag conversational).
- Razonamiento (tag reasoning), presumiblemente con modo de pensamiento y etiquetas think, aunque no se documenta explícitamente.
- Matemáticas y disciplinas STEM (tags math, stem).
- Capacidades multimodales: se incluyen ficheros mmproj (Q8_0 y f16) como suplemento multi-modal, lo que indica soporte de visión en el modelo base.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Modelo "uncensored"/"abliterated": menor tendencia a rechazar peticiones, sin garantía de calidad ni seguridad.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).

## Casos de uso

- Experimentación con modelos "abliterated": útil para investigadores que estudian el efecto de la eliminación de direcciones de rechazo en el comportamiento del modelo, comparando respuestas con la versión alineada.
- Despliegue local en hardware modesto: con cuantizaciones de 2,1 a 4,7 GB, cabe en GPUs de consumo (8-12 GB VRAM) y permite prototipado rápido en portátiles.
- Generación de código y matemáticas en entornos controlados: las etiquetas math y stem sugieren utilidad para resolver problemas técnicos, aunque sin benchmarks que lo respalden.
- Procesamiento multilingüe ligero: cubre seis idiomas, adecuado para tareas de traducción o generación en inglés, chino, coreano, japonés, español y ruso en contextos de bajo recursos.
- Análisis de imágenes con el suplemento mmproj: permite incorporar entrada visual en pipelines de llama.cpp con capacidades multimodales básicas.
- Filtrado y generación de contenido sin restricciones de rechazo: para casos donde el alineamiento estándar interfiere (por ejemplo, investigación en seguridad o generación creativa), asumiendo los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 4,7 GB (Q8_0); f16 requiere unos 8,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más (Q4_K_M ~2,9 GB, Q8_0 ~4,7 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta tgi), transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,3B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj) |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Alineado, sin ablación |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Alineado, contexto amplio |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Alineado, buen rendimiento STEM |

La comparación es orientativa: no hay datos de benchmarks del modelo evaluado, por lo que no puede establecerse una comparación de rendimiento objetiva. Los modelos alternativos citados son referencias de tamaño similar ampliamente documentadas.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no se documentan arquitectura, contexto, dataset ni proceso de entrenamiento.
- Modelo "uncensored"/"abliterated": elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto; no apto para producción sin filtros adicionales.
- Riesgo elevado de alucinación: sin benchmarks ni evaluación publicada, no hay evidencia de fiabilidad.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta): la calidad del artefacto no está contrastada.
- El repositorio contiene solo cuantizaciones GGUF; el modelo base en safetensors debe obtenerse del repositorio xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.
- La licencia Apache 2.0 se declara, pero conviene verificar que el modelo base y los datos de entrenamiento respeten dicha licencia, dado que la ablación puede derivar de pesos con otras condiciones.
- Idiomas limitados a seis; sin garantía de calidad en español más allá de la etiqueta declarada.
- Fecha de creación futura (2026-12-09) en los metadatos: posible error o artefacto del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sazxt/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix (ponderadas): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
