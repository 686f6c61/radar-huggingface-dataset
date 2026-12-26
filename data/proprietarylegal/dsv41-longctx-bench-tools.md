# ProprietaryLegal/dsv41-longctx-bench-tools

## Resumen

`ProprietaryLegal/dsv41-longctx-bench-tools` no es un modelo de lenguaje: es un paquete de herramientas de benchmark publicadas por PLI Labs (el brazo de investigacion abierta de Proprietary Legal Intelligence) para medir el rendimiento de DeepSeek-V4.1-Flash en configuraciones de dos nodos DGX Spark (GB10) mas un host x86 con RTX 3090 usadas como offload. Incluye utilidades para medir tiempos de peticion (TTFT, primer token visible, tokens entregados, tasa por stream y tasa agregada), contadores de decodificacion especulativa, interferencia de enlace directo RDMA, pruebas de aguja (needle) y comprobaciones de identidad de prefijo orientadas a la cache de prefijos.

El repositorio se publica como registro de metodo y esta marcado como retirado ("Retired"): forma parte de un build que ya no se ejecuta y se conserva como referencia metodologica. No incluye corpus ni registros de benchmark en bruto; el usuario debe aportar su propio corpus publico de CourtListener (opiniones y documentos RECAP) en formato JSONL para las pruebas de aguja y de prefijo. La relevancia actual es acotada: sirve para equipos que quieran reproducir o auditar la metodologia de evaluacion de contexto largo, decodificacion especulativa y cache de prefijos en despliegues multi-nodo con vLLM.

La ficha se publica bajo licencia Apache 2.0, con los tags de DeepSeek-V4.1-Flash, DGX Spark, GB10, vLLM, RDMA y legal-ai. No requiere dependencias externas para las herramientas de peticion, needle, prefix y control de enlace: basta la biblioteca estandar de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Tipo de artefacto | Paquete de herramientas de benchmark (no es un modelo de pesos) |
| Arquitectura | no disponible (herramientas en Python sobre API OpenAI-compatible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del servidor DeepSeek-V4.1-Flash evaluado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (codigo fuente Python; sin pesos) |

## Arquitectura y entrenamiento

El paquete no entrena ni distribuye un modelo. Su nucleo es `code/bench.py` y `code/bench/bench2.py`, que envian prompts emparejados a un servidor OpenAI-compatible y registran TTFT, primer token visible, desglose de razonamiento y respuesta, tokens entregados, contadores de decodificacion especulativa, tasa por stream, tasa agregada y tiempo de tarea. Ademas, mide los huecos entre eventos SSE que contienen contenido como temporizador de paso del lado del cliente, una correspondencia que depende de la implementacion del motor y requiere validacion independiente si el servidor empaqueta eventos.

El diseno metodologico separa los modos de fallo: los grupos frios usan sales (salts) frescas con texto de carga identico; los grupos calientes reutilizan sales y marcan la primera ejecucion de cebado como fria; los grupos concurrentes arrancan a la vez; y un caso mixto inicia streams en decodificacion antes de introducir un prefill largo y rechaza declarar solapamiento si esos streams ya han terminado. Las comprobaciones de aguja construyen haystacks a partir de texto publico de CourtListener (`opinions_cl.jsonl` y `filings_recap.jsonl`, ambos leidos por la herramienta), y las comprobaciones de prefijo requieren uso de tokens de cache y logprobs de token significativas, con validacion de que los arrays de logprobs estan poblados antes de interpretar el veredicto. Las herramientas dependientes de topologia (drivers de shell y auxiliares de enlace/observacion) conservan rutas y topologias especificas de despliegue que deben configurarse antes de usarse.

## Capacidades

- Medicion de tiempos de peticion: TTFT, primer token visible, desglose de tokens de razonamiento y de respuesta, tokens entregados y tiempo de tarea.
- Seguimiento de decodificacion especulativa: contadores de aceptacion y rechazo de borradores.
- Temporizacion de pasos del lado del cliente mediante huecos entre eventos SSE con contenido.
- Benchmarks concurrentes de prompts largos y de interferencia en enlace directo RDMA.
- Pruebas de aguja (needle) para distinguir fallos de recuperacion frente a contaminacion entre peticiones.
- Comprobaciones de identidad de prefijo para medir comportamiento de la cache de prefijos.
- Modos frio, caliente y mixto con control de sales (salts) y de solapamiento de prefill con decodificacion.
- Integracion con endpoints `/v1/models`, `/v1/chat/completions`, `/tokenize` y `/metrics` de un servidor OpenAI-compatible.
- Ejecucion solo con biblioteca estandar de Python para las herramientas de peticion, needle, prefix y control de enlace.
- Sistema de especificacion de carga configurable por JSON via la variable `DSV41_BENCH_SPEC_FILE` (claves `workloads`, `first`, `last`, `places`, `verbs`, `claims` y `paragraph`).

## Casos de uso

- Validacion de capacidad real de contexto ocupado: la herramienta ejecuta prompts con haystacks densos y registra conteos reales de prompt ocupado, permitiendo verificar si el limite anunciado se sostiene frente a tamanos efectivos de contexto.
- Auditoria de cache de prefijos en vLLM: con las comprobaciones de identidad de prefijo y el uso de tokens de cache, un equipo puede medir el efecto real de cambios en el layout de cache o en la planificacion del motor, comparando veredictos con logprobs pobladas.
- Evaluacion de decodificacion especulativa con borradores offloaded: al registrar contadores especulativos junto a TTFT y tasa de entrega, se puede cuantificar si un drafter en x86/RTX 3090 mejora el throughput sin penalizar la tasa agregada.
- Analisis de interferencia de enlace RDMA en topologias de dos nodos DGX Spark: el controlador de enlace dirige trafico de carga en una ventana aislada y separa el impacto sobre streams concurrentes del efecto de un prefill largo.
- Diagnostico de fallos de recuperacion vs contaminacion cruzada: las pruebas de aguja sobre corpus publico de CourtListener permiten atribuir un fallo a extravio del pasaje o a mezcla entre peticiones concurrentes, algo que un score de aguja aislado no distingue.
- Replicacion de experimentos publicados: con los hitos del 23 de octubre de 2026 en el archivo de fuentes, un equipo puede reproducir las condiciones de timing y carga de enlace documentadas en el informe de estado del proyecto.
- Verificacion de streams en produccion simulada: en ejecuciones mixtas, la herramienta rechaza declarar solapamiento si los streams de decodificacion ya finalizaron, evitando conclusiones falsas sobre paralelismo real entre prefill y decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto es una herramienta de evaluacion; los resultados numericos citados en la model card (hitos del 23 de octubre de 2026) no se reproducen en el repositorio y no se aportan cifras concretas.

## Requisitos de hardware

- No aplica para el paquete de herramientas: solo requiere Python 3 (biblioteca estandar) y conectividad a un servidor OpenAI-compatible con `/v1/models`, `/v1/chat/completions`, `/tokenize` y `/metrics`.
- La configuracion de referencia objetivo descrita en la model card es de dos nodos DGX Spark (GB10) mas un host x86 con GPUs RTX 3090 para offload; el propio paquete no especifica VRAM, latencia ni throughput.
- Para las pruebas de prefijo el servidor debe exponer uso de tokens de cache y logprobs de token significativas; si el motor no las emite, el veredicto no debe interpretarse.
- Opciones de despliegue soportadas: cualquier servidor OpenAI-compatible, con vLLM citado explicitamente en los tags y en los scripts del archivo fuente del 27 de octubre.
- VRAM, GPU recomendadas, latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Corpus incluido | Servidor objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| `dsv41-longctx-bench-tools` | Timing, especulativa, RDMA, needle y cache de prefijos | No | OpenAI-compatible (vLLM) | Apache 2.0 | Retirado, conservado como metodo |
| `dsv41-window-harness` | Arnés de medicion | No | OpenAI-compatible | no disponible | Repositorio enlazado |
| `dsv41-sampled-drafting` | Carga de redaccion muestreada | No | OpenAI-compatible | no disponible | Repositorio enlazado |
| `DGX 2X AmPLIfy` | Build vigente en dos DGX Spark con TP2 | no disponible | vLLM | no disponible | Vigente, reemplaza a este |

## Limitaciones y advertencias

- Artefacto retirado: la model card lo declara "Retired" y remite a `DGX 2X AmPLIfy` como build vigente; no conviene basar una produccion en estos scripts sin auditar su vigencia.
- No es un modelo: no se debe usar para inferencia ni evaluar como si fuera un checkpoint de DeepSeek-V4.1-Flash.
- No incluye corpus: las pruebas de aguja y de prefijo requieren que el usuario aporte `opinions_cl.jsonl` y `filings_recap.jsonl` publicos; no se deben copiar registros privados de asuntos en un paquete publico de benchmark.
- Los hacer y no hacer son explicitos: no tratar un maximo anunciado, un dry-run, un test de fixture o una puntuacion de aguja como calidad general del modelo o capacidad de contexto largo.
- El temporizador de pasos basado en eventos SSE depende de que el motor emita un evento por paso; los streams con buffering requieren validacion separada.
- Las comprobaciones de prefijo requieren validar que los arrays de logprobs esten poblados antes de interpretar el resultado.
- Riesgo de medicion contaminada: los benchmarks de enlace cargado alteran el trafico y exigen una ventana de medicion aislada; el drill de parada de worker no se debe ejecutar contra un servicio activo fuera de una prueba de fallo planificada.
- Algunos drivers de shell y auxiliares de enlace conservan rutas y topologias especificas de despliegue y deben configurarse antes de su uso.
- Sin datos de sesgo, alucinacion ni restricciones distintas de la licencia Apache 2.0, porque el artefacto es codigo y no un modelo.

## Enlaces

- [Hugging Face: ProprietaryLegal/dsv41-longctx-bench-tools](https://huggingface.co/ProprietaryLegal/dsv41-longctx-bench-tools)
- [GitHub: source and docs](https://github.com/ProprietaryLegal/dsv41-longctx-bench-tools)
- [Current build: DGX 2X AmPLIfy](https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [GitHub: DGX sPLIce](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload)
- [Coleccion completa en Hugging Face](https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [Proprietary Legal Intelligence](https://proprietarylegal.ai)
- [Archivo de fuentes del 27 de octubre](https://github.com/ProprietaryLegal/dsv41-offload)
- [Measurement harness](https://github.com/ProprietaryLegal/dsv41-window-harness)
- [Sampled drafting](https://github.com/ProprietaryLegal/dsv41-sampled-drafting)
- [Informe de estado del proyecto, 27 de octubre](https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md)
