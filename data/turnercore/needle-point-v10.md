# turnercore/needle-point-v10

## Resumen

Needle Point V10 es un artefacto de inferencia autocontenido en formato propietario `.np` publicado por el usuario turnercore bajo el identificador `turnercore/needle-point-v10`. Se distribuye como una release intermedia de produccion aprobada por el propietario y esta disenado exclusivamente para inferencia con PyTorch sobre CPU, con pesos en FP32 y decodificacion restringida estricta. No es un modelo de proposito general al uso: su model card lo describe como un sistema orientado a la seleccion de acciones y herramientas (tool calling) con un corpus de evaluacion sellado y privado.

El paquete publico pesa aproximadamente 0,1 GB (el artefacto `automaticity-v10.np` ocupa 105.775.104 bytes) e incluye unicamente el modelo y los manifiestos de release; el corpus de evaluacion se almacena por separado en un repositorio de datos privado. La release ha sido saneada: se eliminaron 4.900 filas de comportamiento con sus vectores de `retrieval.vectors` y `retrieval.meta`, dejando solo 52 filas de herramientas. Los pesos y el resto de secciones son identicos byte a byte a la release original.

Su relevancia actual es limitada y muy especifica: se trata de un artefacto experimental con fallos declarados en sus propias puertas de evaluacion (no-op exact al 99,322% frente al 100% exigido, y latencias p95/p99 que superan el umbral de 500 ms). La ficha refleja fielmente lo que el autor declara, sin extrapolaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto `.np` para inferencia en PyTorch CPU; atencion manual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32, sin cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.np` (artefacto propietario Needle Point), pesos FP32 |
| Tamano del artefacto | 105.775.104 bytes (~0,1 GB) |
| Runtime | PyTorch CPU only, batch-one, hilos intra-op 1-4 (canonico 4), inter-op fijo a 1 |
| Decodificacion | decodificacion restringida estricta, politica fail-closed (`fallbacks=[]`) |
| SHA-256 del artefacto | `11ce253e9c6e93fd14148b66c8831675a3436409e061828e7fccc0a544e80b92` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un modelo recurrente o una variante hibrida, ni se indican el numero de capas, dimensiones ocultas o cabezas de atencion. Lo unico declarado es que la inferencia se realiza con PyTorch sobre CPU, con pesos en FP32 y atencion implementada de forma manual, lo que sugiere una implementacion de referencia sin kernels optimizados ni aceleracion por GPU.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La informacion de procedencia se limita a hashes: un commit de entrenamiento upstream (`ffb1c5144c5a16cb8ec650dbc8a6f6fd3854f8f2`), un SHA-256 del modelo base publico de Needle y un SHA-256 del tokenizer. El bundle fue saneado el 2026-11-05 eliminando 4.900 filas de comportamiento con sus vectores, conservando 52 filas de herramientas. Los manifiestos `.manifest.json` describen la build original (SHA-256 `13966196b2efff5ca6bf5cefc19127dfad56e261f937e7f9684f8f12a6639672`), que no es publica.

Como innovacion tecnica destacable, la release apuesta por decodificacion restringida estricta con politica fail-closed (sin fallbacks) y batch-one, orientada a garantizar salidas conformes a esquema en entornos de CPU. Las rutas nativas C++/HIP y ROCm estan cuarentenadas y no se consideran opciones de produccion ni fallbacks para esta release.

## Capacidades

- Generacion de texto condicionada a un esquema estricto, con validacion de esquema declarada (1.050/1.050 filas validas en la evaluacion FINAL-BENCH).
- Seleccion de acciones y herramientas (tool calling): la evaluacion reporta exactitud de herramienta del 94,231% (294/312) y exactitud semantica completa de accion del 85,897% (268/312).
- Deteccion de no-op (no ejecutar accion cuando no procede): 733/738 aciertos (99,322%), con 5 sobrellamadas no-op.
- Decodificacion restringida estricta: las salidas se fuerzan a un esquema predefinido, lo que reduce la variabilidad pero limita la generacion libre.
- Sin capacidades declaradas de vision, audio, modo thinking ni razonamiento multi-paso mas alla de la seleccion de herramienta.
- Capacidades multilingues: no disponibles; la model card no declara idiomas soportados.

## Casos de uso

- Enrutamiento de herramientas en agentes de CPU: el modelo puede decidir que herramienta invocar y con que argumentos en un pipeline con esquema fijo, aprovechando la decodificacion restringida para garantizar salidas parseables. Adecuado por su exactitud de herramienta del 94,231%, aunque con margen de mejora en la exactitud semantica de accion.
- Clasificacion de intencion con rechazo explicito: su capacidad de no-op (99,322%) permite usarlo como filtro previo que decida si una peticion requiere accion o no, reduciendo llamadas innecesarias en sistemas de automatizacion.
- Prototipado de asistentes de automatizacion en entornos sin GPU: al ejecutarse solo en CPU con un artefacto de ~0,1 GB, es viable en portatiles y servidores modestos para pruebas de concepto.
- Validacion de pipelines de tool calling: util como referencia para comparar esquemas de decodificacion restringida y medir tasas de sobrellamada y de fallo de esquema en un entorno controlado.
- Sistemas con requisitos de reproducibilidad: los hashes de artefacto, tokenizer y manifiestos permiten verificar la integridad de la build en despliegues auditables.
- Investigacion sobre latencia en CPU: la matriz de latencia publicada (p50 344,667 ms, p95 1.733,279 ms, p99 1.849,877 ms con cuatro hilos) sirve como linea base para optimizar prefill y decode en PyTorch CPU.

## Benchmarks y rendimiento

Resultados declarados en la evaluacion one-shot V10 FINAL-BENCH:

| Metrica | Resultado | Umbral exigido | Estado |
|---|---|---|---|
| Esquema valido | 1.050/1.050 | no declarado | correcto |
| Exactitud semantica completa de accion | 268/312 (85,897%) | no declarado | informativo |
| Exactitud de herramienta | 294/312 (94,231%) | no declarado | informativo |
| No-op exact | 733/738 (99,322%) | 100% | fallido |
| Sobrellamadas no-op | 5 | 0 | fallido |
| Fallos totales | 49 (44 de accion, 5 no-op) | no declarado | informativo |

Latencia en host objetivo (matriz congelada, cuatro hilos CPU canonicos, colas en caliente):

| Percentil | Matriz congelada | Run FINAL sellado (identidad separada) |
|---|---|---|
| p50 | 344,667 ms | 416,886 ms |
| p95 | 1.733,279 ms | 1.980,465 ms |
| p99 | 1.849,877 ms | 3.051,189 ms |

La matriz de latencia fallo su umbral bruto de `<500 ms` en p50/p95/p99; la excepcion de latencia aprobada por el propietario es solo de latencia y no reescribe estos fallos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el runtime declarado es exclusivamente PyTorch sobre CPU.
- GPU: no soportadas en esta release; las rutas nativas C++/HIP y ROCm estan cuarentenadas y no son opciones de produccion ni fallbacks.
- Memoria del sistema: el artefacto ocupa ~0,1 GB en disco; el consumo de RAM en inferencia no se declara.
- CPU: hilos intra-op exactamente 1, 2, 3 o 4 (canonico y por defecto 4); hilos inter-op fijos a 1.
- Despliegue: unicamente el runtime Needle Point con PyTorch CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 344,667 ms, p95 1.733,279 ms y p99 1.849,877 ms con cuatro hilos en la matriz congelada; el run FINAL sellado registro 416,886 / 1.980,465 / 3.051,189 ms. Throughput no disponible (inferencia batch-one).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (artefactos de tool calling en formato propietario para CPU), ni datos de rendimiento de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Release intermedia: el autor declara explicitamente que no es una afirmacion de que las puertas obligatorias se hayan superado.
- No-op exact fallido: 99,322% frente al 100% exigido, con 5 sobrellamadas no-op frente al objetivo de 0.
- Fallos de accion: 44 fallos de accion y 5 de no-op, 49 en total.
- Latencia fuera de umbral: p95 y p99 superan ampliamente los 500 ms exigidos, con colas de hasta 3.051,189 ms en el run FINAL sellado.
- Corpus de evaluacion privado y no publico, por lo que los resultados no son verificables de forma independiente.
- Bundle saneado: se eliminaron 4.900 filas de comportamiento y sus vectores; solo quedan 52 filas de herramientas, lo que puede degradar el comportamiento en dominios no cubiertos.
- Idiomas soportados no declarados; riesgo de comportamiento deficiente fuera del idioma de entrenamiento, que tampoco se especifica.
- Sin datos de sesgos ni de tasas de alucinacion; al usar decodificacion restringida, el riesgo se desplaza a errores de seleccion de accion y de argumentos.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de documentacion sobre el corpus de entrenamiento y los pesos originales impide evaluar riesgos de propiedad intelectual o de datos.
- No apto para produccion en GPU ni para cargas concurrentes: la validacion de concurrencia en produccion queda pendiente segun el autor, y el runtime es batch-one.
- Trabajo pendiente declarado: mejorar la discriminacion de no-op, reducir fallos de accion, bajar la latencia de prefill y decode en CPU, y completar la paridad real FP32/upstream-JAX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turnercore/needle-point-v10
- Documentacion de release: `docs/V10_RELEASE.md` dentro del repositorio del modelo
- Repositorio de datos privado con el corpus sellado: referenciado en el registro de release, no publico
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
