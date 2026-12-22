# TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark

## Resumen

Este repositorio no contiene un modelo, sino un benchmark reproducible de inferencia local del modelo Muse Glimmer 1.5 de 30B en su variante abliterated cuantizada a 4 bits (QAD-INT4) para MLX, ejecutado sobre un Apple M5 Max con 128 GB de memoria unificada. Lo publica el usuario TomatoFrank y documenta el rendimiento de oMLX 0.8.7 (y posteriormente 0.8.8) con y sin un drafter de decodificacion especulativa denominado DFlash-2.

El hallazgo principal es una mejora de 2,53x en el throughput mediano de decodificacion al activar DFlash (de 24,66 a 62,49 tokens/s), con una reduccion del 36,1% en el TTFT y sin regresion apreciable de precision en el subconjunto emparejado de 30 items. Con oMLX 0.8.8 se alcanzan 77,38 tokens/s. Los pesos del modelo objetivo y del drafter se publican en repositorios separados; aqui solo se incluyen scripts, resultados y artefactos de reproducibilidad.

Su relevancia radica en que aporta datos medidos y verificables (con manifiestos SHA-256) sobre decodificacion especulativa en silicio de Apple, un area con poca documentacion publica rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura del modelo objetivo) |
| Parametros totales | 30B (segun el nombre del modelo objetivo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAD-INT4 nativo, MLX 4-bit affine, group size 64 |
| Idiomas soportados | no disponible (los workloads del benchmark incluyen prosa en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (repositorio de benchmark; los pesos estan en repositorios separados) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo objetivo ni sobre su proceso de entrenamiento en la informacion disponible. El repositorio documenta unicamente el entorno de inferencia: runtime oMLX 0.8.7 (commit `70b48f6a02321430db2276d0fd7d0454724db2a0`), hardware Apple M5 Max con 18 nucleos de CPU, 40 nucleos de GPU y 128 GB de memoria unificada, sobre macOS 26.5.1.

La innovacion tecnica destacada es el uso de un drafter DFlash-2 para decodificacion especulativa, con revision fijada (`dc2988fdaf882d71c08d2e9e3ec186c68cf1a207`). El modelo objetivo es un derivado comunitario abliterated, no el checkpoint oficial de Meta, y el autor advierte explicitamente de que los resultados no deben atribuirse a Meta ni presentarse como benchmarks oficiales.

## Capacidades

- Generacion de texto en prosa (evaluada con prosa en chino).
- Generacion de codigo Python.
- Generacion de JSON estructurado.
- Razonamiento matematico de nivel escolar (evaluado con GSM8K).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple (evaluado con ARC-Easy).
- Decodificacion especulativa mediante drafter DFlash-2, con ganancias dependientes del workload.
- Modo de razonamiento configurable mediante `reasoning_effort` (el benchmark usa `low`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de decodificacion especulativa en Apple Silicon: el repositorio sirve como protocolo reproducible para medir el impacto de un drafter DFlash-2 sobre un modelo de 30B cuantizado a 4 bits, con comparacion A/B controlada y hashes de respuesta.
- Despliegue local de un modelo de 30B en un MacBook Pro: los datos de TTFT (0,545 s) y throughput (64,81 tokens/s en la confirmacion final) permiten dimensionar si el modelo cumple requisitos de latencia en un equipo con 128 GB de memoria unificada.
- Generacion de codigo asistida en local: el workload de Python alcanza 64,61 tokens/s medianos, adecuado para autocompletado y generacion de funciones en entornos sin GPU dedicada.
- Generacion de JSON para pipelines de datos: con 65,47 tokens/s y salida estructurada, el modelo es viable para extraccion y transformacion de datos en local.
- Resolucion de problemas matematicos: el workload de matematicas alcanza 99,95 tokens/s y un 96,67% de precision en 30 items de GSM8K, util para tutoria o verificacion aritmetica.
- Validacion de calidad tras cuantizacion: el protocolo de evaluacion (GSM8K y ARC-Easy con extraccion uniforme de respuestas) permite comprobar si una cuantizacion INT4 introduce regresiones frente al modelo sin cuantizar.
- Reproduccion de entornos de inferencia: los manifiestos SHA-256 y las revisiones fijadas permiten auditar exactamente que artefactos produjeron cada resultado.

## Benchmarks y rendimiento

Comparacion A/B controlada (DFlash desactivado frente a activado, medianas agrupadas sobre 24 peticiones):

| Metrica | DFlash off | DFlash on (dos rondas) | Mejora |
|---|---:|---:|---:|
| Throughput mediano de decodificacion | 24,66 tok/s | 62,49 tok/s | 2,53x |
| TTFT mediano | 0,895 s | 0,572 s | 36,1% menor |
| Tiempo total mediano por peticion | 10,595 s | 4,360 s | 2,43x |

Confirmacion final con un solo modelo cargado: 64,81 tok/s de throughput mediano, 0,545 s de TTFT y 4,180 s de tiempo total mediano. Con oMLX 0.8.8 se alcanzan 77,38 tok/s (+19,4% sobre la linea base de 0.8.7).

Throughput mediano por workload en la ejecucion final:

| Workload | Throughput mediano | TTFT mediano |
|---|---:|---:|
| Prosa en chino | 33,53 tok/s | 0,52 s |
| Codigo Python | 64,61 tok/s | 0,55 s |
| Generacion de JSON | 65,47 tok/s | 0,56 s |
| Matematicas | 99,95 tok/s | 0,56 s |

Calidad con DFlash activado:

| Dataset | Items | Correctos | Precision |
|---|---:|---:|---:|
| GSM8K | 30 | 29 | 96,67% |
| ARC-Easy | 50 | 48 | 96,0% |

En el subconjunto emparejado de 30 items (10 de GSM8K y 20 de ARC-Easy) con DFlash activado y desactivado no se observo regresion de precision. El protocolo usa `temperature=0`, `max_tokens=256` en rendimiento y `max_tokens=384` en calidad, con peticion de calentamiento previa e IDs unicos para evitar reutilizacion de cache.

## Requisitos de hardware

- Hardware de referencia: Apple M5 Max con 18 nucleos de CPU, 40 nucleos de GPU y 128 GB de memoria unificada. No se indica el consumo de memoria del modelo ni si cabe en configuraciones menores.
- El modelo objetivo tiene 30B parametros en cuantizacion 4-bit, lo que situa el peso aproximado en torno a 15-18 GB, aunque el repositorio no publica la cifra exacta.
- No se documentan requisitos para GPU NVIDIA ni AMD; el benchmark es exclusivo de Apple Silicon con MLX.
- Runtime: oMLX 0.8.7 y 0.8.8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 0,545 s de TTFT mediano y 64,81 tok/s (0.8.7) o 77,38 tok/s (0.8.8) en la configuracion seleccionada.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparaciones con otros modelos; solo compara configuraciones del mismo modelo (DFlash activado frente a desactivado) y versiones del runtime (oMLX 0.8.7 frente a 0.8.8).

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es exclusivamente un benchmark y un conjunto de artefactos de reproducibilidad.
- El modelo objetivo es un derivado comunitario abliterated, no el checkpoint oficial de Meta. Los resultados no deben atribuirse a Meta ni presentarse como benchmarks oficiales.
- Las ganancias de DFlash dependen del workload: la prosa larga en chino se beneficia mucho menos (33,53 tok/s) que la salida estructurada y las matematicas (65,47 y 99,95 tok/s).
- La evaluacion de calidad se limita a 30 items de GSM8K y 50 de ARC-Easy, una muestra pequena que no permite conclusiones robustas sobre capacidad general.
- El benchmark usa `reasoning_effort=low` y `temperature=0`, por lo que los resultados no reflejan el comportamiento en modo de razonamiento alto ni con muestreo estocastico.
- La comparacion final de un solo modelo usa un estado de carga distinto del baseline controlado y se reporta como confirmacion, no se mezcla en el calculo de la mejora.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del modelo.
- La licencia apache-2.0 se aplica al repositorio de benchmark; no se especifica la licencia de los pesos del modelo objetivo en la informacion disponible.

## Enlaces

- Repositorio de benchmark: https://huggingface.co/TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark
- Modelo objetivo: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit
- Drafter DFlash-2: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Informe en chino: README_zh-CN.md (dentro del repositorio)
- Informes de oMLX 0.8.8: benchmarks/omlx-0.8.8/README.md y benchmarks/omlx-0.8.8/README_zh-CN.md
- Revision oficial de pesos A8: benchmarks/a8-dflash-recheck/README.md
