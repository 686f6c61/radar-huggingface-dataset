# tuhoiisa/Amuse-Glummer-30B-v1-MLX-8bit

## Resumen

Amuse-Glummer-30B-v1-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal TheDrummer/Amuse-Glummer-30B-v1, realizada por el usuario tuhoiisa para su ejecución en Apple Silicon. Se trata de un modelo de imagen-texto-a-texto (image-text-to-text) orientado a tareas de visión, vídeo, agentes, programación y roleplay conversacional, con soporte declarado de inglés y multilingüe.

La conversión aplica cuantización afín de 8 bits con `group_size=64` al modelo de lenguaje, mientras que el codificador de visión y el proyector se mantienen en BF16 dentro del propio checkpoint, sin necesidad de un archivo `mmproj` separado. El resultado ocupa aproximadamente 31,2 GiB repartidos en 7 shards de safetensors y está pensado para equipos Mac con 48 GB o más de memoria unificada.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un modelo de 30B con capacidades multimodales y de agente, algo que en formatos sin cuantizar resultaría inviable en la mayoría de configuraciones de consumo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal basado en transformer; codificador de visión + proyector + modelo de lenguaje) |
| Parametros totales | no disponible (el identificador indica 30B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (group_size=64) para el modelo de lenguaje; codificador de visión y proyector en BF16 |
| Idiomas soportados | inglés, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~31,2 GiB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base TheDrummer/Amuse-Glummer-30B-v1 más allá de su naturaleza multimodal: un codificador de visión acoplado a un modelo de lenguaje mediante un proyector, con capacidad declarada de procesar imagen y texto (pipeline image-text-to-text) y etiquetas que mencionan vídeo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta versión concreta es la conversión a MLX con cuantización afín de 8 bits (group_size=64) del modelo de lenguaje, manteniendo el codificador de visión y el proyector en BF16 dentro del checkpoint. Esto elimina la necesidad de gestionar un archivo `mmproj` independiente y reduce el peso total a unos 31,2 GiB, facilitando la carga en memoria unificada de Apple Silicon mediante `mlx-vlm`.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (image-text-to-text), con etiquetas que indican soporte de visión y vídeo.
- Capacidades de agente y flujos multi-paso (etiqueta "agentic").
- Generación de código (etiqueta "coding").
- Roleplay y conversación creativa (etiquetas "roleplay", "rp", "conversational").
- Soporte multilingüe declarado, además de inglés.
- Integración con `mlx-vlm`, LM Studio (MLX) y oMLX.
- No se especifica en la información disponible si soporta tool calling o function calling de forma nativa.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con roleplay y matices creativos, aprovechando su cuantización a 8 bits para ejecutarse en equipos con 48 GB o más de memoria unificada.
- Descripción y análisis de imágenes: mediante `mlx_vlm.generate` con la opción `--image`, se pueden generar descripciones, resúmenes o respuestas sobre contenido visual, útil para catalogación de imágenes o accesibilidad.
- Generación de código asistida en local: la etiqueta "coding" sugiere uso como copiloto de programación en entornos Apple Silicon sin depender de la nube.
- Flujos de agente y razonamiento multi-paso: la etiqueta "agentic" apunta a escenarios donde el modelo encadena acciones o decisiones, aunque la ausencia de datos sobre tool calling limita su integración directa con APIs externas.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar pipelines de visión-lenguaje en macOS pueden usar esta conversión con `mlx-vlm` sin infraestructura GPU dedicada.
- Escritura creativa y roleplay: la orientación conversacional y de RP del modelo base lo hace adecuado para generación de narrativa interactiva o personajes, ejecutándose íntegramente en local.
- Investigación sobre cuantización MLX: sirve como referencia práctica de conversión 8-bit con codificador de visión en BF16 para estudiar compromisos entre tamaño y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o más; 64 GB o más para contextos largos, según la model card.
- Tamaño del checkpoint: ~31,2 GiB en 7 shards de safetensors.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPUs NVIDIA/AMD en este formato.
- No cabe en GPUs de consumo convencionales con 8-24 GB de VRAM en este formato; requeriría hardware Apple con memoria unificada amplia.
- Despliegue: `mlx-vlm` (CLI `mlx_vlm.generate`), LM Studio (MLX) y oMLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-MLX-8bit | ~30B (sin verificar) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (tuhoiisa) |
| TheDrummer/Amuse-Glummer-30B-v1 | ~30B (sin verificar) | no disponible | safetensors (formato original) | Apache 2.0 | Hugging Face (TheDrummer) |
| Alternativas de 30B multimodal en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base sin cuantizar, del que esta versión es una conversión 8-bit para Apple Silicon. No se dispone de datos de rendimiento ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del identificador (30B) está sin verificar; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No se han publicado benchmarks, por lo que el impacto de la cuantización 8-bit en la calidad frente al modelo base es desconocido.
- El soporte de idiomas se declara como inglés y multilingüe sin detalle de cobertura; el rendimiento en castellano no está verificado.
- No se especifica la longitud de contexto máxima, lo que dificulta planificar aplicaciones con ventanas largas.
- La ausencia de datos sobre tool calling o function calling limita el uso en pipelines de agentes que dependan de APIs externas.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversión.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no hay información sobre mitigaciones aplicadas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de entrenamiento no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Amuse-Glummer-30B-v1-MLX-8bit
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
