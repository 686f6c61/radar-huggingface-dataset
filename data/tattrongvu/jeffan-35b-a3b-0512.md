# tattrongvu/Jeffan-35B-A3B-0512

## Resumen

Jeffan-35B-A3B-0512 es un modelo de investigación derivado por fine-tuning de Qwen4-35B-A3B, desarrollado por el usuario tattrongvu. No es un modelo generativo al uso: responde preguntas de decisión estructuradas leyendo la distribución del siguiente token sobre códigos de opción (A, B, C…) en un único forward pass, sin producir texto. Dado un estado (un documento, una conversación, una lista de herramientas) y una o varias preguntas de elección múltiple, devuelve una probabilidad calibrada para cada opción.

El modelo hereda la arquitectura mixture-of-experts de Qwen4-35B-A3B: 40 capas, 256 expertos enrutados con 8 activos por token más un experto compartido, tablas de embedding n-gram y una torre de visión incluida pero no utilizada. El repositorio declara 56.823.261.843 parámetros en safetensors con pesos en bf16, y una ventana de contexto de hasta 98.304 tokens según la configuración de servidor documentada.

Su relevancia radica en el enfoque: en lugar de generar una respuesta de texto y parsearla, expone directamente la distribución de probabilidad sobre las opciones, lo que permite umbrales, calibración y decisiones de bajo coste. Según la model card, obtiene 69,41 en la suite pública completa del Jev Decision Index 0.3, con una latencia mediana de 24 ms sobre una NVIDIA B200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con mixture-of-experts y indexador de atención dispersa (herencia de Qwen4-35B-A3B) |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | Aproximadamente 3B por token (8 expertos enrutados de 256 más experto compartido) |
| Longitud de contexto | Hasta 98.304 tokens con la configuración de servidor documentada |
| Tipos de cuantización | bf16 (pesos publicados); versión NVFP4 separada para GPU Blackwell |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer causal con mezcla de expertos: 40 capas, 256 expertos enrutados con 8 activos por token, un experto compartido y tablas de embedding n-gram. Conserva el indexador de atención dispersa del modelo base, de modo que vLLM y transformers estándar pueden ejecutarlo. Los pesos se mantienen en el layout y los nombres de fichero del base, e incluyen la torre de visión y la capa de predicción multi-token, aunque ambas quedan sin uso en la inferencia de decisiones.

El fine-tuning lo convierte en un clasificador de decisión: el modelo lee cada pregunta en un formato de prompt propio (línea de sistema fija; campos `State:`, `Question:` y `Options:` con códigos A, B…; línea de cierre; plantilla de chat con thinking desactivado) y responde con la distribución del siguiente token sobre los códigos de opción. No genera texto y cada pregunta se lee una sola vez. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible.

## Capacidades

- Clasificación de decisión estructurada: devuelve probabilidades sobre opciones (hasta 255 códigos A, B…) en un único forward pass.
- Preguntas de elección (`choice`), de sí/no (`noul`) y de puntuación ordinal (`score`) sobre un mismo estado.
- Procesamiento de estados largos: documentos, conversaciones o listas de herramientas de hasta 98.304 tokens.
- Integración vía API compatible con OpenAI: endpoints `/v1/systemone` y `/v1/decisions`, accesibles también con `client.decisions.create` del SDK de OpenAI.
- Soporte de tool calling y agentes: no documentado explícitamente; el modelo está orientado a decisiones, no a generación de acciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: thinking desactivado en el prompt de decisión; torre de visión presente pero no utilizada; predicción multi-token desactivada.

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de un ticket como estado, el modelo clasifica el equipo responsable entre opciones predefinidas (facturación, envíos, soporte técnico) con probabilidades calibradas, como ilustra el ejemplo de la model card con 0,9404 de confianza en "Shipping damage claims".
- Triaje de urgencia: con una pregunta de tipo `score` sobre criterios ordinales (bajo, medio, alto), se obtiene una puntuación continua que permite priorizar colas de atención sin generar texto.
- Verificación de condiciones en pipelines: preguntas de tipo `noul` ("¿el cliente pide un reemplazo?") devuelven una probabilidad de sí/no utilizable como umbral en lógica de negocio automatizada.
- Clasificación de documentos largos: gracias a la ventana de 98.304 tokens, puede decidir sobre contratos, informes o expedientes completos en una sola pasada, sin trocear el contexto.
- Selección de herramientas en agentes: dado un estado con una lista de herramientas disponibles, el modelo puede puntuar qué herramienta es la adecuada para la siguiente acción, actuando como componente de decisión en un bucle de agente.
- Moderación y políticas: evaluar si un contenido cumple una política mediante preguntas de elección múltiple con probabilidades, permitiendo umbrales ajustables por riesgo.
- Evaluación A/B de prompts: al ser determinista en la lectura y de baja latencia (24 ms medianos en B200), sirve para comparar variantes de instrucciones sobre el mismo conjunto de estados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Jev Decision Index 0.3 (suite pública completa) | 69,41 |
| Latencia mediana (suite completa, 1× NVIDIA B200) | 24 ms |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de generación, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 114 GB solo para pesos (56,82B parámetros × 2 bytes), más caché KV y overhead; no cabe en GPU de consumo.
- GPU recomendadas: NVIDIA B200 (verificada en la model card), H100 80 GB en configuraciones multi-GPU o con cuantización; A100 80 GB requiere al menos dos unidades para bf16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en modelos similares en bf16; la versión NVFP4 para Blackwell reduce el requisito pero sigue orientada a hardware profesional.
- Despliegue: vLLM nightly (commit `937ab3837`, build 0.35.0rc1.dev267) con el plugin `jeffan_vdec` en `PYTHONPATH` y `JEFFAN_VDEC=1`; transformers también puede ejecutarlo según la model card. Stock vLLM devuelve HTTP 501 sin el plugin.
- Configuración de servidor documentada: `--language-model-only`, `--tokenizer-mode hf`, `--max-model-len 98312`, `--gpu-memory-utilization 0.85`, `--max-num-batched-tokens 8192`, `--max-logprobs 255`, `--logprobs-mode processed_logprobs`.
- Latencia y throughput: latencia mediana de 24 ms por suite completa en B200; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-35B-A3B-0512 | 56,82B totales, ~3B activos | 98.304 tokens | Clasificación de decisión (sin generación) | Apache 2.0 | Hugging Face, vLLM nightly + plugin |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible en esta ficha | Generación de texto multimodal | Apache 2.0 | Hugging Face, vLLM |
| Modelos generativos con tool calling de tamaño similar | Variable | Variable | Generación + parseo de respuesta | Variable | Variable |

La comparación con alternativas de la misma categoría (modelos de decisión estructurada con lectura de logits) no está disponible en la información proporcionada; el propio autor lo presenta como un primer release sobre esta base.

## Limitaciones y advertencias

- Modelo de investigación con 28 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni histórico de producción.
- No genera texto: cualquier caso de uso que requiera explicaciones o razonamiento en lenguaje natural queda fuera de su alcance.
- Sensible al formato de prompt: la model card advierte que otros formatos distintos al layout propio pueden dar resultados diferentes; se recomienda usar el plugin de vLLM y no construir prompts a mano.
- Idiomas soportados no documentados: el rendimiento fuera del inglés (o de los idiomas del base) no está verificado.
- Riesgo de alucinación y calibración: aunque devuelve probabilidades, no se han publicado estudios de calibración fuera del Jev Decision Index; los umbrales deben validarse en el dominio propio.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el base, arrastra los sesgos de sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de fine-tuning, no detallados.
- Dependencia de hardware y software: requiere vLLM nightly con un commit concreto y un plugin de dos ficheros; la estabilidad de esa combinación en producción no está garantizada.
- La torre de visión y la predicción multi-token están presentes pero sin uso; activarlas no está soportado por la ruta de decisión documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-35B-A3B-0512
- Versión NVFP4 para Blackwell: https://huggingface.co/tattrongvu/Jeffan-35B-A3B-0512-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de inferencia: directorio `inference/vllm_decisions/` dentro del repositorio del modelo (fichero `jeffan_vdec`, Apache 2.0)
- Motor de decisión: `inference/dm_decision_engine/render.py` dentro del repositorio del modelo
- Build de vLLM verificado: https://wheels.vllm.ai/937ab3837e9b19af5e79681c800e3c2edd3920e5/
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
