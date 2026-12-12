# ranadebsaha/career-agent-gemma4-stage1-5

## Resumen

`career-agent-gemma4-stage1-5` es un fine-tuning publicado por el usuario `ranadebsaha` sobre la familia Gemma 4 de Google DeepMind. El repositorio contiene pesos en formato safetensors compatibles con transformers y está etiquetado para la tarea `image-text-to-text`, lo que indica que hereda la capacidad multimodal (texto e imagen) de la familia base. El nombre sugiere un ajuste orientado a un agente de carrera profesional, aunque la model card no documenta el dataset ni el procedimiento de fine-tuning específico.

El tamaño real de los pesos publicados es de 25.805.933.872 parámetros, lo que lo sitúa en la horquilla del modelo MoE de la familia (26B A4B, con 25,2B totales y 3,8B activos) o en un ajuste sobre esa variante. El repositorio ocupa 51,6 GB, coherente con pesos en precisión completa o bf16 de un modelo de ese tamaño.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tuning comunitario con licencia Apache 2.0 sobre una base de pesos abiertos; por otro, sirve para recordar que la información publicada por el autor es mínima (0 descargas, 0 likes, sin idiomas declarados) y que muchas de las capacidades atribuibles provienen de la familia base Gemma 4, no de este ajuste concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (heredada de Gemma 4; variante MoE 26B A4B segun el recuento de parametros, no confirmado por el autor) |
| Parametros totales | 25.805.933.872 |
| Parametros activos | no disponible (la familia 26B A4B declara 3,8B activos; no confirmado para este ajuste) |
| Longitud de contexto | no disponible para el ajuste (la familia Gemma 4 26B A4B declara 256K tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en el repositorio (la familia Gemma 4 declara mas de 140 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del ajuste. Por el recuento de parámetros (25,8B) y la etiqueta `image-text-to-text`, lo más probable es que se trate de un fine-tuning sobre la variante MoE de Gemma 4 (26B A4B), que combina 128 expertos con 8 activos más uno compartido, 30 capas, ventana deslizante de 1024 tokens y contexto de 256K. La familia base emplea atención híbrida que intercala atención local de ventana deslizante con atención global, con claves y valores unificados en las capas globales y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos.

No se dispone de información sobre el dataset de fine-tuning, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de RLHF, DPO o destilación. El nombre del repositorio (`stage1-5`) sugiere un entrenamiento por etapas, pero el autor no lo detalla. Tampoco se documenta si el ajuste conserva el encoder de visión original (~550M de parámetros en la variante 26B A4B) ni si se ha modificado la torre multimodal.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (heredado de la familia Gemma 4; no verificado en este ajuste).
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de relación de aspecto y resolución variable en la familia base.
- Soporte nativo de function calling y flujos agénticos según la documentación de Gemma 4.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades multilingües (más de 140 idiomas en la familia base; no declaradas en este repositorio).
- Generación de código y matemáticas (la familia base reporta mejoras en benchmarks de coding; sin datos específicos del ajuste).
- No se documentan capacidades de audio para este repositorio concreto (la familia las reserva a E2B, E4B y 12B).

## Casos de uso

- Agente de orientación profesional: el ajuste, por su nombre, parece orientado a tareas de carrera (búsqueda de empleo, preparación de entrevistas, análisis de CV). Se usaría como motor conversacional multi-turno con contexto largo si se confirma la ventana de 256K de la familia base.
- Análisis de currículums con imagen: al aceptar entrada image-text, podría procesar capturas o PDFs renderizados de CV y extraer información estructurada.
- Asistente de planificación de carrera con tool calling: integrado con APIs de ofertas de empleo o calendarios mediante function calling nativo de la familia.
- Generación de borradores de cartas de presentación y respuestas a ofertas, con el rol `system` para fijar tono y restricciones.
- Evaluación de compatibilidad candidato-puesto: comparación semántica de descripciones de puesto y perfiles, apoyada en el contexto largo para múltiples documentos.
- Chatbot de recursos humanos para preguntas frecuentes internas, desplegado en servidores con GPU de 40-80 GB por el tamaño del modelo.
- Prototipado de agentes multi-paso en investigación: útil como caso de estudio de fine-tuning comunitario sobre Gemma 4, aunque sin métricas publicadas que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 25,8B parámetros requieren aproximadamente 52 GB solo para pesos, más overhead de KV cache; en cuantización de 8 bits, en torno a 26 GB; en 4 bits, en torno a 13-15 GB (estimaciones teóricas, no verificadas para este ajuste).
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16; para cuantización 4-bit, una RTX 4090 (24 GB) podría ser suficiente para pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits y con contexto reducido; no en bf16 con una sola GPU de 24 GB.
- Opciones de despliegue: transformers (formato nativo del repositorio); vLLM, TGI o llama.cpp requerirían conversión o soporte específico de la arquitectura Gemma 4, no documentado en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| career-agent-gemma4-stage1-5 | 25,8B | no disponible (familia: 256K) | Apache 2.0 | Hugging Face, safetensors |
| Gemma 4 26B A4B (base) | 25,2B totales / 3,8B activos | 256K | Apache 2.0 | Hugging Face, variantes oficiales |
| Gemma 4 31B Dense (base) | 30,7B | 256K | Apache 2.0 | Hugging Face, variantes oficiales |
| Gemma 4 12B Unified (base) | 11,95B | 256K | Apache 2.0 | Hugging Face, variantes oficiales |

La comparación directa con el modelo base es la más relevante: este repositorio no publica métricas que permitan afirmar que supera al 26B A4B original en ninguna tarea, y su licencia Apache 2.0 es la misma que la de la familia.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el fine-tuning.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no se puede acotar su magnitud en este ajuste.
- Licencia Apache 2.0 declarada, pero la model card enlaza a la licencia específica de Gemma 4; conviene verificar la compatibilidad para uso comercial, ya que la familia Gemma tiene términos propios que pueden prevalecer.
- Idiomas soportados no declarados en el repositorio; el rendimiento en castellano no está verificado.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes), lo que reduce la confianza en la reproducibilidad del ajuste.
- El nombre sugiere un dominio muy concreto (agente de carrera); su uso fuera de ese ámbito no está documentado.
- No se ofrecen variantes cuantizadas ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM sin trabajo adicional de conversión.
- El tamaño del repositorio (51,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ranadebsaha/career-agent-gemma4-stage1-5
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
