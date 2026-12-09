# zhuomingliu/MaLoW-Qwen3.5-4B

## Resumen

MaLoW-Qwen3.5-4B es un checkpoint de inferencia publicado por el autor zhuomingliu que implementa el método "Memory as Weights" (memoria como pesos) descrito en el artículo "Memory as Weights: Internalizing Long-Term History for Streaming Videos" (arXiv:2610.22070). No es un modelo base independiente, sino un conjunto de módulos de inferencia y adaptadores que se montan sobre Qwen/Qwen3.5-4B para dotar al modelo de memoria a largo plazo en tareas de comprensión de vídeo en streaming.

El problema que aborda es la gestión del historial prolongado en vídeos continuos: en lugar de mantener un contexto textual creciente con fotogramas y descripciones previas, el método internaliza esa historia en los pesos del adaptador, reduciendo el coste de contexto y permitiendo razonamiento sobre eventos pasados en flujos de vídeo sin límite temporal explícito. La tarea declarada en el pipeline es video-text-to-text.

Es relevante ahora porque propone una alternativa a las ventanas de contexto masivas para memoria en vídeo, un área donde el coste cuadrático de la atención y la degradación con contextos largos son limitaciones prácticas. El checkpoint pesa 1,0 GB, declara 235.033.152 parámetros en safetensors (los módulos del adaptador, no el modelo base completo) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador "memory-as-weights" sobre transformer Qwen3.5-4B (detalles internos no disponibles) |
| Parametros totales | 235.033.152 (safetensors del repositorio; excluye el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del adaptador. Se sabe que el modelo base es Qwen/Qwen3.5-4B y que MaLoW introduce un mecanismo denominado "memory as weights": la historia de un vídeo en streaming se internaliza en los pesos de un módulo adaptador en lugar de residir en el contexto. El repositorio contiene módulos de inferencia y metadatos JSON con la configuración de inferencia, que deben cargarse a través del runtime MaLoW; no es un modelo autónomo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación o atención más allá del propio mecanismo de memoria en pesos. Para reproducir la inferencia es necesario descargar por separado el modelo base Qwen/Qwen3.5-4B y seguir `docs/video_evaluation.md` del repositorio de código.

## Capacidades

- Comprensión de vídeo en streaming con historial a largo plazo mediante memoria internalizada en pesos.
- Respuesta a preguntas sobre eventos pasados, presentes y futuros de un vídeo (evaluado en las categorías backward, real-time y forward de OVO-Bench).
- Razonamiento multimodal vídeo-texto en tiempo real y en modo omni (evaluado en StreamingBench).
- Capacidades proactivas y de SQA sobre flujos de vídeo según las métricas reportadas.
- Hereda las capacidades del modelo base Qwen3.5-4B, si bien la model card no las detalla.
- Soporte de tool calling, agentes, thinking mode, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Vigilancia y monitorización de vídeo continuo: el adaptador permite consultar eventos ocurridos horas antes sin arrastrar todo el historial en el contexto, lo que encaja con flujos de cámara ininterrumpidos.
- Asistentes sobre retransmisiones en directo: responder preguntas sobre lo sucedido en un directo (backward) o anticipar eventos (forward) aprovechando la memoria persistente en pesos.
- Análisis de reuniones y clases grabadas en streaming: resumir o recuperar intervenciones previas sin ventanas de contexto gigantes.
- Moderación de contenido en plataformas de vídeo: detección de patrones que solo se manifiestan a lo largo del tiempo, donde el historial internalizado reduce la latencia frente a reinyectar contexto.
- Robótica y agentes embodied con entrada de cámara: mantener memoria de observaciones pasadas para planificación multi-paso en entornos dinámicos.
- Investigación en memoria de modelos multimodales: servir como referencia reproducible para comparar "memoria como pesos" frente a memoria en contexto sobre los benchmarks OVO-Bench y StreamingBench.

## Benchmarks y rendimiento

Resultados de referencia reportados en la model card (porcentaje):

| Benchmark | Subtarea | Resultado |
|---|---|---|
| OVO-Bench | Backward | 61,15 |
| OVO-Bench | Real-time | 70,52 |
| OVO-Bench | Forward | 50,82 |
| OVO-Bench | Average | 60,83 |
| StreamingBench | Average | 71,18 |
| StreamingBench | Real-time | 80,8 |
| StreamingBench | Omni | 60,2 |
| StreamingBench | Proactive | 56,8 |
| StreamingBench | SQA | 55,2 |

El promedio de StreamingBench se calcula con pesos 2500:1500:250:250 según la model card. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el adaptador suma 1,0 GB en safetensors y requiere además cargar el modelo base Qwen3.5-4B.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; dependerá del modelo base y de la cuantización elegida, dato no publicado.
- Opciones de despliegue: el runtime propietario MaLoW (repositorio GitHub); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (memoria en vídeo en streaming) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar Qwen/Qwen3.5-4B por separado y cargar los módulos a través del runtime MaLoW.
- El recuento de 235 millones de parámetros corresponde solo a los módulos del adaptador, no al modelo completo; no debe interpretarse como el tamaño total del sistema.
- No se documentan sesgos, idiomas soportados ni comportamiento ante entradas fuera del dominio de vídeo en streaming.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache-2.0 cubre los pesos y metadatos de este repositorio, pero el modelo base y los activos de los benchmarks conservan sus términos originales; conviene revisar `LICENSE` y `NOTICE`.
- El uso comercial está permitido por Apache-2.0, pero la dependencia del modelo base obliga a verificar su licencia por separado.
- Repositorio con muy poca tracción (34 descargas, 0 likes) y sin validación externa conocida; tratarlo como material de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/zhuomingliu/MaLoW-Qwen3.5-4B
- Artículo: https://arxiv.org/abs/2610.22070
- Repositorio de código: https://github.com/dragonlzm/MaLoW
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
