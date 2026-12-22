# SlayerLab/Wrobel-1.7B-SFT2

## Resumen

Wrobel-1.7B-SFT2 es un modelo de lenguaje de 1,73B parámetros desarrollado por SlayerLab (Fabryka AI), especializado en instrucciones y *tool calling* en polaco e inglés. Se construye mediante ajuste supervisado (SFT) sobre el modelo base SlayerLab/Wrobel-1.7B-Base, que emplea la arquitectura Liquid Foundation Model 3 (LFM3) con una ventana de contexto de 24K tokens. El entrenamiento SFT utilizó 28,96 millones de tokens en 136.140 conversaciones aisladas de hasta 8K de longitud de secuencia.

El modelo aborda tres fallos concretos detectados en checkpoints anteriores de 1,7B para polaco: la fabricación de parámetros inexistentes en llamadas a herramientas, la alucinación de datos ausentes en documentos en polaco y las fugas de plantilla o cambios de idioma no deseados. Para ello combina un base afinado en polaco, entrenamiento estricto de una conversación por secuencia (sin contaminación cruzada), *tool calling* nativo en XML de LFM3 y datos específicos de trayectorias agénticas, recuperación de errores y QA con anclaje documental.

Es relevante ahora porque demuestra que un modelo pequeño y bilingüe puede ofrecer comportamiento fiable en producción para tareas agénticas y de extracción estructurada en polaco, un idioma con menos recursos que el inglés, con una licencia derivada de LFM1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model 3 (LFM3), transformer híbrido (detalles internos no disponibles) |
| Parámetros totales | 1.990.945.536 (~1,99B según metadatos del Hub; 1,73B según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 24K tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de Liquid AI, un diseño híbrido de tipo transformer que combina capas de atención con mecanismos de estado espacial o lineal, según la familia LFM3. No se dispone de detalles técnicos específicos sobre el número de capas, cabezas de atención ni la composición exacta del bloque híbrido en la información proporcionada.

El entrenamiento SFT se realizó sobre 28,96 millones de tokens repartidos en 136.140 conversaciones aisladas con longitud máxima de 8K y sin *packing* con contaminación cruzada entre conversaciones. El dataset incluye 6,0 millones de tokens de trayectorias agénticas multi-paso en polaco, 7.688 trayectorias de recuperación de errores (denominadas e5_repair), 19.300 ejemplos de QA con anclaje documental en polaco y ejemplos específicos de detección de información ausente en polaco e inglés. El *tool calling* se entrenó exclusivamente en formato XML nativo de LFM3, sin JSON de tipo Hermes.

## Capacidades

- Generación de texto en polaco e inglés con fluidez morfológica mejorada en polaco.
- Razonamiento de sentido común y lógica concisa, con ejemplos de respuesta breve y explicación.
- *Tool calling* nativo en XML (formato LFM3), incluyendo herramientas no vistas durante el entrenamiento.
- Detección de parámetros faltantes en llamadas a herramientas: solicita la información en lugar de inventarla.
- Trayectorias agénticas multi-paso y recuperación de errores en flujos de herramientas.
- QA con anclaje documental: responde únicamente con la información presente en el texto proporcionado y declara cuándo una respuesta no es posible.
- Extracción estructurada en JSON estricto (por ejemplo, datos de facturas).
- Reescritura y adaptación de estilo de textos (correos formales a mensajes informales).
- Modo de pensamiento controlable mediante el parámetro `enable_thinking` (los ejemplos de la model card usan `enable_thinking=False`).
- Capacidad conversacional multi-turno dentro de la ventana de 24K tokens.

## Casos de uso

- **Atención al cliente automatizada en polaco**: el modelo gestiona conversaciones multi-turno con hasta 24K tokens de contexto y mantiene el idioma polaco en aclaraciones, evitando los cambios al inglés observados en modelos multilingües base.
- **Agentes de automatización de tareas con herramientas**: con *tool calling* XML nativo y entrenamiento en trayectorias multi-paso, puede encadenar llamadas a funciones en flujos como reservas, búsqueda de vuelos o gestión de bases de datos, solicitando parámetros ausentes en lugar de fabricarlos.
- **Procesamiento de documentos contractuales en polaco**: el entrenamiento en QA anclado permite responder preguntas sobre contratos o facturas citando solo el contenido del texto y declarando explícitamente cuando la información no está presente.
- **Extracción de datos estructurados**: genera JSON estricto a partir de facturas y documentos comerciales en polaco, adecuado para pipelines de digitalización contable.
- **Asistentes de desarrollo para código y automatización**: puede integrarse en flujos de CI/CD o herramientas internas como componente de generación de llamadas a funciones y recuperación de errores en pasos previos.
- **Reescritura y adaptación de comunicación empresarial**: transforma correos formales en mensajes informales manteniendo el contenido, útil en herramientas de productividad y edición asistida.
- **Sistemas de ayuda en lógica y cálculo sencillo**: resuelve problemas de razonamiento aritmético y lógico con respuestas concisas y explicación, adecuado para asistentes educativos o de soporte técnico.

## Benchmarks y rendimiento

La model card indica que se evaluó con `lm-evaluation-harness` en BF16 comparando el modelo con LFM3-1.7B, LFM3-Base + SFT (control) y versiones anteriores de Wrobel, pero la tabla de resultados no está incluida en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB para los pesos (1,99B parámetros × 2 bytes) más overhead de activaciones y KV cache para 24K de contexto, lo que sitúa el consumo práctico en torno a 6-10 GB según la longitud de secuencia.
- En cuantización de 8 bits: aproximadamente 2-3 GB de pesos; en 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para despliegue en producción con mayor throughput, A10G, L4, A100 o H100.
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code=True`); compatibilidad con endpoints del Hub indicada en los tags (`endpoints_compatible`). No se especifican soportes para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Wrobel-1.7B-SFT2 | ~1,99B (1,73B según model card) | 24K | pl, en | lfm1.0 | SFT sobre base polaco, tool calling XML nativo, QA anclado |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | multilingüe | lfm1.0 | Modelo base multilingüe; según la model card, presenta fugas de etiquetas think, cambios al inglés y morfología polaca rota |
| Wrobel-1.7B-SFT (v1) | ~1,7B | 24K | pl, en | lfm1.0 | Checkpoint anterior; fabricaba parámetros en herramientas con datos faltantes |
| Wrobel-Cwir-v0.1 | no disponible | no disponible | pl, en | no disponible | No emite tool calls en algunos casos y alucina en QA anclado según los ejemplos de la model card |

## Limitaciones y advertencias

- Solo soporta polaco e inglés; no hay evidencia de capacidades en otros idiomas.
- El entrenamiento se centró en conversaciones de hasta 8K de secuencia, aunque el contexto del base es de 24K; el rendimiento más allá de 8K no está validado en la información disponible.
- La licencia lfm1.0 impone condiciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del repositorio del modelo.
- Riesgo de alucinación reducido en QA anclado y parámetros de herramientas, pero no eliminado en otros dominios no cubiertos por el SFT.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Los benchmarks completos no están publicados en la información disponible, lo que dificulta comparar objetivamente con alternativas.
- El tamaño de parámetros reportado difiere entre metadatos del Hub (1,99B) y la model card (1,73B), lo que puede afectar a las estimaciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-1.7B-SFT2
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Base
- Modelo de referencia LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo de referencia LiquidAI/LFM3-1.7B-Base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
