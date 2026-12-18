# shisa-ai/soku-2.1-FP8-dynamic

## Resumen

Soku 2.1 FP8-dynamic es una cuantización en FP8 dinámico de `shisa-ai/soku-2.1`, un modelo multimodal de tipo "decision engine" desarrollado por Shisa AI (anteriormente denominado Shisa DE-2.1). Está construido sobre la familia Gemma 4 y combina capacidades de visión, audio y texto con un enfoque de "system-one": en lugar de generar texto libre, produce lecturas de probabilidad sobre opciones discretas, lo que lo hace adecuado para tareas de clasificación y toma de decisiones directa.

El modelo original pesa 51,6 GB en BF16; esta versión cuantizada reduce el repositorio a 27,2 GB (25.805.936.206 parámetros en pesos completos según los metadatos del Hub) sin cambiar el contrato de inferencia ni la política de uso. La cuantización se realizó sin datos con `llm-compressor` 0.13.0 mediante el esquema `FP8_DYNAMIC` (pesos en float de 8 bits con escalas por canal y escalas de activación dinámicas por token).

Es relevante porque demuestra que una cuantización agresiva a FP8 en un modelo multimodal de ~26 mil millones de parámetros mantiene prácticamente intacta la calidad de decisión: en JevBench, la coincidencia con el original es de 224 de 231 ítems en lectura única y la probabilidad top cambia de media solo 0,017. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Gemma 4 (con torre de visión, torre de audio y router MoE) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (pesos FP8 con escalas por canal, activaciones con escalas dinámicas por token); el modelo base está en BF16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4, un transformer multimodal con torre de visión y torre de audio, además de un router MoE en el bloque de mezcla de expertos. La cuantización FP8_DYNAMIC se aplicó únicamente a las capas `Linear` dentro de los bloques transformer; se mantienen en BF16 la torre de visión, la torre de audio, los embeddings de tokens, la cabeza de salida, el router MoE y las capas de normalización. El proceso fue data-free, usando `model_free_ptq` de `llm-compressor` 0.13.0, y el repositorio incluye un `recipe.yaml` con la receta equivalente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base `shisa-ai/soku-2.1`. La innovación destacable de esta ficha es el propio esquema de cuantización: al mantener en BF16 las partes sensibles (visión, audio, router y normalización) y cuantizar solo las capas lineales del transformer, se preserva la fidelidad del "readout" de probabilidades que define el comportamiento de decision engine.

## Capacidades

- Generación de texto y clasificación de texto (pipeline `text-generation` y tag `text-classification`).
- Decision engine con salida de probabilidades sobre opciones discretas (lectura única y política adaptativa).
- Capacidades multimodales de imagen a texto (`image-text-to-text`) y torre de audio integrada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la política adaptativa del SDK permite lecturas iterativas.
- Capacidades multilingües limitadas a inglés y japonés.
- Modo de razonamiento "system-one" (decisiones directas en lugar de cadenas de pensamiento largas).
- Integración con el SDK `shisa-de` (DecisionModel) para clasificación estructurada.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe un ticket y un conjunto de intenciones candidatas (por ejemplo `{"intent": ["refund", "cancel"]}`) y devuelve probabilidades por opción, lo que permite enrutar automáticamente incidencias sin generar texto libre.
- Moderación de contenido: al producir lecturas de probabilidad sobre categorías discretas, se puede usar como clasificador de políticas con umbrales calibrados, aprovechando la política adaptativa para casos ambiguos.
- Enrutamiento de consultas en asistentes conversacionales: dado un mensaje de usuario, decidir entre herramientas o flujos disponibles mediante `de.classify`, integrándolo en un pipeline de agentes.
- Análisis de documentos con imagen: gracias a la torre de visión en BF16, puede clasificar capturas, formularios o recibos hacia etiquetas predefinidas en flujos de back office.
- Procesamiento de audio para triaje: la torre de audio permite clasificar segmentos de voz hacia categorías (por ejemplo, tipo de llamada) en sistemas de atención telefónica.
- Evaluación de calidad en pipelines de datos: usar el modelo como juez binario o multietiqueta sobre pares de ejemplos, con la ventaja de que la cuantización FP8 reduce el coste de servir el juez en producción.
- Despliegue en infraestructura con VRAM limitada: al ocupar 27,2 GB frente a 51,6 GB del original, cabe en una única GPU de 48 GB o en configuraciones con cuantización adicional, facilitando entornos de staging y producción con presupuesto ajustado.

## Benchmarks y rendimiento

Resultados del test de readout sobre los 231 ítems públicos de JevBench, leídos mediante el SDK Shisa DE desde vLLM 0.30.0 en una RTX PRO 6000, con probabilidades en bruto y comparados contra el modelo original en el mismo servidor:

| Metrica | Original (BF16) | FP8-dynamic |
|---|---:|---:|
| Lectura única, easy / medium / hard | 48 / 72 / 85 | 48 / 72 / 84 |
| Política adaptativa, easy / medium / hard | 48 / 72 / 91 | 48 / 72 / 93 |
| Misma respuesta que el original, lectura única | — | 224 de 231 |
| Misma respuesta que el original, política adaptativa | — | 221 de 231 |
| Cambio medio en la probabilidad top, lectura única | — | 0,017 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,2 GB en FP8; con overhead de KV cache y activaciones, se recomienda al menos 32-40 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX PRO 6000 (usada en los benchmarks del autor), A100 40/80 GB, H100, L40S.
- Cabe en GPU de consumo: no en tarjetas de 24 GB (RTX 4090, RTX 3090) sin cuantización adicional; sí en GPUs profesionales de 48 GB o superiores.
- Opciones de despliegue: vLLM (`vllm serve shisa-ai/soku-2.1-FP8-dynamic`), con soporte de `compressed-tensors`; el SDK `shisa-de` 0.6.1 o superior aplica automáticamente la calibración del modelo original por nombre (en 0.6.0 hay que pasar `tokenizer="shisa-ai/soku-2.1"`). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta que el test de readout se ejecutó en una RTX PRO 6000 con vLLM 0.30.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| shisa-ai/soku-2.1-FP8-dynamic | 25,8 B | no disponible | FP8 safetensors | Apache 2.0 | Cuantización FP8 del modelo base; 27,2 GB |
| shisa-ai/soku-2.1 | 25,8 B | no disponible | BF16 safetensors | Apache 2.0 | Modelo original; 51,6 GB; misma calidad de readout |
| Gemma 4 (familia base) | no disponible | no disponible | safetensors | Gemma 4 License | Arquitectura subyacente; no es un decision engine |

No se dispone de información sobre otros decision engines comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y japonés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: aunque el modelo produce probabilidades en lugar de texto libre, las lecturas pueden estar mal calibradas fuera de la distribución de JevBench; el autor reporta cambios de hasta 0,017 en la probabilidad top, pero no se han publicado métricas de calibración en dominios nuevos.
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero el enlace de licencia apunta a la Gemma 4 License de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos de la licencia base antes de uso comercial.
- La cuantización FP8_DYNAMIC es data-free, por lo que no hay garantía de preservar el rendimiento en tareas muy alejadas del test de readout publicado.
- El modelo está diseñado para clasificación y decisión, no para generación de texto largo ni conversación abierta; usarlo fuera de su contrato de inferencia puede degradar la calidad.
- Dependencia del SDK `shisa-de` para aplicar la calibración correcta; con versiones anteriores a 0.6.1 hay que indicar explícitamente el tokenizer del modelo original.
- El modelo base no publica detalles sobre datos de entrenamiento ni sobre sesgos conocidos; no hay información disponible sobre sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/shisa-ai/soku-2.1-FP8-dynamic
- Modelo base: https://huggingface.co/shisa-ai/soku-2.1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llm-compressor: https://github.com/vllm-project/llm-compressor
- JevBench: https://github.com/fstandhartinger/jevbench
- Shisa DE SDK: https://github.com/shisa-ai/shisa-de
