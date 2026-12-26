# sraivante/LMLM_11M_math_transfer_100M

## Resumen

LMLM_11M_math_transfer_100M es un experimento de aprendizaje continuo y expansion de modelo publicado por el usuario sraivante en Hugging Face. Parte del checkpoint matematico LMLM_11M_math (11.014.400 parametros, 8 capas) y estudia si es posible ensanchar la red hasta 35,66M y 125,85M parametros para ensenarle una notacion aritmetica nueva (el simbolo `@` como suma) sin perder las habilidades matematicas previas. Todo el trabajo se ejecuto en CPU en FP32, con 384 ejemplos de entrenamiento, 24 actualizaciones AdamW y lotes de 16.

El resultado principal es que, en la comparativa entre las dos tecnicas de inicializacion (expansion densa y "self-stitch" tipo S4), ambas obtuvieron exactamente las mismas respuestas correctas e incorrectas en cada paso medido; las diferencias aparecieron solo en la perdida. El factor determinante fue la tasa de aprendizaje: a 125,85M y 3e-05 la precision en matematicas previas cae de 83/92 a 36/92, mientras que a 3e-06 el modelo expandido alcanza 96/96 en la nueva notacion conservando 83/92 en la tarea previa.

Es relevante como estudio reproducible de expansion de modelos pequenos y de retencion de conocimiento en un regimen de recursos minimos, no como un modelo listo para produccion: el paquete no incluye checkpoints completos entrenados y el alcance se limita a una semilla, una notacion aritmetica y un calendario de entrenamiento corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo LMLM, 8 capas; variantes ensanchadas con expansion de atencion (Q, K, V) y FFN |
| Parametros totales | 11.014.400 (base); 35.660.288 (x2); 125.846.528 (x4) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los experimentos se ejecutan en FP32 sobre CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; no contiene checkpoints entrenados completos) |

Detalle de las variantes de ensanchado (convencion de escalado S4):

| Copias | Parametros | Anchura | Cabezas | FFN | Ceros iniciales (expansion / stitch) |
|---|---:|---:|---:|---:|---:|
| 2 | 35.660.288 | 512 | 8 | 2.304 | 0% / 50% |
| 4 | 125.846.528 | 1.024 | 16 | 4.608 | 0% / 75% |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 8 capas con atencion multi-cabeza y FFN, ampliado mediante dos reglas de inicializacion aplicadas a los bloques de Q, K y V. En la expansion densa, cada bloque duplicado se inicializa como W/2 y esta activo de inmediato. En el self-stitch tipo S4, el bloque se dispone como matriz diagonal con W en la diagonal y ceros fuera de ella, de modo que los pesos entre copias arrancan en cero pero son entrenables. Para entradas identicas (x, x) ambas construcciones producen (Wx, Wx), por lo que las predicciones iniciales coinciden: se verifico el top token en 282 posiciones de referencia sobre 32 prompts, con diferencia maxima absoluta de logits inferior a 0,000077.

El entrenamiento se realizo exclusivamente en CPU en FP32, con AdamW, 24 actualizaciones, lotes de 16, clip de norma 1, weight decay 0,01 y el mismo orden de datos en todas las ejecuciones. Se usaron 384 ejemplos del dataset sraivante/LMLM_11M_math-data y no se reinsertaron ejemplos previos (sin replay). Se compararon tasas de aprendizaje de 3e-06 y 3e-05. La tarea nueva consiste en interpretar `58 @ 3 =` como una suma; la evaluacion previa consta de 92 preguntas (cuatro ejemplos de cada una de 23 tareas) y ademas se midieron 420 pares no vistos solo despues del entrenamiento. Como innovacion experimental destaca la comprobacion formal de equivalencia funcional entre ambas inicializaciones y el hallazgo de que la tasa de aprendizaje domina sobre el metodo de inicializacion.

## Capacidades

- Aritmetica basica en ingles: suma, y en general las 23 tareas matematicas del conjunto de evaluacion del modelo base.
- Aprendizaje de una notacion nueva: interpretacion del simbolo `@` como operador de suma tras un entrenamiento breve.
- Aprendizaje continuo con retencion parcial: mantiene entre 84 y 86 de las 86 respuestas previas correctas en el mejor de los casos.
- Generalizacion limitada a pares no vistos: hasta 418/420 (99,52%) en la condicion de 125,85M con tasa 3e-06.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en expansion de modelos: replicar el protocolo para medir si la expansion densa o el self-stitch conservan mejor las habilidades al aumentar anchura; el paquete incluye CSV emparejados, logs por item y guia de reproduccion.
- Estudio de olvido catastrofico: usar las 92 preguntas previas y las 96 de la nueva notacion como banco de pruebas para analizar la relacion entre tasa de aprendizaje y retencion.
- Docencia y divulgacion tecnica: ejemplo reproducible en CPU de aprendizaje continuo en transformers pequenos, sin necesidad de GPU.
- Validacion de tecnicas de inicializacion: comprobar la equivalencia funcional de una nueva regla de inicializacion frente a la funcion widen_sd original mediante la verificacion de logits en posiciones de referencia.
- Prototipado de juguetes aritmeticos: experimentar con simbolos u operadores nuevos en un modelo de 11M a 35M parametros antes de escalar a modelos mayores.
- Benchmarking metodologico de bajo coste: generar trayectorias paso a paso (3 a 14 a 91 aciertos en la tarea nueva) para calibrar protocolos de evaluacion antes de invertir en entrenamientos largos.

## Benchmarks y rendimiento

Resultados finales tras 384 ejemplos de entrenamiento (cada fila cubre dos ejecuciones, una por metodo; las puntuaciones aplican a ambos):

| Tamano | LR | Notacion nueva (/96) | Matematicas previas (/92) | Pares extra (/420) | Diferencia de precision |
|---|---:|---:|---:|---:|---:|
| 35,66M | 3e-06 | 91 · 94,79% | 85 · 92,39% | 398 · 94,76% | 0 pp |
| 35,66M | 3e-05 | 96 · 100,00% | 65 · 70,65% | 416 · 99,05% | 0 pp |
| 125,85M | 3e-06 | 96 · 100,00% | 83 · 90,22% | 418 · 99,52% | 0 pp |
| 125,85M | 3e-05 | 95 · 98,96% | 36 · 39,13% | 416 · 99,05% | 0 pp |

Trayectorias paso a paso (aciertos en pasos 0 a 4 a 24, es decir, tras 0, 64 y 384 ejemplos):

| Tamano | LR | Nueva /96 | Previa /92 |
|---|---:|---:|---:|
| 35,66M | 3e-06 | 3 a 14 a 91 | 86 a 86 a 85 |
| 35,66M | 3e-05 | 3 a 86 a 96 | 86 a 81 a 65 |
| 125,85M | 3e-06 | 3 a 38 a 96 | 86 a 86 a 83 |
| 125,85M | 3e-05 | 3 a 91 a 95 | 86 a 70 a 36 |

Estudio de transferencia 11M a 100M:

- Todas las configuraciones partian de 3/96 en la notacion nueva y 86/92 en la tarea previa.
- Proyeccion de 11M a 100M antes de entrenar: 2.300 respuestas greedy completas por modelo, 2.111 correctas en ambos (91,78%), con coincidencia total incluidos 189 errores.
- El modelo expandido alcanzo 96/96 en la notacion nueva a tasa baja conservando 84 de 86 aciertos previos.
- Actualizar un unico vector de entrada conservo los 86 aciertos previos y logro 93/96 en la nueva tarea.
- A tasa estandar, el modelo mas ancho pierde rendimiento en ambas pruebas (de 83/92 a 36/92 a 125,85M, es decir, 47 respuestas correctas menos por metodo).

## Requisitos de hardware

- Inferencia en CPU en FP32: el modelo base de 11M y las variantes de 35,66M y 125,85M se entrenaron y evaluaron enteramente en CPU; con 125.846.528 parametros, los pesos en FP32 ocupan aproximadamente 503 MB, y el modelo base unos 44 MB.
- VRAM estimada: no disponible de forma explicita; por tamano, el modelo base cabe en cualquier GPU consumer con 1 GB o mas, la variante de 35,66M en 1-2 GB y la de 125,85M en torno a 1 GB en FP32 solo para pesos, con margen adicional para activaciones y KV cache no cuantificado.
- GPU recomendadas: no hay requisitos publicados; el diseno es CPU-first, por lo que cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o acelerador de datacenter (A100, H100) seria sobredimensionado para estos tamanos.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; se requiere el codigo personalizado del repositorio (custom-code) y el paquete de scripts incluido.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no se midieron velocidad de inferencia ni ahorro de computo.
- Los ahorros de computo y la aceleracion por decodificacion especulativa no se evaluaron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_11M_math_transfer_100M | 11M / 35,66M / 125,85M | no disponible | Estudio de expansion y aprendizaje continuo en aritmetica | no disponible | Repo con scripts y logs, sin checkpoints entrenados |
| LMLM_11M_math | 11.014.400 | no disponible | Modelo base matematico del que parte el estudio | no disponible | Disponible en Hugging Face |
| Modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros modelos comparables con arquitectura y objetivo equivalentes; la comparativa natural es entre las propias variantes de anchura (11M, 35,66M y 125,85M), que muestran un intercambio claro entre precision en la tarea nueva y retencion de la tarea previa segun la tasa de aprendizaje.

## Limitaciones y advertencias

- Una sola semilla y una unica notacion aritmetica: no se probaron modelos padre independientes, entrenamientos largos, razonamiento amplio ni rompimiento deliberado de simetria en la comparativa.
- La igualdad de aciertos entre metodos no implica cadenas generadas, logits ni pesos aprendidos identicos; los logs solo verifican correccion exacta por item, y dos respuestas erroneas pueden tener texto distinto.
- El paquete no contiene checkpoints completos entrenados: solo logs, CSV y codigo, por lo que no es utilizable directamente para inferencia de produccion.
- Requiere codigo personalizado (custom-code) y no se especifica compatibilidad con frameworks de inferencia estandar.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribucion.
- Idioma limitado al ingles y tarea restringida a las 23 categorias oficiales del conjunto de evaluacion.
- Tasa de aprendizaje muy sensible: con 3e-05 el modelo de 125,85M pierde 47 respuestas previas correctas respecto a 3e-06.
- No se midieron velocidad de inferencia, ahorro de computo ni rendimiento fuera de la aritmetica de juguete.
- Riesgo de alucinacion no evaluado; sin datos de benchmarks generales (por ejemplo MMLU o HumanEval) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M
- Modelo base: https://huggingface.co/sraivante/LMLM_11M_math
- Dataset: https://huggingface.co/sraivante/LMLM_11M_math-data
- Paquete del experimento (ZIP): https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/resolve/main/LMLM_self_stitch_vs_expansion.zip?download=true
- Puntuaciones emparejadas: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/blob/main/self_stitch/paired.csv
- Codigo y logs por item: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/tree/main/self_stitch
- Guia de reproduccion del self-stitch: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/blob/main/self_stitch/README.md
- Log de validacion: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/blob/main/self_stitch/validate.log
- Todas las puntuaciones del estudio de transferencia: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/blob/main/summary.csv
- Guia de reproduccion del estudio de transferencia: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/blob/main/GUIDE.md
- Archivos del repositorio: https://huggingface.co/sraivante/LMLM_11M_math_transfer_100M/tree/main
- Funcion widen_sd original (S4): https://huggingface.co/sraivante/LMLM_11M/blob/main/experiments/s4_stitch_20261212/code/stitch_lm.py
