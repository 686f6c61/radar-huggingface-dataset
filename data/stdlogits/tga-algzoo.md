# stdlogits/tga-algzoo

## Resumen

`stdlogits/tga-algzoo` es una coleccion de gemelos ("twins") con igualdad de parametros de los 116 modelos del AlgZoo del Alignment Research Center (ARC), un banco de modelos diminutos entrenados en tareas algoritmicas (`2nd_argmax`, `argmedian`, `median`, `longest_cycle`) como objetivos para interpretabilidad mecanistica. Para cada celda de la rejilla de ARC (tamano oculto x longitud de secuencia) el repositorio publica un modelo TGA (Triply Gated Attention) mas SwiGLU de dos capas, con el numero de parametros mas cercano al de ARC y un token de lectura, entrenado con 5 semillas.

La relevancia es metodologica, no de producto: TGA aplica SiLU a queries y keys, las normaliza y compuerta la salida de cada cabeza con una sigmoide, de modo que las puntuaciones y escrituras de atencion quedan en una base privilegiada y son mas faciles de descompilar. Cada semilla se publica con su propia traduccion simbolica y una verificacion de acuerdo frente a la red original, lo que convierte al repositorio en un banco de pruebas para estudiar hasta que profundidad se puede reducir una red a una formula o a un puntero.

No es un modelo de lenguaje: no tiene tokenizador de texto natural, ni contexto conversacional, ni capacidades multilingues. Los pesos son de juguete (decenas de parametros por celda) y el repo ocupa 0.0 GB. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atencion con Triply Gated Attention (TGA) + SwiGLU, 2 capas, con token de lectura |
| Parametros totales | No disponible como cifra unica; por celda entre 64 y ~100+ parametros (p. ej. 64, 68, 72, 76, 80, 88, 96 en `2nd_argmax` con hidden 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; depende de la celda `n` (longitud de secuencia de la tarea, de 2 a ~10 en las celdas listadas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, precision no documentada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entradas son secuencias numericas de tareas algoritmicas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Cada gemelo es un transformer de dos capas con atencion TGA: SiLU sobre queries y keys, normalizacion de ambas y una compuerta sigmoide por cabeza sobre la salida de atencion, seguida de un bloque SwiGLU. El modelo incluye un token de lectura que produce la respuesta de la tarea. La correspondencia con ARC es por numero de parametros (ratio logaritmico mas cercano), no por datos: los gemelos ven 20,5 millones de secuencias cada uno (10.000 pasos x 2.048), frente a 2^30 secuencias de los modelos de ARC. Cada celda se entrena con 5 semillas y el "twin" de la celda es la mejor semilla (mayor precision, o menor RMSE en `median`). Celdas vecinas que colapsan a la misma configuracion TGA comparten ejecuciones.

El entrenamiento es supervisado sobre las tareas sinteticas del AlgZoo (`2nd_argmax`, `argmedian`, `median`, `longest_cycle`), sin RLHF ni DPO. La innovacion tecnica es la descompilacion en escalera: cada gemelo se reduce a traves de 6 niveles de sustitutos (red completa, capa 0 sin posicion, estados de token, puntero o estado de un salto, ridge, forma cerrada) y cada nivel se valida contra las respuestas de la red (entradas aleatorias en tareas de puntero, todas las entradas en `longest_cycle`). Se considera fiel un nivel con acuerdo >= 97%, o en `median` un RMSE no mayor que el error propio de la red, acotado entre 0,01 y 0,05.

## Capacidades

- Resolucion de tareas algoritmicas sinteticas sobre secuencias numericas: `2nd_argmax`, `argmedian`, `median` y `longest_cycle`.
- Salida de una respuesta por secuencia mediante token de lectura; en `median` la salida es un valor continuo evaluado por RMSE.
- Traduccion simbolica integrada: cada semilla incluye un programa `program.py` en numpy independiente cuando la descompilacion alcanza profundidad 5 (forma cerrada).
- Verificacion de fidelidad: cada nivel de descompilacion viene acompanado de una medida de acuerdo con la red.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, vision, audio ni dialogo.
- No hay capacidades multilingues: las entradas no son texto natural.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar los gemelos como pares controlados frente a los RNN ReLU de ARC para medir si una arquitectura con base privilegiada en atencion es mas descompilable que una recurrente en la misma tarea y tamano.
- Validacion de descompiladores automaticos: el repositorio ofrece ground truth (red original, semillas, niveles de fidelidad) para comprobar si una herramienta de decompilacion encuentra la formula o el puntero correctos.
- Estudio de leyes de escala en tareas algoritmicas: la rejilla de tamano oculto x longitud de secuencia permite trazar curvas de precision frente a parametros con 5 semillas por celda para estimar varianza de entrenamiento.
- Analisis de semillas y estabilidad: al publicar todas las semillas con su propia descompilacion, se puede medir cuanto varia la estructura simbolica aprendida entre inicializaciones (por ejemplo, celdas donde solo algunas semillas alcanzan profundidad >= 4).
- Benchmark de metodos de reduccion de circuitos: los niveles 1 a 5 (capa 0 sin posicion, estados de token, puntero, ridge, forma cerrada) sirven como escalera de dificultad creciente para comparar tecnicas de abstraccion.
- Docencia y reproduccion: modelos de decenas de parametros que caben en CPU y se entrenan en minutos permiten reproducir experimentos de interpretabilidad en entornos sin GPU.
- Audicion de afirmaciones sobre atencion: comprobar experimentalmente si la compuerta sigmoide y la normalizacion de queries/keys facilitan la lectura de puntuaciones de atencion en un regimen de parametros minimo.

## Benchmarks y rendimiento

Los datos publicados son de precision por celda frente a los modelos de ARC (no hay MMLU, HumanEval ni GSM8K, que no aplican). Resumen agregado de la model card:

| Tarea | Celdas | Twin >= ARC | De ellas, igualadas en parametros (<= 1,25x) | Mejor semilla con profundidad >= 4 | Alguna semilla con profundidad >= 4 |
|---|---:|---:|---:|---:|---:|
| `2nd_argmax` | 56 | 32 | 15 de 29 | 18 | 20 |
| `argmedian` | 20 | 13 | 8 de 12 | 1 | 4 |
| `median` | 20 | 10 | 4 de 12 | 5 | 8 |
| `longest_cycle` | 20 | 16 | 12 de 16 | 0 | 0 |

Ejemplos de celdas de `2nd_argmax` (hidden de ARC, n, parametros ARC, parametros twin, mejor semilla, ARC, profundidad, fidelidad):

| Celda | ARC hidden | n | Params ARC | Params twin | Mejor semilla | ARC | Profundidad | Fidelidad |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| `zoo_2nd_argmax_h2_n2` | 2 | 2 | 10 | 64 | 100,0% | 100,0% | ridge (5/5) | 99,95% |
| `zoo_2nd_argmax_h2_n3` | 2 | 3 | 12 | 68 | 93,3% | 41,0% | solo red (5/5) | - |
| `zoo_2nd_argmax_h2_n4` | 2 | 4 | 14 | 72 | 55,8% | 32,8% | solo red (5/5) | - |
| `zoo_2nd_argmax_h2_n6` | 2 | 6 | 18 | 80 | 39,4% | 26,9% | solo red (5/5) | - |
| `zoo_2nd_argmax_h3_n3` | 3 | 3 | 21 | 68 | 93,3% | 90,8% | solo red (5/5) | - |
| `zoo_2nd_argmax_h3_n4` | 3 | 4 | 24 | 72 | 55,8% | 43,3% | solo red (5/5) | - |

Patrones reportados: con igualdad de parametros los gemelos van por detras de los RNN de ARC sobre todo entre 70 y 130 parametros (`2nd_argmax` con hidden 6-8 y n >= 4, hasta 49 puntos; `argmedian` con hidden 8) y en `median` cuando el modelo de ARC es casi exacto. Van por delante en `argmedian` con hidden 16-32 y n >= 7 (hasta 45 puntos). Donde el gemelo minimo es mayor que el modelo de ARC, lidera hasta 52 puntos. `longest_cycle` se queda en profundidad 3 (puntero o estado de un salto) en todas las celdas.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los modelos tienen decenas de parametros y caben en CPU y en cualquier GPU.
- GPU recomendadas: no aplica; no se requiere GPU. Cualquier CPU es suficiente para inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU (incluso integradas); tambien en CPU.
- Opciones de despliegue: PyTorch (libreria declarada); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni tendria sentido por el tamano y el tipo de tarea.
- Latencia y throughput: no disponible; no se publican mediciones. El entrenamiento usa 10.000 pasos x 2.048 secuencias por gemelo, lo que sugiere coste muy bajo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/tga-algzoo` (este) | TGA + SwiGLU, 2 capas | ~64-100+ por celda | `2nd_argmax`, `argmedian`, `median`, `longest_cycle` | MIT | Hugging Face (repo `stdlogits/tga-algzoo`) |
| AlgZoo de ARC | RNN ReLU (3 tareas) y transformer de 2 capas solo atencion (`longest_cycle`) | 10-24+ por celda | Las mismas 4 tareas | No disponible en la informacion | GitHub `alignment-research-center/alg-zoo` |
| Gemelos de igualdad de parametros | Mismo concepto, distinta arquitectura | Ajustados por ratio logaritmico | Las mismas | MIT | Este repositorio |

No se dispone de comparativas con modelos de lenguaje ni con otros bancos de interpretabilidad en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto natural, no tiene tokenizador de texto, ni capacidades conversacionales, de codigo, matematicas generales o vision.
- Entrenamiento no igualado en datos: los gemelos ven 20,5 millones de secuencias frente a 2^30 de ARC, por lo que las diferencias de precision no aislan solo el efecto de la arquitectura.
- En celdas pequenas no existe gemelo TGA tan pequeno como el modelo de ARC (una TGA de dos capas con atencion necesita unos 64 parametros minimo); esas celdas se marcan y no son comparaciones justas en tamano.
- `longest_cycle` no supera la profundidad 3 en ninguna semilla: no hay forma cerrada ni reduccion ridge fiel para esa tarea en este banco.
- La fidelidad de las descompilaciones se define con umbrales (>= 97% de acuerdo, o RMSE acotado en `median`); no es una prueba formal de equivalencia.
- Riesgo de alucinacion no aplica en el sentido habitual, pero las salidas en tareas de puntero son probabilisticas y dependen de la semilla; la varianza entre semillas es alta en varias celdas (por ejemplo, `2nd_argmax` h2 n3: 64,8%-93,3%).
- Licencia MIT: permite uso comercial, pero el valor del artefacto es de investigacion; no hay garantias de idoneidad para produccion.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; no hay senales de mantenimiento ni de comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/tga-algzoo
- Repositorio del experimento (codigo, descompilador y hallazgos): https://github.com/stdlogits/tga-algzoo-experiment
- Documento de hallazgos citado (`docs/findings.md`, secciones 4, 5, 7 y 8): https://github.com/stdlogits/tga-algzoo-experiment/blob/main/docs/findings.md
- AlgZoo del Alignment Research Center: https://github.com/alignment-research-center/alg-zoo
