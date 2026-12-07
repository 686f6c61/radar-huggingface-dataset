# UnikAILab/nanoku-54k

## Resumen

Nanoku-54K es una red neuronal recurrente de razonamiento diseñada específicamente para resolver Sudoku, desarrollada por UnikAI Lab. Con tan solo 53.905 parámetros, el modelo aborda el Sudoku como un problema de satisfacción de restricciones, representando el tablero como 729 hechos ("esta celda contiene este dígito") y aplicando pasos de razonamiento iterativos mediante una GRU que actualiza la memoria de cada hecho en función de las restricciones de fila, columna, caja y celda.

La relevancia del modelo reside en su enfoque neuro-simbólico y su extrema eficiencia: se entrenó en 32 minutos usando solo 2 núcleos de CPU, sin GPU, y los pesos ocupan 227 KB. El modelo demuestra que una arquitectura pequeña con las reglas del Sudoku incorporadas en el diseño puede resolver el 85,8% de los puzles mínimos de 17 pistas sin búsqueda explícita, y el 100% cuando se combina con búsqueda guiada por sus confianzas.

Nanoku-54K no es un modelo de lenguaje general: es un solver especializado de Sudoku que ejemplifica cómo el razonamiento iterativo y las arquitecturas recurrentes pueden aplicarse a dominios acotados con una eficiencia computacional extrema. Su interés es principalmente como caso de estudio en razonamiento neuro-simbólico y modelos tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con actualización GRU sobre grafo de restricciones (CandidateRRN con 48 dimensiones ocultas) |
| Parametros totales | 53.905 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija: tablero de Sudoku de 9x9 representado como 729 hechos) |
| Tipos de cuantizacion | No disponible (pesos en float, archivo .pt de 227 KB) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (.pt) |

## Arquitectura y entrenamiento

Nanoku-54K representa el tablero de Sudoku como 729 hechos binarios (81 celdas × 9 dígitos posibles), donde cada hecho mantiene un vector de memoria de 48 números. En cada paso de razonamiento, cada hecho atiende a los otros 8 dígitos de su misma celda y al mismo dígito en el resto de su fila, columna y caja. Estas son exactamente las cuatro reglas del Sudoku, por lo que las restricciones están incorporadas en la arquitectura en lugar de aprenderse desde cero. Una GRU actualiza la memoria de cada hecho en cada paso, y la red emite una confianza por dígito en cada iteración.

El entrenamiento se realizó sobre 220.000 puzles difíciles de Sudoku, aumentados mediante las simetrías del Sudoku (reordenamientos aleatorios). Se entrenó durante 32 minutos en 2 núcleos de CPU, sin GPU. El modelo fue entrenado para razonar durante 16 pasos, pero en inferencia puede ejecutar más pasos obteniendo mejoras continuas: 59,6% de puzles de 17 pistas resueltos con 16 pasos, 78,6% con 32, 83,4% con 48 y 85,8% con 64 pasos. Esta capacidad de "pensar más de lo que fue entrenado" es una innovación destacable del modelo. La decodificación combina la red con una búsqueda en profundidad guiada por las confianzas del modelo cuando este no está seguro.

## Capacidades

- Resolución de Sudoku como problema de satisfacción de restricciones, con representación basada en hechos y razonamiento iterativo.
- Razonamiento iterativo con número variable de pasos en inferencia (16, 32, 48, 64 o más), mejorando con más pasos.
- Generación de confianzas por dígito y celda que pueden guiar una búsqueda exacta en profundidad.
- Búsqueda guiada por confianzas que reduce el número de conjeturas necesarias frente a la búsqueda clásica (de 5,9 a 3,2 en puzles de 17 pistas; de 91,5 a 37,0 en Magictour top1465).
- Integración neuro-simbólica: recibe los candidatos restantes tras propagación básica de restricciones.
- No soporta tool calling, function calling, agentes multi-paso generales, capacidades multilingües ni visión. Es un modelo especializado exclusivamente en Sudoku.

## Casos de uso

- Resolución automática de Sudoku en aplicaciones de ocio: el modelo puede integrarse en apps o webs de Sudoku para resolver puzles introducidos por el usuario, con la opción de usar solo la red (rápida, 70 ms por puzle en CPU) o la red con búsqueda guiada para garantizar el 100% de acierto.
- Generación de pistas y sugerencias en juegos de Sudoku: las confianzas por dígito permiten al modelo sugerir el siguiente movimiento más probable, útil en asistentes de juego que guían al usuario paso a paso.
- Investigación en razonamiento neuro-simbólico: el modelo sirve como banco de pruebas para estudiar cómo las restricciones incorporadas en la arquitectura y el razonamiento iterativo afectan al rendimiento en problemas de satisfacción de restricciones.
- Educación en algoritmos y redes neuronales: por su tamaño (54K parámetros) y su entrenamiento en CPU en 32 minutos, es adecuado para demostraciones docentes sobre arquitecturas recurrentes, grafos de restricciones y búsqueda guiada.
- Benchmarking de solvers de Sudoku: el modelo y sus resultados (85,8% en 17 pistas, 29,6% en Magictour top1465) proporcionan una referencia para comparar enfoques neuro-simbólicos frente a solvers clásicos y modelos como RRN o TRM.
- Optimización de búsqueda en solvers exactos: la guía de confianzas del modelo reduce el número de conjeturas en la búsqueda en profundidad, lo que puede integrarse en solvers existentes para acelerar la resolución de puzles difíciles en términos de nodos explorados.
- Despliegue en dispositivos de recursos limitados: con 227 KB de pesos y ejecución en CPU, el modelo puede embeberse en sistemas empotrados o aplicaciones móviles sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), con 64 pasos de razonamiento y los primeros 500 puzles de cada conjunto, ninguno visto en entrenamiento:

| Conjunto de prueba | Red sola (resueltos) | Conjeturas con búsqueda clásica → guiada por Nanoku |
|---|---|---|
| Minimal 17-clue (held out) | 85,8% | 5,9 → 3,2 (−46%) |
| Magictour top1465 | 29,6% | 91,5 → 37,0 (−60%) |
| Forum hardest 1106 | 0% | 318,1 → 333,8 (+5%) |
| Forum hardest 11+ | 0% | 176,5 → 176,4 (0%) |

Evolución del rendimiento con el número de pasos de razonamiento en puzles de 17 pistas:

| Pasos de razonamiento | 16 | 32 | 48 | 64 |
|---|---|---|---|---|
| Puzles de 17 pistas resueltos | 59,6% | 78,6% | 83,4% | 85,8% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. Los pesos ocupan 227 KB.
- GPU recomendadas: no necesarias. El modelo está diseñado para CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el entrenamiento se realizó en 2 núcleos de CPU.
- Opciones de despliegue: PyTorch (state dict `.pt`), scripts incluidos `solve.py` y `train.py`; requiere numpy, numba y torch.
- Latencia y throughput estimados: aproximadamente 70 ms por puzle en CPU con la red sola. La búsqueda clásica es más rápida en tiempo de reloj; la ventaja de Nanoku es la reducción del número de conjeturas.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanoku-54K | 53.905 | RNN con grafo de restricciones y razonamiento iterativo | Tablero 9x9 (729 hechos) | 85,8% en 17 pistas; 29,6% en Magictour top1465 | MIT | Hugging Face y GitHub |
| RRN (Recurrent Relational Network) | No disponible | RNN sobre grafo de relaciones | Tablero 9x9 | No disponible en la información proporcionada | No disponible | Paper arXiv:1711.08028 |
| TRM (Tiny Recursive Model) | No disponible | Modelo recursivo tiny | Tablero 9x9 | No disponible en la información proporcionada | No disponible | Paper arXiv:2510.04871 |

Nota: el autor advierte que Nanoku recibe los candidatos restantes tras propagación básica de restricciones, por lo que es neuro-simbólico y sus números no son directamente comparables con modelos que solo reciben las pistas, como RRN o TRM.

## Limitaciones y advertencias

- Los Sudokus "más difíciles de la historia" del foro siguen superando a la red por sí sola (0% resueltos) y la guía no reduce la búsqueda en esos casos (+5% y 0% de cambio en conjeturas).
- En CPU la red tarda unos 70 ms por puzle, por lo que un solver clásico es más rápido en tiempo de reloj; la ganancia está en el menor número de conjeturas.
- El modelo recibe los candidatos tras propagación básica de restricciones, por lo que es neuro-simbólico y sus resultados no son directamente comparables con modelos que solo reciben las pistas (RRN, TRM).
- Es un modelo especializado exclusivamente en Sudoku; no tiene capacidades de lenguaje, visión, tool calling ni agentes generales.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No se dispone de información sobre sesgos, riesgos de alucinación en sentido lingüístico ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero no se proporcionan garantías sobre el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/nanoku-54k
- GitHub: https://github.com/tgakathunderr/nanoku-54k
- Paper RRN (referencia): https://arxiv.org/abs/1711.08028
- Paper TRM (referencia): https://arxiv.org/abs/2510.04871
- Colecciones de puzles tdoku: https://github.com/t-dillon/tdoku
