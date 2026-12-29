# Outsider69/zils-lite-v1

## Resumen

`Outsider69/zils-lite-v1` es un fine-tune del modelo base `zils-ai/z3-lite-weekly` (semana 2026-w53 del proyecto Zils), publicado por el usuario Outsider69 el 29 de diciembre de 2026. Se trata de un ajuste fino orientado al pool de modelos tipo "soup" (mezcla de pesos) de la categoría `d3-lite` del proyecto SN127 Zils. El modelo tiene 852.985.920 parámetros (aproximadamente 853 millones) y un tamaño de repositorio de 1,7 GB, lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en GPU de consumo.

La model card es extremadamente escueta: se limita a un encabezado, etiquetas y una frase que declara la licencia Apache-2.0 y el propósito del fine-tune. No se documentan datos de entrenamiento, hiperparámetros, composición del dataset ni procedimiento de mezcla de pesos. Los metadatos del Hub indican la etiqueta `qwen3_5`, lo que sugiere que el modelo base deriva de la familia Qwen con soporte de código personalizado (`custom_code`), si bien el pipeline de inferencia no está especificado.

La relevancia de esta ficha es limitada pero real: documenta un modelo recién publicado, sin descargas ni likes, dentro de un ecosistema paralelo (Zils) cuyas capacidades y procedencia no están públicamente detalladas. Para desarrolladores e investigadores, la ficha sirve como inventario y advertencia sobre un artefacto con documentación mínima y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de la familia Qwen (`qwen3_5`), con código personalizado (`custom_code`); detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatibilidad con GGUF no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente no está documentada en la model card ni en los metadatos del repositorio. Las etiquetas del Hub indican `qwen3_5` y `custom_code`, lo que implica que el modelo base `zils-ai/z3-lite-weekly` emplea una implementación de la familia Qwen 3.5 que requiere código personalizado para cargarse. Con 853 millones de parámetros, el modelo se enmarca en la categoría small/lite, probablemente con arquitectura transformer densa o MoE compacta, aunque el dato no está confirmado.

No existe información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de mezcla de pesos. El nombre "Soup Body (`v1`)" sugiere que forma parte de un ejercicio de weight merging ("model souping") dentro del pool `d3-lite` del proyecto SN127 Zils, pero el procedimiento exacto no se describe.

## Capacidades

- No hay documentación pública de las capacidades del modelo. Se infiere, a partir de la etiqueta `qwen3_5` y del tamaño, que puede realizar generación de texto y posiblemente razonamiento básico, pero no está confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Despliegue en entornos con GPU de consumo: con unos 853 M de parámetros y pesos safetensors en fp32/bf16 (repo de 1,7 GB), el modelo puede cargarse en GPUs de 8-16 GB de VRAM; resulta adecuado para pruebas de inferencia local durante la selección de modelos.
- Evaluación dentro del pool `d3-lite`: el modelo está pensado para su uso en SN127 Zils `d3-lite` soup pool, por lo que su caso de uso natural es la participación en experimentos de weight merging y comparativas internas del proyecto.
- Prototipado rápido de aplicaciones de NIC (NLP) de bajo coste: dado su tamaño reducido, sirve para validar pipelines de generación de texto antes de escalar a modelos mayores, siempre que se valide su calidad por falta de benchmarks.
- Fine-tuning posterior sobre dominio específico: la licencia Apache-2.0 permisiva y los 853 M de parámetros lo hacen viable como punto de partida para ajuste fino con datasets propios en investigación.
- Experimentos de reproducibilidad y linaje de modelos: al estar documentado el `base_model` (`zils-ai/z3-lite-weekly`), puede utilizarse como caso de estudio para evaluar el efecto de operaciones de souping o fine-tuning sobre un modelo base.
- Uso educativo para demostrar carga de modelos con `custom_code`: las etiquetas indican dependencia de código personalizado, por lo que puede emplearse en pruebas de portabilidad entre frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en fp16/bf16 (~1,7 GB de pesos), ~1 GB en cuantización de 8 bits y ~0,6 GB en cuantización de 4 bits; la cuantización por la comunidad no está confirmada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, L4 o superiores pueden cargar el modelo sin problema en precisión nativa.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores; también en GPUs de 8 GB en fp16 con margen amplio.
- Opciones de despliegue: al depender de `custom_code` y `qwen3_5`, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada; se requiere cargar el código personalizado del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Outsider69/zils-lite-v1 | 853 M | Apache-2.0 | no disponible | sin benchmarks | Hugging Face, sin descargas |
| Qwen3-0.6B (referencia de la familia) | 0,6 B | Apache-2.0 | 32 K (según documentación pública de Qwen 3) | benchmark público disponible | Hugging Face |
| Qwen3-1.7B (referencia de la familia) | 1,7 B | Apache-2.0 | 32 K (según documentación pública de Qwen 3) | benchmark público disponible | Hugging Face |

No se dispone de comparaciones con modelos del propio ecosistema Zils (`zils-ai/z3-lite-weekly`) porque su ficha no está documentada en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe dataset, arquitectura, contexto ni rendimiento, lo que impide evaluar el modelo rigurosamente.
- Riesgo de alucinación no evaluado: sin benchmarks ni evaluación de seguridad, no se puede estimar su fiabilidad en tareas críticas.
- Sesgos desconocidos: no hay información sobre composición del corpus de entrenamiento.
- Idiomas no declarados: no se puede asumir calidad en castellano u otros idiomas.
- Dependencia de código personalizado (`custom_code`) y etiqueta `qwen3_5`: la carga puede fallar en los principales frameworks si no se incluye el código del autor.
- Licencia Apache-2.0: permite uso comercial, pero no exime de verificar la procedencia de los pesos y los términos del modelo base `zils-ai/z3-lite-weekly`, cuya ficha no está documentada.
- Ausencia de validación: sin descargas ni likes al momento de la publicación; no hay evidencia de uso en producción.
- Riesgo de procedencia: el ecosistema "Zils" y "SN127" no cuenta con documentación pública en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Outsider69/zils-lite-v1
- Modelo base: https://huggingface.co/zils-ai/z3-lite-weekly
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
