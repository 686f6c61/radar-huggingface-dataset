# ProjectMercy/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

ProjectMercy/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "abliterated" (eliminación de la dirección de rechazo en los pesos) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El autor de la cuantización es ProjectMercy, y el modelo base sobre el que se construye es `unsloth/Qwen4-35B-A3B-GGUF`, que a su vez deriva de la familia Qwen4 de Alibaba.

La ficha corresponde a una variante "uncensored" orientada a red-teaming y evaluación de seguridad, con cuantizaciones dinámicas UD-GGUF (Unsloth Dynamic) en varios niveles. El repositorio ocupa 272,4 GB, lo que refleja la presencia de múltiples cuantizaciones en un mismo espacio. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (visión-lenguaje), aunque la model card no detalla las capacidades de visión.

La relevancia de esta ficha es doble: por un lado, documenta una variante sin censura de un MoE de última generación con ventana de contexto larga y modo de razonamiento; por otro, advierte de que los datos técnicos publicados son muy escasos (0 descargas, 0 likes, sin benchmarks), por lo que la evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiqueta `moe` y `mixture-of-experts` |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; sin verificar) |
| Longitud de contexto | no disponible (la etiqueta `long-context` aparece, pero sin cifra) |
| Tipos de cuantizacion | GGUF dinámico UD (Unsloth Dynamic) en 9 niveles; etiqueta `dynamic` |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | image-text-to-text (multimodal) |
| Repositorio | 272,4 GB |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad de un modelo de 35B. La model card menciona las etiquetas `moe`, `mixture-of-experts`, `long-context` y `reasoning`, lo que sugiere soporte de ventana de contexto extendida y modo de razonamiento con etiquetas think.

La variante es "abliterated": se ha aplicado una técnica de edición de pesos (tensor transplant / abliteración) para eliminar la dirección de rechazo en las representaciones internas, con el objetivo de reducir los comportamientos de negativa del modelo. La model card también menciona `lora` y `tensor-transplant`, lo que indica que la modificación se realizó mediante LoRA y trasplante de tensores. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento (etiqueta `reasoning`; etiquetas think mencionadas en la model card).
- Capacidades multimodales de imagen a texto (`image-text-to-text`), aunque sin detalle de tareas concretas.
- Soporte de contexto largo (etiqueta `long-context`, sin cifra concreta).
- Capacidades multilingües limitadas a inglés y chino.
- Orientación a red-teaming y evaluación de seguridad (etiqueta `red-teaming`).
- Comportamiento "uncensored" / "abliterated": menor tasa de rechazos en solicitudes sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo, al estar abliterated, permite generar respuestas que un modelo censurado rechazaría, lo que lo hace útil para probar filtros, clasificadores de contenido y sistemas de moderación en entornos controlados.
- Investigación sobre alineación y seguridad: permite estudiar cómo la eliminación de la dirección de rechazo afecta a la calidad, la coherencia y la tasa de alucinación, comparando contra el modelo base censurado.
- Evaluación de cuantizaciones dinámicas: al ofrecer 9 niveles UD-GGUF, permite medir el impacto de la cuantización en un MoE de 35B con 3B activos, útil para decidir qué nivel desplegar en producción.
- Despliegue local en hardware de consumo: al ser GGUF y con 3B activos, puede ejecutarse en GPUs consumer (por ejemplo, RTX 4090) con niveles de cuantización bajos, para prototipos y pruebas offline.
- Generación de código y texto en inglés y chino: adecuado para tareas bilingües de generación y resumen, siempre que no se requiera cumplimiento estricto de políticas de contenido.
- Evaluación de contexto largo: la etiqueta `long-context` sugiere uso en tareas de resumen de documentos extensos y recuperación aumentada, aunque la longitud exacta no está publicada.
- Pruebas de robustez de pipelines de moderación: integrar el modelo en un banco de pruebas para generar prompts adversarios y validar clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con 35B totales y 3B activos, la VRAM depende del nivel de cuantización GGUF elegido; el repositorio de 272,4 GB incluye múltiples niveles, por lo que el peso real de cada archivo debe consultarse en el árbol del repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, se espera que niveles bajos de cuantización quepan en GPUs consumer de gama alta (por ejemplo, RTX 4090) y que niveles altos requieran A100/H100, pero no hay datos confirmados.
- Cabe en consumer GPU: probable en cuantizaciones bajas, sin confirmación oficial.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp`), y por extensión cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.); vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProjectMercy/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (GGUF) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" / "uncensored": la eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es apto para despliegues orientados a usuarios finales sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modelo base y la variante abliterated pueden alucinar, especialmente en tareas de razonamiento y contexto largo.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- Contexto: la etiqueta `long-context` no viene acompañada de una cifra verificable.
- Licencia Apache-2.0: permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de uso aceptable de plataformas y proveedores.
- Datos de entrenamiento y benchmarks no publicados: no se puede verificar el rendimiento real ni la composición del dataset.
- Repositorio de 272,4 GB: el tamaño refleja múltiples cuantizaciones; debe seleccionarse el archivo concreto antes de descargar.
- Recuento de parámetros sin verificar: el tamaño de pesos y la VRAM no deben inferirse del nombre del modelo.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectMercy/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante relacionada (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
