# noemacee/coilstellaration-v19-ctbv-opt

## Resumen

`coilstellaration-v19-ctbv-opt` es un solver ONNX de forma fija (`fixed_shape`) para el diseno de bobinas de stellarators, publicado por el usuario `noemacee` bajo licencia MIT. No es un modelo de lenguaje: es un pipeline de inferencia especializado que sustituye la propuesta de Stage-0 y la comprobacion densa de factibilidad del modelo base `NannaQin123/coilstellaration-ctbv-fixed` por un inicializador neuronal equivariante (`coil_equiv_v19`) de aproximadamente 0,34 ms y una puerta de factibilidad en dos etapas (`16x16 -> 30x30`).

El pipeline combina tres bloques: una propuesta neuronal equivariante seguida de un prefiltro `16x16` (`P=24`), una verificacion densa `30x30` (`P=40`) que solo se ejecuta si el prefiltro pasa, y un fallback de Levenberg-Marquardt (`If[499]`) heredado del modelo base cuando Stage-0 no supera la comprobacion. El modelo tiene 5.306.298 parametros y un tamano de repositorio de 0,1 GB.

Su relevancia radica en la reduccion de latencia frente al baseline: en el benchmark local del autor (`eval_local.py --n 20`, CPU de 1 hilo con `taskset -c 0`) reporta 166,408 ms de media frente a 220,652 ms del modelo base, un -24,6 %, manteniendo `strict=1.0000` en los conjuntos loose, medium y tight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX `fixed_shape`: inicializador neuronal equivariante (`coil_equiv_v19`) + puerta de factibilidad en dos etapas (`chk16 -> chk30`) + fallback Levenberg-Marquardt (`If[499]`) |
| Parametros totales | 5.306.298 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un grafo ONNX de forma fija que encapsula un solver de optimizacion para bobinas de stellarator. La Stage 0 combina `coil_equiv_v19`, un inicializador neuronal equivariante que produce una propuesta en torno a 0,34 ms, con un prefiltro de factibilidad `16x16` (`P=24`). Si el prefiltro pasa, se ejecuta la confirmacion densa `chk30` a `30x30` (`P=40`) con margenes de factibilidad `1.045 / 1.045 / 0.92 / 0.86`. Si Stage-0 no supera la comprobacion, el grafo deriva al fallback de Levenberg-Marquardt (`If[499].else_branch`), una cascada LM heredada de `NannaQin123/coilstellaration-ctbv-fixed`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o ejemplos, la composicion de los datos ni sobre el uso de tecnicas de ajuste como RLHF o DPO. La unica innovacion tecnica documentada es la sustitucion de la propuesta Stage-0 y de la comprobacion densa del modelo base por el inicializador equivariante y la puerta jerarquica `chk16 -> chk30`, que evita ejecutar la verificacion costosa cuando el prefiltro ya descarta la propuesta. La atribucion del autor indica que `coil_equiv_v19` y la puerta `chk16 -> chk30` son originales, mientras que el subgrafo de fallback LM deriva del modelo base bajo licencia MIT.

## Capacidades

- Resolucion de factibilidad de bobinas de stellarator mediante un pipeline ONNX de forma fija.
- Propuesta inicial rapida mediante el inicializador neuronal equivariante `coil_equiv_v19` (~0,34 ms).
- Prefiltrado de factibilidad a `16x16` (`P=24`) y confirmacion densa a `30x30` (`P=40`) con margenes `1.045 / 1.045 / 0.92 / 0.86`.
- Fallback automatico a una cascada de Levenberg-Marquardt (`If[499]`) cuando Stage-0 no pasa.
- Ejecucion en CPU de un solo hilo (el benchmark del autor se realizo con `taskset -c 0`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de factibilidad de bobinas en pipelines de diseno de stellarators: el modelo actua como puerta rapida que descarta propuestas inviables en Stage-0 antes de invocar el solver LM completo, reduciendo el coste computacional por candidato.
- Optimizacion de bucles de busqueda de configuraciones: al ejecutarse en CPU de un solo hilo con latencias de 144-192 ms segun dificultad, puede integrarse en barridos masivos de parametros sin requerir GPU.
- Servicio de inferencia en entornos con recursos limitados: el formato ONNX de forma fija y los 5,3 M de parametros permiten desplegarlo en contenedores ligeros o nodos de computo sin acelerador.
- Verificacion en dos niveles como patron de filtrado: el esquema `chk16 -> chk30` sirve de referencia para disenar puertas jerarquicas en otros solvers donde la comprobacion densa es el cuello de botella.
- Integracion como componente de un solver mayor: el fallback LM (`If[499]`) permite sustituir solo la etapa de propuesta de un pipeline existente basado en `coilstellaration-ctbv-fixed` sin reescribir el resto.
- Benchmarking de latencia en CPU: el modelo incluye un script de evaluacion local (`eval_local.py --n 20`) con conjuntos loose, medium y tight, util para comparar variantes de solver en la misma maquina.

## Benchmarks y rendimiento

Datos del benchmark local publicado por el autor (`eval_local.py --n 20`, CPU de 1 hilo con `taskset -c 0`):

| Conjunto | n | strict | Tiempo (ms) |
|---|---|---|---|
| Overall | 60 | 1.0000 | 166.408 |
| loose | 20 | 1.0000 | 162.437 |
| medium | 20 | 1.0000 | 192.436 |
| tight | 20 | 1.0000 | 144.351 |

| Modelo | Parametros | strict | Tiempo (ms) |
|---|---|---|---|
| `coilstellaration-v19-ctbv-opt` | 5.306.298 | 1.0000 | 166.408 |
| `NannaQin123/coilstellaration-ctbv-fixed` (baseline) | 7.728.821 | 1.0000 | 220.652 |

El autor reporta tambien `soft0.9=1.0000` y `mean=1.0000` en el conjunto overall, y una reduccion de latencia del -24,6 % frente al baseline en la misma maquina. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo se ejecuta en CPU. El repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: no se documenta ninguna; el benchmark del autor se realizo en CPU de un solo hilo (`taskset -c 0`).
- Cabe en consumer GPU: si, aunque no es necesario; el grafo ONNX puede ejecutarse en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) sobre el grafo `fixed_shape`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: 166,408 ms de media por caso en overall (162,437 ms en loose, 192,436 ms en medium, 144,351 ms en tight) en CPU de un solo hilo; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | strict | Tiempo (ms) | Licencia |
|---|---|---|---|---|---|
| `coilstellaration-v19-ctbv-opt` | 5.306.298 | Inicializador equivariante + puerta `chk16 -> chk30` + fallback LM | 1.0000 | 166.408 | MIT |
| `NannaQin123/coilstellaration-ctbv-fixed` | 7.728.821 | Stage-0 propuesta + comprobacion densa + cascada LM | 1.0000 | 220.652 | MIT |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (diseno de bobinas de stellarator); no es utilizable fuera de ese ambito.
- No se documentan sesgos, pero al ser un modelo numerico entrenado para un problema de optimizacion concreto, su comportamiento fuera de la distribucion de entrenamiento no esta caracterizado.
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo equivalente es la produccion de propuestas que pasan el prefiltro `chk16` pero requieren la confirmacion densa `chk30` o el fallback LM.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el subgrafo de fallback LM deriva de `NannaQin123/coilstellaration-ctbv-fixed` (MIT), por lo que deben respetarse las atribuciones correspondientes.
- El benchmark reportado es local del autor (`n=20` por conjunto, 60 en total) y en CPU de un solo hilo; no hay validacion independiente ni resultados en GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline ni idiomas, lo que limita la evidencia externa sobre su robustez en produccion.
- El grafo es `fixed_shape`, por lo que no admite formas de entrada dinamicas sin reexportacion.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-v19-ctbv-opt
- Modelo base citado en la model card: `NannaQin123/coilstellaration-ctbv-fixed` (no se proporciona URL directa en la informacion disponible)
