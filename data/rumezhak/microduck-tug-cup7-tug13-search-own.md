# rumezhak/microduck-tug-cup7-tug13-search-own

## Resumen

`rumezhak/microduck-tug-cup7-tug13-search-own` es un modelo de política para robótica (pipeline `robotics`) derivado por fine-tuning de `DenRakEiw/microduck-songkran-duck-tug13`, el campeón de la copa #6 de la Microduck Arena. Se trata de una red neuronal pequeña en formato ONNX pensada exclusivamente para la simulación de "Tug of War" (tirar de la cuerda) dentro del simulador de la Arena, no para un robot físico.

El autor no ha entrenado la red desde cero: mantiene intactas las tres capas ocultas y la escala de observación de DenRakEiw, y solo ha modificado la última capa (14 x 128 pesos y 14 sesgos) y la media del normalizador de observaciones mediante una búsqueda con estrategia evolutiva ejecutada directamente en el simulador de la Arena (runner 0.7.0 del Space). El objetivo era reajustar la capa de salida contra el resto de entrantes públicos de la copa #7.

Es relevante ahora porque documenta un caso de estudio de ajuste adversarial de políticas pequeñas contra un campo concreto de oponentes, y porque muestra de forma explícita los riesgos de sobreajuste a rivales específicos: el modelo gana casi todos los enfrentamientos cara a cara contra los entrantes de la copa #7, pero pierde 21 cm de puntuación de rating frente al pato de referencia en comparación con el modelo base sin modificar. El repositorio ocupa 0,0 GB según la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con 3 capas ocultas y capa de salida de 14 unidades; pesos en ONNX (`policy.onnx`) |
| Parametros totales | no disponible (la última capa tiene 14 x 128 pesos y 14 sesgos; el resto corresponde al modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible (el modelo base `DenRakEiw/microduck-songkran-duck-tug13` no declara licencia ni incluye archivo de licencia) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa (MLP) que mapea observaciones del entorno a 14 salidas de control. La red original fue entrenada por DenRakEiw; el autor de este repositorio solo ha modificado los tensores `mlp.6.weight`, `mlp.6.bias` y `obs_normalizer._mean` respecto al `policy.onnx` original, según el archivo `NOTICE`. Todos los demás tensores conservan los valores de DenRakEiw.

El ajuste de la última capa y de la media del normalizador se realizó mediante una búsqueda con estrategia evolutiva ejecutada en el simulador de la Arena (código del runner 0.7.0 del Space). En cada generación, los candidatos disputaban combates con reglas de copa contra entrantes públicos de la copa #7 (GinDuck, DenRakEiw, azukiq, nootxlm, lphatnguyen, HlibPlakhtii y otros cinco como guardia), con semillas nuevas en cada generación. No hubo reentrenamiento de las capas ocultas ni cambios en la escala de observación. Una versión anterior del mismo repositorio (`tug-cup7-tug13-search`) respondía los combates de rating con filas grabadas de la entrada de jrubiosainz y fue descartada por la Arena por considerarse una copia; esta versión elimina esas filas y juega sus propios combates de rating.

## Capacidades

- Control de política para el entorno de simulación "Tug of War" de la Microduck Arena (tirar de la cuerda).
- Inferencia en formato ONNX mediante la librería `microduck`.
- Juego de combates con reglas de copa en el simulador de la Arena.
- No es un modelo de lenguaje: no genera texto, no razona de forma general, no soporta tool calling ni agentes.
- No tiene capacidades multilingües, visión, audio ni modo de razonamiento extendido.
- Diseñado y validado únicamente en simulación; no apto para un MicroDuck físico.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede cargarse en el Space de la Arena para disputar combates de la copa #7 con reglas estándar, ya que su red ONNX es compatible con el runner 0.7.0.
- Estudio de sobreajuste adversarial en políticas pequeñas: sirve como ejemplo reproducible de cómo una búsqueda evolutiva en la capa de salida mejora el rendimiento cara a cara contra rivales conocidos mientras degrada el rating frente al pato de referencia (de 146,80 cm a 125,70 cm).
- Análisis comparativo de entrantes de la copa: sus datos medidos (120 combates por oponente, semillas no vistas por la búsqueda, lados intercambiados) permiten comparar el efecto del reajuste de la última capa frente al modelo base `tug13`.
- Simulación de cuadros y brackets: con los resultados de combates cara a cara se puede estimar la probabilidad de ganar la copa (el autor estima un 98,6 % con una muestra finita del 18 de diciembre de 2026 a las 13:06 CET).
- Docencia o divulgación sobre fine-tuning de bajo coste: el repositorio ilustra cómo modificar solo la capa de salida y el normalizador de un modelo base existente sin reentrenar las capas ocultas.
- Pruebas de robustez en simulación: útil para comprobar cómo se comporta una política ajustada a un campo concreto frente a oponentes nunca vistos, escenario en el que el autor advierte que puede no ser mejor que `tug13`.

## Benchmarks y rendimiento

Resultados medidos por el autor con el runner de la Arena, reglas de copa, 120 combates por oponente, semillas no vistas por la búsqueda y lados intercambiados (victorias-derrotas-sin resultado):

| Oponente (entrante copa #7) | Esta entrada | `tug13` sin modificar |
|---|---|---|
| GinDuck | 112-1-7 | 47-27-46 |
| DenRakEiw | 111-3-6 | 35-35-50 |
| azukiq | 105-10-5 | 70-42-8 |
| nootxlm | 102-2-16 | 49-54-17 |
| lphatnguyen | 93-6-21 | 59-48-13 |
| HlibPlakhtii | 103-2-15 | 73-34-13 |
| suraj-phanindra | 106-4-10 | 97-0-23 |
| SSH111111 | 105-6-9 | 91-0-29 |
| greecree | 111-4-5 | 115-3-2 |
| BabyClaw | 118-1-1 | 117-0-3 |

Contra los otros 29 entrantes en conjunto: 3219-10-251. Rating: 125,70 cm, con resultados por semilla de 134,98, 114,80, 135,07, 114,34 y 129,34 cm en las semillas 1 a 5, inferior al `tug13` sin modificar (146,80 cm).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la red es un MLP pequeño en ONNX, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; cualquier GPU con soporte ONNX Runtime es suficiente, aunque no se publican requisitos concretos.
- Cabe en GPU consumer: sí, por el tamaño del modelo (MLP de tres capas ocultas y salida de 14 unidades); no se especifica un modelo mínimo.
- Opciones de despliegue: librería `microduck` y el runner del Space `pollen-robotics/microduck-arena` (versión 0.7.0); ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rumezhak/microduck-tug-cup7-tug13-search-own` | no disponible (MLP; última capa 14x128) | no aplica | 125,70 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `DenRakEiw/microduck-songkran-duck-tug13` | no disponible (MLP) | no aplica | 146,80 | no disponible | Hugging Face (modelo base) |
| `rumezhak/microduck-tug-cup7-tug13-search` | no disponible (MLP) | no aplica | sin plaza (descartado por copia de jrubiosainz) | no disponible | Hugging Face (versión anterior) |

## Limitaciones y advertencias

- La búsqueda ajustó la última capa contra archivos públicos concretos de la copa #7; frente a un pato nunca visto puede no ser mejor que `tug13`.
- El reajuste costó 21 cm de rating frente al pato de referencia (125,70 cm frente a 146,80 cm).
- Solo validado en el simulador de la Arena; el autor advierte explícitamente que no debe cargarse en un MicroDuck físico.
- Estado de licencia: el modelo base `DenRakEiw/microduck-songkran-duck-tug13` no declara licencia en su tarjeta ni incluye archivo de licencia (comprobado en el Hub el 18 de diciembre de 2026); el autor no ha relicenciado el trabajo de DenRakEiw y no pidió permiso antes de publicar la entrada, ofreciéndose a retirarla si el autor original objeta.
- La estimación de un 98,6 % de victoria en la copa procede de una muestra finita con los archivos tal como estaban el 18 de diciembre de 2026 a las 13:06 CET y será incorrecta si las entradas cambian antes del cierre.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso independiente ni revisión por pares de los resultados.
- El autor indica que la entrada fue construida y medida por un asistente de IA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup7-tug13-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Versión anterior descartada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug13-search
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
