# Xylolabs/Ling-3.3-flash-MLX-3bit

## Resumen

Ling-3.3-flash-MLX-3bit es una cuantizacion a 3 bits en formato MLX de Ling-3.3-flash, un modelo de mezcla de expertos (MoE) multimodal nativo desarrollado por inclusionAI (grupo Ant, Alipay). El modelo base cuenta con 560.000 millones de parametros totales y 25.000 millones activos por token, con una ventana de contexto de hasta 1 millon de tokens para entradas de texto, imagen y video. Esta version concreta, publicada por Xylolabs, conserva solo la rama de texto y reduce el peso de los ficheros a 257,2 GB frente a los 566,7 GB de la version FP8 original.

La relevancia de esta ficha radica en que permite ejecutar en equipos Apple Silicon un modelo de escala fronteriza (560B totales) mediante cuantizacion agresiva a 3 bits y la libreria mlx-lm (>= 0.32.2). La model card declara una divergencia KL de 0,0974 frente a los pesos FP8 en tareas de chat y una coincidencia top-1 del 90,1 %, datos que cuantifican el coste de precision de la cuantizacion. La licencia es MIT, lo que facilita su uso comercial, aunque el autor advierte explicitamente de que el modelo todavia no se ha ejecutado en un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal nativo (base: bailing_moe_v3_vl) cuantizado en MLX; esta version maneja solo texto |
| Parametros totales | 560B (modelo base) |
| Parametros activos | 25B por token (modelo base) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; la model card estima 32K tokens de contexto practico en un Mac de 512 GB con limite wired por defecto |
| Tipos de cuantizacion | 3 bits (MLX); el repositorio hermano ofrece 4 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, fichero de 257,2 GB) |

Datos adicionales del repositorio: tamano total 257,2 GB, libreria mlx, pipeline text-generation, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un MoE multimodal nativo de 560B totales y 25B activos por token, con soporte de texto, imagen y video sobre una ventana de 1M tokens. La arquitectura de referencia en los tags es bailing_moe_v3_vl. Esta version de Xylolabs aplica cuantizacion a 3 bits con MLX y restringe la inferencia a texto, por lo que las capacidades visuales del modelo base no estan disponibles aqui. El repositorio incluye un fichero `ling33_mlx.py` que se ejecuta con `--trust-remote-code`.

En cuanto a entrenamiento, la informacion disponible indica que Ling-3.3-flash mejora sobre Ling-3.2-flash en razonamiento cientifico, resolucion de problemas complejos y automatizacion de flujos multi-paso, lo que sugiere etapas de post-entrenamiento orientadas a razonamiento y agentes. No hay datos publicados en la informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso concreto de RLHF o DPO. La model card no describe innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento cientifico y resolucion de problemas complejos (mejora notable en Terminal-Bench-Science 0.1 y HLE Diamond frente a Ling-3.2-flash).
- Modo de pensamiento (thinking) activable o desactivable mediante el parametro de plantilla de chat `enable_thinking`.
- Automatizacion de flujos multi-paso orientados a agentes (AutomationBench-AA).
- Comprension de documentos profesionales y fiabilidad factual (evaluada en GDP.pdf y AA-Omniscience).
- Generacion de codigo en entornos agente con Claude Code (evaluaciones FrontierCode-AA, ProgramBench, SWE-Marathon, FrontierSWE, SkillsBench, Toolathlon).
- Uso como agente de navegacion web (BrowseComp) con gestion de contexto.
- No soporta vision ni video en esta cuantizacion; el modelo base si lo hace.

## Casos de uso

- Atencion al cliente automatizada: el modelo base admite contextos de hasta 1M tokens, lo que permite mantener historicos extensos de conversacion multi-turno e integrar documentacion de producto sin trocear; en esta version MLX el contexto practico se limita a unos 32K tokens en Mac de 512 GB, suficiente para sesiones de soporte tipicas.
- Automatizacion de flujos agente multi-paso: su puntuacion en AutomationBench-AA (78,7) y su soporte de thinking mode lo hacen adecuado para orquestar tareas encadenadas, con la opcion de desactivar el razonamiento para reducir latencia en pasos simples.
- Revisión y generacion de codigo en pipelines de CI/CD: los resultados en ProgramBench, SWE-Marathon v1.2 y FrontierSWE v2, evaluados con Claude Code, indican capacidad de resolver tareas de ingenieria con agente; se integraria como backend local en un servidor `mlx_lm.server` compatible con la API de chat completions.
- Analisis de documentacion tecnica y cientifica: la mejora en GDP.pdf (38,0 % de tareas completamente cumplidas frente a 24,8 % del modelo anterior) lo hace util para extraer y verificar informacion de manuales e informes largos.
- Asistencia a la investigacion cientifica: la mejora de 39,0 % en Terminal-Bench-Science 0.1 y de 37,1 en HLE Diamond lo posiciona para tareas de razonamiento tecnico con verificacion posterior, siempre teniendo en cuenta el riesgo de alucinacion declarado (20,8 % de tasa en AA-Omniscience).
- Desarrollo en local en Mac con Apple Silicon: permite ejecutar un modelo de 560B cuantizado en estaciones de trabajo de 256 GB o 512 GB con mlx-lm, sin GPU NVIDIA ni servicio en la nube, lo cual es relevante para entornos con restricciones de confidencialidad de datos.
- Agentes de busqueda y navegacion: el modelo base se evaluo en BrowseComp con gestion de contexto y umbral de compresion de 200K tokens; esta cuantizacion no conserva esa ventana, por lo que solo seria viable con contextos reducidos.

## Benchmarks y rendimiento

La information disponible incluye dos conjuntos de resultados: los benchmarks del modelo base Ling-3.3-flash (publicados por inclusionAI) y las metricas de fidelidad de la cuantizacion (publicadas por Xylolabs).

Resultados del modelo base frente a Ling-3.2-flash:

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1 % | 39,0 % |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas con todos los requisitos) | 24,8 % | 38,0 % |
| AA-Omniscience (precisión) | 31,8 % | 34,0 % |
| AA-Omniscience (tasa de alucinacion) | 34,7 % | 20,8 % |

Fidelidad de la cuantizacion frente a los pesos FP8 (divergencia KL, menor es mejor):

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL held-out | KL 32K tokens | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 257,2 GB | 0,0974 | 0,0926 | 0,0613 | 0,0837 | 90,1 % |
| MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0 % |

No se han publicado resultados de benchmarks específicos de la cuantizacion 3-bit sobre tareas de razonamiento o codigo en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: al tratarse de MLX sobre Apple Silicon, la memoria unificada debe alojar al menos los 257,2 GB de pesos; el tamaño de la cuantizacion es comparable al requisito de memoria unificada.
- Equipo Apple Silicon de 512 GB (Mac Studio con M Ultra): la model card estima que con 32K tokens de contexto cabe con el limite wired por defecto.
- Equipo de 256 GB: requiere ejecutar `sudo sysctl iogpu.wired_limit_mb=254238` antes de cargar el modelo, dejando unos 8 GB para macOS.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en Apple Silicon de 64-192 GB.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI indicadas; el despliegue documentado es `mlx_lm.server` con `--trust-remote-code`.
- Latencia y throughput: no disponibles. La model card advierte de que el modelo aun no se ha ejecutado en un Mac.
- Para reducir latencia en modo inferencia: se puede desactivar el razonamiento con `--chat-template-args '{"enable_thinking": false}'`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash (base, FP8) | 560B / 25B | 1M tokens (texto, imagen, video) | MIT | inclusionAI | 566,7 GB; multimodal; referencia de la cuantizacion |
| Ling-3.3-flash-MLX-3bit (esta ficha) | 560B / 25B | 32K tokens estimado en 512 GB | MIT | Xylolabs | 257,2 GB; solo texto; KL 0,0974 vs FP8 |
| Ling-3.3-flash-MLX-4bit (hermano) | 560B / 25B | no disponible | MIT | Xylolabs | 325,7 GB; KL 0,0568; 68,5 GB mas que la 3-bit |
| Ling-3.2-flash | 560B (mismo orden) | no disponible | no disponible | inclusionAI | Generacion anterior: 30 en AA Intelligence Index frente a 41 |

No se dispone de modelos comparables de terceros con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una divergencia KL de 0,0974 frente a FP8 en chat y una coincidencia top-1 del 90,1 %, lo que implica degradacion de calidad en la generacion; la version 4-bit presenta metricas mejores.
- El repositorio advierte explicitamente: "The model hasn't been run on a Mac yet", por lo que el despliegue no esta validado en produccion.
- Solo idiomas ingles y chino; no se declara soporte de espanol ni de otros idiomas.
- La cuantizacion elimina las capacidades multimodales del modelo base (solo maneja texto).
- Contexto practico limitado a unos 32K tokens en Mac de 512 GB, muy por debajo de los 1M tokens del modelo base.
- Riesgo de alucinacion: la model card del modelo base reporta una tasa del 20,8 % en AA-Omniscience; es recomendable validar las salidas en tareas factuales.
- Requiere `--trust-remote-code`, lo que ejecuta codigo Python incluido en el repositorio (`ling33_mlx.py`); hay que auditar ese fichero antes de usarlo.
- En equipos de 256 GB hay que modificar el limite `iogpu.wired_limit_mb` mediante sysctl, dejando solo ~8 GB para el sistema operativo.
- Licencia MIT: permite uso comercial, pero debe revisarse el fichero NOTICE del repositorio para posibles atribuciones adicionales.
- Hay notas de evaluación del modelo base que indican modificaciones en las rúbricas y tareas (SkillsBench, Toolathlon, BrowseComp) que pueden afectar a la comparabilidad de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- Modelo en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Generacion anterior: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit/blob/main/BENCHMARKS.md
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit/resolve/main/accuracy-kl-dark.png
