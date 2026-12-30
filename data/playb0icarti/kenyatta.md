# playb0icarti/kenyatta

## Resumen

kenyatta es un transformer con bucles (looped transformer) de 8,4 millones de parámetros entrenado desde cero por el usuario playb0icarti para resolver tareas de razonamiento abstracto del benchmark ARC-AGI-2. No parte de ningún modelo preentrenado ni utiliza datos de entrenamiento generados por LLM: la arquitectura y la receta proceden del proyecto mdlARC de Mithil Vakde, reescalado a un tamaño que cabe en una GPU de consumo de 12 GB (RTX 5070 Ti), con un entrenamiento de aproximadamente 32 horas.

El modelo reporta un 20,14 % en el conjunto público de evaluación de ARC-AGI-2 (120 puzles) permitiendo dos intentos por pregunta, y un 13,47 % con un solo intento. El autor lo presenta como la puntuación más alta que ha encontrado para modelos por debajo de 10 millones de parámetros a fecha de 30 de diciembre de 2026, aunque la evaluación es propia y no ha sido verificada por ARC Prize. Su relevancia radica en demostrar que un modelo de razonamiento de escala muy pequeña, entrenable en hardware doméstico, puede obtener resultados competitivos frente a arquitecturas como TRM, DRM o LoopSight en tareas de generalización abstracta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (4 bloques centrales repetidos 6 veces), ancho 256, 4 cabezas, 8 bloques |
| Parametros totales | 8.438.304 (8,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (modelo orientado a rejillas de ARC, no a texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de transformer con bucles de mdlARC: una anchura de 256, 4 cabezas de atención y 8 bloques, de los cuales los 4 centrales se ejecutan 6 veces de forma secuencial, de modo que el cómputo efectivo del modelo es mayor que el que corresponde a sus 8,4 millones de parámetros únicos. El entrenamiento se realizó desde cero, sin inicialización desde un LLM, sobre un conjunto compuesto por ARC-AGI-1, ARC-AGI-2, ConceptARC y ejemplos adicionales de RE-ARC de puzles conocidos. Se reservaron 200 puzles de entrenamiento de ARC-AGI-2 como conjunto de test.

No se documenta el número total de tokens ni la duración exacta del cómputo en GPU-horas más allá de las ~32 horas en una RTX 5070 Ti. Tampoco se describen fases de RLHF o DPO, ya que el modelo no es de lenguaje natural. El repositorio incluye un módulo `flash_attn.py` que actúa como shim para evitar compilar FlashAttention, y el código original de mdlARC se mantiene en la carpeta `mdlarc/` sin modificaciones en el commit `28ab7ed`. La inferencia utiliza 80 vistas por puzle y una votación simple para seleccionar la respuesta.

## Capacidades

- Resolución de puzles de ARC-AGI-2 y ARC-AGI-1 mediante inferencia sobre rejillas de entrada y salida.
- Razonamiento multi-paso mediante los bucles internos del transformer (los 4 bloques centrales repetidos 6 veces).
- Generación de candidatos por puntuación; el sistema de evaluación permite dos intentos por pregunta y voto entre 80 vistas.
- Ejecución de la receta completa de evaluación sobre las 120 preguntas del conjunto público de evaluación.
- No dispone de generación de texto libre, código, matemáticas simbólicas ni capacidades multilingües documentadas.
- No se documenta soporte de tool calling, function calling ni agentes.

## Casos de uso

- Evaluación de investigación en ARC-AGI-2: usar el modelo como referencia de bajo coste computacional para comparar arquitecturas de razonamiento abstracto frente a TRM, DRM o LoopSight en el conjunto público de evaluación.
- Validación de recetas de entrenamiento desde cero: reproducir el pipeline de mdlARC a menor escala en una GPU de consumo para medir el efecto de cambiar el número de bucles, la anchura o el número de cabezas.
- Experimentos de destilación o currículum de datos: entrenar variantes con distintos subconjuntos de RE-ARC y ConceptARC y medir la caída o subida de la puntuación en ARC-AGI-2 para identificar qué tipos de puzle aportan más rendimiento.
- Benchmarking de hardware doméstico: el modelo se ejecuta en 12 GB de VRAM y completa la evaluación en unos 19 minutos, por lo que sirve para medir el rendimiento de GPUs de consumo en cargas de transformers con bucles.
- Estudio de solapamiento de datos (data leakage): el propio autor comprobó si las respuestas de evaluación coincidían con rejillas de entrenamiento; el modelo sirve como caso de prueba para protocolos de detección de fugas en benchmarks pequeños.
- Base para investigación de arquitecturas recurrentes: permite estudiar imputación entre bucles (weight tying) y el efecto de la profundidad efectiva en tareas de generalización composicional sin los costes de entrenar modelos de miles de millones de parámetros.

## Benchmarks y rendimiento

| ARC-AGI-2 public eval (120 puzles) | Resultado |
|---|---:|
| Dos intentos | 20,14 % |
| Solo primer intento | 13,47 % |
| Respuesta correcta en alguna de las conjeturas | 25,56 % |
| Puzles resueltos por completo | 22 (con 80 vistas y voto simple) |

Comparación con modelos pequeños, con cifras tomadas de los papers y repositorios del autor original:

| Modelo | Parametros | Puntuacion ARC-AGI-2 |
|---|---:|---:|
| DRM (arXiv:2604.18839) | 14 M | 24,9 |
| Loop-OWM (arXiv:2606.12316) | 10,6 M + tabla por puzle | 22,5 |
| kenyatta | 8,4 M | 20,14 |
| mdlARC, receta completa | 18,9 M | 20,14 |
| DRM (arXiv:2604.18839) | 7 M | 16,7 |
| LoopSight (arXiv:2611.28575) | 4,3 M | 13,2 |
| mdlARC, receta simple (8 bucles) | 8,4 M | 12,64 |
| TRM (arXiv:2510.04871) | 7 M | 7,8 |

No hay resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: 12 GB para la evaluación completa con el script proporcionado; no se indica memoria mínima exacta. Con 8,4 M de parámetros en FP32 los pesos ocupan unos 34 MB, por lo que el consumo dominante es el de activaciones y lotes durante la evaluación con 80 vistas.
- GPU recomendadas: el autor usó una NVIDIA RTX 5070 Ti con 12 GB. No se han probado explícitamente otras tarjetas, pero por tamaño del modelo cualquier GPU consumer con 6-12 GB debería ser suficiente ajustando el lote.
- Cabe en GPU consumer: sí, en la RTX 5070 Ti del autor y en tarjetas de rango similar. El script admite reducir `--batch` si se agota la memoria.
- Requisito de plataforma: el README indica que se necesita GPU NVIDIA y depende de un shim de FlashAttention (`flash_attn.py`).
- Opciones de despliegue: script propio `solve.py` sobre el repositorio `arcprize/ARC-AGI-2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluación completa de 120 puzles con 80 vistas y dos intentos tarda unos 19 minutos en la RTX 5070 Ti del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Puntuacion | Licencia | Notas |
|---|---:|---:|---|---|
| DRM | 14 M | 24,9 | no disponible | Mejor resultado de la comparativa publicada por el autor |
| Loop-OWM | 10,6 M + tabla por puzle | 22,5 | no disponible | Usa tabla auxiliar por puzle |
| kenyatta | 8,4 M | 20,14 | MIT | Reproduce el resultado de mdlARC con menos de la mitad del tamaño |
| mdlARC | 18,9 M | 20,14 | MIT-0 | Receta original completa |
| DRM | 7 M | 16,7 | no disponible | Variante pequeña |
| LoopSight | 4,3 M | 13,2 | no disponible | Modelo de 4,3 M |
| mdlARC (8 bucles) | 8,4 M | 12,64 | MIT-0 | Receta simple |
| TRM | 7 M | 7,8 | no disponible | Modelo de referencia pequeño |

## Limitaciones y advertencias

- La puntuación de 20,14 % no ha sido verificada por ARC Prize: procede de una única ejecución y el propio autor señala que resultados de este tipo pueden variar varios puntos entre entrenamientos.
- El modelo se entrenó con los ejemplos resueltos de los puzles del conjunto público de evaluación, igual que TRM y modelos similares. No vio las respuestas de test, pero para resolver puzles nuevos sería necesario reentrenar añadiendo sus ejemplos; apuntarlo directamente a puzles propios dará resultados inferiores.
- El autor realizó una comprobación de fugas tras el entrenamiento y encontró tres puzles de evaluación cuya respuesta coincidía con una rejilla del conjunto de entrenamiento (contando rotaciones, volteos y recolocaciones de color). El modelo falló los tres, por lo que no inflan la puntuación.
- Es un modelo específico de ARC: no genera lenguaje natural, no tiene capacidades multilingües ni soporta tool calling o agentes.
- No se documentan tamaños de contexto, esquemas de cuantización ni versiones GGUF para ejecución fuera de PyTorch.
- Requiere GPU NVIDIA y un clon del repositorio de ARC-AGI-2 para reproducir la evaluación.
- La licencia MIT cubre los pesos y scripts del autor; el código original de mdlARC (MIT-0) y los conjuntos de datos (ARC-AGI-1/2 con Apache 2.0, RE-ARC y ConceptARC con MIT) tienen licencias propias que conviene revisar en `LICENSES/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/playb0icarti/kenyatta
- Repositorio mdlARC (idea original de la arquitectura): https://github.com/mvakde/mdlARC
- Repositorio transductARC: https://github.com/kschweig/transductARC
- ARC-AGI-1: https://github.com/fchollet/ARC-AGI
- ARC-AGI-2: https://github.com/arcprize/ARC-AGI-2
- RE-ARC: https://github.com/michaelhodel/re-arc
- ConceptARC: https://github.com/victorvikram/ConceptARC
- Paper DRM: https://arxiv.org/abs/2604.18839
- Paper Loop-OWM: https://arxiv.org/abs/2606.12316
- Paper LoopSight: https://arxiv.org/abs/2611.28575
- Paper TRM: https://arxiv.org/abs/2510.04871
