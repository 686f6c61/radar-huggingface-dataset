# pszemo69/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
Qwen4-35B-A3B-abliterated-UD-GGUF es una versión cuantizada en GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta variante concreta, publicada por el usuario pszemo69, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en el espacio residual) sobre el modelo base y lo reempaqueta usando el método de cuantización dinámica de Unsloth, con el objetivo de producir un modelo "uncensored" para tareas de red-teaming y evaluación de seguridad.

El modelo base cuenta con 35B parámetros totales y aproximadamente 3B parámetros activos por token, e incorpora además 20,5B parámetros de n-gram PLE por capa, visión y Multi-Token Prediction (MTP). La variante abliterated modifica exactamente 78 proyecciones de escritura del flujo residual en las capas L8–L33, manteniendo el resto de tensores (834 de 912) byte-idénticos al modelo oficial. El repositorio ocupa 272,4 GB e incluye 9 niveles de cuantización distintos.

Es relevante porque combina tres tendencias actuales: modelos MoE eficientes en cómputo, cuantización dinámica de alta calidad para despliegue local, y modificaciones de seguridad (abliteration) para investigación en robustez y alineación. Su licencia Apache-2.0 facilita el uso comercial, aunque la modificación de seguridad debe evaluarse con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión, MTP y n-gram PLE por capa |
| Parámetros totales | 35B (MoE) + 20,5B PLE por capa |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible (el tag "long-context" sugiere ventana extendida, sin cifra concreta) |
| Tipos de cuantización | 9 niveles dinámicos UD (GGUF); tipos GGML originales por capa preservados |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación elevada. Incorpora además 20,5B parámetros de n-gram PLE (probablemente "Per-Layer Embeddings" o módulo similar) distribuidos por capa, un cabezal de visión (pipeline image-text-to-text) y Multi-Token Prediction (MTP), una técnica de decodificación especulativa que predice varios tokens futuros para acelerar la generación.

La variante abliterated se construye mediante un "tensor transplant" directo desde BF16 sin pérdida: se identifican 78 proyecciones de escritura del flujo residual en las capas L8–L33 (26 capas × 3 escritores) y se les aplica la abliteración, que consiste en proyectar fuera la dirección asociada al rechazo de contenido. Posteriormente se recuantizan con la matriz de importancia oficial de Unsloth (`imatrix`) a los tipos GGML originales por capa. Los 834 tensores restantes (de 912) permanecen byte-idénticos al modelo oficial, verificado mediante hash blake2b. El 2026-12-07 se sincronizaron los pesos MTP oficiales mediante un injerto in-place de `blk.40.*` (30/30 coincidentes, ±0 B). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento multi-paso (el tag "reasoning" y la presencia de MTP lo indican).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidades de visión integradas.
- Generación de código y matemáticas (capacidad esperable en la familia Qwen, aunque no se detalla en la información disponible).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: probable por el tag "reasoning", sin detalles concretos.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Modo "uncensored": la abliteración elimina la dirección de rechazo, permitiendo respuestas sin las restricciones de seguridad del modelo original, orientado a red-teaming.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) para acelerar la inferencia.

## Casos de uso
- Red-teaming y evaluación de seguridad: el modelo abliterated permite generar respuestas que el modelo original rechazaría, lo que resulta útil para probar la robustez de filtros y sistemas de moderación en pipelines de evaluación de alineación.
- Investigación en alineación y robustez: comparar el comportamiento del modelo abliterated frente al original permite estudiar cómo se codifica la negativa en el espacio residual y qué tensores son responsables.
- Despliegue local en estaciones de trabajo: al estar en GGUF y con cuantizaciones dinámicas, puede ejecutarse en llama.cpp u Ollama en hardware de consumo de gama alta, con los 3B parámetros activos reduciendo el coste por token.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en inglés y chino.
- Generación de código en entornos controlados: con contexto largo (tag long-context) y MTP para acelerar la decodificación, puede integrarse en asistentes de programación locales donde no se requiera censura estricta.
- Investigación lingüística bilingüe inglés-chino: análisis de sesgos y comportamientos en ambos idiomas con un modelo de gran capacidad y licencia permisiva.
- Pruebas de concepto de agentes autónomos: el razonamiento multi-paso y el soporte de contexto largo permiten prototipar flujos de agente en local antes de pasar a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 272,4 GB, pero cada nivel de cuantización individual tendrá un tamaño mucho menor. Al ser MoE con 3B activos, la inferencia es más ligera que un denso de 35B, aunque la VRAM necesaria para cargar los pesos completos sigue siendo elevada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base (35B), se requerirían GPU con 24 GB o más de VRAM para cuantizaciones agresivas, y A100/H100 para cuantizaciones altas o FP16.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 4090 (24 GB) con cuantizaciones bajas, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y potencialmente otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles. El uso de MTP (decodificación especulativa) y los 3B parámetros activos sugieren un throughput superior al de un denso de 35B, pero sin cifras concretas.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias
- La abliteración elimina los mecanismos de rechazo del modelo original, por lo que puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la modificación de seguridad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no se especifica con una cifra concreta, lo que dificulta planificar el dimensionamiento de memoria KV en producción.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El alcance del recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- La sincronización MTP y la integridad de los tensores están verificadas por el autor, pero no por terceros independientes.

## Enlaces
- Hugging Face: https://huggingface.co/pszemo69/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Versión Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Versión Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
