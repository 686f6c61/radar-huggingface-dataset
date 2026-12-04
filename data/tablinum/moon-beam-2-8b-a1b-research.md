# tablinum/Moon-Beam-2-8B-A1B-Research

## Resumen

Moon-beam 2 8B-A1B Research Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura de transformer con bucle ("looped transformer"), desarrollado por tablinum. Continúa el linaje de Moon-Beam-8B-A1B, que a su vez se construye sobre `inclusionAI/Ling-3.0-tiny`. Su rasgo distintivo es que las capas centrales de la red (12 a 19) se ejecutan dos veces por token, lo que proporciona más cómputo secuencial sin añadir parámetros nuevos. El modelo cuenta con 8B parámetros totales y aproximadamente 1B activos por token.

Esta versión concreta es un "retrofit" de bucle de la ronda 2: un adaptador LoRA (0,29 % de los parámetros) más un adaptador de reentrada y enrutadores de banda, entrenado sobre 14M tokens con una ventana de contexto de 131K. Se publica como Research Preview con fines de reproducibilidad, mientras el autor avanza hacia una versión Preview con entrenamiento de todos los 8B parámetros y un objetivo de contexto de 3M tokens.

La relevancia del modelo reside en su exploración abierta de técnicas de bucle y atención híbrida (MLA y Kimi Delta Attention) para alcanzar contextos muy largos en hardware de consumo, así como en la publicación de resultados negativos y telemetría de enrutamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer); atención híbrida MLA + Kimi Delta Attention (KDA) |
| Parametros totales | 8B |
| Parametros activos | ~1B (MoE) |
| Longitud de contexto | 131K tokens (esta version); objetivo de 3M en la version Preview |
| Tipos de cuantizacion | no disponible (la version GGUF asociada soporta cuantizacion, pero no se detalla en esta ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con bucle: las capas 12 a 19 se ejecutan dos veces por token, de modo que cada token recibe más cómputo secuencial sin incrementar el número de pesos. La atención es híbrida: solo 6 de las 24 capas (más sus dos pasadas de bucle) usan MLA con caché creciente, mientras que las otras 18 emplean Kimi Delta Attention con estado de tamano fijo, lo que reduce drasticamente el coste de memoria en contextos largos. Esta version Research Preview es un retrofit de bucle sobre Moon-Beam-8B-A1B: se entrena un adaptador LoRA (0,29 % de los parámetros) junto con un adaptador de reentrada y enrutadores de banda, sobre 14M tokens y con contexto de 131K.

El autor documenta hallazgos relevantes: medido de forma justa (entrenando también la ruta de una sola pasada), la ganancia del bucle en NLL de desarrollo cae a 0,001-0,005 nats. Las ablaciones muestran que el adaptador de reentrada es el componente crítico (su eliminación empeora el NLL más que no aplicar bucle), mientras que la incrustación de la segunda pasada, la reinyección de entrada y los enrutadores separados tienen efecto prácticamente nulo. El modelo base Ling-3.0-tiny aporta el punto de partida; no se detalla la composición completa del dataset de entrenamiento original.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking", mediante etiquetas think).
- Razonamiento multi-paso y trazas de razonamiento (el modelo se evalua sobre OpenR1).
- Matematicas (evaluado sobre FineMath y conjuntos de desarrollo matematicos).
- Generacion de codigo (evaluado sobre MBPP, sin ser fuente de entrenamiento).
- Capacidades multilingues limitadas: aunque el modelo solo declara ingles, muestra mejoras de perplejidad en aleman, frances, espanol y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Contexto largo: ventana de 131K tokens en esta version.

## Casos de uso

- Procesamiento de documentos largos: con 131K tokens de contexto, el modelo puede resumir o extraer informacion de informes, articulos o libros completos en una sola pasada, aprovechando la atencion hibrida que mantiene un estado de tamano fijo en la mayoria de capas.
- Analisis de reasoning traces: util para investigacion sobre cadenas de razonamiento, ya que el modelo se entrena y evalua con trazas de tipo OpenR1 y dispone de modo thinking.
- Generacion de codigo asistida: puede emplearse en tareas de completado y sintesis de codigo, con mejoras de perplejidad del 21,2 % en MBPP respecto a Moon-Beam 1, aunque no se declara soporte de tool calling.
- Investigacion sobre arquitecturas con bucle: sirve como banco de pruebas reproducible para estudiar el efecto del bucle, los adaptadores de reentrada y el enrutamiento MoE, gracias a la publicacion de telemetria y resultados negativos.
- Experimentacion con contextos largos en hardware limitado: la combinacion de MLA y KDA permite explorar ventanas de 131K tokens con requisitos de memoria reducidos, adecuado para laboratorios con GPUs de gama media.
- Evaluacion comparativa de modelos MoE pequenos: con ~1B parametros activos, es util para comparar tecnicas de eficiencia (bucle, atencion hibrida) frente a transformers densos equivalentes.
- Fine-tuning de bajo coste: al ser un adaptador LoRA sobre el modelo base, permite a investigadores reproducir o extender el entrenamiento con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de NLL de desarrollo y perplejidad frente a Moon-Beam 1:

| Conjunto de desarrollo (filas limpias) | Moon-Beam 1 | Preview, bucle activo | Preview, bucle desactivado | Perplejidad vs Moon-Beam 1 (bucle activo) |
|---|---:|---:|---:|---:|
| Chat (smoltalk test) | 0,833 | 0,698 | 0,701 | −12,6 % |
| Web general (FineWeb-Edu) | 2,422 | 2,293 | 2,298 | −12,1 % |
| Matematicas (FineMath) | 1,463 | 1,337 | 1,340 | −11,9 % |
| Trazas de razonamiento (OpenR1) | 0,451 | 0,345 | 0,347 | −10,0 % |
| Codigo (MBPP, no entrenado) | 1,504 | 1,265 | 1,254 | −21,2 % |
| Multilingue de/fr/es/zh (no entrenado) | 2,987 | 2,890 | 2,888 | −9,2 % |
| Chat escrito por humanos (no_robots, no entrenado) | 1,971 | 1,899 | 1,900 | −6,9 % |

Ablaciones de la segunda pasada (cambio en NLL con bucle activo, chat / web / razonamiento): eliminar el adaptador de reentrada produce +0,051 / +0,059 / +0,020; la incrustacion de la segunda pasada, la reinyeccion de entrada, los enrutadores separados y el experto mas ocupado de la segunda pasada tienen efecto cercano a cero (≤ +0,001).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para esta version; la model card indica que la version Preview con contexto de 3M requeriria aproximadamente 8 GB de cache KV en q4 mas ~5 GB de pesos en Q4, con objetivo de caber en una GPU de 16 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada para esta version; la arquitectura hibrida de atencion esta disenada para reducir memoria en contextos largos.
- Opciones de despliegue: transformers (libreria declarada, con custom_code). Existe una version GGUF asociada (Moon-Beam-2-8B-A1B-GGUF) que habilita llama.cpp y entornos compatibles, aunque no se detalla en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-beam 2 8B-A1B Research | 8B / ~1B | 131K | MIT | Looped MoE, atencion hibrida MLA + KDA, solo ingles |
| Moon-Beam-8B-A1B (modelo base) | 8B / ~1B | no disponible | MIT (segun repo base) | Punto de partida; el Preview mejora su perplejidad entre 6,9 % y 21,2 % |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | Modelo subyacente sobre el que se construye Moon-Beam |

No se dispone de datos de benchmarks estandar para comparar rendimiento absoluto con alternativas de la misma categoria.

## Limitaciones y advertencias

- Version de investigacion (Research Preview): no es un modelo final y su comportamiento puede cambiar en versiones posteriores.
- Solo declara soporte de ingles; el multilingue es emergente y no garantizado.
- La ganancia del bucle en modelado de lenguaje es pequena cuando se mide de forma justa (0,001-0,005 nats de NLL), segun admite el propio autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- No se declara soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia MIT: permite uso comercial, pero al ser una version de investigacion conviene validar el comportamiento antes de desplegarla en produccion.
- El contexto de 3M tokens es un objetivo de la version Preview, no una capacidad de esta version (131K).
- La model card advierte que las afirmaciones de contexto largo se acompanaran de resultados RULER solo cuando se hayan medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Version completa: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Version GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1 (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Checkpoint 2 (contexto largo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base Moon-Beam-8B-A1B: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo subyacente Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Estudio "Staircase": https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness
