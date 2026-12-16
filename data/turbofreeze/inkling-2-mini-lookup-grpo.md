# TurboFreeze/inkling-2-mini-lookup-grpo

## Resumen

Inkling 2 Mini Lookup GRPO es un adaptador LoRA (PEFT) entrenado por TurboFreeze sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador resuelve una tarea muy concreta: recuperación multi-salto (multi-hop lookup) sobre grafos sintéticos, es decir, seguir cadenas de 4 a 10 saltos en tablas de correspondencias para identificar el nodo final entre cinco opciones etiquetadas.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) offline con recompensa exact-match de Halo, partiendo de un adaptador SFT previo y sobre 202 grupos de rollouts con recompensa mixta. Se trata del checkpoint seleccionado para la competición White Circle Halo (ft-inkling), por lo que su relevancia es acotada a este tipo de benchmark y no a un uso generalista.

El adaptador se publica bajo licencia Apache 2.0 y requiere cargarse sobre el modelo base en una revisión concreta. No se dispone de datos sobre arquitectura del modelo base, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (tamaño del repo del adaptador: 0.0 GB) |
| Parametros activos | No aplica (no es MoE, o no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador PEFT; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) |
| Dataset de entrenamiento | `TurboFreeze/inkling-multihop-lookup` |
| Libreria | peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango, no un modelo completo. Se entrena con GRPO offline usando recompensa exact-match de Halo sobre 202 grupos de rollouts con recompensa mixta, correspondientes a tareas de lookup de 4 a 6 saltos. El punto de partida es un adaptador SFT previo (`TurboFreeze/inkling-2-mini-lookup-sft`), y el checkpoint publicado corresponde al paso 202 del entrenamiento.

La evaluación se realiza puntuando el siguiente token tras un prefijo `Answer:` con el esfuerzo de razonamiento configurado a cero. El adaptador debe cargarse sobre el modelo base en la revisión indicada, usando el procesador del modelo base. No se ha publicado información sobre el número de tokens de entrenamiento, composición del dataset más allá de los grafos sintéticos, ni innovaciones técnicas del modelo base.

## Capacidades

- Recuperación multi-salto sobre grafos sintéticos y tablas de correspondencias (4 a 10 saltos en evaluación).
- Selección de respuesta entre cinco opciones etiquetadas en el formato de evaluación del benchmark.
- Inferencia con esfuerzo de razonamiento a cero (modo directo, sin cadena de pensamiento extensa).
- Capacidades de generación general, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (el adaptador está especializado en la tarea de lookup).

## Casos de uso

- Evaluación de razonamiento multi-salto en grafos: el adaptador sirve como referencia reproducible para medir la mejora de un modelo base en tareas de seguimiento de cadenas de correspondencias de 4 a 10 saltos.
- Investigación en RL con GRPO: permite reproducir el pipeline de entrenamiento (SFT warm start + GRPO offline con recompensa exact-match) sobre un modelo base concreto.
- Benchmarking de adaptadores LoRA: útil para comparar el efecto de GRPO frente a SFT puro en una tarea de precisión exacta (77,67% frente a 67,25% en el conjunto de evaluación).
- Reproducción de la competición White Circle Halo: el checkpoint seleccionado permite verificar los resultados publicados en el espacio de la competición.
- Análisis de robustez ante permutaciones: la evaluación con tablas barajadas (shuffled-table) permite estudiar la sensibilidad del modelo al orden de las entradas.
- Prototipado de pipelines de evaluación con prefijos forzados (`Answer:`) y control de esfuerzo de razonamiento, como plantilla para otros benchmarks de respuesta corta.
- Base para fine-tuning posterior en tareas de lookup sobre dominios propios, partiendo del adaptador SFT o del checkpoint GRPO.

## Benchmarks y rendimiento

Evaluación sobre tres semillas de fixtures held-out con 7 a 10 saltos, tablas barajadas y cinco opciones etiquetadas:

| Modelo | Precision (shuffled-table, 7-10 hops) |
|---|---|
| Adaptador GRPO (este checkpoint) | 77,67% |
| Adaptador SFT (warm start) | 67,25% |
| Modelo base `Inkling-2-Mini` | 51,33% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se indican).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base con su procesador; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en lookup (7-10 hops) | Licencia |
|---|---|---|---|---|---|
| Inkling 2 Mini Lookup GRPO | Adaptador LoRA (GRPO) | No disponible | No disponible | 77,67% | Apache 2.0 |
| Inkling 2 Mini Lookup SFT | Adaptador LoRA (SFT) | No disponible | No disponible | 67,25% | No disponible en la informacion |
| Inkling-2-Mini (base) | Modelo base | No disponible | No disponible | 51,33% | No disponible en la informacion |

No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El adaptador está especializado en una tarea sintética de lookup multi-salto; su rendimiento fuera de ese dominio no está caracterizado.
- Los resultados (77,67%) provienen de una evaluación concreta: grafos sintéticos, tablas barajadas, cinco opciones etiquetadas, prefijo `Answer:` y esfuerzo de razonamiento a cero. No son extrapolables a otros formatos.
- Requiere cargarse sobre una revisión específica del modelo base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); otras revisiones pueden degradar el comportamiento.
- Riesgo de alucinación en cadenas largas: la precisión cae fuera del rango de saltos evaluado (4-6 en entrenamiento, 7-10 en evaluación) y no hay datos más allá de 10 saltos.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Licencia Apache 2.0 para el adaptador; las condiciones de uso del modelo base deben verificarse por separado.
- El tamaño del repositorio aparece como 0.0 GB, lo que sugiere pesos de adaptador de muy pequeño tamaño o un empaquetado incompleto; conviene verificar los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-grpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador SFT (warm start): https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-sft/tree/194eb6b14cd946b3327c09f8dc9d5f841cce406e
- Dataset: https://huggingface.co/datasets/TurboFreeze/inkling-multihop-lookup
- Write-up de la competición: https://huggingface.co/spaces/TurboFreeze/inkling-lookup-space
