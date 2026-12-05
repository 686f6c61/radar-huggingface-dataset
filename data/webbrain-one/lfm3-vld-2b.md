# webbrain-one/lfm3-vld-2b

## Resumen

LFM3-VLD-2B es un modelo multimodal de decisión para agentes de navegador desarrollado por WebBrain, construido mediante el denominado método Pegasus sobre el backbone de decisión `LiquidAI/d1-2B`. El modelo combina la arquitectura híbrida completa de 24 capas (convoluciones, atención GQA y feed-forward), la torre de visión, el proyector multimodal y los embeddings del modelo de decisión de LiquidAI, con la cabeza de lenguaje generativa original de `LiquidAI/LFM3-VL-2B`, desligada de los embeddings de tokens.

El problema que resuelve es concreto: cuando modelos como `d1-2B` se ajustan completamente en tareas de decisión con embeddings atados, los pesos de la cabeza de lenguaje derivan y pierden fluidez, produciendo repeticiones de tokens y prosa degradada. Al desatar los embeddings y restaurar la cabeza original de LFM3-VL-2B sobre el backbone entrenado en decisiones, el modelo recupera generación de texto y chat multimodal sin artefactos, manteniendo a la vez la separabilidad de decisiones del backbone.

Con 2.180.325.888 parámetros (aproximadamente 2,18 mil millones) y un repositorio de 4,4 GB, es un modelo compacto orientado a ejecución local en el contexto de un agente de navegador open source. Su relevancia actual radica en que demuestra que es posible preservar conocimiento de decisión especializado y capacidad generativa general en un único modelo pequeño, con artefactos de despliegue en GGUF y ONNX WebGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrida (Conv + GQA attention + Feed-Forward), 24 capas, con torre de visión y proyector multimodal |
| Parámetros totales | 2.180.325.888 (~2,18 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M (GGUF); decoder_q8f16, decoder_q4f16, vision_encoder_fp16 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors; GGUF y ONNX en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/d1-2B`, un backbone de decisión entrenado sobre trayectorias de acciones de navegador, verificación y decisión. Sobre esa base se aplica el método Pegasus: se desata la cabeza de lenguaje (`tie_word_embeddings: false`) y se restaura el `lm_head.weight` original e íntegro de `LiquidAI/LFM3-VL-2B`. La arquitectura resultante conserva las 24 capas híbridas (convoluciones, atención con grouped-query attention y feed-forward), la torre de visión, el proyector multimodal y los embeddings del modelo de decisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable es precisamente el procedimiento de restauración de la cabeza de lenguaje sobre un backbone especializado, que permite mantener simultáneamente fluidez generativa y conocimiento de decisión. El modelo incluye código personalizado (`custom_code`) y requiere `trust_remote_code=True` para su carga.

## Capacidades

- Generación de texto conversacional y chat multimodal abierto (image-text-to-text) sin artefactos de repetición.
- Razonamiento de decisión para agentes de navegador: verificación de estado de página, decisión de siguiente acción y reconocimiento de finalización de tarea.
- Procesamiento de imágenes junto con texto mediante torre de visión y proyector multimodal.
- Modo de verificación zero-shot (`verify`) para evaluar si una decisión o tarea se ha completado.
- Sonda de decisión (decision probe) que alcanza alta precisión en clasificación categórica de decisiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes multi-step: orientado a trayectorias de decisión de navegador, aunque sin detalle de API de agente en la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de navegador autónomo: el modelo decide la siguiente acción (clic, scroll, rellenado de formulario) a partir de la captura de pantalla y el estado de la página, gracias a su backbone entrenado en trayectorias de decisión y su torre de visión.
- Verificación de finalización de tareas web: usando el modo `verify`, el modelo comprueba si una tarea (por ejemplo, completar una compra o enviar un formulario) se ha ejecutado correctamente, con 0% de falsos positivos de finalización en el benchmark balanceado.
- Chat sobre páginas y PDFs: al conservar la cabeza de lenguaje original, puede responder preguntas abiertas sobre el contenido de una página o documento con generación fluida, sin las repeticiones que aparecen en el backbone de decisión original.
- Automatización de pruebas de interfaz: el modelo puede actuar como oráculo de decisión para validar flujos de UI en pipelines de CI, clasificando estados y detectando cuándo una acción ha surtido efecto.
- Asistente local en el navegador: con las cuantizaciones GGUF (Q4_K_M, Q8_0) y el bundle ONNX WebGPU, puede desplegarse en el propio navegador o en hardware de consumo para tareas de asistencia sin enviar datos a la nube.
- Extracción y clasificación de decisiones estructuradas: la sonda de decisión permite usar los estados ocultos del modelo para clasificar decisiones categóricas (por ejemplo, tipo de acción a ejecutar) con un 91,3% de precisión en el benchmark del autor.
- Moderación o enrutamiento de acciones en agentes: dado su bajo coste computacional (~2,18 B de parámetros), puede emplearse como modelo de decisión rápido que filtre o valide las acciones propuestas por un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark balanceado de decisión de `d1` (`final_test`, 126 decisiones categóricas):

| Modelo / método | Precisión | Finalización detectada | Falsas finalizaciones | Desconocido reconocido |
|---|---:|---:|---:|---:|
| LFM3-VLD-2B (sonda de decisión) | 115/126 (91,3%) | 24/24 (100%) | 0/48 (0%) | 24/24 (100%) |
| LFM3-VLD-2B (`verify` zero-shot) | 85/126 (67,5%) | 22/24 (91,7%) | 0/48 (0%) | 0/24 (0%) |
| LFM3-VL-2B-VLD (destilación LoRA) | 126/126 (100,0%) | 24/24 (100%) | 0/48 (0%) | 24/24 (100%) |
| Base `LiquidAI/LFM3-VL-2B` (`verify` zero-shot) | 106/126 (84,1%) | 24/24 (100%) | 0/48 (0%) | 4/24 (16,7%) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 5-6 GB en GPU.
- Cuantización Q8_0 (GGUF): aproximadamente 2,3 GB de pesos; Q4_K_M: aproximadamente 1,3 GB, más el proyector multimodal `mmproj-F16`.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para BF16; en 4-6 GB con cuantizaciones Q4_K_M o Q8_0.
- GPU profesionales recomendadas: A100, H100 o L40S para servir múltiples peticiones concurrentes con vLLM o TGI.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `llama.cpp` (con endpoints `/v1/chat/completions` y `/v1/systemone`), y bundle ONNX WebGPU para ejecución en navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VLD-2B | ~2,18 B | no disponible | Decisión de navegador + generación multimodal restaurada | lfm1.0 | Hugging Face, GGUF, ONNX |
| LiquidAI/d1-2B | no disponible | no disponible | Backbone de decisión de navegador | no disponible | Hugging Face |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | Modelo multimodal generativo base | no disponible | Hugging Face |
| LFM3-VL-2B-VLD (LoRA) | no disponible | no disponible | Decisión vía destilación LoRA | no disponible | Hugging Face |

La comparativa directa con modelos de propósito general de tamaño similar no está disponible en la información proporcionada. El propio autor reporta que la destilación LoRA alcanza 100% en el benchmark de decisión, mientras que LFM3-VLD-2B prioriza preservar la generación de lenguaje a costa de una precisión algo menor en la sonda (91,3%).

## Limitaciones y advertencias

- La licencia `lfm1.0` (etiquetada como "other") impone restricciones que deben revisarse antes de cualquier uso comercial; no se detallan en la información disponible.
- El modelo está especializado en decisiones de navegador; su rendimiento en tareas generales de razonamiento o código no está documentado y podría ser inferior a modelos de propósito general del mismo tamaño.
- La precisión de la sonda de decisión (91,3%) es inferior a la de la variante LoRA (100%), por lo que en escenarios de decisión crítica conviene evaluar ambas alternativas.
- El modo `verify` zero-shot reconoce correctamente 0/24 casos "desconocidos", lo que indica riesgo de no detectar estados ambiguos si se usa sin la sonda de decisión.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación en generación abierta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de desplegarlo en producción.
- No se han publicado datos de contexto máximo, por lo que no puede garantizarse el manejo de conversaciones o páginas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/lfm3-vld-2b
- Repositorio GGUF: https://huggingface.co/webbrain-one/lfm3-vl-2b-vldr-gguf
- Repositorio ONNX WebGPU: https://huggingface.co/webbrain-one/lfm3-vl-2b-vldr-onnx
- Modelo base de decisión: https://huggingface.co/LiquidAI/d1-2B
- Modelo de lenguaje original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Inspiración del método Pegasus: https://huggingface.co/AveLabs/Qwen3.8-27B-Perplexing-Pegasus
- Sitio del proyecto: https://webbrain.one/
- Repositorio del proyecto: https://github.com/webbrain-one/webbrain
