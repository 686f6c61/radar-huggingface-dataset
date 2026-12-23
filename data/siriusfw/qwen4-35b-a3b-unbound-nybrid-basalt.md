# SiriusFW/Qwen4-35B-A3B-Unbound-Nybrid-Basalt

## Resumen

SiriusFW/Qwen4-35B-A3B-Unbound-Nybrid-Basalt es una variante híbrida y cuantizada del modelo nokeepai/Qwen4-35B-A3B-Unbound-Basalt, preparada específicamente para el motor de inferencia Basalt. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado de la familia Qwen4 y ajustado por Nokeep Labs en su variante "Unbound" (sin restricciones de censura).

El modelo es multimodal, con pipeline image-text-to-text, y está orientado a tareas de generación de texto e imagen a texto en inglés y chino, con soporte multilingüe adicional. Su relevancia radica en la combinación de una cuantización mixta (MXFP8 en las cinco primeras y cinco últimas capas, NVFP4 en el resto) que reduce el tamaño del repositorio a 48,4 GB manteniendo la arquitectura MoE, lo que facilita el despliegue en GPUs con memoria limitada.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, aunque el ajuste "uncensored" implica que el modelo no incorpora las salvaguardas habituales de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), híbrida con cuantización mixta MXFP8/NVFP4 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (primeras 5 y últimas 5 capas), NVFP4 (resto de capas) |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato nativo del motor Basalt); repo de 48,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, lo que permite un coste de inferencia cercano al de un modelo de 3B mientras se dispone de la capacidad representacional de un modelo de 35B. La variante "Nybrid" aplica una cuantización mixta: las cinco primeras y las cinco últimas capas se almacenan en MXFP8 (formato de punto flotante de 8 bits con escalado microscópico), mientras que las capas intermedias usan NVFP4 (formato de 4 bits de NVIDIA con escalado por bloque). Esta distribución busca preservar la precisión en las capas de entrada y salida, más sensibles, y comprimir agresivamente el cuerpo del modelo.

El modelo es un fine-tuning de nokeepai/Qwen4-35B-A3B-Unbound-Basalt, que a su vez deriva de la familia Qwen4. La variante "Unbound" de Nokeep Labs se caracteriza por eliminar las restricciones de censura del modelo base. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con soporte multilingüe adicional.
- Procesamiento multimodal image-text-to-text: el modelo acepta imágenes como entrada junto con texto.
- Arquitectura MoE con 3B parámetros activos, lo que reduce el coste computacional por token.
- Variante "uncensored": el modelo no aplica las salvaguardas de contenido habituales del modelo base.
- Capacidad de razonamiento multi-paso inherente a la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones en inglés y chino con capacidad multimodal para interpretar capturas de pantalla o documentos enviados por el usuario, gracias a su pipeline image-text-to-text.
- Generación de código y asistencia técnica: con 3B parámetros activos y arquitectura MoE, el modelo ofrece un equilibrio entre calidad y coste de inferencia adecuado para entornos de desarrollo con múltiples peticiones concurrentes.
- Procesamiento de documentos con imágenes: extracción de información de facturas, formularios o capturas mediante la entrada multimodal, combinando comprensión visual y generación de texto estructurado.
- Investigación en modelos sin censura: la variante "Unbound" permite estudiar el comportamiento de modelos sin las restricciones de alineación habituales, útil para investigación en seguridad y evaluación de sesgos.
- Despliegue en entornos con VRAM limitada: la cuantización mixta MXFP8/NVFP4 reduce el peso del modelo a 48,4 GB, permitiendo su ejecución en GPUs de gama alta para consumo o en nodos con memoria moderada.
- Generación de contenido creativo en inglés y chino: la ausencia de filtros de contenido permite su uso en aplicaciones de escritura creativa sin restricciones temáticas, siempre que el operador asuma la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 48,4 GB en cuantización mixta MXFP8/NVFP4. Con 35B parámetros totales y 3B activos, la inferencia requiere cargar los pesos completos, por lo que se necesitan al menos 48-50 GB de VRAM para el modelo en memoria, más overhead para el contexto y el runtime.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o GPUs con al menos 48 GB de VRAM. En GPUs de 24 GB (RTX 4090) no cabe el modelo completo en esta cuantización.
- Cabe en consumer GPU: no en configuraciones de una sola GPU de 24 GB. Sería necesario un sistema multi-GPU o una cuantización adicional más agresiva no disponible en este repositorio.
- Opciones de despliegue: el modelo está preparado para el motor Basalt (library_name: basalt). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SiriusFW/Qwen4-35B-A3B-Unbound-Nybrid-Basalt | 35B | 3B | no disponible | Apache 2.0 | Basalt (MXFP8/NVFP4) |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B | 3B | no disponible | no disponible | Basalt |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | no disponible |

El modelo comparado más directo es su base, nokeepai/Qwen4-35B-A3B-Unbound-Basalt, del que hereda arquitectura y pesos, diferenciándose únicamente en la cuantización híbrida MXFP8/NVFP4 y el empaquetado para el motor Basalt. No se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Variante "uncensored": el modelo no incorpora las salvaguardas de contenido del modelo base, por lo que puede generar contenido sensible o inapropiado sin filtros. El operador debe implementar sus propias capas de moderación si el caso de uso lo requiere.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo de lenguaje, puede generar información incorrecta con apariencia de verosimilitud.
- Longitud de contexto no disponible: no se especifica la ventana de contexto, lo que impide estimar su idoneidad para tareas de contexto largo.
- Idiomas: el soporte principal es inglés y chino; el rendimiento en otros idiomas multilingües no está cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el ajuste "Unbound" pueden tener implicaciones de responsabilidad para el operador en aplicaciones sensibles.
- Dependencia del motor Basalt: el formato de pesos es específico del motor Basalt, lo que limita la portabilidad a otros runtimes de inferencia.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar la calidad del modelo frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo recién publicado, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SiriusFW/Qwen4-35B-A3B-Unbound-Nybrid-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
