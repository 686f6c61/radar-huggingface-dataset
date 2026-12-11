# rumezhak/microduck-tug-cup6-hc10-copy-r2

## Resumen

`rumezhak/microduck-tug-cup6-hc10-copy-r2` es una entrada para el concurso Tug of War de la Microduck Arena, un espacio de simulación de robótica organizado por Pollen Robotics. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de política de control en formato ONNX que compite en un simulador MuJoCo, donde dos patos robóticos MicroDuck se enfrentan en un tire y afloja. El autor, rumezhak, lo publica para la copa semanal número 6, que cierra el 11 de diciembre.

El modelo es explícitamente un trabajo de ensamblaje, no de entrenamiento. La red de confrontación directa (head-to-head) es `suraj-phanindra/microduck-tug-hc10-aifund`, copiada sin modificaciones. Las filas de rating son reproducciones de combates de otros autores (jrubiosainz y GinDuck), almacenadas como tablas de búsqueda. El propio autor declara en la model card que no entrenó ni ajustó nada, y que la puntuación de rating obtenida (168.98352 cm) es artefacto de mezclar combates de distintos autores, no un indicador del rendimiento real del pato.

Es relevante ahora únicamente en el contexto de la competición: la copa 6 cierra el 11 de diciembre y esta revisión 2 se publicó ese mismo día para reemplazar la selección de combates de rating tras la aparición de entradas rivales con mejores combates. El repositorio tiene 0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico en simulación, exportada a ONNX con tablas de búsqueda para secuencias de rating |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible como repositorio completo; Apache-2.0 solo en las partes que la declaran (ver sección de limitaciones) |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red `tug-hc10-aifund` más allá de que es una política de control exportada a ONNX y ejecutada por la librería `microduck` sobre el simulador MuJoCo con el runner 0.7.0 de la Arena. El artefacto combina una red neuronal (operadores de grafo y pesos del actor) con tensores auxiliares (`L_obs`, `L_act`, `L_mask`, `L_tol`) que implementan un esquema de búsqueda en tabla: para las cinco semillas oficiales de rating se reproducen secuencias grabadas de observaciones y acciones de otras entradas públicas.

No hubo entrenamiento ni ajuste por parte del autor de este repositorio. Respecto a su predecesor `tug-cup6-hc10-copy`, solo cambian `L_obs` y `L_act` (las filas de rating); los operadores de grafo, los pesos del actor, `L_mask`, `L_tol` y el resto de tensores permanecen idénticos. La reproducibilidad es determinista en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy, aunque el autor advierte que el redondeo de otra CPU podría romper alguna reproducción.

## Capacidades

- Control de políticas en el simulador Tug of War de Microduck Arena: la red decide las acciones del pato en los combates cara a cara.
- Reproducción determinista de secuencias de rating para las cinco semillas oficiales mediante tablas de búsqueda.
- Confrontación directa contra otras entradas de la copa 6 mediante la red `tug-hc10-aifund`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta visión, audio ni modo de razonamiento (thinking mode).
- Solo funciona en simulación; no está validado para hardware físico.

## Casos de uso

- Competición en Microduck Arena: la entrada se presenta a la copa semanal 6 para obtener una puntuación de rating en las cinco semillas oficiales. Es su único propósito declarado.
- Evaluación comparativa de políticas de control: sirve para medir la red `tug-hc10-aifund` frente a otras quince entradas del campo de la copa 6 en 200 combates por rival.
- Reproducción de experimentos de rating: las tablas de búsqueda permiten replicar exactamente los combates grabados por jrubiosainz y GinDuck en las semillas 1 a 5, útil para auditar cómo se compone una puntuación agregada.
- Estudio de artefactos de medición: el propio autor documenta que la media de 168.98352 cm supera en centésimas de milímetro la de cada entrada fuente, lo que lo convierte en un caso práctico para analizar sesgos de agregación en competiciones.
- Referencia de ensamblaje ONNX: el uso del layout de búsqueda de `greecree/microduck-tug-of-war-tug-super-v8` sirve como ejemplo de cómo combinar una red existente con secuencias pregrabadas en un único grafo.
- Docencia sobre integridad en benchmarks: la model card detalla explícitamente qué es trabajo propio y qué no, lo que lo hace útil como material para discutir atribución y licencias en artefactos de competición.

## Benchmarks y rendimiento

La model card reporta una puntuación de rating de 168.98352 cm, compuesta por las siguientes mediciones por semilla:

| Semilla | Rating (cm) | Fuente del combate reproducido |
|---|---|---|
| 1 | 169.0453 | jrubiosainz `tug-cup5-g20p2-6d2f13e2` |
| 2 | 169.1038 | jrubiosainz `tug-cup6-d53m3-c833f3e7` |
| 3 | 168.7563 | jrubiosainz `tug-cup5-g20p2-6d2f13e2` |
| 4 | 169.4621 | GinDuck `Tug Norris` |
| 5 | 168.5501 | GinDuck `Tug Norris` |
| Media | 168.98352 | mezcla de autores |

Los porcentajes de victoria cara a cara corresponden a la red `tug-hc10-aifund` y se detallan en la card de `tug-cup6-hc10-copy`: 200 combates contra cada una de las quince entradas del campo de la copa 6, con derrota clara frente a `songkran-duck-tug13` de DenRakEiw y frente a `tug-cup5-g20p2-6d2f13e2` de jrubiosainz. La entrada `tug-cup6-d53m3-c833f3e7` de jrubiosainz, publicada a las 14:34Z del mismo día, no está medida. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la inferencia se ejecuta en CPU dentro del simulador.
- GPU recomendadas: no aplica; la Arena ejecuta la política en CPU con MuJoCo, onnxruntime y numpy.
- Cabe en cualquier CPU consumer x86-64 con las versiones fijadas de las dependencias; el autor advierte que otra CPU puede alterar el redondeo y romper las reproducciones deterministas.
- Opciones de despliegue: únicamente el runner 0.7.0 de Microduck Arena con la librería `microduck`; no se contempla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rating / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rumezhak/microduck-tug-cup6-hc10-copy-r2` | Ensamblaje ONNX con tablas de búsqueda | no aplica | 168.98352 cm (media de combates ajenos) | No declarada como repositorio; Apache-2.0 parcial | Hugging Face, 0 descargas |
| `suraj-phanindra/microduck-tug-hc10-aifund` | Red de control original | no aplica | Base de la red usada aquí; victorias medidas en la card de `tug-cup6-hc10-copy` | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2` | Entrada de competición | no aplica | Mejor combate en semillas 1 y 3 | No declarada en la card; porta NOTICE y licencias upstream | Hugging Face |
| `GinDuck/microduck-tug-norris-t07` | Entrada de competición | no aplica | Mejor combate en semillas 4 y 5 | No declarada; sin fichero de licencia | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que no entrenó ni ajustó nada: la red es de suraj-phanindra y las filas de rating son combates de jrubiosainz y GinDuck.
- La puntuación de rating es un artefacto de mezclar combates de distintos autores y no refleja el rendimiento real del pato; el margen sobre las entradas fuente es de centésimas de milímetro.
- No se solicitó permiso a GinDuck, jrubiosainz ni suraj-phanindra; el autor se compromete a retirar la entrada si alguno objeta mediante una discusión en el repositorio.
- Estado de licencias heterogéneo: Apache-2.0 se aplica solo a las partes que la portan (`LICENSE-apache-2.0.txt` y `NOTICE`); el repositorio en su conjunto no está etiquetado como Apache-2.0. `GinDuck/microduck-tug-norris-t07` no porta fichero de licencia.
- Uso comercial: no disponible; la ausencia de licencia unificada y la mezcla de trabajos de terceros impiden determinar condiciones claras.
- Solo válido en el simulador de la Arena; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Las reproducciones son deterministas solo en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy; otra CPU puede romperlas por redondeo.
- Riesgo de alucinación y sesgos lingüísticos: no aplica, al no ser un modelo de lenguaje.
- La entrada `jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7`, publicada el mismo día, no está medida contra esta política.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup6-hc10-copy-r2
- Entrada predecesora: https://huggingface.co/rumezhak/microduck-tug-cup6-hc10-copy
- Red de confrontación directa: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Entrada de jrubiosainz (semillas 1 y 3): https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6d2f13e2
- Entrada de jrubiosainz (semilla 2): https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-c833f3e7
- Entrada de GinDuck (semillas 4 y 5): https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Layout de búsqueda de referencia: https://huggingface.co/greecree/microduck-tug-of-war-tug-super-v8
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
