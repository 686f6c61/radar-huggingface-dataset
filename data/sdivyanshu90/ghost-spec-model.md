# sdivyanshu90/ghost-spec-model

## Resumen

GhostSpec es un adaptador LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `sdivyanshu90`. Su tarea es clasificar y ordenar tres veredictos posibles para una especificación booleana: satisfacible con asignación única, ambigua (múltiples asignaciones) o contradictoria (sin asignación satisfactoria). El modelo no genera la solución por sí mismo: aprende a ordenar veredictos y un solver exacto externo valida las dos primeras predicciones, devolviendo una asignación, una variable libre o UNSAT.

El sistema combina dos componentes: una red neuronal sobre el grafo de restricciones, congelada, que propaga mensajes entre variables con signo durante 23 pasos recurrentes, y un adaptador LoRA de Inkling 2 Mini que lee las cláusulas como texto. Las puntuaciones de ambos se suman para producir el ranking de veredictos. El adaptador se entrenó sobre el dataset `sdivyanshu90/ghost-spec-data` con supervisión a nivel de variable.

Es relevante como ejemplo de integración neuro-simbólica en un caso acotado: el modelo se usa únicamente como heurístico de ordenación y la corrección la garantiza el solver exacto. El repositorio ocupa 0,1 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre arquitectura interna, número de parámetros ni longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, combinado con una red neuronal de propagación de mensajes sobre grafo de restricciones (componente congelado) |
| Parametros totales | No disponible (depende del modelo base Inkling 2 Mini, no se especifica en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el README menciona "dequantized Inkling 2 Mini backbone", sin detallar formatos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

GhostSpec suma las logits de veredicto de dos componentes. Por un lado, una red neuronal congelada que pasa mensajes entre variables con signo en el grafo de restricciones; por otro, un adaptador LoRA de Inkling 2 Mini que lee las cláusulas como texto. El modelo base se fija a la revisión `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`. Para cada variable, el componente candidato predice si su valor está fijado a cero, fijado a uno o es libre en todas las asignaciones satisfactorias, sobre 16 ventanas solapadas de ocho pasos cada una; calcula el log odds de que la variable sea libre frente a fijada en cada ventana, toma el mínimo entre ventanas por variable y el máximo entre variables de la entrada (ignorando el padding). El sistema candidato redistribuye la masa de probabilidad factible original de la red entre los veredictos único y ambiguo, conservando la logit de contradicción del grafo, y después suma sus propias logits de Inkling.

El entrenamiento usa grupos de tres circuitos que difieren en una sola cláusula; cada predicción se hace sobre un único circuito, excluyendo identificadores de grupo, respuestas del solver y otros miembros del grupo. Ambas redes ejecutan 23 pasos recurrentes con los pesos aprendidos en el piloto de CPU, sin ajuste posterior. El adaptador candidato usa objetivos a nivel de variable solo durante el entrenamiento; la red de comparación con solo cross-entropy también ejecuta 23 pasos, pero su cabeza de veredicto agrupa características únicamente de los primeros ocho pasos. El experimento se diseñó tras un fallo de validación previo y los circuitos de held-out usan una gramática restringida con 6 a 10 variables.

## Capacidades

- Ordenación de veredictos para especificaciones booleanas: único, ambiguo o contradictorio.
- Predicción a nivel de variable sobre si su valor está fijado a 0, fijado a 1 o es libre en el conjunto de asignaciones satisfactorias.
- Trabajo conjunto con un solver exacto que valida las dos primeras predicciones del ranking y emite certificados (asignación, variable libre o UNSAT).
- Abstention explícita: si ninguno de los dos primeros veredictos es válido, el sistema devuelve `None` con puntuación cero.
- Lectura de cláusulas como texto (por ejemplo `A=1`, `A=B`, `A!=B`, `A|B`) sobre variables consecutivas desde `A` hasta como máximo `L`.
- Capacidad de comparar pares de especificaciones que difieren en una sola cláusula.
- No dispone de soporte documentado de tool calling, agentes, visión, audio, razonamiento multi-paso general ni capacidades multilingües más allá del inglés.

## Casos de uso

- Verificación de contratos formales de configuración: el sistema puede ordenar los veredictos de un contrato booleano de hasta 12 variables y el solver exacto devuelve la asignación o la variable libre que falta, integrándose en un pipeline de validación previo al despliegue.
- Depuración de especificaciones contradictorias: cuando el solver devuelve UNSAT, el ranking del modelo indica si la especificación es claramente contradictoria o ambigua, ayudando a discriminar entre un error de diseño y una restricción insuficiente.
- Análisis de sensibilidad por cláusula: gracias al entrenamiento con grupos de circuitos que difieren en una cláusula, el modelo puede usarse para comparar pares de especificaciones casi idénticas y detectar qué cláusula provoca el cambio de veredicto.
- Enseñanza e investigación en métodos neuro-simbólicos: el repositorio incluye contratos (`implementation-contract.json`, `readout-contract.json`) y resultados de piloto (`pilot/report.json`, `pilot/replay.json`, `pilot/shift.json`, `pilot/readout.json`) que permiten reproducir el experimento y estudiar el efecto de la anchura y topología del grafo.
- Generación de certificados guiados en entornos restrictivos: en circuitos pequeños de 6 a 10 variables el sistema produce rankings utilizables como heurístico en un entorno donde no se quiere ejecutar un solver completo sobre todas las ramas del espacio de búsqueda.
- Banco de pruebas de adaptadores LoRA: el tamaño reducido del repositorio (0,1 GB) y la fijación de la revisión del modelo base facilitan su uso como caso de estudio reproducible de adaptadores PEFT sobre modelos pequeños.

## Benchmarks y rendimiento

| Split | Método | Raw verdict | Raw pairs | Joint | Tripletas válidas completas | Raw false UNSAT |
|---|---|---:|---:|---:|---:|---:|
| Validation | GhostSpec (adaptador candidato + grafo de ventana) | 100.0 | No disponible | No disponible | No disponible | No disponible |

Nota: la tabla de la model card aparece truncada en el dato disponible; el único valor legible es 100.0 en la columna "Raw verdict" para el split de validación con el adaptador candidato y el grafo de ventana. El README indica además que el solver exacto por sí solo alcanza el 100 % en todos los splits. El resto de métricas (Raw pairs, Joint, Complete valid triples, Raw false UNSAT) no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el README exige una GPU CUDA con memoria suficiente para el backbone Inkling 2 Mini desquantizado.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: no se indican runners estándar (vLLM, llama.cpp, Ollama, TGI); el flujo documentado consiste en descargar el repositorio con `hf download`, instalar `requirements.txt` y ejecutar el ejemplo de Python con `peft`, el módulo `inkling` (carga del modelo base) y los módulos `readout`, `evaluate` y `solver` incluidos en el repositorio.
- Latencia y throughput estimados: no disponibles.
- Nota de ejecución: la carga del adaptador se hace con `PeftModel.from_pretrained(base, "model", local_files_only=True)` y los componentes del grafo se cargan con `load_component` a partir de los nombres registrados en `implementation-contract.json`.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. GhostSpec no es un modelo de propósito general sino un adaptador LoRA para una tarea específica de clasificación de veredictos booleanos, por lo que la comparación con modelos generales del mismo tamaño no sería homogénea. El propio README incluye una red de comparación interna (cross-entropy solo, 23 pasos, cabeza de veredicto con pooling de los primeros ocho pasos) y diagnósticos cross-swap que emparejan cada adaptador con la red de grafo del otro sistema, pero no se ofrecen resultados numéricos de esas comparaciones en el fragmento disponible.

## Limitaciones y advertencias

- Los resultados se limitan a circuitos pequeños con una gramática restringida y entre 6 y 10 variables; el README advierte explícitamente de que no establecen capacidad de razonamiento en lenguaje natural ni rendimiento en problemas SAT grandes.
- Para los circuitos de este tamaño, una búsqueda exhaustiva por sí sola es suficiente, por lo que el valor práctico del adaptador frente a métodos exactos es limitado.
- El experimento se diseñó tras un fallo de validación previo y los resultados de validación influyeron en las reparaciones propuestas, lo que introduce un riesgo de sobreajuste al conjunto de validación.
- Los resultados miden el efecto combinado del objetivo de entrenamiento y la lectura del grafo; no permiten aislar cuánto mejora aporta el LoRA por sí solo.
- Antes de puntuar los splits de held-out, el sistema completo debe pasar validación con criterios estrictos: como máximo 25 falsos contradictorios sobre 240 especificaciones satisfacibles de validación y ninguna falsa contradicción del solver, con todos los certificados devueltos válidos y reproducción exacta de logits y métricas tras una carga nueva de los adaptadores.
- El modelo solo admite inglés y un rango restringido de nombres de variable (`A` hasta `L`, consecutivos).
- La licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- El repositorio no tiene descargas ni likes y no se han publicado benchmarks completos; se trata de un artefacto experimental.
- Los logits a nivel de fila permanecen privados, lo que limita la verificación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/ghost-spec-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/ghost-spec-data
- Revisión fijada del modelo base: `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
