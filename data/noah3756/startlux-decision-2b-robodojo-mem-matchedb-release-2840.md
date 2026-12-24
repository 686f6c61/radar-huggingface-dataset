# noah3756/StartLux-Decision-2B-RoboDojo-Mem-MatchedB-Release-2840

## Resumen

StartLux-Decision-2B es un modelo de decisión de 2B parámetros orientado a robótica y planificación encarnada (embodied planning), publicado por el usuario `noah3756` bajo el identificador `noah3756/StartLux-Decision-2B-RoboDojo-Mem-MatchedB-Release-2840`. La model card lo describe como una fusión ("merged") de un evaluador de finalización ("completion evaluator") y un adaptador, en su versión de despliegue para seis tareas, etiquetada como Release-2840.

El artefacto se archivó el 24 de diciembre de 2026 desde el espacio de trabajo propietario `embodied-planner-harness`. Según el autor, el repositorio solo conserva los artefactos del modelo: para ejecutar el sistema completo hacen falta además el código del planificador, los modelos de percepción y las dependencias del simulador. Esto implica que el modelo no es autónomo en producción sin el stack que lo acompaña.

Su relevancia es acotada pero específica: se encuadra en la línea de trabajo de "planner harnesses" donde un modelo pequeño de decisión se emplea como módulo de evaluación o selección de acciones dentro de un bucle de planificación robótica, en lugar de como política generalista. La nomenclatura (`RoboDojo`, `Mem-MatchedB`, `six-task deployment`) sugiere una variante condicionada a memoria y emparejada en tamaño ("matched B") para un banco de pruebas concreto, si bien la información pública no detalla el esquema experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (etiqueta `qwen3_5`); el detalle interno no está documentado en la model card |
| Parametros totales | 2B según el identificador del repositorio (no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos en `safetensors` compatibles con cuantización posterior (GGUF/AWQ/GPTQ) mediante herramientas estándar |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que se conservan los ficheros originales de licencia "donde estén disponibles") |
| Formato de pesos | `safetensors` (tamaño del repo: 4,7 GB) |
| Pipeline | robotics |
| Etiquetas | robotics, embodied-planner-harness, region:us |

## Arquitectura y entrenamiento

El modelo hereda la etiqueta `qwen3_5`, lo que indica que la base pertenece a la familia Qwen3.5 de Alibaba, aunque el repositorio no documenta si se trata de una destilación, un merge de adaptadores o un fine-tuning completo. La model card lo describe explícitamente como "merged StartLux completion evaluator and adapter": es decir, un punto de control resultante de fusionar un adaptador entrenado con un evaluador de finalización ("completion evaluator") dentro de la familia StartLux, orientado a decidir cuándo una tarea de planificación se ha completado o qué acción seleccionar a continuación.

No se dispone de cifras de entrenamiento (tokens vistos, composición del dataset, número de épocas), ni de información sobre técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica destacable más allá de la naturaleza de merge y del sufijo `Mem-MatchedB`, que los nombres sugieren relacionado con memoria y emparejamiento de tamaño, pero sin descripción formal. El sufijo `Release-2840` parece un identificador de versión de despliegue para seis tareas.

## Capacidades

- Decisión de acciones y evaluación de completitud de tareas dentro de un bucle de planificación encarnada.
- Uso previsto como componente de un "planner harness": evaluation/completion checking y selección de acciones.
- Capacidades de generación de texto propias de la base Qwen3.5, supeditadas a que el merge no haya degradado el modelo.
- Soporte de tool calling o function calling: no documentado; probable por herencia de la familia Qwen3.5, no confirmado para este checkpoint.
- Razonamiento multi-paso / agentes: indirecto, en tanto que el modelo actúa dentro de un planificador externo, no de forma autónoma.
- Capacidades multilingües: no disponibles.
- Capacidades especiales en el checkpoint (visión, audio, thinking mode): no disponibles.

## Casos de uso

- **Evaluación de completitud en tareas robóticas**: dado el estado actual y el objetivo, el modelo decide si una tarea se ha completado, lo que permite cerrar bucles de control en un planificador. El identificador "completion evaluator" indica que este es su rol principal.
- **Selección de acciones en planificadores externos**: embebido en un harness (por ejemplo, el `embodied-planner-harness` del autor), el modelo puntúa o selecciona acciones candidatas generadas por el planificador de alto nivel, reduciendo la carga combinatoria del bucle.
- **Benchmark interno en RoboDojo**: el nombre `RoboDojo` sugiere un banco de pruebas para tareas de manipulación o navegación sim, con seis tareas de despliegue; el modelo serviría para pilotar agentes en ese entorno y comparar configuraciones.
- **Validación de trayectorias en simulación**: usado como filtro de calidad de trayectorias generadas por otros modelos, descartando planes que el evaluador de completitud considera inviables antes de ejecutarlos en el simulador.
- **Estudio de adaptadores de tamaño emparejado**: el sufijo `MatchedB` permite usar el checkpoint como referencia en experimentos de comparación de variantes de igual tamaño paramétrico.
- **Investigación en planificación simbólica + neuronal**: como bloque de decisión acotado en entornos donde no se requiere un modelo generalista y sí uno pequeño, inspeccionable y con pesos en `safetensors`.
- **Integración en pipelines de CI con dependencias externas**: solo si se dispone del código del planificador, los modelos de percepción y las dependencias del simulador, ya que el repositorio únicamente contiene los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio tiene 0 descargas y 0 likes el 24 de diciembre de 2026, y no incluye métricas de evaluación ni comparaciones en la model card.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de 2B parámetros, inferior a 2 GB en cuantización de 4 bits (Q4_K_M, ~1,2 GB) y aproximadamente 4-5 GB en FP16/BF16, sin contar el KV cache, la longitud de contexto (no documentada) ni el resto del stack (modelos de percepción, simulador, planificador).
- **GPU recomendadas**: consumer (RTX 3060/4060 Ti/4070 en adelante) suficiente para el checkpoint aislado en cuantización; para el sistema completo con simulador y percepción se recomienda A10/RTX 4090 o superior, aunque no hay datos del stack que permitan afinar.
- **Cabe en consumer GPU**: sí, en cuantización, siempre que el modelo se use aislado.
- **Opciones de despliegue**: `safetensors` se carga con `transformers` (pendiente de confirmar que Qwen3.5 esté soportado en la versión instalada); también es convertible a GGUF con llama.cpp/Ollama y sirvable con vLLM o TGI, aunque sin documentación oficial del autor.
- **Latencia y throughput**: no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| StartLux-Decision-2B-RoboDojo (este) | 2B (según nombre, no verificado) | no disponible | no disponible | oriented a completion evaluator / planner harness; 6 tareas |
| Modelos pequeños de robótica como ERA-1B / TinyLLaVA-robotics | ~1B | variable | variable | similares en tamaño, distintos propósitos; no verificable sin datos públicos aquí |
| Qwen3.5 base (familia) | 0.6B–largos | hasta 128K en la familia | Apache-2.0 en la familia Qwen | el punto de partida presumible; este modelo no hereda licencia confirmada |

Comparativa cuantitativa de rendimiento no disponible: la model card no publica métricas ni comparaciones directas con el checkpoint base, de modo que no es posible una comparación rigurosa.

## Limitaciones y advertencias

- **Licencia no documentada**: el autor indica que se conservan los ficheros originales "donde estén disponibles", pero no los declara. Antes de un uso comercial es imprescindible verificar la licencia resultante del merge —típicamente más restrictiva que la de la base Qwen3.5— y consultar la licencia del adaptador y de la base en los repositorios de origen.
- **Dependencia de código externo**: el repositorio solo contiene artefactos; el sistema completo requiere código del planificador, modelos de percepción y dependencias del simulador. No es un checkpoint autónomo.
- **Model card mínima**: no aporta número de tokens de entrenamiento, dataset, evaluación, ni parámetros de inferencia. Sin verificación empírica del autor, la calidad real es desconocida.
- **Repositorio sin tracción**: 0 descargas y 0 likes el día de archivo; el artefacto es un volcado de archivo, no un release validado por la comunidad.
- **Riesgo de alucinación**: no evaluado; los modelos Qwen presentan alucinación habitual en tareas generativas, aunque aquí el uso previsto sea clasificación/evaluación de estados, más acotada.
- **Sesgos**: no evaluados; al ser un merge de adaptadores en una base grande, puede heredar sesgos de la base.
- **Contexto y lenguas no documentados**: no se puede garantizar viabilidad en tareas que requieran ventanas largas ni en idiomas distintos del inglés.
- **Reproducibilidad**: sin datos del esquema de merge (pesos, método, temperatura) no se puede reproducir el checkpoint.
- **Uso en producción**: no recomendado sin evaluación propia, sin claridad de licencia y sin la pila asociada (planificador + percepción + simulador) replicada y validada.

## Enlaces

- Hugging Face: https://huggingface.co/noah3756/StartLux-Decision-2B-RoboDojo-Mem-MatchedB-Release-2840
- Repositorio del usuario `noah3756` en Hugging Face: https://huggingface.co/noah3756 (no se ha localizado el código del `embodied-planner-harness` en la búsqueda)
- Referencia de la familia Qwen3.5: https://huggingface.co/Qwen (base presumible; no confirmada)
- No se han encontrado papers, blogs, repositorios de código ni demos asociados a este checkpoint en la información disponible.
