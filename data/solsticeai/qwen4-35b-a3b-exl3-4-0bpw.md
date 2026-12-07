# SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantización EXL3 de 4.0 bits por peso (bpw) del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen. La cuantización la firma SolsticeAI mediante exllamav3 v1.7.0 con la opción `-hq` y `-ngb 8`, y mantiene la licencia Apache-2.0 del modelo base. El resultado es un repositorio autónomo de 41,4 GB que contiene los pesos cuantizados, la tabla de embeddings n-gram y los ficheros de tokenizador y procesador de Qwen4.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35B de parámetros nominales y 3B activos por token, orientado a tareas multimodales de imagen-texto a texto (pipeline `image-text-to-text`). La cuantización EXL3 está pensada para inferencia eficiente en GPUs de consumo y de datacenter mediante exllamav3, con soporte directo en TabbyAPI como servidor compatible con la API de OpenAI.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 35B en hardware mucho más modesto que el modelo en precisión completa, con una perplejidad medida en wikitext-2 de 7,5126 ± 0,0528 (4,14 bpw efectivos incluyendo la cabeza de 6 bits). Es una opción práctica para despliegues locales de asistentes multimodales con requisitos de VRAM contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4; cuantizado con EXL3 (exllamav3) |
| Parametros totales | 35B nominales (10.265.124.480 parámetros contados en safetensors del quant) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (4,14 bpw efectivos con cabeza de 6 bits); otras anchuras en el repo multi-quant y GGUF en repo aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B de parámetros totales con 3B activos por token, lo que reduce el coste computacional por paso de decodificación manteniendo capacidad representacional alta. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base incorpora un codificador visual y un procesador multimodal para entrada de imágenes junto a texto. La model card de esta cuantización no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base Qwen/Qwen4-35B-A3B, que no se incluye en la información proporcionada.

La innovación técnica de esta ficha es la cuantización EXL3 con exllamav3 v1.7.0, aplicada con el comando `convert.py -b 4.0 -hq -ngb 8`. La opción `-hq` activa el modo de alta calidad y `-ngb 8` configura los grupos de cuantización (n-gram blocks) a 8. El repositorio incluye además una tabla de embeddings n-gram (`ngram_embedding.safetensors`) que forma parte del esquema EXL3 y que debe cargarse junto a las capas cuantizadas. La verificación de integridad (completeness check) del build se declara correcta y la perplejidad medida en wikitext-2 es 7,5126 ± 0,0528, un dato que permite comparar la degradación frente al modelo en precisión completa.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto de entrada (`image-text-to-text`): acepta imágenes junto a prompts textuales y produce respuestas textuales.
- Capacidad de código y matemáticas: esperable por la familia Qwen4, aunque la model card de esta cuantización no detalla evaluaciones específicas.
- Soporte multilingüe: no documentado en esta ficha; depende del modelo base.
- Tool calling y function calling: no documentado explícitamente en la model card de la cuantización; debe verificarse contra la model card del modelo base.
- Modo de razonamiento extendido (thinking): no documentado en esta ficha.
- Ejecución local mediante exllamav3 y servidor compatible con OpenAI a través de TabbyAPI.

## Casos de uso

- Asistente multimodal local en estación de trabajo: cargar el quant EXL3 4.0 bpw en exllamav3 o TabbyAPI permite tener un asistente que acepta imágenes y texto con un consumo de VRAM contenido (entorno a 25-30 GB en función del contexto), adecuado para equipos con una RTX 4090 o A6000.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite extraer descripciones, resúmenes o respuestas sobre capturas, diagramas o páginas escaneadas en flujos de procesamiento por lotes.
- Servidor de inferencia compatible con OpenAI: TabbyAPI expone el modelo con la API de OpenAI, de modo que aplicaciones existentes pueden apuntar al endpoint sin cambios de código, útil para prototipos y entornos de desarrollo internos.
- Evaluación comparativa de cuantizaciones: al disponer de la perplejidad wikitext-2 (7,5126 ± 0,0528) y de otras anchuras en el repo multi-quant y GGUF, sirve para medir el compromiso calidad/VRAM antes de fijar una anchura en producción.
- Investigación sobre MoE multimodal: los 3B activos por token permiten estudiar comportamiento de modelos MoE multimodales con coste de decodificación reducido en comparación con un denso de 35B.
- Despliegue en clústeres pequeños con GPUs de consumo: al ser un quant de 41,4 GB, puede repartirse entre dos GPUs de 24 GB (por ejemplo, 2× RTX 4090) con tensor parallelism de exllamav3, habilitando inferencia multimodal sin GPUs de datacenter.
- Fine-tuning o adaptación ligera: aunque el formato EXL3 no está pensado para entrenamiento directo, el repo GGUF y el modelo base en safetensors permiten experimentar con adaptadores sobre el modelo sin cuantizar y luego re-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de calidad reportado por el autor es la perplejidad en wikitext-2:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (EXL3 4.0 bpw) | 7,5126 ± 0,0528 |
| Bits por peso efectivos | 4,14 (incluye cabeza de 6 bits) |
| Comprobación de integridad | OK |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 41,4 GB; en carga completa con contexto moderado se recomienda al menos 48 GB de VRAM para una sola GPU, o 2× 24 GB con reparto entre GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB, A6000 48 GB, L40S 48 GB; en consumer, 2× RTX 4090 24 GB o 2× RTX 3090 24 GB.
- ¿Cabe en una consumer GPU? No en una sola de 24 GB; sí repartido entre dos de 24 GB o en una de 48 GB.
- Opciones de despliegue: exllamav3 (chat de ejemplo `examples/chat.py -mode qwen4`), TabbyAPI como servidor compatible con OpenAI. El repo GGUF permite llama.cpp y Ollama, pero no es este repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El carácter MoE con 3B activos sugiere throughput por token superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw | 35B (MoE) | 3B | no disponible | Apache-2.0 | EXL3 safetensors | Quant 4,0 bpw; PPL wikitext-2 7,5126 |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | 3B | no disponible | Apache-2.0 | safetensors | Modelo sin cuantizar; referencia de calidad |
| SolsticeAI/Qwen4-35B-A3B-EXL3 (multi-quant) | 35B (MoE) | 3B | no disponible | Apache-2.0 | EXL3 safetensors | Mismo modelo en varias anchuras EXL3 |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 35B (MoE) | 3B | no disponible | Apache-2.0 | GGUF | Para llama.cpp/Ollama |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; la comparación se limita a formato, licencia y anchura de cuantización.

## Limitaciones y advertencias

- La cuantización a 4,0 bpw introduce degradación respecto al modelo base; la perplejidad reportada (7,5126 ± 0,0528) debe compararse con la del modelo sin cuantizar antes de fijar esta anchura en producción.
- Requiere exllamav3 v1.7.0 o superior con soporte para Qwen4; versiones anteriores no cargarán el modelo.
- El tokenizador y el procesador de Qwen4 requieren `trust_remote_code=True`; conviene auditar el código remoto antes de ejecutarlo en entornos sensibles.
- El formato EXL3 está atado a exllamav3 y TabbyAPI; no es portable a vLLM, TGI o llama.cpp sin reconvertir (para llama.cpp existe el repo GGUF).
- No hay información sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto en la model card de la cuantización; deben consultarse en la model card del modelo base.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el cumplimiento de las condiciones del modelo base y de las dependencias (exllamav3) debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un build reciente (creado el 2026-12-05) sin validación comunitaria amplia.
- El número de parámetros contado en safetensors (10.265.124.480) no coincide con los 35B nominales del nombre; esto es esperable en un quant EXL3 con embeddings n-gram empaquetados y no debe interpretarse como un modelo de 10B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Repo GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
- Sitio del autor: https://solsticeai.ml
