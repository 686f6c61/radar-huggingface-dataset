# Vishva007/d3-mini-W4A16-AutoRound

## Resumen

d3-mini-W4A16-AutoRound es una versión cuantizada a 4 bits (pesos) con activaciones en 16 bits del modelo multimodal vllm-sr/d3-mini, un modelo de decisión de aproximadamente 1.540 millones de parámetros (según los safetensors del repo) que forma parte de Decision 3.0, el enrutador semántico de vLLM. A diferencia de un modelo generativo convencional, d3-mini no produce tokens: evalúa un estado de entrada (texto, JSON, imágenes o fragmentos de vídeo) contra una serie de preguntas de decisión y devuelve probabilidades directas en un único forward pass.

La cuantización la ha realizado el usuario Vishva007 (el repo se titula internamente OpenTensorLab/d3-mini-W4A16-AutoRound) usando Intel AutoRound con una configuración orientada a producción: W4A16, grupo de 32, simétrico, 1.200 iteraciones y 512 muestras de calibración. El detalle técnico más relevante es que el codificador visual se mantiene sin cuantizar (quant_nontext_module=False), de modo que la torre de visión conserva precisión FP16/BF16 y evita la deriva en tareas de grounding visual.

El interés actual de esta ficha es doble: por un lado, documenta una técnica de cuantización (AutoRound) aplicada a un modelo de decisión multimodal poco habitual; por otro, permite desplegar el enrutador en GPUs de consumo o aceleradores de borde con una huella de pesos del backbone lingüístico reducida entre 3 y 3,5 veces respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje con atención lineal opcional + torre de visión), etiquetada como qwen3_5 en los tags; modelo de decisión con API `system_one` |
| Parametros totales | 1.541.787.136 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la calibración usó seqlen 4096, no necesariamente el contexto máximo) |
| Tipos de cuantizacion | W4A16: pesos 4 bits, activaciones 16 bits; grupo 32, simétrico; visión sin cuantizar (FP16/BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,0 GB), compatible con transformers y con código remoto (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-mini es un modelo de decisión multimodal de la familia Decision 3.0 (vLLM Semantic Router). Su diseño no es el de un LLM generativo: recibe un estado y un conjunto de preguntas tipadas (choice, noul —sí/no— y score) y devuelve, en un solo forward pass, probabilidades para cada opción. Los tags del repo lo etiquetan como qwen3_5, lo que sugiere un backbone derivado de la familia Qwen 3.5, con soporte opcional de flash-linear-attention para acelerar la atención lineal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta variante concreta es una cuantización post-entrenamiento con Intel AutoRound: W4A16, group size 32, simétrico, 1.200 iteraciones, 512 muestras de calibración, batch 4 y seqlen 4096, con torch.compile habilitado durante la calibración. La decisión de no cuantizar el módulo no textual (la torre de visión) es la innovación práctica clave: preserva la fidelidad del grounding visual y de vídeo a costa de no reducir esa parte de los pesos. El resultado es una reducción aproximada de 3 a 3,5 veces en la huella de pesos del backbone lingüístico frente a BF16.

## Capacidades

- Clasificación zero-shot y enrutamiento semántico: evalúa un estado contra criterios definidos en tiempo de inferencia sin reentrenamiento.
- Preguntas de tipo choice (selección entre criterios), noul (sí/no) y score (puntuación ordinal sobre una lista de criterios).
- Salida de probabilidades directas en un único forward pass, sin generación de tokens, lo que reduce latencia frente a esquemas de prompting generativo.
- Procesamiento multimodal: acepta texto, JSON, imágenes (rutas, URLs, PIL o base64) y fragmentos de vídeo.
- Grounding visual preservado por mantener el codificador de visión sin cuantizar.
- API `system_one` con soporte de múltiples preguntas simultáneas en una misma llamada.
- Integración con vLLM Semantic Router (vllm-semantic-router) como modelo de decisión.
- Compatible con endpoints (`endpoints_compatible`) y con `device_map="auto"` para reparto automático.
- Tool calling / function calling: no disponible (no es un modelo generativo de agentes).
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada solicitud entrante en equipos (devoluciones, facturación, técnico) con preguntas de tipo choice, usando probabilidades para establecer umbrales de derivación y escalado.
- Verificación documental con imágenes: comprobar si un recibo adjunto lista un producto concreto (pregunta noul) combinando el estado textual y la imagen, gracias a la torre de visión sin cuantizar.
- Priorización por urgencia: asignar una puntuación ordinal (rutina, pronto, hoy) a cada petición para ordenar colas de trabajo en atención al cliente.
- Moderación y filtrado previo: decidir sí/no si un contenido cumple políticas antes de enviarlo a un modelo generativo mayor, actuando como primera etapa barata del pipeline.
- Clasificación de clips de vídeo: evaluar fragmentos de vídeo contra preguntas de decisión para etiquetado automático o triaje de contenido multimedia.
- Despliegue en borde: ejecutar el enrutador en GPUs de consumo o aceleradores de baja memoria gracias a la reducción de pesos del backbone lingüístico, manteniendo la calidad visual.
- Evaluación de JSON estructurado: validar si un payload cumple condiciones de negocio (campos presentes, rangos, categorías) mediante preguntas tipadas en lugar de reglas frágiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma cero degradación en benchmarks de QA visual (CV-Bench, Perception Test) atribuida a la torre de visión sin cuantizar, pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM estimada: el repo pesa 4,0 GB; con W4A16 y visión en FP16/BF16, la inferencia completa requiere aproximadamente 4-6 GB de VRAM, dependiendo de la resolución de imagen y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060/4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está pensado para aceleradores de borde y GPUs de estación de trabajo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 6-8 GB o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; AutoRound para recuantizar; flash-linear-attention opcional para acelerar la atención lineal. Compatibilidad con vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponibles; al no generar tokens, la latencia debería ser sustancialmente menor que la de un LLM generativo del mismo tamaño, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-mini-W4A16-AutoRound (esta ficha) | ~1,54 B | no disponible | Decisión multimodal cuantizado W4A16 | apache-2.0 | Hugging Face |
| vllm-sr/d3-mini (base) | ~1,54 B (estimado) | no disponible | Decisión multimodal BF16 | no disponible | Hugging Face |
| Modelos de clasificación zero-shot tipo BART-large-MNLI | ~0,4 B | 1024 tokens | Clasificación NLI solo texto | MIT | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas; la comparativa anterior es estructural.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite conversación multi-turno; solo responde a preguntas de decisión predefinidas.
- La model card no documenta sesgos, composición del dataset ni evaluación de alucinación; el riesgo de calibración deficiente en las probabilidades no está cuantificado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin validación.
- El contexto máximo no está documentado; la calibración se hizo con seqlen 4096, lo que no garantiza ese límite en inferencia.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base vllm-sr/d3-mini, que no se indica.
- Requiere `trust_remote_code=True` y transformers 5.17.0 según la model card; versiones distintas pueden romper la carga.
- El repo incluye enlaces de afiliado a RunPod en la model card; no afectan al modelo pero conviene tenerlo en cuenta al leer la documentación.
- El autor del repo (Vishva007) no coincide con el título interno de la model card (OpenTensorLab); verificar la procedencia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/d3-mini-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Intel AutoRound: https://github.com/intel/auto-round
- vLLM Semantic Router: no disponible en la información proporcionada
