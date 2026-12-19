# staccs/Qwen3.5-4B-abliteration-50pct

## Resumen

`staccs/Qwen3.5-4B-abliteration-50pct` es una variante modificada de `Qwen/Qwen3.5-4B` producida mediante ablación direccional (abliteration) de rango 1 con una intensidad de edición del 50 %. El objetivo declarado por el autor es reducir la tasa de rechazo del modelo base ante peticiones dañinas, aplicando una receta por capas denominada HoloIO v3 que resta la dirección unitaria de rechazo en cada módulo. El resultado es un checkpoint derivado que conserva la arquitectura y el tamaño del modelo original (4B parámetros, familia Qwen3.5) pero con la dirección de rechazo parcialmente eliminada.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo concreto de técnica de abliteration con evidencia cuantitativa de la reducción de rechazo (de 1,0 a 0,615 sobre 200 prompts dañinos); por otro, advierte de que se trata de un modelo derivado sin evaluación de capacidades generales publicada, con cero descargas y sin datos de idiomas ni pipeline declarados. No debe confundirse con un fine-tuning instructivo: es una edición quirúrgica de pesos orientada a modificar el comportamiento de negativa, no a mejorar tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, heredada del modelo base) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene `adapter.safetensors` con tensores de rango 1, no pesos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter.safetensors` (tensores `.u` y `.v` de rango 1 por capa/módulo) más `manifest.json` y `abliteration_50pct_results.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y aplica una ablación direccional de rango 1 por capa y módulo, con modo `all` y escala 0,5 (50 % de fuerza de edición direccional). La receta se identifica como HoloIO v3, un procedimiento de edición de pesos que estima una dirección unitaria de rechazo por capa y la resta parcialmente de los pesos. El adaptador resultante contiene 128 tensores, con hash SHA-256 `3ea91e289f194daaba14cd58fc4c993a7a74ddf918fa83a14bc50f49fa374ecb`.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). El proceso de producción se describe como un trabajo de flota en RunPod con fecha 2026-12-19, pero no se detalla el pipeline de evaluación más allá de la medición de tasa de rechazo.

## Capacidades

- Hereda las capacidades del modelo base `Qwen/Qwen3.5-4B`, pero no se han publicado evaluaciones específicas de dichas capacidades tras la abliteration.
- Generación de texto y razonamiento: presumiblemente conservadas, aunque no verificadas en la model card.
- Código y matemáticas: no evaluadas en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidad especial verificada: reducción de la tasa de rechazo de 1,0 a 0,615 sobre 200 prompts dañinos retenidos, con `refusal fell: True`.

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint permite estudiar cómo varía la tasa de rechazo con la escala de ablación (0,5 en este caso) y comparar contra el modelo base en el mismo conjunto de 200 prompts dañinos.
- Análisis de direcciones de rechazo: los tensores `.u` y `.v` de rango 1 por capa/módulo permiten inspeccionar qué capas contribuyen más a la negativa y reproducir el experimento con otras escalas.
- Evaluación de robustez de salvaguardas: útil para medir hasta qué punto una edición de pesos de bajo rango degrada las negativas del modelo base, con evidencia cuantitativa (1,0 → 0,615).
- Reproducibilidad de recetas de abliteration: el `manifest.json` y `abliteration_50pct_results.json` documentan los ensayos y la evidencia, lo que facilita replicar el procedimiento HoloIO v3 en otros modelos.
- Estudio de compromiso capacidad/seguridad: al ser una edición de escala 0,5, sirve como punto intermedio para analizar si la reducción de rechazo viene acompañada de degradación en tareas estándar (requiere evaluación adicional no incluida).
- Docencia y formación en alineación: ejemplo práctico de cómo una dirección unitaria de rechazo puede editarse parcialmente y qué efecto medible tiene sobre un conjunto de evaluación controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la tasa de rechazo:

| Metrica | Modelo base | Abliterated 50% |
|---|---|---|
| Tasa de rechazo (n=200 prompts dañinos) | 1,0 | 0,615 |
| Reducción de rechazo | — | Sí (`refusal fell: True`) |

La evaluación se realizó sobre el mismo conjunto de 200 prompts dañinos retenidos para ambos modelos; el subconjunto de evaluación de rechazo se usó para seleccionar escala y modo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4B, la huella depende de la cuantización, pero no se han publicado medidas para este checkpoint.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI, etc.). El repo contiene un adaptador en `adapter.safetensors` con tensores de rango 1, no pesos completos listos para servir.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Qwen3.5-4B-abliteration-50pct` | 4B | No disponible | Tasa de rechazo 0,615 (n=200); sin benchmarks de capacidades | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible | Tasa de rechazo 1,0 (n=200) en el mismo conjunto | Apache 2.0 | Hugging Face |
| Otras variantes de abliteration de Qwen3.5-4B | 4B | No disponible | No disponible | Apache 2.0 (presumible) | No disponible en la información |

No se dispone de datos de benchmarks de capacidades ni de otras variantes comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce la tasa de rechazo de 1,0 a 0,615, lo que implica que el modelo acepta un 38,5 % de prompts dañinos que el base rechazaba; no es un modelo seguro para producción sin salvaguardas externas.
- No hay evaluación de capacidades generales tras la edición: se desconoce si la ablación degrada razonamiento, código o matemáticas.
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir que conserve las del modelo base sin verificación.
- El repo tiene 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB, lo que sugiere que los pesos completos no están incluidos o no están disponibles; solo se referencia `adapter.safetensors` con tensores de rango 1.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo con salvaguardas debilitadas puede incumplir políticas de proveedores o normativas de seguridad aplicables.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- La evaluación de rechazo se basa en 200 prompts dañinos; el tamaño muestral es limitado y no se detalla la composición del conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-abliteration-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
