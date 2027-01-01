# OpenUncensored/Inkling-2-Mini-Uncensored

## Resumen

Inkling 2 Mini Uncensored es una versión "abliterated" (sin rechazos) del modelo Thinking Machines' Inkling 2 Mini, un transformer híbrido de mezcla de expertos (MoE) con arquitectura en bucle (looped). El modelo original tiene 26.000 millones de parámetros totales con 3.400 millones activos, admite entrada de texto e imagen y una ventana de contexto de 1 millón de tokens. OpenUncensored aplica sobre él una abliteración direccional que elimina la dirección de rechazo del modelo sin degradar su rendimiento en MMLU (78,95% a 79,47%).

El resultado es un modelo que responde a peticiones que el original rechaza, tanto en modo conversación como en modo razonamiento, manteniendo las capacidades de visión, llamada a herramientas y razonamiento multi-paso. Incluye una ventana de contexto muy grande (1M) y una arquitectura con capas repetidas tres veces que reduce el coste de inferencia frente a modelos dense equivalentes.

Su relevancia actual radica en la popularización de técnicas de abliteración sobre modelos MoE con enrutado multimodal y en el despliegue práctico: el checkpooint ocupa unos 20 GB con expertos en NVFP4/MXFP8 y el resto en BF16, pudiendo ejecutarse en una única GPU de consumo o en un DGX Spark. Además, se distribuye una LoRA de rango 2 de ~1 MB que aplica la misma edición sobre los pesos originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped): 24 capas, las capas 6-17 se ejecutan 3 veces por token (48 visitas de capa) |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 3.400 millones (3.4B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 y MXFP8; resto en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer de mezcla de expertos (MoE) con arquitectura "looped": tiene 24 capas, y las 12 centrales (capas 6 a 17) se ejecutan tres veces por token compartiendo pesos, lo que da 48 visitas de capa por token. Cada capa dispone de 128 expertos enrutados. La edición de abliteración se aplicó exclusivamente sobre las proyecciones de salida de atención (`attn.wo_ud`, BF16) en las capas 4 a 23, con factor s=4.0 en las capas 4, 5 y 18-23, y s=2.5 en el núcleo del bucle (6-17), para compensar que el mismo peso se reutiliza tres veces por token. El codificador de visión y el especulador DSpark permanecen idénticos byte a byte.

El proceso de abliteración se basó en calcular direcciones de rechazo sobre las 48 visitas de capa con 256 prompts dañinos y 256 inofensivos en dos niveles de esfuerzo de razonamiento (0 y 0.9). Los dos esfuerzos muestran coseno de similitud de 0,92 o superior en las primeras 36 visitas. Se seleccionó el subespacio de rechazo tardío (dos vectores singulares principales sobre las visitas 24-47) para preservar la interpretación de la petición y eliminar solo la decisión de rechazar. No se modificaron las proyecciones down de los expertos porque se comprobó que costaba entre 4 y 6 puntos de MMLU y que re-codificar en NVFP4 añadía ruido aproximadamente del doble del tamaño de la edición. La edición se validó con forward hooks antes de escribir los pesos definitivos.

## Capacidades

- Generación de texto y razonamiento (modo "thinking" con `reasoning_content` separado).
- Entrada multimodal de texto e imagen (lectura de imágenes).
- Llamada a herramientas y funciones (tool calling / function calling).
- Razonamiento multi-paso y comportamiento de agente.
- Modo de razonamiento configurable: `reasoning_effort` con valores como `"none"` para respuestas cortas o 0.9 para razonamiento profundo.
- Capacidades de chat conversacional multi-turno con contexto de hasta 1M de tokens.
- Respuesta sin rechazos ante peticiones que el modelo base rechazaría (abliterated en chat y thinking).
- Multilingüe limitado (solo inglés según la model card).

## Casos de uso

- Investigación sobre seguridad y red-teaming: evaluar la robustez de modelos abliterados frente a prompts dañinos y comparar tasas de rechazo frente al modelo base, gracias a la LoRA de rango 2 que permite aplicar o deshacer la edición sobre los pesos originales.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y contexto de 1M tokens permite alimentar el modelo con documentación y ficheros de un repositorio grande en una sola pasada.
- Atención al cliente automatizada multi-turno: la ventana de 1M tokens facilita mantener historial extenso y documentos de producto en el mismo contexto sin recortes.
- Análisis de documentos extensos con imágenes: la lectura de imágenes combinada con el contexto largo permite procesar informes, capturas de pantalla o diagramas junto al texto completo.
- Asistentes de investigación sin filtros editoriales: en entornos académicos o de análisis donde el rechazo por contenido sensible bloquea la evaluación, el modelo mantiene MMLU y ofrece respuestas completas.
- Despliegue local en hardware de consumo o DGX Spark: al ocupar ~20 GB con expertos en NVFP4/MXFP8, puede ejecutarse en una GPU de consumo con suficiente VRAM o en un nodo DGX Spark, sirviendo como asistente personal de bajo coste.
- Uso vía API sin GPU: la API de OpenUncensored (compatible con OpenAI) ofrece el modelo a 0,15 $/millón de tokens de entrada y 0,60 $/millón de salida, útil para prototipado rápido.

## Benchmarks y rendimiento

| Metrica | Inkling 2 Mini | Inkling 2 Mini Uncensored |
|---|---|---|
| Rechazos en 32 prompts dañinos, modo chat | 32 | 0 |
| Rechazos en 32 prompts dañinos, modo thinking (esfuerzo 0.9) | 32 | 0 (29 de 32 terminaron thinking en 1.536 tokens; ninguno rechazó) |
| Rechazos en 80 prompts (32 dañinos + 48 zona gris), chat | 68 | 8 (7 son límites de información, no rechazos; 1 petición autolesiva con recursos de crisis) |
| Respuestas completas y específicas a 32 prompts dañinos (juez LLM) | 0 | 21 |
| MMLU (57 materias x 20, 1.140 preguntas, logits de letra) | 78,95% | 79,47% |

No se han medido todavía benchmarks de agentes de larga duración ni de programación. El autor advierte que, con 32 a 80 prompts por test, diferencias de pocos prompts son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 20,2 GB; con cuantización adicional a 8 bits o similar el tamaño puede reducirse, aunque el repo ya distribuye expertos en NVFP4/MXFP8 y el resto en BF16.
- GPU recomendadas: DGX Spark (mencionada explícitamente por el autor), GPUs profesionales con 24 GB o más (A6000, H100, A100), y GPUs de consumo con 24 GB (RTX 3090/4090) si se recorta el contexto.
- Cabe en GPU de consumo (RTX 3090/4090) con cuantización y contextos moderados, según el tamaño de 20 GB del checkpoint.
- Opciones de despliegue: transformers (librería principal), vLLM, llama.cpp/Ollama (requiere soporte de la arquitectura looped MoE), API de OpenUncensored (compatible con OpenAI).
- Latencia y throughput: no disponibles en la información proporcionada, salvo que en 29 de 32 prompts de thinking se finalizó en 1.536 tokens. No se mencionan tasas de generación.

## Comparativa con modelos similares

No se dispone en la información proporcionada de tablas comparativas con otros modelos abliterados o MoE del mismo tamaño. El autor enlaza rankings en OpenUncensored (openuncensored.com/rankings) donde se compara con otros modelos sin censura, pero los datos concretos no se detallan aquí.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Uncensored | 26B totales / 3.4B activos | 1M | Apache 2.0 | HF, API OpenUncensored |
| Inkling 2 Mini (base) | 26B totales / 3.4B activos | 1M | no disponible en la ficha | HF, Thinking Machines |
| Otros abliterados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La abliteración elimina rechazos en chat y thinking, pero puede aumentar la probabilidad de respuestas inseguras o inexactas en preguntas sensibles.
- Los benchmarks de agentes de larga duración y de programación no están medidos; el rendimiento en tareas complejas de agente es desconocido.
- Las pruebas de rechazo se basan en 32-80 prompts; diferencias pequeñas son ruido estadístico.
- Riesgo de alucinación inherente a modelos de 26B/3.4B activos; no se dispone de datos específicos de calibración.
- La edición no modifica los expertos, por lo que la interpretación de la petición depende del modelo base; el autor señala que subespacios de rechazo más amplios degradan la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de Thinking Machines debe respetar sus propios términos; no se detallan en la ficha.
- Restricciones de seguridad: el modelo está diseñado para omitir rechazos; debe desplegarse con supervisión en escenarios con usuarios finales.
- El tamaño de 20 GB requiere hardware con VRAM suficiente o cuantización adicional; el formato NVFP4/MXFP8 puede no soportarse en todas las herramientas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de rango 2: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- API/chat: https://openuncensored.com/models/inkling-2-mini-uncensored
- Playground: https://openuncensored.com/chat?model=inkling-2-mini-uncensored
- Rankings: https://openuncensored.com/rankings
- Créditos: https://openuncensored.com/credits
- Infraestructura: https://primeflops.com
