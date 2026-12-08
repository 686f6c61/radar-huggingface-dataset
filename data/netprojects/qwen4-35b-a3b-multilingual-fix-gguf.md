# netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-GGUF es una conversión a formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario netprojects. Se trata de un artefacto derivado que fusiona un adaptador LoRA de corrección multilingüe (obra de LPFchan, de rango 37) en la cabeza de salida del modelo base antes de cuantizar, de modo que el usuario final no necesita cargar el LoRA por separado. El resultado se distribuye en dos cuantizaciones: Q4_K_M (principal) y Q3_K_M (versión compacta).

El modelo base pertenece a la familia Qwen4 y emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B). Según los metadatos de safetensors, el recuento real de parámetros es de 56.376.690.560, un dato que conviene tener en cuenta frente a la nomenclatura comercial del nombre. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta una corrección multilingüe aplicada sobre un modelo grande con activación dispersa; por otro, advierte de que el artefacto es puramente estructural. El propio autor indica que la inferencia en tiempo de ejecución y la calidad multilingüe no han sido probadas para esta conversión, lo que lo convierte en un artefacto a validar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, según el modelo base Qwen4-35B-A3B; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (según el sufijo A3B del nombre); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (principal) y Q3_K_M (compacta); cabeza de salida en BF16 |
| Idiomas soportados | No disponible (el adaptador se denomina "Multilingual Fix", pero no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (912 tensores verificados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Sobre esa base, el autor de este artefacto aplica el adaptador LoRA de rango 37 de LPFchan, orientado a corregir el comportamiento multilingüe, y lo fusiona en la cabeza de salida antes de la cuantización. La conversión se realizó con llama.cpp en el commit `72a780e6a6b5e64aee96379f67765760003d7948`. La cabeza de salida fusionada se mantiene en BF16 y el resto de tensores sigue el esquema mixto Q4_K_M del conversor. La verificación realizada es exclusivamente estructural: los 912 tensores están contabilizados y la cabeza BF16 es byte-idéntica al maestro fusionado. No se incluye proyector de visión y la decodificación especulativa MTP no está validada.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y la pipeline `text-generation`.
- Corrección multilingüe: el adaptador fusionado está diseñado para mitigar deficiencias del modelo base en idiomas distintos del inglés, aunque no se especifica qué idiomas cubre ni con qué métricas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso con infraestructura de inferencia estándar de Hugging Face.
- Compatibilidad con plantillas de chat mediante `--jinja` en llama.cpp, tal como muestra el ejemplo de la model card.
- Modo de razonamiento conmutable: el ejemplo de uso incluye `--reasoning off`, lo que indica que el modelo base soporta un modo de razonamiento que puede desactivarse.
- Capacidades de tool calling, agentes, visión, audio o matemáticas: no disponibles en la información proporcionada para este artefacto.

## Casos de uso

- Evaluación de modelos MoE cuantizados en local: el GGUF Q4_K_M permite cargar un modelo de 56B parámetros totales en hardware de gama alta de consumo y medir el rendimiento real de la activación dispersa antes de comprometerse con despliegues mayores.
- Pruebas de corrección multilingüe: dado que el adaptador está pensado para mejorar idiomas no ingleses, resulta útil para comparar la calidad de salida con y sin la fusión en tareas de traducción o generación en lenguas específicas, siempre validando primero la integridad del artefacto.
- Despliegue en llama.cpp u Ollama: al ser GGUF, puede servirse con llama-server o integrarse en Ollama para prototipos de asistentes conversacionales en entornos sin GPU de datacenter.
- Ajuste fino posterior sobre la cabeza fusionada: la cabeza BF16 preservada permite continuar el entrenamiento o aplicar nuevos adaptadores sin perder la corrección multilingüe ya integrada.
- Investigación sobre fusión de LoRA en modelos MoE: el artefacto documenta un procedimiento reproducible (fusión en la cabeza de salida, cuantización posterior) útil para estudiar cómo afecta la cuantización a adaptadores de bajo rango.
- Validación de pipelines de conversión: sirve como caso de prueba para verificar conversores GGUF, comprobando el recuento de tensores y la identidad byte a byte de las capas críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la inferencia en tiempo de ejecución y la calidad multilingüe no han sido probadas para este artefacto.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 66,2 GB, lo que corresponde aproximadamente a los ficheros Q4_K_M y Q3_K_M combinados. El Q4_K_M completo requiere del orden de 40-45 GB de VRAM o memoria unificada para cargarse íntegramente; el Q3_K_M, alrededor de 30-35 GB. Son estimaciones a partir del tamaño del repo, no cifras publicadas por el autor.
- GPU recomendadas: A100 80GB o H100 para el Q4_K_M con holgura; A100 40GB o dos GPU de 24 GB para el Q3_K_M.
- GPU de consumo: el Q4_K_M no cabe en una RTX 4090 de 24 GB sin offload a RAM del sistema; el Q3_K_M tampoco cabe completo en 24 GB. Ambos pueden ejecutarse con descarga parcial de capas a CPU, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El ejemplo de la model card usa `llama-cli` con `--jinja`.
- Latencia y throughput: no disponibles. El autor no ha medido el rendimiento en ejecución.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-GGUF (este) | 56,4B (safetensors) | ~3B | No disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (safetensors) | ~3B | No disponible | Apache 2.0 | Safetensors |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador sobre la base | ~3B | No disponible | No disponible | LoRA |

La comparación con otras familias MoE de tamaño similar no está disponible en la información proporcionada. La diferencia clave frente al modelo base es la fusión del adaptador multilingüe y la cuantización; frente al LoRA original, este artefacto no requiere cargar el adaptador por separado.

## Limitaciones y advertencias

- Artefacto no validado en ejecución: el autor declara explícitamente que la inferencia y la calidad multilingüe no se han probado. La verificación es solo estructural (recuento de tensores e identidad byte a byte de la cabeza BF16).
- Sin datos de evaluación: no hay benchmarks, ni comparativas de calidad con el modelo base, ni métricas del adaptador multilingüe.
- Discrepancia de parámetros: el nombre indica 35B pero safetensors registra 56,4B totales; conviene verificar el recuento real antes de dimensionar hardware.
- Idiomas no especificados: se desconoce qué lenguas cubre la corrección y en qué grado.
- Sin visión: no se incluye proyector de visión, por lo que el modelo es solo de texto.
- MTP no validado: la decodificación especulativa del modelo base no está comprobada en esta conversión.
- Riesgo de alucinación: inherente al modelo base; no hay evaluación específica para este artefacto.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base y del adaptador original, así como la atribución indicada en `UPSTREAM-ADAPTER.md`.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin comunidad que haya validado su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Commit de llama.cpp usado en la conversión: `72a780e6a6b5e64aee96379f67765760003d7948` (repositorio de llama.cpp)
