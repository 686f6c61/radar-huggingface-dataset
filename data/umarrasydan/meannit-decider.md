# umarrasydan/meannit-decider

## Resumen

Meannit Decider es un modelo de decisión de 2B parámetros afinado por el desarrollador umarrasydan a partir del checkpoint Strands Decider 2B v1, que a su vez deriva de Qwen3.5-2B-Base. No es un modelo conversacional general: está entrenado específicamente para emitir decisiones binarias o probabilísticas con umbrales calibrados en tres tareas concretas de la aplicación Meannit (desambiguación de diccionario en transcripciones de reuniones, desambiguación en dictado de una sola línea y sugerencia de etiquetas de reunión). Se distribuye empaquetado como un único fichero GGUF Q8_0 de 2,05 GB que corre directamente sobre llama.cpp en Apple Silicon.

Su relevancia es doble. Por un lado, demuestra un patrón de despliegue on-device para modelos pequeños especializados en tareas de clasificación con requisitos estrictos de precisión (falsos positivos con coste alto). Por otro, documenta con detalle un pipeline de entrenamiento con generación sintética dual-teacher, auditoría con un modelo frontera, entrenamiento multi-semilla tipo Model Soup y calibración de temperatura por tipo de decisión, lo que lo convierte en un caso de estudio reproducible.

La versión v2 (la recomendada) sustituye a v1 manteniendo idéntico consumo de memoria y velocidad, con mejoras drásticas en las métricas de las tres tareas. La licencia es propia (meannit-model-license-1.0), no estándar, por lo que conviene revisar sus términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-2B-Base con capa GatedDeltaNet y cabecera PointerHead (768, 2048) en float32 |
| Parametros totales | 2B (aproximado, según denominación del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único formato publicado) |
| Idiomas soportados | no disponible (la model card menciona líneas Manglish/code-switched en evaluación) |
| Licencia | meannit-model-license-1.0 (licencia propia, etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 2.048.810.464 B (2,05 GB) para v2; 2.048.810.400 B para v1 |
| Modelo base | StrandsAgents/strands-decider-2B-qwen3.5-v1-2610 (finetune de Qwen/Qwen3.5-2B-Base) |
| Herramienta de conversion | llama.cpp commit d81235049384534c167caea52b85a694f6103d14 (--no-mtp) |
| Ficheros auxiliares | tokenizer.huggingface.json, decider.config, decider.head (base64) |

## Arquitectura y entrenamiento

El modelo parte del torso fusionado de Strands Decider 2B v1, construido sobre Qwen3.5-2B-Base, e incorpora una cabecera PointerHead de dimensiones (768, 2048) en float32 que produce la distribución sobre opciones. La arquitectura incluye proyecciones GatedDeltaNet además de atención y MLP convencionales. El paquete GGUF es solo texto (--no-mtp) y empaqueta tokenizer, configuración y cabecera por separado dentro del contenedor.

El entrenamiento de v2 siguió cinco fases: (1) generación sintética de 6.327 candidatos con dos profesores locales Apache-2.0 (Qwen3.8-27B y Gemma 4 31B IT), con pools disjuntos de entidades y perfiles de etiquetas para train/cal/test; (2) puntuación con logprobs de orden directo e invertido para eliminar sesgo de posición; (3) auditoría de 1.924 filas con Gemini 4 Neon para descartar frases antinaturales, corregir errores de profesor y limitar probabilidades en ejemplos ambiguos (max(p) <= 0.58); (4) fine-tuning LoRA con r=16, alpha=32 sobre atención, GatedDeltaNet y MLP más PointerHead completo en float32, 2 épocas, barajado dinámico del orden de opciones cada época, pérdida de entropía cruzada sobre gold más destilación KL de profesores más anclaje KL del modelo en producción, con 3 semillas independientes promediadas en espacio de pesos (Model Soup); (5) calibración de temperature_by_kind["choice"] = 1.20 sobre cal.jsonl para alcanzar 100% de precisión en los tres umbrales de Meannit. Los conjuntos finales congelados son train 4.284 filas (4.623 preguntas), cal 683 filas (734 preguntas) y test 1.045 filas (1.114 preguntas).

## Capacidades

- Decisión binaria/probabilística sobre pares de opciones en tareas de desambiguación léxica y clasificación de etiquetas.
- Desambiguación de términos de diccionario personalizado en transcripciones de reuniones con dos líneas de contexto circundante, devolviendo una probabilidad calibrada frente a umbrales de 0,20 y 0,80.
- Desambiguación en dictado de una sola línea sin turnos de contexto, con umbral único de 0,80 y coste alto de falso positivo.
- Sugerencia de etiquetas de reunión comparando un resumen contra hasta 60 reuniones previamente etiquetadas, con umbral de 0,92.
- Replay de elección general (general choice replay), lo que indica cierta capacidad de decisión genérica entre opciones más allá de las tres tareas de producción.
- Manejo de líneas con code-switching (Manglish) en la tarea de transcripción.
- No dispone de tool calling, ni de modo agente multi-paso, ni de visión, ni de audio, ni de generación libre de texto según la información disponible.
- No se documenta un modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Desambiguación de diccionario en transcripciones de reuniones: integrado en el pipeline de post-procesado de Meannit, el modelo recibe una línea de transcripción más dos líneas de contexto y decide si una palabra común era en realidad un término mal transcrito del diccionario del usuario. Con precisión del 98,79% y recall del 97,02% al umbral 0,80, permite auto-reemplazar sin intervención humana en la mayoría de casos.
- Dictado de una sola frase con corrección automática conservadora: dado que el coste de falso positivo es alto, el modelo solo sustituye cuando p >= 0,80. Los 0 falsos positivos sobre 129 negativos en el conjunto de test lo hacen apto para dictado en producción sin revisión posterior.
- Sugerencia de etiquetas en herramientas de gestión de reuniones: comparando el resumen de una reunión nueva contra hasta 60 reuniones etiquetadas, el modelo propone una etiqueta no por defecto solo con p >= 0,92, con precisión del 99,50% en test. Útil para mantener taxonomías consistentes sin fricción para el usuario.
- Clasificador on-device en aplicaciones de escritorio para macOS: al ser un GGUF Q8_0 de 2,05 GB que corre en llama.cpp sobre Apple Silicon con latencia mediana de 30,7 ms por fila en un M5 Ultra, encaja en flujos interactivos de dictado y transcripción sin depender de la nube.
- Filtro de calidad en pipelines de ASR: el modelo puede colocarse tras un motor de reconocimiento de voz para decidir si una palabra dudosa debe corregirse, mantenerse o marcarse como sugerencia, reduciendo el ruido de correcciones automáticas.
- Base para fine-tuning de clasificadores de decisión con umbral calibrado: el pipeline documentado (profesores sintéticos, auditoría con modelo frontera, Model Soup, calibración de temperatura) es replicable para otras tareas de decisión con requisitos de precisión estrictos.
- Evaluación de code-switching en entornos multilingües: su rendimiento del 97,7% en líneas Manglish del conjunto tr_extra lo hace útil como componente en aplicaciones de transcripción para hablantes que mezclan inglés y malayo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test held-out (1.045 filas, 1.114 preguntas, auditado con Gemini 4 Neon), evaluados con el motor Rust Metal de Meannit:

| Tarea | Metrica | v1 (Strands 2B) | v2 (Meannit Decider 2B) |
|---|---|---|---|
| Dictado (316 etiquetadas, 15 ambiguas) | Accuracy | 56,65% | 98,42% |
| Dictado | Precision / Recall / F1 @0,80 | 75,00% / 11,23% / 19,53% | 100,00% / 98,40% / 99,19% |
| Dictado | Falsos positivos sobre negativos | 7 / 129 | 0 / 129 |
| Dictado | Negativos con mayúscula inicial (dict_neg_adv_cap) | 25,6% | 97,4% |
| Transcripcion (289 etiquetadas, 16 ambiguas) | Accuracy | 65,05% | 97,58% |
| Transcripcion | Precision / Recall / F1 @0,80 | 90,48% / 11,31% / 20,11% | 98,79% / 97,02% / 97,90% |
| Transcripcion | Negativos limpios (<= 0,20) | 12,4% (15/121) | 86,0% (104/121) |
| Transcripcion | Lineas Manglish / code-switched (tr_extra) | 62,8% | 97,7% |
| Etiquetas (319 etiquetadas, 19 ambiguas) | Accuracy | 91,85% | 97,81% |
| Etiquetas | Precision / Recall / F1 @0,92 | 100,00% / 39,82% / 56,96% | 99,50% / 90,50% / 94,79% |
| Etiquetas | Sugerencias falsas sobre etiqueta por defecto | 0 / 98 | 0 / 98 |
| Replay de eleccion general (139 etiquetadas) | Accuracy / NLL | 94,96% / 0,1962 | 96,40% / 0,1653 |

Suite diagnóstica curada manualmente (57 filas, 62 preguntas):

| Tarea | v1 | v2 |
|---|---|---|
| Dictado (33 etiquetadas, 2 ambiguas) | 60,61% acc, R@0,80 = 5,88% (1/17), FP = 1/16 | 90,91% acc, P@0,80 = 100,0%, R = 94,12% (16/17), FP = 0/16 |
| Transcripcion (15 etiquetadas, 1 ambigua) | 60,00% acc, R@0,80 = 0,00% (0/8), negativos limpios 42,9% | 100,00% acc, P@0,80 = 100,0%, R = 75,00% (6/8), FP = 0/7 |
| Etiquetas (9 etiquetadas, 2 ambiguas) | 88,89% acc, R@0,92 = 12,50% (1/8) | 100,00% acc, P@0,92 = 100,0%, R = 87,50% (7/8), FP = 0 |

Latencia mediana de 30,7 ms por fila en Apple M5 Ultra Metal, idéntica a v1 en memoria y velocidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5-3 GB en Q8_0 (fichero de 2,05 GB más overhead de contexto y cabecera).
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM, y en Apple Silicon con memoria unificada (el caso de referencia es un M5 Ultra).
- GPU recomendadas: no se documentan requisitos para GPUs NVIDIA o AMD; el motor de referencia es Rust Metal sobre Apple Silicon. En CUDA funcionaría vía llama.cpp pero sin datos de rendimiento publicados.
- Despliegue: llama.cpp (formato nativo), con posibilidad de usar Ollama u otros frontends compatibles con GGUF. No se mencionan vLLM ni TGI, que no soportan este formato de forma directa.
- Latencia: 30,7 ms por fila en Apple M5 Ultra Metal. Throughput no disponible.
- No requiere GPU dedicada para funcionar, pero la latencia en CPU pura no está documentada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan características estructurales con el modelo base y con el predecesor:

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Meannit Decider 2B v2 | 2B | no disponible | GGUF Q8_0 | meannit-model-license-1.0 | Decisión especializada |
| Strands Decider 2B v1 | 2B | no disponible | no disponible (checkpoint) | no disponible | Decisión especializada |
| Qwen3.5-2B-Base | 2B | no disponible | safetensors (base) | no disponible | Modelo base generalista |

Las métricas de la tabla de benchmarks permiten comparar v1 frente a v2 en las mismas tareas, pero no hay comparación publicada con otros modelos de decisión de la misma categoría.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo conversacional ni de generación libre; su uso fuera de las tres tareas para las que fue entrenado producirá resultados no fiables.
- Las probabilidades están calibradas con temperature_by_kind["choice"] = 1.20 para los umbrales 0,20, 0,80 y 0,92 de Meannit. Usar otros umbrales invalida la calibración y puede degradar la precisión.
- Riesgo de alucinación en el sentido de decisiones erróneas: aunque los falsos positivos son 0 en los conjuntos de test documentados, el modelo puede fallar en dominios léxicos o perfiles de etiquetas no representados en el entrenamiento (pools de entidades disjuntos entre splits).
- Idiomas soportados no documentados; solo se evalúa explícitamente code-switching Manglish en la tarea de transcripción. El comportamiento en otros idiomas o en texto no inglés no está caracterizado.
- Longitud de contexto no publicada; el uso está pensado para líneas cortas con dos líneas de contexto, no para documentos largos.
- Licencia meannit-model-license-1.0, propia y no estándar: es imprescindible revisar el fichero LICENSE antes de uso comercial, redistribución o modificación. No es una licencia open source reconocida por OSI.
- Solo se publica Q8_0; no hay versiones Q4, Q5 ni FP16, lo que limita el ajuste fino de memoria/calidad.
- Los pesos GGUF empaquetan la cabecera PointerHead en base64 dentro del contenedor, lo que ata el uso a la herramienta de empaquetado del autor (pack.py) y complica la reutilización fuera de ese ecosistema.
- Sin datos de sesgo demográfico ni de robustez ante entradas adversariales más allá de los conjuntos de evaluación descritos.
- El modelo base Qwen3.5-2B-Base hereda las limitaciones y sesgos de su corpus de preentrenamiento, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umarrasydan/meannit-decider
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Profesor Qwen3.8-27B (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Profesor Gemma 4 31B IT (GGUF): https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Sitio de Meannit: https://meannit.com
- Repositorio de llama.cpp (commit de conversión): https://github.com/ggml-org/llama.cpp/commit/d81235049384534c167caea52b85a694f6103d14
