# RJTPP/scot0500s-qwen3-4b-dedup

## Resumen

RJTPP/scot0500s-qwen3-4b-dedup es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-4B en su versión cuantizada a 4 bits de Unsloth (unsloth/Qwen3-4B-unsloth-bnb-4bit). Lo desarrolla el usuario RJTPP y se publica bajo la librería PEFT. El adaptador implementa lo que su autor denomina SA-CoT (self-declared effort tier, then reasoning at that tier), un esquema de razonamiento en el que el modelo declara primero un nivel de esfuerzo y después razona ajustándose a ese nivel declarado.

El adaptador se ha entrenado mediante QLoRA con rango 16 y una única época sobre el split sft del dataset RJTPP/adapt-v2-reclassify, que contiene 6.437 filas (una fila por problema, seleccionada aleatoriamente con semilla 0, tarea 008, deduplicada). Sigue la misma receta que el resto de adaptadores de la familia scot0500s del mismo autor. El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental de nicho, sin descargas ni likes, sin model card detallada, sin licencia declarada y sin benchmarks publicados. Resulta útil como ejemplo de adaptación ligera sobre Qwen3-4B para controlar el nivel de razonamiento, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-4B |
| Parametros totales | No disponible (el adaptador LoRA con rango 16 sobre un modelo de 4B implica un número reducido de parámetros entrenables; el dato exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (heredada del modelo base Qwen3-4B; no confirmada) |
| Tipos de cuantizacion | El adaptador se entrenó sobre base en 4 bits (bnb-4bit); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer denso de la familia Qwen3. El entrenamiento se realizó con QLoRA: el modelo base se cargó cuantizado a 4 bits (variante unsloth-bnb-4bit) y se entrenó un adaptador LoRA de rango 16 durante una sola época. El dataset de entrenamiento es el split sft de RJTPP/adapt-v2-reclassify, con 6.437 filas, una por problema, seleccionadas aleatoriamente con semilla 0 (tarea 008) y deduplicadas.

La innovación declarada es el esquema SA-CoT: el modelo aprende a declarar primero un nivel de esfuerzo (effort tier) y después a razonar ajustándose a ese nivel. No se documentan en la información disponible detalles sobre el volumen total de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en el estilo SA-CoT: declaración de un nivel de esfuerzo seguida de razonamiento ajustado a ese nivel.
- Razonamiento multi-paso orientado a resolución de problemas, dado que el dataset de entrenamiento contiene una fila por problema.
- Herencia de las capacidades del modelo base Qwen3-4B (generación, código, matemáticas), aunque no se verifica su preservación tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información del adaptador.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (visión, audio, thinking mode nativo): no disponibles para este adaptador.

## Casos de uso

- Investigación sobre control del esfuerzo de razonamiento: el adaptador permite experimentar con la declaración explícita de un nivel de esfuerzo antes de razonar, útil para estudiar cómo varía la calidad y la longitud de la cadena de razonamiento según el tier declarado.
- Prototipado de asistentes de resolución de problemas: al haberse entrenado sobre un dataset de una fila por problema, puede emplearse para generar soluciones paso a paso en entornos de prueba controlados.
- Comparación de recetas de ajuste: sirve como punto de referencia dentro de la familia scot0500s para comparar el efecto de la deduplicación y del esquema SA-CoT frente a otros adaptadores del mismo autor.
- Experimentos académicos de QLoRA: su reducido tamaño (0,1 GB) y su receta reproducible (rango 16, una época, semilla 0) lo hacen adecuado para replicar y auditar el proceso de entrenamiento.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuar entrenándose sobre Qwen3-4B en flujos de investigación con recursos limitados.
- Evaluación de sesgos y alucinación en razonamiento: útil para medir cómo un esquema de esfuerzo declarado afecta a la fiabilidad de las respuestas en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3-4B y de la cuantización empleada.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base de 4B es en principio desplegable en GPU de consumo, pero no se confirma para este adaptador.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), potencialmente integrable con frameworks que soporten LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-dedup | Adaptador LoRA sobre Qwen3-4B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4B | No disponible en esta ficha | Benchmarks públicos de Qwen3 | Según licencia de Qwen3 | Hugging Face |
| Otros adaptadores scot0500s del mismo autor | LoRA sobre Qwen3-4B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparables para este adaptador; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda sin definir y requiere contactar con el autor.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no debe asumirse un rendimiento superior al modelo base.
- Entrenado con una sola época y 6.437 filas: riesgo de sobreajuste al estilo del dataset y de degradación de capacidades generales del modelo base.
- Riesgo de alucinación inherente al modelo base y potencialmente amplificado por el esquema de razonamiento declarado.
- Sin descargas ni validación comunitaria: no hay señales de uso en producción ni informes de terceros.
- El repositorio contiene solo el adaptador; es necesario cargar el modelo base unsloth/Qwen3-4B-unsloth-bnb-4bit para su uso.
- No se documentan sesgos conocidos, pero tampoco se han auditado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-dedup
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
