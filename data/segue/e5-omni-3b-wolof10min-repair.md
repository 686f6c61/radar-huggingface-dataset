# segue/e5-omni-3b-wolof10min-repair

## Resumen

`segue/e5-omni-3b-wolof10min-repair` es un conjunto de tensores ajustados (no un modelo completo) sobre el modelo multimodal `Haon-Chen/e5-omni-3B`, un modelo de embedding de 3B parámetros con interfaz de audio. El ajuste lo publica el usuario `segue` y sustituye únicamente el proyector de audio, las 4 últimas capas del encoder de audio (de 32) y la normalización final: 81,3M de parámetros, aproximadamente el 2% del total. La ruta de texto y el modelo de lenguaje no se modifican.

El objetivo es la recuperación audio-texto en contextos de muy bajos recursos: el ajuste se realizó con 44 clips del split de entrenamiento de FLEURS en wólof (615,4 segundos en total) emparejados con sus transcripciones. Según la model card, esta intervención mínima mejora la recuperación audio-texto tanto en lenguas africanas no vistas durante el ajuste como en habla leída y espontánea.

Es relevante ahora porque demuestra que un ajuste de diez minutos de audio puede reparar la interfaz de audio de un modelo omni de 3B para tareas de retrieval entre lenguas africanas de bajos recursos, con una huella de almacenamiento de solo 0,2 GB (los tensores en bfloat16). No obstante, la evidencia se limita a una única semilla y a una tarea concreta: recuperar la transcripción de una consulta hablada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal `Haon-Chen/e5-omni-3B` (encoder de audio de 32 capas + modelo de lenguaje de 3B + proyector de audio); el ajuste modifica solo el proyector, las 4 ultimas capas del encoder de audio y el layer norm final |
| Parametros totales | No disponible para el modelo completo; los tensores ajustados suman 81,3M (64 tensores) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los tensores publicados estan en bfloat16) |
| Idiomas soportados | Wólof (`wo`) para el ajuste; el modelo base se evalua en la tarea FLEURS de 101 idiomas |
| Licencia | MIT |
| Formato de pesos | `repair.safetensors` (safetensors, bfloat16, 64 tensores con los nombres del modelo base) + `training_history.json` |

## Arquitectura y entrenamiento

El modelo base `Haon-Chen/e5-omni-3B` es un modelo de embedding multimodal con una torre de audio de 32 capas que se proyecta al espacio del modelo de lenguaje de 3B parámetros. El ajuste publicado no entrena el modelo completo: congela el LM y la ruta de texto y sobreescribe 64 tensores (81,3M parámetros): el proyector de audio, las 4 últimas capas del encoder de audio y el layer norm final. La carga se hace cargando el base en la revisión `c302bf66d9fb80112e867a1caf253c4e2a23b9e2` y aplicando los tensores con `load_state_dict(..., strict=False)`.

El entrenamiento usa 44 clips del split de entrenamiento de FLEURS en wólof, de 16 kHz y hasta 30 segundos cada uno (615,4 s en total), cada uno emparejado con su transcripción. La pérdida es InfoNCE simétrico entre audio y transcripción con temperatura 0,05. Se usa AdamW con weight decay 0,01, learning rate de 1e-4 para el proyector y 2e-5 para las capas del encoder, calentamiento lineal sobre el 5% de los pasos y decaimiento lineal posterior. Se entrenan 120 pasos con batch 24 y semilla 20260921; se publica el checkpoint del último paso sin selección por validación. No consta RLHF ni DPO: es un ajuste contrastivo supervisado.

## Capacidades

- Extracción de características y embeddings de audio y texto (`feature-extraction`), orientada a recuperación audio-texto.
- Recuperación de la transcripción de una consulta hablada (audio a texto) mediante similitud en espacio de embedding.
- Generalización declarada a lenguas africanas no vistas durante el ajuste (según los dos conjuntos de evaluación que reporta la model card).
- Soporte de habla leída (FLEURS) y habla espontánea (WAXAL).
- El modelo base conserva su ruta de texto y su modelo de lenguaje de 3B parámetros, no modificados por este ajuste.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes para estos tensores ajustados; la pipeline declarada es exclusivamente `feature-extraction`.

## Casos de uso

- Búsqueda sobre archivo sonoro en wólof: indexar grabaciones y localizar, dada una consulta de audio, el clip cuya transcripción coincide, aprovechando los 101 idiomas de FLEURS en los que se evalúa el modelo base.
- Recuperación transversal de habla en lenguas africanas: el ajuste está orientado a generalizar a lenguas no vistas (WAXAL, 19 lenguas), útil para sistemas multilingües con cobertura desigual.
- Alineación de transcripciones con audio en corpus de bajos recursos: usar los embeddings para emparejar clips sin transcripción con transcripciones existentes y detectar desalineaciones.
- Construcción de índices vectoriales de audio para bibliotecas de historia oral o archivos comunitarios, empleando el modelo como encoder de audio.
- Evaluación interna de calidad de habla: medir la degradación de la recuperación audio-texto en grabaciones propias de los usuarios antes de desplegar.
- Investigación en adaptación con muy pocos datos: reproducir el ajuste de 120 pasos con 615,4 segundos de audio para estudiar la reparación de la interfaz de audio en modelos omni.
- Prefiltrado de datos no etiquetados: generar embeddings de audio para clusterizar grabaciones por contenido antes de anotarlas.

## Benchmarks y rendimiento

| Test | Base publicado | Ajustado | Semillas |
|---|---|---|---|
| FLEURS, 101 idiomas, audio a texto hit@5 | 0,332 | 0,905 | una semilla |
| WAXAL, 19 lenguas africanas, habla espontánea, audio a texto R@1 | 0,042 | 0,365 | una semilla |

Los resultados son sin centrado y comparan antes y después del ajuste. La model card no reporta comparaciones con modelos de terceros en formato de tabla; no se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El modelo completo tiene 3B parámetros (no se especifica su tamaño en bytes); los tensores publicados ocupan 0,2 GB.
- GPU recomendadas: no especificadas. Por tamaño, un modelo de 3B en bfloat16 requiere aproximadamente 6 GB de pesos (estimación, no reportada por el autor).
- ¿Cabe en GPU de consumo? No confirmado por el autor.
- Opciones de despliegue: carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` y sustitución con `load_state_dict(strict=False)`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `segue/e5-omni-3b-wolof10min-repair` | 81,3M ajustados sobre 3B | no disponible | FLEURS 101 idiomas hit@5 0,905; WAXAL R@1 0,365 | MIT | Hugging Face (0 descargas, 0 likes) |
| `Haon-Chen/e5-omni-3B` (base) | 3B | no disponible | FLEURS 101 idiomas hit@5 0,332; WAXAL R@1 0,042 (antes del ajuste) | no disponible | Hugging Face |
| Jina nano (mencionado en la model card) | no disponible | no disponible | El modelo ajustado queda por debajo de una pipeline de transcripción en recuperación por significado entre lenguas | no disponible | no disponible |

## Limitaciones y advertencias

- Se publica una única semilla; no hay varianza entre semillas publicada.
- El ajuste solo cubre wólof; la generalización a otras lenguas africanas se reporta, pero no se midió con lenguas de ajuste adicionales.
- Las ganancias se midieron en recuperación de la transcripción de una consulta hablada. La recuperación por significado entre lenguas solo se probó con Jina nano, donde el modelo ajustado queda por debajo de una pipeline de transcripción.
- Todos los corpus de evaluación son públicos, por lo que el modelo base podría haberlos visto en preentrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; se trata de un encoder, no de un generador.
- Privacidad: la model card advierte de que las lenguas afectadas se hablan más de lo que se escriben y que un sistema de búsqueda sobre habla permite buscar grabaciones de personas que no lo consintieron; recomienda medirlo con el habla de los propios usuarios antes de desplegar.
- No es un modelo completo: los tensores dependen de la revisión exacta `c302bf66d9fb80112e867a1caf253c4e2a23b9e2` del base y de un wrapper que no renombre módulos.
- Licencia MIT heredada del modelo base; no consta restricción adicional para uso comercial.
- El artículo que describe el trabajo está en revisión y la model card se completará tras la decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/segue/e5-omni-3b-wolof10min-repair
- Modelo base: https://huggingface.co/Haon-Chen/e5-omni-3B
- Artículo de referencia: en revisión, sin enlace disponible
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada
