# samartho4/conewise-mib-circuits

## Resumen

`samartho4/conewise-mib-circuits` es un conjunto de circuitos de interpretabilidad mecanica a nivel de arista para el track de circuitos del Mechanistic Interpretability Benchmark (MIB). Cada circuito es un subconjunto pequeno de conexiones internas de un modelo de lenguaje que, por si solo, reproduce un comportamiento concreto. El paquete cubre las doce parejas modelo-tarea del benchmark: GPT-2 small, Qwen2.5-0.5B, Gemma 2 2B y Llama 3.1 8B, con entre una y seis tareas por modelo (IOI, eleccion multiple, suma, resta, ARC Easy y ARC Challenge).

No es un modelo entrenado, sino un artefacto de analisis: un repositorio de 0,1 GB con circuitos de hasta nueve tamanos por pareja (de 0,1 % a 50 % del total de conexiones). Se publican dos variantes porque el benchmark puntua dos criterios contrapuestos: `circuits/abs-True` persigue fidelidad prompt a prompt (puntuacion CMD, menor es mejor) y `circuits/abs-False` maximiza la fuerza con la que el circuito ejecuta la tarea (puntuacion CPR, mayor es mejor). El artefacto se genero con la libreria Python `conewise`, del mismo autor, creada para experimentos de interpretabilidad.

Su relevancia es practica para investigadores en interpretabilidad mecanica: disponer de circuitos precalculados y verificados frente al benchmark permite reproducir analisis de localizacion de circuitos, comparar metodos de descubrimiento y estudiar el comportamiento de modelos de 0,5B a 8B sin repetir las busquedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; artefacto de circuitos (subconjuntos de conexiones) sobre cuatro modelos base: GPT-2 small, Qwen2.5-0.5B, Gemma 2 2B y Llama 3.1 8B |
| Parametros totales | No aplica al artefacto; los modelos base van de 124M aproximadamente (GPT-2 small, dato no explicitado en la model card) a 8B (Llama 3.1 8B) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos de circuitos del paquete `conewise`; formato de los ficheros no especificado en la informacion disponible |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo, sino circuitos a nivel de arista: conjuntos de conexiones (atención y MLP) que llevan una conducta por si mismos. Las busquedas que los generaron forman parte de `conewise`, una libreria Python en GitHub para experimentos de interpretabilidad; la carpeta `code` incluye la version exacta que produjo la entrada del benchmark. Cuando se evalua un circuito, todas las conexiones fuera de el reciben la activacion de un prompt contrafactual.

Por cada pareja modelo-tarea hay nueve circuitos, con un maximo de 0,1 %, 0,2 %, 0,5 %, 1 %, 2 %, 5 %, 10 %, 20 % y 50 % de todas las conexiones. La variante `abs-True` se ajusta al modelo completo prompt a prompt (fidelidad cercana a 1); la variante `abs-False` alcanza fidelidades muy superiores al modelo (hasta aproximadamente 12 en GPT-2/IOI y entre 8 y 12 en Llama 3.1). Como ejemplo documentado, un circuito de GPT-2 para la tarea de nombres (IOI) con el 0,2 % de conexiones (64 de 32.491) pasa por 13 cabezas de atencion y los seis primeros MLP, y las 13 cabezas estan entre las 26 que describe el paper de IOI (arXiv:2211.00593).

## Capacidades

- Localizacion de circuitos a nivel de arista en modelos de 0,5B a 8B para tareas concretas: IOI (identificacion de entidades), eleccion multiple, suma, resta, ARC Easy y ARC Challenge.
- Dos regimenes de fidelidad complementarios: `abs-True` reproduce la preferencia del modelo completo por la respuesta correcta con CMD muy bajo (0,0004 a 0,0049 segun pareja); `abs-False` amplifica el efecto de la tarea por encima del modelo (CPR de 4,68 a 9,48).
- Analisis de escalabilidad de circuitos: curvas de fidelidad para nueve presupuestos de conexiones (0,1 % a 50 %), con intervalos de confianza bootstrap del 95 %.
- Evaluacion de metodos de descubrimiento de circuitos frente a los criterios CMD y CPR del benchmark MIB.
- Integracion con la libreria `conewise` para reproducir y re-ejecutar las busquedas.
- No ofrece generacion de texto, tool calling, capacidades de agente, vision ni audio: es un artefacto de analisis, no un modelo de produccion.

## Casos de uso

- Reproduccion y extension de analisis de interpretabilidad mecanica: cargar los circuitos de `abs-True` para GPT-2 o Llama 3.1 en IOI y comparar las aristas seleccionadas con las cabezas y MLP descritos en la literatura (por ejemplo, las 26 cabezas del paper de IOI), sin tener que repetir la busqueda.
- Desarrollo de metodos de descubrimiento de circuitos: usar las puntuaciones CMD y CPR como linea base frente a la que evaluar nuevas heuristicas de seleccion de aristas en las doce parejas del benchmark.
- Estudio de circuitos compactos en tareas aritmeticas: Llama 3.1 8B en suma y resta con CMD de 0,0008 y 0,0004 demuestra que circuitos muy pequenos capturan casi todo el efecto; util para investigar representaciones aritmeticas.
- Analisis de generalizacion de circuitos: emplear la variante `abs-False` (CPR hasta 9,48 en Llama 3.1/ARC Easy) para estudiar que aristas amplifican la conducta y probar si transferen a otros prompts o dominios.
- Auditoria comparativa entre familias de modelos: comparar, a igual tarea (IOI), circuitos de GPT-2, Qwen2.5-0.5B, Gemma 2 2B y Llama 3.1 8B para estudiar como cambia la estructura de circuitos con escala y familia.
- Docencia y formacion en interpretabilidad: los circuitos precalculados con ficheros de ejemplo y figuras permiten ilustrar conceptos de fidelidad, contrafactuales y localizacion sin infraestructura de busqueda.
- Base para investigacion de ablacion contrafactual: sustituir activaciones fuera del circuito por las de un prompt contrafactual (comportamiento del benchmark) y medir el efecto residual, como protocolo reproducible en experimentos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split publico de test. CMD: menor es mejor (`abs-True`); CPR: mayor es mejor (`abs-False`). Intervalos bootstrap del 95 % entre parentesis.

| Modelo, tarea | Prompts | CMD de `abs-True` | CPR de `abs-False` |
|---|---:|---:|---:|
| GPT-2, IOI | 1.000 | 0,0049 (0,0042 a 0,0055) | 8,96 (8,79 a 9,13) |
| Qwen2.5-0.5B, IOI | 1.000 | 0,0043 (0,0034 a 0,0051) | 4,68 (4,61 a 4,74) |
| Qwen2.5-0.5B, multiple choice | 50 | 0,0010 (0,0008 a 0,0029) | 7,65 (7,37 a 7,98) |
| Gemma 2 2B, IOI | 1.000 | 0,0015 (0,0011 a 0,0026) | 5,24 (5,18 a 5,31) |
| Gemma 2 2B, multiple choice | 50 | 0,0016 (0,0010 a 0,0040) | 4,96 (4,78 a 5,14) |
| Gemma 2 2B, ARC Easy | 1.188 | 0,0019 (0,0011 a 0,0032) | 5,14 (5,08 a 5,21) |
| Llama 3.1 8B, IOI | 1.000 | 0,0020 (0,0015 a 0,0026) | 9,22 (9,12 a 9,33) |
| Llama 3.1 8B, multiple choice | 50 | 0,0019 (0,0014 a 0,0035) | 8,10 (7,90 a 8,29) |
| Llama 3.1 8B, addition | 1.000 | 0,0008 (0,0005 a 0,0011) | 5,88 (5,82 a 5,93) |
| Llama 3.1 8B, subtraction | 1.000 | 0,0004 (0,0003 a 0,0008) | 7,12 (7,00 a 7,25) |
| Llama 3.1 8B, ARC Easy | 1.188 | 0,0023 (0,0015 a 0,0032) | 9,48 (9,40 a 9,57) |
| Llama 3.1 8B, ARC Challenge | 586 | 0,0039 (0,0025 a 0,0055) | 9,19 (9,07 a 9,33) |

Fidelidad por tamano de circuito (`abs-True`; 1 equivale al efecto del modelo completo, 0 al del prompt contrafactual):

| Pareja | 0,1 % | 0,2 % | 0,5 % | 1 % | 2 % | 5 % | 10 % | 20 % | 50 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-2, IOI | 0,507 | 0,978 | 0,955 | 0,977 | 0,971 | 0,981 | 0,994 | 1,010 | 0,999 |
| Qwen2.5-0.5B, IOI | 0,864 | 0,930 | 0,942 | 0,963 | 0,967 | 0,993 | 1,004 | 0,991 | 0,999 |
| Qwen2.5-0.5B, multiple choice | 0,996 | 1,003 | 0,988 | 0,991 | 1,012 | 1,001 | 1,005 | 1,000 | 0,999 |
| Gemma 2 2B, IOI | 1,040 | 1,008 | 0,981 | 0,959 | 0,984 | 0,993 | 0,995 | 1,000 | 1,000 |
| Gemma 2 2B, multiple choice | 0,678 | 0,940 | 1,011 | 0,996 | 1,002 | 0,998 | 1,000 | 1,001 | 1,002 |
| Gemma 2 2B, ARC Easy | 0,695 | 0,878 | 0,997 | 0,994 | 1,007 | 1,002 | 1,003 | 1,001 | 1,002 |
| Llama 3.1 8B, IOI | 1,039 | 1,049 | 1,002 | 0,999 | 1,004 | 1,003 | 1,004 | 1,003 | 1,002 |
| Llama 3.1 8B, multiple choice | 1,007 | 0,959 | 0,962 | 0,981 | 0,976 | 1,003 | 0,998 | 1,002 | 1,001 |
| Llama 3.1 8B, addition | 0,988 | 0,990 | 0,987 | 0,985 | 0,996 | 0,997 | 0,998 | 0,999 | 1,000 |
| Llama 3.1 8B, subtraction | 0,991 | 0,994 | 0,988 | 0,990 | 0,995 | 0,998 | 0,999 | 1,000 | 1,000 |
| Llama 3.1 8B, ARC Easy | 0,989 | 1,005 | 0,993 | 0,996 | 0,995 | 0,986 | 0,987 | 0,998 | 1,000 |
| Llama 3.1 8B, ARC Challenge | 0,999 | 1,002 | 0,979 | 1,010 | 0,977 | 0,990 | 0,979 | 0,994 | 0,999 |

La model card tambien indica que `abs-False` escala la fidelidad hasta 12 en GPT-2, entre 6 y 10 en Qwen2.5-0.5B, entre 6 y 7 en Gemma 2 2B y entre 8 y 12 en Llama 3.1 8B (los valores por tamano de esta variante no se incluyen completos en la informacion proporcionada).

## Requisitos de hardware

- El artefacto ocupa 0,1 GB en disco; no requiere GPU para almacenarse.
- Para evaluar los circuitos de GPT-2 small (124M aproximadamente) basta una CPU o una GPU consumer de gama baja.
- Qwen2.5-0.5B y Gemma 2 2B caben en GPUs consumer (por ejemplo, RTX 3060/4070 en precision fp16 con margen); Llama 3.1 8B en fp16 necesita del orden de 16 GB de VRAM, por lo que encaja en RTX 4090 (24 GB) o A100/H100, y en consumer de 16-24 GB con cuantizacion.
- Descargas registradas: 151; likes: 1.
- Opciones de despliegue: la model card solo documenta la libreria `conewise` y el codigo incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros conjuntos de circuitos en la informacion disponible. Como referencia de la misma tarea, la model card cita el paper de circuitos de IOI (arXiv:2211.00593), cuyas 26 cabezas descritas coinciden parcialmente con el circuito de GPT-2 publicado aqui (13 de 13 cabezas incluidas en ese conjunto).

| Alternativa | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `samartho4/conewise-mib-circuits` | Circuitos a nivel de arista para MIB | 4 modelos, 12 parejas modelo-tarea, 9 tamanos | Apache 2.0 | Hugging Face |
| Circuitos de IOI de arXiv:2211.00593 | Cabezas y MLP identificados para GPT-2 en IOI | 1 modelo, 1 tarea | No disponible | Paper |
| Otros metodos de descubrimiento de circuitos (mencionados en los papers de referencia) | Comparativas no disponibles | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para inferencia de texto ni como sustituto de los modelos base.
- Generalizacion limitada: la propia model card advierte que, sobre otros nombres y frases, un circuito tan pequeno pierde parte del efecto, y que determinar cuantas conexiones bastan para cada frase es un reto abierto (carpeta `challenge` del repositorio).
- Las tareas de eleccion multiple solo se evaluan con 50 prompts, por lo que los intervalos de confianza son mas anchos (por ejemplo, Qwen2.5-0.5B multiple choice: 0,0010 con intervalo de 0,0008 a 0,0029).
- La variante `abs-False` no representa el comportamiento real del modelo (amplifica la conducta por encima de el); usarla como explicacion del modelo induce a error.
- La licencia Apache 2.0 aplica al artefacto; el uso de los modelos base subyacentes (GPT-2, Qwen2.5, Gemma 2, Llama 3.1) queda sujeto a sus respectivas licencias, algunas con condiciones adicionales (por ejemplo, Llama).
- Idiomas soportados, cuantizacion y formato exacto de los ficheros de circuitos no estan documentados en la informacion disponible.
- El artefacto es reciente (creado el 27 de diciembre de 2026) y cuenta con 151 descargas y 1 like, por lo que la validacion externa de la comunidad es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samartho4/conewise-mib-circuits
- Leaderboard del benchmark MIB: https://huggingface.co/spaces/mib-bench/leaderboard
- Libreria conewise en GitHub: https://github.com/samartho4/conewise
- Reto de circuitos compactos: https://github.com/samartho4/conewise/tree/main/challenge
- Paper de circuitos de IOI: https://arxiv.org/abs/2211.00593
- Referencias adicionales citadas en los tags: arXiv:2504.13151, arXiv:2310.10348, arXiv:2403.17806
- Figuras de fidelidad: https://huggingface.co/samartho4/conewise-mib-circuits/resolve/main/figures/faithfulness-light.png y https://huggingface.co/samartho4/conewise-mib-circuits/resolve/main/figures/faithfulness-dark.png
- Diagrama de circuito de ejemplo: https://raw.githubusercontent.com/samartho4/conewise/main/docs/img/circuit-light.svg y https://raw.githubusercontent.com/samartho4/conewise/main/docs/img/circuit-dark.svg
