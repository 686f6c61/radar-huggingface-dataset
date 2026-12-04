# yigitselcuk123/kumru-2b-int4-ov

## Resumen

Kumru-2B-int4-ov es una conversión a formato OpenVINO IR en precisión INT4 del modelo vngrs/Kumru-2B, un modelo de lenguaje de 2 mil millones de parámetros desarrollado desde cero por VNGRS específicamente para el turco. La conversión la firma el usuario yigitselcuk123 y su objetivo es permitir la inferencia eficiente en hardware Intel, en particular en iGPU integradas, sin necesidad de GPU dedicada. El modelo base resuelve el problema de la baja eficiencia de los modelos multilingües genéricos en turco, gracias a un tokenizador BPE nativo de 50.176 entradas que reduce entre un 38 % y un 98 % el número de tokens necesarios frente a alternativas con vocabularios mayores.

El modelo base se preentrenó sobre un corpus limpio y deduplicado de 500 GB durante 300.000 millones de tokens y se ajustó con supervisión sobre 1 millón de ejemplos. La versión aquí publicada es la variante instruct. La conversión INT4 mantiene la ventana de contexto nativa de 8.192 tokens y, según el autor, alcanza unos 30 tokens por segundo en una iGPU Intel Core Ultra 5 125H con esa longitud de contexto.

La relevancia de esta ficha radica en que combina dos tendencias: modelos pequeños y especializados por idioma, y despliegue en hardware de consumo mediante OpenVINO. Para desarrolladores que necesiten procesamiento de turco en portátiles o equipos sin GPU discreta, esta conversión ofrece un punto de partida práctico, aunque con las limitaciones propias de una cuantización INT4 y de un modelo de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kumru-2B) |
| Parametros totales | 2.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT4 (OpenVINO IR); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (INT4); el modelo base en safetensors |
| Tamano del repo | 1,6 GB |
| Vocabulario | 50.176 tokens (tokenizador BPE del modelo base) |

## Arquitectura y entrenamiento

El modelo base Kumru-2B es un transformer decoder-only entrenado desde cero por VNGRS para turco. Se preentrenó sobre un corpus limpio y deduplicado de 500 GB, consumiendo 300.000 millones de tokens, y posteriormente se sometió a un ajuste supervisado (SFT) sobre 1 millón de ejemplos. La model card no detalla si hubo fases de RLHF o DPO, ni especifica la composición exacta del dataset más allá de la mención a código, matemáticas y plantilla de chat. La innovación técnica más destacable es el tokenizador: un BPE moderno con regex de pre-tokenización, vocabulario de 50.176 entradas y plantilla de chat integrada, diseñado específicamente para las particularidades morfológicas del turco.

La versión publicada en este repositorio es una conversión del checkpoint en safetensors a OpenVINO IR con cuantización INT4. No se documenta en la información disponible el proceso exacto de calibración de la cuantización, ni qué técnicas de compresión adicionales se aplicaron. El resultado es un artefacto de 1,6 GB pensado para ejecutarse con el runtime de OpenVINO, lo que habilita la inferencia en CPU e iGPU Intel sin depender de CUDA.

## Capacidades

- Generación de texto en turco con calidad ajustada al idioma, incluyendo corrección gramatical y resumen de textos.
- Razonamiento y respuesta a preguntas en turco, con plantilla de chat para roles system, user y assistant.
- Soporte de código y matemáticas según la model card del modelo base, aunque sin benchmarks específicos publicados en la información disponible.
- Tokenizador nativo turco que reduce el consumo de tokens y, por tanto, el coste y la latencia en contextos largos.
- Capacidad multilingüe limitada: el modelo está entrenado y etiquetado exclusivamente para turco.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 8.192 tokens de contexto, suficiente para historiales de soporte y bases de conocimiento inyectadas en el prompt, ejecutándose en portátiles sin GPU dedicada.
- Corrección gramatical y de estilo: la model card del modelo base destaca su rendimiento en corrección de errores gramaticales en turco, por lo que encaja en herramientas de edición o plugins de procesadores de texto para hablantes nativos.
- Resumen de documentos turcos: con la ventana de 8.192 tokens y el tokenizador eficiente, puede resumir artículos, informes o actas sin fragmentación excesiva, en despliegues locales.
- Procesamiento por lotes en equipos Intel: gracias a OpenVINO INT4 y a los ~30 tokens/s en iGPU, es viable para tareas de clasificación, extracción o generación masiva en estaciones de trabajo sin GPU NVIDIA.
- Asistentes conversacionales embebidos: el tamaño de 1,6 GB y la licencia Apache 2.0 permiten integrarlo en aplicaciones de escritorio o entornos edge con hardware Intel.
- Prototipado e investigación en PLN turco: sirve como línea base ligera para experimentos de ajuste fino o evaluación de técnicas de cuantización, al ser reproducible en hardware de consumo.
- Educación y generación de contenido en turco: puede emplearse para crear materiales didácticos o borradores, con revisión humana dado el riesgo de alucinación propio de un modelo de 2B.

## Benchmarks y rendimiento

La model card del modelo base menciona evaluación en el benchmark Cetvel y afirma que Kumru supera a modelos mayores como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, destacando en corrección gramatical y resumen. Sin embargo, no se publican cifras numéricas concretas en la información disponible, por lo que no se presenta tabla de resultados.

Respecto al rendimiento de esta conversión, el autor indica aproximadamente 30 tokens por segundo en una iGPU Intel Core Ultra 5 125H con 8.192 tokens de contexto. No se dispone de datos de latencia, throughput en CPU ni comparativas con otras cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto INT4 ocupa 1,6 GB, por lo que la inferencia requiere del orden de 2 a 3 GB de memoria considerando overhead del runtime y caché KV para contexto largo.
- GPU recomendadas: no requiere GPU dedicada; está optimizado para iGPU Intel (probado en Core Ultra 5 125H) y CPU Intel con soporte OpenVINO.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB, aunque el formato OpenVINO está orientado a hardware Intel (CPU, iGPU, NPU y GPU Arc).
- Opciones de despliegue: runtime de OpenVINO, OpenVINO GenAI, Optimum-Intel; el modelo base puede desplegarse con transformers, vLLM o llama.cpp si se convierte a otros formatos.
- Latencia y throughput: ~30 tokens/s en iGPU Intel Core Ultra 5 125H con contexto de 8.192 tokens, según el autor; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kumru-2B-int4-ov | ~2B | 8.192 | Turco | Apache 2.0 | OpenVINO IR INT4 |
| vngrs/Kumru-2B (base) | ~2B | 8.192 | Turco | Apache 2.0 | Safetensors |
| vngrs-ai/Kumru-7B | ~7B | no disponible | Turco | no disponible | Safetensors |
| Modelos multilingües pequeños (p. ej. Qwen-2.5-1.5B/3B) | 1,5-3B | 32.768 (Qwen-2.5) | Multilingüe | Apache 2.0 (Qwen-2.5) | Safetensors, GGUF |

La comparativa directa con modelos multilingües es desfavorable en cobertura de idiomas pero favorable en eficiencia de tokens para turco, según los datos del autor. No se dispone de comparativas de rendimiento numéricas entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco: su rendimiento en castellano u otros idiomas será previsiblemente bajo.
- Tamaño de 2B parámetros: mayor propensión a alucinaciones y menor capacidad de razonamiento complejo que modelos de 7B o superiores.
- Cuantización INT4: puede degradar la calidad respecto al checkpoint original en safetensors; no se documenta la pérdida exacta.
- Dependencia de OpenVINO: el artefacto está atado al runtime de Intel; no es directamente portable a CUDA, ROCm o llama.cpp sin reconversión.
- La model card no detalla sesgos conocidos, composición del dataset ni filtros de seguridad; se recomienda evaluación propia antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene muy pocas descargas y likes (22 y 0 en el momento de la consulta), lo que sugiere escasa validación comunitaria de esta conversión concreta.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/yigitselcuk123/kumru-2b-int4-ov
- Modelo base instruct: https://huggingface.co/vngrs-ai/Kumru-2B
- Modelo base preentrenado: https://huggingface.co/vngrs-ai/Kumru-2B-Base
- Demo del modelo 7B: https://kumru.ai/
- OpenVINO: https://docs.openvino.ai/
