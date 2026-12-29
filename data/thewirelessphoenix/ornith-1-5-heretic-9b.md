# TheWirelessPhoenix/Ornith-1.5-heretic-9B

## Resumen

Ornith-1.5-heretic-9B es una variante modificada del modelo base Ornith-1.5-9B, publicada por el usuario TheWirelessPhoenix en Hugging Face. La modificación se ha realizado con Heretic, una herramienta de intervención sobre pesos que altera el comportamiento del modelo mediante optimización automática. Según la model card, el proceso empleó 250 ensayos de optimización y los pesos resultantes se exportaron y fusionaron en formato Transformers.

El checkpoint conserva la arquitectura y el tamaño del modelo original, con 9.409.813.744 parámetros completos según los metadatos del Hub, y se distribuye en safetensors dentro de un repositorio de 18,8 GB. La etiqueta qwen3_5 sugiere una arquitectura de la familia Qwen 3.5, aunque no se dispone de confirmación detallada en la información proporcionada. El modelo se publica bajo licencia MIT, heredada del modelo base.

Su relevancia es sobre todo práctica para investigación en interpretabilidad y análisis de modificaciones de comportamiento: permite estudiar cómo una intervención sobre pesos altera las respuestas del modelo base. No obstante, el autor advierte explícitamente de que no se ha realizado ninguna evaluación independiente de capacidades ni de seguridad, por lo que no debe asumirse que mantenga el rendimiento o las garantías del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiqueta del Hub; detalles no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan revisiones cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos Transformers fusionados) |

## Arquitectura y entrenamiento

El modelo es un ajuste o intervención sobre el modelo base ornith-ai/Ornith-1.5-9B. La etiqueta qwen3_5 apunta a una arquitectura transformer de la familia Qwen 3.5, con 9.409.813.744 parámetros totales según los metadatos del Hub. No se dispone de información sobre número de capas, dimensiones ocultas, mecanismo de atención, longitud de contexto nativa ni si existe mezcla de expertos.

La modificación se llevó a cabo con Heretic mediante 250 ensayos de optimización, tras los cuales los pesos se exportaron como pesos Transformers fusionados. No se especifican los datos de entrenamiento ni los objetivos de la optimización más allá de la afirmación de que el checkpoint "cambia el comportamiento del modelo". Tampoco se indica si hubo ajuste fino adicional, RLHF o DPO. La model card no detalla la naturaleza exacta de la alteración introducida por Heretic.

## Capacidades

- Generación de texto y razonamiento: heredadas, en principio, del modelo base Ornith-1.5-9B, aunque no se ha evaluado su estado tras la modificación.
- Generación de código y matemáticas: presumiblemente disponibles por el modelo base, sin verificación independiente.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el Hub no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La única característica declarada es la alteración de comportamiento mediante Heretic.

## Casos de uso

- Investigación en interpretabilidad de modelos: comparar las respuestas de este checkpoint con las de ornith-ai/Ornith-1.5-9B bajo el mismo conjunto de prompts para medir el efecto de 250 ensayos de optimización sobre pesos concretos.
- Evaluación de fiabilidad de técnicas de edición de modelos: usar el checkpoint como caso de estudio para cuantificar cuánto cambia el comportamiento y qué capacidades se degradan tras una intervención automática.
- Análisis de seguridad y alineamiento: servir de ejemplo controlado para estudiar hasta qué punto las intervenciones sobre pesos pueden eliminar o alterar mecanismos de rechazo, siempre en entornos de laboratorio.
- Pruebas de regresión en pipelines de evaluación: incluir este modelo como referencia negativa en baterías internas de benchmarks para calibrar la sensibilidad de las métricas de capacidad y seguridad.
- Experimentación con herramientas de modificación de pesos: reproducir o comparar el flujo de Heretic con 250 ensayos y exportación a Transformers frente a otras técnicas de edición de modelos.
- Docencia y divulgación: ilustrar en talleres sobre IA abierta cómo un mismo modelo base puede tener variantes con comportamientos distintos y por qué es necesario documentar el origen y la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha realizado ninguna evaluación independiente de capacidades ni de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18,8 GB solo de pesos, más la memoria de activaciones y caché KV; en la práctica se recomiendan 24 GB o más para contexto moderado.
- Cuantización en 8 bits: en torno a 9,5 GB de pesos; en 4 bits, en torno a 5 GB, aunque no hay revisiones GGUF o AWQ publicadas en el repositorio.
- GPU recomendadas por segmento: A100 40 GB, H100 80 GB o L40S 48 GB para bf16 con contexto extendido; RTX 4090 de 24 GB puede ejecutar el modelo en bf16 con contexto limitado o en cuantización de 8 bits con margen amplio.
- GPU de consumo: sí cabe en RTX 4090 y en tarjetas de 24 GB en bf16 con contexto ajustado, y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Despliegue: vLLM y TGI para servir en bf16; llama.cpp u Ollama requerirían convertir los pesos safetensors a GGUF, ya que no se ofrecen cuantizaciones listas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-heretic-9B | 9.409.813.744 | No disponible | Sin evaluación publicada | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B | 9B (según nombre; detalle no disponible) | No disponible | No disponible | MIT | Hugging Face |
| Otros modelos de la familia qwen3_5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación fiable es con el modelo base ornith-ai/Ornith-1.5-9B. Este checkpoint debe considerarse una variante experimental con comportamiento modificado y sin evaluación independiente; no se han identificado en la información proporcionada otras alternativas de la misma categoría con datos comparables.

## Limitaciones y advertencias

- Comportamiento modificado sin evaluación: la model card afirma que el checkpoint cambia el comportamiento del modelo y que no se ha realizado ninguna evaluación independiente de capacidades ni de seguridad.
- Sesgos: no disponibles, pero la edición de pesos puede alterar sesgos y patrones de respuesta de forma no documentada.
- Riesgo de alucinación: sin medir; no se puede asumir que la tasa sea igual a la del modelo base.
- Idiomas y contexto: no disponibles; el Hub no declara idiomas soportados ni longitud de contexto.
- Licencia: MIT, heredada del modelo base, pero se indica que también aplican los términos upstream; conviene revisar la licencia de ornith-ai/Ornith-1.5-9B antes de uso comercial.
- Uso en producción: desaconsejado sin una evaluación propia previa, dado que el autor no ha validado capacidad, seguridad ni estabilidad del checkpoint.
- Trazabilidad: el proceso de Heretic con 250 ensayos de optimización no detalla los objetivos ni los datos empleados, lo que dificulta auditar qué se cambió exactamente en los pesos.
- Metadatos escasos: descargas y likes son cero en el momento de la consulta y el pipeline no está declarado, lo que indica una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TheWirelessPhoenix/Ornith-1.5-heretic-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B

No se han encontrado en la búsqueda web otros enlaces a papers, blogs, repositorios o demos relacionados con este checkpoint.
