# richardyoung/Qwen3.8-27B-MPOA-heretic

## Resumen

Qwen3.8-27B-MPOA-heretic es un fine-tune del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario richardyoung y publicado en Hugging Face. Se trata de una variante "abliterated" o "decensored": el autor ha aplicado técnicas de modificación de pesos (probablemente basadas en el método MPOA, mencionado en el nombre y asociado al paper arXiv:2611.17846) para eliminar los mecanismos de rechazo y censura del modelo original, manteniendo el resto de capacidades intactas. El resultado es un modelo multimodal de tipo image-text-to-text orientado a conversación sin restricciones de contenido.

El modelo conserva la arquitectura del Qwen3.8-27B original (familia Qwen3, tag `qwen3_5` en el repo), con 27.356.728.560 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 54,8 GB, lo que sugiere pesos en precisión bf16/fp16. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia es doble: por un lado, ejemplifica la práctica creciente de publicar variantes "heretic" reproducibles sobre modelos abiertos de gran tamaño; por otro, ofrece a investigadores un punto de partida para estudiar alineación, robustez y comportamiento de modelos sin rechazo. El número de descargas (136) y la ausencia de likes indican una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3, tag `qwen3_5`), image-text-to-text |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline `image-text-to-text`). No se dispone de información detallada sobre el número de capas, dimensión oculta, cabezas de atención ni mecanismos específicos (atención lineal, decodificación especulativa, etc.) en la información proporcionada. El tag `qwen3_5` sugiere que el repo se construyó con una versión concreta de la librería de modelado de Qwen.

El proceso de entrenamiento del fine-tune consiste, según la nomenclatura del autor, en una modificación de tipo MPOA (método referenciado en arXiv:2611.17846) orientada a eliminar el comportamiento de rechazo ("heretic", "abliterated", "decensored"). No se detalla el volumen de datos, la composición del dataset ni si hubo RLHF o DPO adicional. El tag "reproducible" indica que el autor documenta o permite reproducir el procedimiento. No hay información sobre tokens de entrenamiento ni sobre posibles etapas de alineación posteriores.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes junto con texto (image-text-to-text), lo que permite describir, analizar o razonar sobre contenido visual.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo (comportamiento "uncensored").
- Capacidades multilingües: no confirmadas explícitamente; dependen del modelo base Qwen3.8-27B.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo "thinking" o etiquetas think: no confirmado.
- Capacidades de código y matemáticas: presumibles por herencia del modelo base, pero no verificadas en esta ficha.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM de 27B sin mecanismos de rechazo, comparándolo con el base para analizar qué se pierde y qué se gana en utilidad y seguridad.
- Red teaming y evaluación de robustez: sirve como sujeto de pruebas para medir la eficacia de filtros externos, clasificadores de contenido o guardrails en producción.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que el modelo base rechazaría por políticas de contenido, con control humano posterior.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede emplearse para describir o extraer información de imágenes en conjuntos de datos de estudio.
- Experimentación con técnicas de edición de pesos: dado el tag "reproducible", es útil como referencia para replicar métodos de abliteration sobre otros modelos.
- Evaluación comparativa de fine-tunes: punto de partida para medir el impacto de la modificación MPOA en benchmarks estándar frente al Qwen3.8-27B original.
- Prototipado de asistentes conversacionales en entornos controlados donde no se requieran las salvaguardas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se necesitan 60-70 GB o más según longitud de contexto.
- Cuantización a 8 bits: en torno a 28-30 GB de VRAM, viable en una A100 40GB o H100.
- Cuantización a 4 bits: aproximadamente 15-18 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) o RTX 3090, siempre que se genere un GGUF (no publicado en el repo).
- GPU recomendadas: A100 80GB, H100 80GB o múltiples GPUs para precisión completa; A100 40GB o L40S para 8 bits.
- Consumer GPU: solo con cuantización agresiva (4 bits) y generando los pesos GGUF por cuenta propia, ya que el repo solo incluye safetensors.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints (tag `endpoints_compatible`); vLLM, TGI o llama.cpp no están confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen3.8-27B-MPOA-heretic | 27,36 B | no disponible | apache-2.0 | gated | Fine-tune abliterated, multimodal |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | apache-2.0 | presumiblemente abierto | Modelo original con alineación estándar |
| Otras variantes "heretic"/abliterated de la familia Qwen | variable | variable | variable | variable | Publicadas por la comunidad; comportamiento y calidad dependen del método aplicado |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o inexacto sin filtro. No apto para producción orientada al usuario final sin guardrails externos.
- Riesgo elevado de alucinación, agravado por la modificación de pesos, que puede degradar la calibración del modelo base.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del Qwen3.8-27B original.
- Longitud de contexto no especificada; no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0 declarada, pero el acceso es gated: es necesario aceptar condiciones en Hugging Face antes de descargar. Verificar que el uso comercial cumpla también con las condiciones del modelo base Qwen.
- Solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones oficiales, lo que complica el despliegue en hardware de consumo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que conserve las capacidades del base tras la modificación.
- Adopción muy baja (136 descargas, 0 likes): poca validación comunitaria y soporte limitado.
- El método MPOA y el paper asociado (arXiv:2611.17846) no están descritos en la información proporcionada; conviene revisar su rigor antes de confiar en la reproducibilidad declarada.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-MPOA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado (según tag): arXiv:2611.17846 (no verificado en la información disponible)
