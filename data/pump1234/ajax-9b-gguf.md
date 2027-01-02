# pump1234/Ajax-9B-GGUF

## Resumen

Ajax 9B GGUF es la distribucion cuantizada en formato GGUF del modelo Ajax-9B, un modelo de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B y afinado especificamente para tareas de agente y uso de herramientas (tool-use). Lo publica el usuario pump1234 bajo licencia Apache 2.0 y esta pensado para ejecutarse con llama.cpp en equipos Mac y tarjetas graficas de gama media o baja.

El repositorio incluye cuatro ficheros: dos pesos base cuantizados (Q4_K_M de 5,8 GB y Q8_0 de 9,8 GB), un adaptador LoRA obligatorio en precision f32 (0,35 GB) y un proyector multimodal mmproj en f16 (0,9 GB) para entrada de imagenes. El modelo esta entrenado de forma especifica para las herramientas del framework Odysseus, por lo que sus capacidades de agente estan orientadas a ese ecosistema.

Su relevancia radica en que permite desplegar localmente un modelo de 9B con soporte de tool calling, vision y decodificacion especulativa (draft-mtp) en hardware de consumo, gracias a la cuantizacion a 4 y 8 bits y a la integracion con llama-server. La informacion disponible no incluye datos sobre la composicion del dataset de entrenamiento ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; no se especifica en la model card) |
| Parametros totales | 9B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor configurado en el comando de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (4 bits), Q8_0 (8 bits), adaptador LoRA en f32, proyector multimodal en f16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors de origen no incluidos en este repo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; unicamente indica que se trata de una cuantizacion GGUF de Qwen/Qwen3.5-9B (relacion `quantized`), lo que implica que hereda la arquitectura del modelo base sin cambios estructurales. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si se explicita es que Ajax-9B fue entrenado especificamente para las herramientas de Odysseus y que el Pacificador de aplicaciones recomienda usarlo unicamente dentro de ese entorno. La inferencia se realiza con llama-server combinando los pesos base con el adaptador LoRA (`--lora ajax-adapter-f32.gguf`), el proyector multimodal (`--mmproj mmproj-ajax-f16.gguf`) y `--jinja`. El comando sugerido habilita decodificacion especulativa con borrador MTP (`--spec-type draft-mtp --spec-draft-n-max 3`), lo que acelera la generacion en CPUs y GPUs modestas.

## Capacidades

- Generacion de texto y razonamiento general como modelo base de 9B.
- Uso de herramientas (tool-use / function calling), entrenado especificamente para las herramientas de Odysseus.
- Comportamiento de agente, por los tags `agent` y `tool-use` del repositorio.
- Entrada de imagenes gracias al proyector multimodal `mmproj-ajax-f16.gguf`.
- Decodificacion especulativa con `draft-mtp` y hasta 3 tokens de borrador.
- Soporte de contexto de hasta 65.536 tokens en la configuracion sugerida.
- Capacidades multilingues: no disponibles (no se indica en la informacion proporcionada).
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de agente local en Odysseus: el modelo esta disenado y entrenado para las herramientas de este framework, por lo que puede ejecutar flujos de agente con llamadas a herramientas directamente desde llama-server sin adaptaciones adicionales.
- Automatizacion de tareas en estaciones de trabajo con Mac: la cuantizacion Q4_K_M (5,8 GB) permite ejecutar un 9B con tool calling en equipos Apple Silicon mediante llama.cpp, con el adaptador LoRA cargado.
- Orquestacion de herramientas en entornos con GPU de gama media: el modelo ocupa unos 5,8 GB en 4 bits, dejando margen en tarjetas de 8-12 GB para el contexto y el proyector multimodal.
- Procesamiento de capturas o documentos con texto e imagenes: el mmproj f16 (0,9 GB) habilita entrada visual, util en tareas de extraccion de informacion de pantallas o diagramas dentro de un flujo de agente.
- Despliegue de un agente de codigo con contexto largo: la ventana de 65.536 tokens configurada permite mantener conversaciones multi-turno y ficheros extensos en memoria sin reanudar la sesion.
- Servidor local de bajo coste para prototipos de tool calling: llama-server con `--jinja` y decodificacion especulativa draft-mtp ofrece una API compatible con OpenAI que se puede integrar en pipelines de pruebas internas.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es el resultado del fichero cuantizado Q4_K_M en la tarea GAIA:

| Metrica | Resultado |
|---|---|
| GAIA (una pasada) | 49,7 (fichero `ajax-base-Q4_K_M.gguf`) |
| Q8_0 | no puntuado |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo consciente de los tamanos de fichero):
  - Q4_K_M: 5,8 GB de pesos, mas adaptador (0,35 GB) y proyector f16 (0,9 GB); contexto adicional segun `-c`.
  - Q8_0: 9,8 GB de pesos, mas adaptador y proyector.
- GPUs recomendadas: no se indica en la model card; el autor lo orienta a "Macs y tarjetas pequenas", es decir, equipos con memoria unificada de Apple Silicon y GPUs de consumo con 8-12 GB.
- Cabida en GPU de consumo: el Q4_K_M es apto para GPUs de 8-12 GB (por ejemplo, la gama RTX con 12 GB o las Apple Silicon con memoria unificada de 8-16 GB), siempre que se deje margen para el contexto; el Q8_0 requiere al menos 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`, `--mmproj`, `--jinja`), y Odysseus con su flux de Cookbook y Ajax Router. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El comando sugerido incluye `--spec-type draft-mtp --spec-draft-n-max 3`, que apunta a un rendimiento reforzado por decodificacion especulativa, sin cifras publicadas.

## Comparativa con modelos similares

La informacion disponible no incluye datos de rendimiento comparables con otros modelos, por lo que no es posible construir una comparativa numerica. Se resume unicamente la situacion de este modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | GAIA |
|---|---|---|---|---|---|
| Ajax-9B-GGUF (Q4_K_M) | 9B (modelo base) | 65.536 (configurado) | apache-2.0 | GGUF | 49,7 (una pasada) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | no disponible |
| Otros GGUF de 9B | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de modelos comparables evaluados en la misma configuracion; los datos de Qwen3.5-9B no se han publicado en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento especifico para Odysseus: el autor desaconseja usar Ajax en aplicaciones distintas, ya que fue entrenado para las herramientas concretas de ese framework; el rendimiento de tool-use fuera de ese ecosistema no esta garantizado.
- Adaptador obligatorio: el fichero de 0,35 GB en f32 es un adaptador LoRA, no un modelo completo en 32 bits; omitirlo en llama-server puede degradar o romper el comportamiento, y la model card advierte explicitamente de esta confusion.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se detalla; como modelo de 9B cuantizado a 4 bits, conviene validar salidas criticas.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingue sin verificacion.
- Fenomeno relevante de la cuantizacion: los resultados de GAIA solo se relegan para Q4_K_M (49,7), no para Q8_0; el impacto de la cuantizacion en otras tareas es desconocido.
- Contexto: los 65.536 tokens son un valor de configuracion del comando de despliegue, no un dato certificado en la model card; el limite real del modelo base no se explicita.
- Licencia Apache 2.0: permisiva para uso comercial, pero sujeta a las condiciones del modelo base y a la ausencia de garantias sobre el comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pump1234/Ajax-9B-GGUF
- Modelo completo Ajax-9B (enlace citado en la model card): https://huggingface.co/pewdsiepie/Ajax-9B
- Créditos del modelo base Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B#credits
- Repositorio Odysseus: https://github.com/odysseus-dev/odysseus
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Modelo base Qwen/Qwen3.5-9B (referenciado en los tags): https://huggingface.co/Qwen/Qwen3.5-9B
