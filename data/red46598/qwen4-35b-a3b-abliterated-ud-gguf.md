# Red46598/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Red46598/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El autor de esta variante es Red46598, que parte del repositorio cuantizado de unsloth (unsloth/Qwen4-35B-A3B-GGUF) como modelo base.

La ficha declara la etiqueta de pipeline image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y está orientada a tareas de razonamiento, contexto largo, red-teaming y generación de código. El modelo se distribuye en formato GGUF para su uso con llama.cpp y otras herramientas compatibles, e incluye cuantizaciones dinámicas ("UD", Unsloth Dynamic) en varios niveles de compresión.

Su relevancia radica en ofrecer una variante sin las restricciones de alineación habituales (mediante la técnica de abliteration, que elimina direcciones de rechazo del espacio de activaciones), lo que la hace útil para investigación en seguridad, evaluación de sesgos y aplicaciones donde se requiere control total sobre las respuestas del modelo. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun etiquetas moe/mixture-of-experts |
| Parametros totales | 35B (segun nomenclatura del nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (etiqueta long-context) |
| Tipos de cuantizacion | GGUF dinamico (UD), 9 niveles declarados en la model card |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de 3B pese a la capacidad total de 35B. La variante es una cuantización GGUF dinámica (UD) realizada por Red46598 sobre el modelo cuantizado de unsloth, que a su vez deriva del Qwen4-35B-A3B original.

La característica diferencial es la "abliteration": una técnica de modificación de pesos que identifica y elimina las direcciones de activación asociadas al comportamiento de rechazo, produciendo un modelo "uncensored" que responde a solicitudes que el modelo base rechazaría. La model card menciona también "tensor-transplant" y "lora" entre las etiquetas, lo que sugiere que el proceso de abliteration pudo combinar trasplante de tensores y ajuste con LoRA. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiqueta reasoning).
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Generación y análisis de código.
- Soporte de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento "abliterated"/"uncensored": menor tasa de rechazos ante solicitudes sensibles.
- Orientado a red-teaming y evaluación de seguridad.
- No se confirma soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite evaluar cómo responde un LLM sin alineación de rechazo ante prompts adversarios, lo que resulta útil para construir clasificadores de seguridad y estudiar vectores de ataque.
- Evaluación de sesgos y alucinaciones: al eliminar las capas de rechazo, se pueden observar las respuestas "crudas" del modelo base y medir la tendencia a generar contenido no deseado sin la interferencia del filtro de alineación.
- Generación de código en entornos controlados: con 3B parámetros activos y arquitectura MoE, el modelo ofrece un equilibrio entre calidad y coste computacional adecuado para autocompletado y revisión de código en pipelines internos.
- Procesamiento de documentos con imágenes: la capacidad image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Análisis de contexto largo: la etiqueta long-context sugiere que puede manejar conversaciones o documentos extensos, útil para resumen y recuperación sobre corpus largos.
- Despliegue local en hardware de consumo: al estar en formato GGUF con cuantizaciones dinámicas de 9 niveles, puede ejecutarse con llama.cpp en equipos con GPU de gama media o incluso CPU, facilitando prototipado sin infraestructura de nube.
- Experimentación con técnicas de cuantización: el repositorio sirve como referencia para comparar el impacto de distintos niveles UD en calidad y tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 272,4 GB en total, lo que corresponde a la suma de los 9 niveles de cuantización. Cada nivel individual tendrá un tamaño menor, pero no se especifica cuál.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de parámetros (35B totales, 3B activos), se espera que las cuantizaciones más agresivas quepan en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantización elegido.
- Opciones de despliegue: llama.cpp (etiqueta llama-cpp), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Red46598/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | apache-2.0 (segun modelo base) | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; no es adecuado para despliegues públicos sin capas de moderación adicionales.
- Riesgo elevado de alucinación y de respuestas incorrectas en dominios sensibles, agravado por la ausencia de alineación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto exacta no está documentada, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- El repositorio ocupa 272,4 GB, lo que implica un coste de almacenamiento considerable si se descargan todos los niveles.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin censura conlleva responsabilidad legal y reputacional; se recomienda revisar las políticas de contenido aplicables.
- No hay evidencia de soporte de tool calling ni de agentes multi-paso en la documentación disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Red46598/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante relacionada del autor SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
