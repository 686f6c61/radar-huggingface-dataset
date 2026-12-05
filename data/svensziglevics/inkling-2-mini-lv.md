# svensziglevics/Inkling-2-Mini-LV

## Resumen

Inkling-2-Mini-LV es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario svensziglevics, orientado a mejorar el rendimiento en letón (lv) manteniendo capacidades en inglés. Se distribuye como un modelo de arquitectura MoE con transformer "looped" (con bucles de iteración interna), 26.388.641.280 parámetros totales y entre 3.400 y 5.400 millones de parámetros activos por token, según indica la model card.

La version v2.2 incorpora un modo de razonamiento conciso en letón mediante etiquetas think propias, una corrección gramatical para eliminar calcos del inglés (translationese) y una destilación de cadena de pensamiento (CoT) procedente de TildeOpen-30B. El modelo se publica en pesos completos de 16 bits (safetensors), con cuantizaciones GGUF Q3_K_M, Q4_K_M y Q8_0, y adaptadores LoRA separados.

Es relevante para desarrolladores que necesiten un modelo abierto con licencia Apache 2.0 y buen soporte de letón en tareas de comprensión y generación, con un equilibrio entre coste de inferencia (parámetros activos reducidos) y calidad multilingüe. El repositorio ocupa 104 GB y acumula 111 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles iterativos (looped-transformer) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | Aproximadamente 3,4-5,4 B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16-bit (pesos completos), GGUF Q3_K_M, Q4_K_M, Q8_0 |
| Idiomas soportados | Leton (lv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con un mecanismo de bucles iterativos que reutiliza bloques internos para refinar la representación, lo que explica la diferencia entre parámetros totales (26,4 B) y activos (3,4-5,4 B). El ajuste fino de svensziglevics se centra en el letón: según la model card, incorpora una destilación de CoT desde TildeOpen-30B, corrección de gramática y concordancia para eliminar calcos del inglés, y una adaptación del modo de razonamiento para que las etiquetas think generen contenido en letón en lugar de inglés.

El entrenamiento se apoya en un dataset propio publicado en Hugging Face (svensziglevics/inkling-lv-dataset) y se distribuye también como adaptadores LoRA. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona el uso de herramientas del ecosistema Unsloth para el ajuste.

## Capacidades

- Generación de texto en letón e inglés con razonamiento interno mediante etiquetas think.
- Modo de razonamiento conciso en letón (content_thinking), con finalización del bloque de pensamiento en el 100 % de los casos a 320 tokens según la model card.
- Comprensión lectora multilingüe (evaluada con belebele en letón).
- Razonamiento causal y de sentido común en letón (evaluado con copa-lv).
- Corrección gramatical y de concordancia, con reducción de calcos del inglés.
- Conocimiento factual sobre Letonia (evaluado con la sonda latvia_facts_50).
- Capacidades de codificación y respuesta en inglés preservadas (sanity check de 10 ítems al 100 %).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en letón: el modelo gestiona diálogos multi-turno con razonamiento interno en letón, adecuado para chatbots de atención al ciudadano o servicios locales que requieran respuestas gramaticalmente correctas y sin calcos del inglés.
- Corrección y edición de textos en letón: puede emplearse para revisar concordancia, gramática y estilo en documentos administrativos o periodísticos, gracias al ajuste específico contra translationese.
- Generación de contenido divulgativo sobre Letonia: la sonda de hechos letones y la mejora en copa-lv lo hacen útil para materiales educativos, aunque conviene verificar datos factuales por la caída observada en latvia_facts_50.
- Traducción asistida inglés-letón: al mantener capacidades en inglés y mejorar la pureza del letón, sirve como motor de traducción o postedición en pipelines de localización.
- Evaluación de modelos multilingües: su conjunto de benchmarks en letón (belebele, copa-lv, suite gramatical) lo convierte en referencia para comparar modelos abiertos en lenguas bálticas.
- Despliegue en entornos con recursos limitados: con cuantizaciones GGUF Q3_K_M y Q4_K_M y solo 3,4-5,4 B de parámetros activos, puede ejecutarse en infraestructura modesta frente a modelos densos de tamaño similar.
- Investigación en destilación de CoT: la integración de la destilación de TildeOpen-30B y los adaptadores LoRA publicados permiten estudiar técnicas de transferencia de razonamiento a lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparación entre el modelo base y el ajuste en letón):

| Metrica | Base Inkling-2-Mini | Inkling-2-Mini-LV |
|---|---:|---:|
| belebele (lvs_Latn, 50 items) | 94,0 % | 92,0 % |
| copa-lv (50 items) | 88,0 % | 92,0 % |
| Suite de gramatica y calcos en leton (15 items) | 73,3 % | 80,0 % |
| Pureza del razonamiento en leton (content_thinking) | 7,9 % | 100,0 % |
| Tasa de finalizacion del razonamiento (a 320 tokens) | 41,2 % | 100,0 % |
| Precision de hechos sobre Letonia (latvia_facts_50) | 67,7 % | 48,5 % |
| Sanity check en ingles y codigo (10 items) | 100,0 % | 100,0 % |

Nota de la model card: en las suites sin razonamiento (effort="none"), el modelo base se evaluó con el prefijo message_model y content_text porque, de lo contrario, emitía etiquetas think en inglés incluso con nivel de esfuerzo 0.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: alrededor de 53 GB solo para pesos, más overhead de contexto y caché KV; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización Q8_0: aproximadamente 26-28 GB, viable en una RTX 4090 (24 GB) solo con contexto muy reducido o en A6000/48 GB.
- Cuantización Q4_K_M: aproximadamente 15-16 GB, cabe en RTX 4090, RTX 4080 (16 GB) y GPUs consumer de gama alta.
- Cuantización Q3_K_M: aproximadamente 11-12 GB, cabe en RTX 4070 Ti, RTX 3080 (12 GB) y similares.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para pesos safetensors si el soporte de la arquitectura looped MoE está disponible (no confirmado en la información).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-LV | 26,4 B totales / 3,4-5,4 B activos | no disponible | Apache 2.0 | Ajuste en letón, benchmarks propios en lv |
| Inkling-2-Mini (base) | 26,4 B totales / 3,4-5,4 B activos | no disponible | no disponible | Modelo original de thinkingmachines |
| TildeOpen-30B | 30 B (aproximado) | no disponible | no disponible | Fuente de la destilación CoT; referencia en letón |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La precisión factual sobre Letonia cae del 67,7 % al 48,5 % tras el ajuste, lo que indica un mayor riesgo de alucinación en datos concretos sobre el país.
- El rendimiento en belebele baja ligeramente (94,0 % a 92,0 %), lo que sugiere una posible pérdida de comprensión multilingüe general.
- El alcance lingüístico declarado se limita a letón e inglés; el comportamiento en otras lenguas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar escenarios de contexto largo.
- Los benchmarks publicados usan muestras pequeñas (50 ítems en belebele y copa-lv, 15 en la suite gramatical), por lo que la significación estadística es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilación pueden tener condiciones adicionales no detalladas.
- El soporte de tool calling y agentes no está confirmado; conviene validarlo antes de usarlo en producción.
- El repo principal ocupa 104 GB en 16 bits; el despliegue en producción requiere planificar almacenamiento y ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV
- Cuantizaciones GGUF: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV-GGUF
- Adaptadores LoRA: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV-LoRA
- Dataset: https://huggingface.co/datasets/svensziglevics/inkling-lv-dataset
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
