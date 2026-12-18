# ZUST-BitLab/SciHelix

## Resumen

SciHelix es un componente de enrutamiento (*evidence routing*) para agentes cientificos, desarrollado por ZUST-BitLab (autores: Chang Zong, Yizhuang Dai, Lei Zhang y Jian Wan). No es un modelo generativo ni un solver autonomo: su funcion es evaluar si un plan de evidencias existente debe mantenerse o si conviene anadir un recurso que aporte una entrada que falta. El agente anfitrion construye las caracteristicas del plan, ejecuta el plan seleccionado y valida sus salidas; SciHelix actua como la pieza intermedia que decide entre ambas opciones.

El repositorio publica un encoder en formato `safetensors` y tres checkpoints de enrutamiento en JSON (`append.json`, `standalone.json` y `joint.json`). La evaluacion v1, con un solver congelado Qwen3.5-9B, registro 511 reparaciones y 119 regresiones sobre 21.840 comparaciones emparejadas (728 tareas, diez selectores, tres repeticiones), con una ganancia agregada de 1,79 puntos porcentuales a cambio de un 46,4 % mas de tokens totales.

Su relevancia es acotada pero especifica: ocupa el nicho de los modelos de decision ligeros integrados en pipelines de agentes cientificos, donde el coste de invocar un solver completo en cada paso es prohibitivo y se necesita una politica barata que decida cuando merece la pena ampliar la evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (componente de enrutamiento); arquitectura no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la release fuente no especifica licencia para los checkpoints) |
| Formato de pesos | `encoder.safetensors` y checkpoints JSON (`append.json`, `standalone.json`, `joint.json`) |

## Arquitectura y entrenamiento

SciHelix se describe como un encoder que recibe caracteristicas de un plan de evidencias construidas por el agente anfitrion y emite una decision de enrutamiento: conservar el plan actual o anadir un recurso que cubra una entrada ausente. Los tres checkpoints publicados (`append`, `standalone`, `joint`) corresponden a variantes de esa politica de decision. El repositorio incluye un fichero `SHA256SUMS` para verificar la integridad de los cuatro artefactos.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas mas alla del propio esquema de enrutamiento de evidencias descrito en el paper asociado (arXiv:2612.24405). El codigo fuente y las instrucciones de reproducibilidad estan fijados al commit `5fd6235` del repositorio de GitHub, donde los pesos residen originalmente en `scihelix/weights/`.

## Capacidades

- Decision binaria de enrutamiento: evaluar si se mantiene un plan de evidencias o se anade un recurso adicional.
- Integracion con agentes cientificos: opera como modulo intermedio entre la construccion del plan y su ejecucion por parte del agente anfitrion.
- Verificacion de integridad de artefactos mediante `sha256sum -c SHA256SUMS`.
- Reproducibilidad: `python reproduce.py check` verifica el manifiesto y recalcula metricas a partir de registros liberados; `python reproduce.py model` ejecuta una prueba de humo sintetica en CPU.
- No genera texto ni resuelve tareas cientificas de forma autonoma.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Orquestacion de agentes cientificos: SciHelix se inserta entre la fase de planificacion y la de ejecucion para decidir si el plan de evidencias actual es suficiente o requiere un recurso adicional, reduciendo llamadas innecesarias al solver.
- Control de coste en pipelines de investigacion automatizada: al evitar invocaciones superfluas al solver, limita el consumo de tokens, aunque la evaluacion publicada indica un incremento del 46,4 % en tokens totales cuando se activan las reparaciones.
- Sistemas de recuperacion de evidencia cientifica: en flujos que combinan busqueda bibliografica y sintesis, el enrutador decide si falta una fuente o un calculo intermedio antes de continuar.
- Integracion en frameworks de agentes existentes: al ser un encoder con checkpoints JSON y un `safetensors`, puede cargarse como modulo de decision junto a un agente anfitrion que construya las caracteristicas del plan.
- Validacion de pipelines reproducibles: los comandos `reproduce.py check` y `reproduce.py model` permiten verificar el manifiesto y ejecutar una prueba de humo en CPU antes de desplegar en un entorno de investigacion.
- Experimentacion academica en enrutamiento de evidencias: el paper y el codigo fijado a un commit concreto permiten reproducir la evaluacion con un solver congelado y comparar variantes de selector.

## Benchmarks y rendimiento

Evaluacion v1 publicada en la model card, con solver congelado Qwen3.5-9B:

| Metrica | Valor |
|---|---|
| Comparaciones emparejadas | 21.840 |
| Tareas | 728 |
| Selectores | 10 |
| Repeticiones | 3 |
| Reparaciones registradas | 511 |
| Regresiones registradas | 119 |
| Ganancia agregada | 1,79 puntos porcentuales |
| Incremento de tokens totales | 46,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y no se detallan parametros del encoder.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la model card menciona una prueba de humo sintetica en CPU (`python reproduce.py model`), lo que sugiere que el componente puede ejecutarse en CPU.
- Opciones de despliegue: carga directa del `encoder.safetensors` y de los checkpoints JSON desde el checkout de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. SciHelix no es un modelo generativo, por lo que las comparativas habituales de LLM (parametros, contexto, benchmarks) no aplican directamente; el unico punto de referencia publicado es el solver congelado Qwen3.5-9B utilizado en la evaluacion v1.

## Limitaciones y advertencias

- No es un solver autonomo ni un modelo de generacion de texto; usarlo fuera de un agente anfitrion que construya las caracteristicas del plan y valide las salidas no tiene sentido.
- Los resultados de la evaluacion v1 (1,79 puntos porcentuales de ganancia, 46,4 % mas de tokens, 511 reparaciones frente a 119 regresiones) describen unicamente ese montaje concreto con Qwen3.5-9B y no son extrapolables a otros modelos o despliegues.
- La licencia de los checkpoints no esta especificada en la release fuente; el mirror de Hugging Face no anade licencia ni implica derechos adicionales de reutilizacion. Antes de un uso comercial es necesario contactar con los autores.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones de contexto.
- El codigo de reproduccion no regenera las respuestas de benchmark; solo verifica el manifiesto y recalcula metricas a partir de registros liberados.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/ZUST-BitLab/SciHelix
- Paper: https://arxiv.org/abs/2612.24405
- Codigo fuente (commit `5fd6235`): https://github.com/ZUST-BIT/SciHelix/tree/5fd6235c3d5172bfcdc340508641cd6f1eb62960
