# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su ejecucion en hardware Apple Silicon. El modelo base emplea una arquitectura de mezcla de expertos (MoE) de tipo qwen3_5_moe, con 34.660.608.768 parametros totales y un nombre que indica aproximadamente 3.700 millones de parametros activos por token (el sufijo A3B). Resuelve el problema de desplegar un modelo MoE de gran tamano en equipos Mac con memoria unificada, manteniendo una fidelidad numerica alta respecto a la referencia BF16.

La relevancia de esta publicacion radica en que ofrece una alternativa de 8 bits con divergencia KL muy baja (0,012688 en WikiText-2 y 0,014562 en prosa reservada) y una concordancia top-1 del 95,15 % y 95,72 % respectivamente frente al modelo original. Frente a la variante de 4 bits del mismo autor, el coste en tamano es notable (36,83 GB frente a 21,39 GB), pero la perdida de precision se reduce aproximadamente a la mitad.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y la libreria MLX, y esta pensada para ejecutarse mediante `mlx_lm` en MacBook Pro y Mac Studio con 64 GB o mas de memoria unificada. No se dispone de informacion sobre los idiomas soportados ni sobre los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo qwen3_5_moe |
| Parametros totales | 34.660.608.768 |
| Parametros activos | no disponible (el nombre indica ~3.700 millones, sin confirmacion en la model card) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afina con grupo de 64, normas/escalas/sesgos en BF16; existe variante de 4 bits (OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de tipo qwen3_5_moe, segun la etiqueta de arquitectura del repositorio, con 34.660.608.768 parametros totales. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el numero exacto de expertos ni cuantos se activan por token, mas alla de la indicacion del nombre (A3B) de unos 3.700 millones de parametros activos.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion afina de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16, y se evalua la fidelidad mediante divergencia KL y concordancia top-1 contra la referencia BF16 en WikiText-2 y en un corpus de prosa reservado. El autor menciona ademas una calibracion Hessian OBS para la variante de 4 bits, aunque no se detalla su aplicacion en la version de 8 bits. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion: la etiqueta conversational y la tarea text-generation indican uso en dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card; se infiere del tipo de modelo, pero no hay documentacion que lo verifique.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon: capacidad destacada de esta cuantizacion, con soporte nativo de MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con una ventana de 32K tokens, ejecutandose en un MacBook Pro o Mac Studio con 64 GB de memoria unificada mediante `mlx_lm`, sin depender de servicios en la nube.
- Prototipado y evaluacion de pipelines de generacion de texto: util para desarrolladores que necesiten probar prompts y flujos sobre un MoE grande en hardware de escritorio antes de migrar a infraestructura de servidor.
- Investigacion sobre cuantizacion: sirve como referencia para comparar la fidelidad de la cuantizacion de 8 bits frente a la de 4 bits del mismo autor, usando las metricas KL y top-1 publicadas.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de documentos extensos en local, adecuado para entornos con requisitos de privacidad.
- Desarrollo de aplicaciones offline: al ejecutarse integramente en el dispositivo, encaja en escenarios sin conectividad o con restricciones de envio de datos a terceros.
- Experimentacion academica con modelos MoE: permite estudiar el comportamiento de un MoE de 35B en un equipo individual, sin necesidad de GPUs de centro de datos.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de cuantizacion frente a la referencia BF16, no resultados de tareas estandar como MMLU, HumanEval o GSM8K.

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 36,83 GB | 21,39 GB |
| WikiText-2 KL | 0,012688 | 0,026673 |
| WikiText-2 top-1 | 95,15 % | 93,07 % |
| Prosa reservada KL | 0,014562 | 0,041799 |
| Prosa reservada top-1 | 95,72 % | 92,94 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB como minimo para la variante de 8 bits con contexto de 32K; el tamano del repositorio es de 36,8 GB.
- Equipos compatibles segun la model card: MacBook Pro, Mac Studio (64 GB y 128 GB) y Mac Studio Ultra (256 GB).
- GPU dedicadas (A100, H100, RTX 4090): no contempladas por el autor; el formato MLX esta orientado a Apple Silicon.
- Despliegue: libreria MLX mediante `mlx_lm.generate`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Surogate3.7-35B-A3B-MLX-8bit | 34,66B (MoE) | 32K | 36,83 GB | Apache 2.0 | MLX safetensors |
| Surogate3.7-35B-A3B-MLX-4bit | 34,66B (MoE) | no disponible | 21,39 GB | Apache 2.0 | MLX safetensors |
| surogate/Surogate3.7-35B-A3B (base) | 34,66B (MoE) | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de otras familias; la comparacion se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion, por lo que no es posible evaluar riesgos de sesgo.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados en esta ficha.
- Cuantizacion de 8 bits: aunque la fidelidad es alta (KL de 0,0127 en WikiText-2), existe una degradacion medible frente a BF16 que puede afectar a tareas sensibles a la precision.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no es desplegable en GPUs NVIDIA sin conversion adicional.
- El contexto de 32K indicado en la tabla de hardware puede requerir ajustes de memoria adicionales segun la implementacion.
- Repositorio con pocas descargas (68) y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (./BENCHMARKS.md)
