# Neurobrix/gemma-4-26B-A4B-it-nbx

## Resumen

Neurobrix/gemma-4-26B-A4B-it-nbx es una adaptacion del modelo google/gemma-4-26B-A4B-it publicada por el usuario Neurobrix bajo el formato y la libreria propietaria "neurobrix" (etiquetas nbx y triton), orientada a inferencia local con soporte multimodal de tipo image-text-to-text. El nombre indica una arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, aunque la model card no detalla la configuracion exacta.

El modelo deriva del checkpoint instruct de Google Gemma 4, por lo que hereda sus capacidades de generacion de texto, razonamiento y vision, pero se redistribuye como un finetune/adaptacion con licencia Apache 2.0 y acceso restringido (gated). El repositorio ocupa 106,3 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) junto con posibles artefactos adicionales del formato nbx.

Su relevancia radica en que propone un runtime alternativo basado en Triton para ejecutar un modelo MoE multimodal de gran tamano en local, aunque la ausencia de documentacion tecnica detallada en la informacion disponible limita la evaluacion rigurosa de sus garantias de rendimiento y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida del nombre; no detallada en la model card) |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B aproximados (segun el sufijo A4B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario "nbx" de la libreria neurobrix (tamano de repo 106,3 GB); no se confirma safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no incluye una descripcion tecnica de la arquitectura mas alla de lo que sugiere el identificador: un modelo Gemma 4 de 26B parametros totales con 4B activos, lo que apunta a un diseno Mixture-of-Experts con enrutamiento disperso por token. El pipeline declarado es image-text-to-text, por lo que el modelo integra un codificador visual y un decodificador de lenguaje, aunque no se especifican detalles del vision encoder, la resolucion de imagen soportada ni el mecanismo de fusion multimodal.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning adicionales sobre el checkpoint base google/gemma-4-26B-A4B-it. Tampoco se describe el papel exacto de Triton en el stack (probablemente kernels personalizados para atencion o capas MoE) ni el formato nbx, que parece ser un contenedor o runtime propio de Neurobrix.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del checkpoint instruct de Gemma 4.
- Procesamiento multimodal image-text-to-text: el pipeline declarado acepta imagenes junto con texto como entrada.
- Capacidades de codigo y matematicas esperables en un modelo instruct de la familia Gemma, aunque no se documentan explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal en local: el modelo puede recibir imagenes y texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados, ejecutandose en infraestructura propia gracias al runtime neurobrix/Triton.
- Analisis de capturas y diagramas en entornos con requisitos de privacidad: al ser un modelo desplegable en local con licencia Apache 2.0, encaja en flujos donde no se permite enviar imagenes a APIs externas.
- Prototipado de pipelines image-text-to-text: util para validar arquitecturas MoE multimodales antes de migrar a un runtime estandar (vLLM, TGI) si se dispone de los pesos convertidos.
- Investigacion sobre kernels Triton para MoE: el sufijo nbx y la dependencia de la libreria neurobrix lo convierten en un caso de estudio para evaluar implementaciones Triton de capas dispersas.
- Evaluacion comparativa frente al checkpoint original google/gemma-4-26B-A4B-it: permite medir si la adaptacion nbx introduce divergencias de calidad o rendimiento respecto al modelo base.
- Despliegue en entornos de investigacion con GPU unica de gran memoria: con 26B parametros totales y 4B activos, el coste por token es menor que el de un modelo denso de 26B, lo que facilita inferencia interactiva en A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un MoE de 26B totales en bf16 requiere del orden de 52 GB de pesos mas overhead de activaciones y KV cache; el repo de 106,3 GB sugiere pesos en precision alta o artefactos adicionales.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo cabria con cuantizacion agresiva, no documentada.
- Cabe en consumer GPU: no confirmado; sin cuantizaciones publicadas, no es viable en RTX 4090 (24 GB) en bf16.
- Opciones de despliegue: libreria neurobrix (runtime propio basado en Triton). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/gemma-4-26B-A4B-it-nbx | 26B totales / ~4B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / ~4B activos | no disponible | Terminos de Gemma (no Apache 2.0 en el original) | Publico en Hugging Face |
| Alternativas MoE de tamano similar (p. ej. familia Mixtral o Qwen MoE) | ~20-30B totales | variable | variable | Publicas |

La comparativa se limita al modelo base y a la categoria MoE, ya que la informacion proporcionada no incluye datos de rendimiento que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatizacion de pipelines.
- Documentacion tecnica muy escasa: sin model card detallada, sin idiomas declarados, sin contexto especificado y sin benchmarks; el riesgo de comportamiento inesperado en produccion es alto.
- Formato propietario nbx y dependencia de la libreria neurobrix: reduce la portabilidad y puede atar el despliegue a un runtime con soporte limitado.
- Licencia Apache 2.0 declarada en los tags, pero el modelo deriva de google/gemma-4-26B-A4B-it, cuyos terminos originales pueden imponer condiciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por documentacion especifica de esta adaptacion.
- Sin datos sobre sesgos, cobertura idiomatica ni comportamiento multimodal en casos limite.
- El repositorio pesa 106,3 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- Solo 1 descarga y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/gemma-4-26B-A4B-it-nbx
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
