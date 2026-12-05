# WhyNotZJ/mib-circuits-reline

## Resumen

`WhyNotZJ/mib-circuits-reline` no es un modelo de lenguaje, sino un artefacto de investigación: un conjunto de circuitos a nivel de arista (edge-level circuits) para la pista de localización de circuitos del benchmark MIB (Mechanistic Interpretability Benchmark). El autor, WhyNotZJ, publica los resultados de un método propio de re-linealización iterativa aplicado a dos tareas de interpretabilidad mecanicista: IOI (Indirect Object Identification) y MCQA (Multiple-Choice Question Answering).

El método parte de las puntuaciones de atribución sobre el modelo completo, conserva las k aristas principales y vuelve a calcular repetidamente el gradiente del objetivo sobre el circuito actual, parcheando el resto de aristas con las activaciones contrafactuales. Los tamaños van de mayor a menor, cada uno inicializado en caliente desde el siguiente tamaño superior, y se generan nueve circuitos binarios por carpeta con fracciones de aristas de 0,1, 0,2, 0,5, 1, 2, 5, 10, 20 y 50 por ciento.

El repositorio contiene dos variantes separadas: `cpr/`, que maximiza el logit difference medio del circuito (métrica CPR), y `faithful/`, que ajusta el logit difference por ejemplo al del modelo completo (métrica CMD). Los circuitos se localizaron sobre el split de entrenamiento, se seleccionaron por validación y se evaluaron una única vez sobre el split público de test. El artefacto es relevante para investigadores que trabajen en interpretabilidad mecanicista y en la evaluación de circuitos sobre GPT-2 small y Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefacto de circuitos (grafos binarios dirigidos), no un modelo neuronal |
| Parametros totales | No disponible (los modelos subyacentes son GPT-2 small y Qwen2.5-0.5B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch); cada fichero es un dict con `cfg`, `src_nodes`, `dst_nodes`, `edges_in_graph` y `nodes_in_graph` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo, sino que extrae circuitos de dos modelos preentrenados: GPT-2 small (tarea IOI, 32.491 aristas) y Qwen2.5-0.5B (tareas IOI y MCQA, 179.749 aristas). El procedimiento de búsqueda es una re-linealización iterativa: se calculan las puntuaciones de atribución sobre el modelo completo, se retienen las k aristas superiores y se recalcula el gradiente del objetivo sobre el circuito actual parcheando el resto de aristas con activaciones contrafactuales. Las puntuaciones se acumulan y se vuelve a seleccionar el top-k, con tamaños decrecientes y warm-start desde el circuito inmediatamente mayor.

Se generan dos objetivos distintos. La variante `cpr/` maximiza el logit difference medio del circuito y puede superar la fidelidad del modelo completo en tamaños pequeños (CPR mayor que 1). La variante `faithful/` iguala el logit difference por ejemplo al del modelo completo para minimizar CMD. Los circuitos se obtuvieron sobre el split de entrenamiento, el de validación eligió entre los circuitos con como máximo ese número de aristas y el split público de test se usó una sola vez. El export incluye una huella de código (md5) con los hashes de engine, search, selection y export.

## Capacidades

- Localización de circuitos a nivel de arista en GPT-2 small y Qwen2.5-0.5B.
- Soporte de dos objetivos de optimización: maximización de CPR y minimización de CMD.
- Generación de circuitos binarios en nueve tamaños (0,1 % a 50 % de aristas) por tarea y modelo.
- Formato de grafo compatible con el layout del `Graph` de EAP-IG (`edges_in_graph` como matriz booleana fuentes x destinos).
- Selección de nodos derivada de las aristas: un nodo pertenece al circuito cuando toca una arista del circuito; el nodo de entrada siempre está incluido.
- Evaluación con intervalos de confianza al 95 % mediante 2000 remuestreos bootstrap sobre los ejemplos de test.
- No incluye puntuaciones de atribución en los ficheros exportados.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo generativo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los circuitos para analizar qué componentes de GPT-2 small implementan la tarea IOI y comparar la estructura con la literatura existente.
- Evaluación de métodos de atribución: emplear los circuitos `cpr/` y `faithful/` como referencia para medir CPR y CMD de nuevos algoritmos de búsqueda de circuitos sobre las mismas tareas.
- Reproducción de experimentos del benchmark MIB: los ficheros `.pt` permiten recalcular métricas sobre el split público de test con los mismos grafos binarios.
- Análisis de fidelidad frente a tamaño: estudiar cómo evoluciona el logit difference al reducir el número de aristas de 50 % a 0,1 % en Qwen2.5-0.5B.
- Comparación entre modelos de distinto tamaño: contrastar los circuitos de GPT-2 small (32.491 aristas) con los de Qwen2.5-0.5B (179.749 aristas) en la misma tarea IOI.
- Estudio de robustez de circuitos: analizar la variante `faithful/` en MCQA, donde CMD es 0,005 con intervalo [0,000, 0,018], para evaluar la estabilidad de la coincidencia por ejemplo.
- Docencia y divulgación: ilustrar con grafos binarios reales cómo se representa un circuito y cómo se seleccionan nodos a partir de aristas.

## Benchmarks y rendimiento

Resultados del split público de test reportados por el autor (intervalos al 95 % con 2000 remuestreos bootstrap):

| Modelo, tarea | Carpeta | CPR | CMD |
|---|---|---|---|
| GPT-2 small, IOI (32.491 aristas, 1000 ejemplos) | `cpr/ioi_gpt2` | 8,756 [8,58; 8,93] | 7,758 [7,582; 7,927] |
| GPT-2 small, IOI (32.491 aristas, 1000 ejemplos) | `faithful/ioi_gpt2` | 0,964 [0,96; 0,97] | 0,035 [0,026; 0,043] |
| Qwen2.5-0.5B, IOI (179.749 aristas, 1000 ejemplos) | `cpr/ioi_qwen2.5` | 4,410 [4,35; 4,47] | 3,411 [3,348; 3,473] |
| Qwen2.5-0.5B, IOI (179.749 aristas, 1000 ejemplos) | `faithful/ioi_qwen2.5` | 0,999 [0,99; 1,01] | 0,000 [0,000; 0,008] |
| Qwen2.5-0.5B, MCQA (179.749 aristas, 50 ejemplos) | `cpr/mcqa_qwen2.5` | 7,515 [7,23; 7,84] | 6,516 [6,233; 6,839] |
| Qwen2.5-0.5B, MCQA (179.749 aristas, 50 ejemplos) | `faithful/mcqa_qwen2.5` | 1,004 [0,99; 1,02] | 0,005 [0,000; 0,018] |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No se requiere GPU para consumir los ficheros `.pt`: los grafos binarios son ligeros y el repositorio ocupa 0,0 GB.
- Para recalcular métricas sobre los circuitos es necesario ejecutar GPT-2 small (aproximadamente 124 millones de parámetros) o Qwen2.5-0.5B (aproximadamente 500 millones de parámetros) en inferencia; ambos caben en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Qwen2.5-0.5B en precisión completa; GPT-2 small funciona en CPU o en GPU con 4 GB o más.
- Opciones de despliegue: PyTorch para cargar los `.pt` y el código de EAP-IG para interpretar el layout del grafo; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo en el repositorio.
- Latencia y throughput: no disponibles; dependen del modelo subyacente y del pipeline de evaluación, no del artefacto.

## Comparativa con modelos similares

| Artefacto | Modelos subyacentes | Tareas | Tamaños de circuito | Métricas reportadas | Licencia |
|---|---|---|---|---|---|
| `WhyNotZJ/mib-circuits-reline` | GPT-2 small, Qwen2.5-0.5B | IOI, MCQA | 9 fracciones (0,1 % a 50 %) | CPR y CMD con IC 95 % | No disponible |
| Circuitos EAP-IG de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros envíos del benchmark MIB | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros artefactos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no se puede usar para generación de texto, razonamiento, código ni ninguna tarea generativa.
- Solo cubre dos modelos (GPT-2 small y Qwen2.5-0.5B) y dos tareas (IOI y MCQA); no hay circuitos para otras arquitecturas ni tareas.
- La evaluación de MCQA se hizo sobre solo 50 ejemplos de test, lo que produce intervalos de confianza amplios y menor potencia estadística.
- Los ficheros no incluyen puntuaciones de atribución, solo la estructura binaria del grafo; no permiten análisis de magnitud de las atribuciones.
- Los circuitos se localizaron sobre el split de entrenamiento y se seleccionaron por validación; el test público se usó una sola vez, pero no se documenta el tamaño ni la composición de los splits de entrenamiento y validación.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el artefacto no genera texto.
- La variante `cpr/` puede superar la fidelidad del modelo completo en tamaños pequeños (CPR mayor que 1), lo que debe interpretarse con cautela al comparar con otros métodos.
- El método depende de la implementación concreta de EAP-IG para el layout del grafo; cambios en esa librería pueden romper la compatibilidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/WhyNotZJ/mib-circuits-reline
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
