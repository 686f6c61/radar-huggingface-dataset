# webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ1_M-Engram-Q3_K-GGUF

## Resumen

Sakura es una cuantizacion GGUF de terceros del modelo DeepSeek-V4.1-Flash-1214, un modelo de lenguaje hibrido de gran escala desarrollado por DeepSeek y publicado con licencia MIT. La cuantizacion, obra del usuario de Hugging Face webmp3, combina los archivos UD-IQ1_M generados por Unsloth con una tabla de busqueda Engram en formato Q3_K procedente del repositorio de merve, reduciendo el repositorio a 224,3 GB frente a los 250,4 GB de la version original de Unsloth.

El modelo completo tiene 748.494.643.824 parametros (unos 748,5 B), lo que lo situa en la categoria de modelos frontier de codigo abierto con capacidades de razonamiento, generacion de codigo y agentes. El modelo base destaca especialmente en tareas de agentes terminales (SWE-sweep) y tareas de investigacion matematica, segun los benchmarks publicados por DeepSeek.

Es relevante ahora porque permite ejecutar un modelo de 748 B en maquinas con 192 GB de memoria combinada, como dos RTX PRO 6000 o un Mac de 192 GB, algo impensable con el modelo sin cuantizar. La publicacion es reciente (16 de diciembre de 2026) y lleva 710 descargas y 1 like hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (MoE, segun la etiqueta "hybrid" y el soporte de `--n-cpu-moe`) |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | UD-IQ1_M (backbone) + Q3_K (tabla de busqueda Engram) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (5 archivos sharded, `00001-of-00005` a `00005-of-00005`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un modelo hibrido de arquitectura MoE (la model card de la cuantizacion lo etiqueta como "hybrid" y el procedimiento de despliegue emplea `--n-cpu-moe` para descargar expertos a RAM, lo que confirma la presencia de capas MoE). La cuantizacion Sakura no modifica la arquitectura: reutiliza el backbone GGUF de Unsloth en UD-IQ1_M sin re-cuantizar.

La innovacion de esta publicacion concreta es la sustitucion de la tabla de busqueda Engram de Unsloth (que pesa 84,5 GB en sus archivos originales, llevando el total a 250,4 GB) por una tabla Q3_K de merve de menor tamano, copiada fila a fila sin re-cuantizacion ni matriz de importancia. El proceso de verificacion incluyo la comparacion de 48 filas muestreadas con una diferencia RMS relativa maxima de 0,1902 (limite 0,3) y la comprobacion de SHA-256 de los archivos del backbone contra el proveedor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Los archivos de esta cuantizacion son solo de texto: no hay proyector de vision.

## Capacidades

- Generacion de texto conversacional multilingue (ingles y chino).
- Razonamiento de nivel frontier, con benchmarking en tareas de investigacion matematica (THU-ResearchMath).
- Generacion y manipulacion de codigo en entornos reales de desarrollo (SWE-sweep, Terminal-Bench).
- Capacidades de agente sobre entornos de escritorio y terminal (OSWorld V2.1, Terminal-Bench 4.1).
- Razonamiento de multiples pasos (capacidad derivada de los benchmarks de agentes).
- Soporte de tool calling y function calling: no disponible como dato explicito, aunque el tag `endpoints_compatible` y el uso con `--jinja` sugieren compatibilidad con plantillas de chat.
- Modo texto unicamente: no soporta imagenes, audio ni vision.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Agentes autonomos de terminal: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que puede ejecutar tareas de ingenieria en entornos tipo shell. La cuantizacion permite desplegarlo en 2x RTX PRO 6000 o Mac de 192 GB.
- Generacion de codigo en produccion: para pipelines de CI/CD y asistencia en entornos de desarrollo, con la advertencia de que la cuantizacion IQ1_M puede degradar la calidad frente a los resultados publicados del modelo base.
- Razonamiento matematico de investigacion: el modelo base obtiene 65,7 en THU-ResearchMath; adecuado para asistencia a investigacion con contexto de 32K tokens segun el ejemplo de lanzamiento.
- Automatizacion de escritorio: 83,3 en OSWorld V2.1 sugiere capacidades de interaccion con interfaces graficas, si bien el despliegue local via llama.cpp no incluye un proyector de vision.
- Investigacion academica en entornos con memoria limitada: combina modelo de 748 B con 224,3 GB en disco y 139,8 GB en memoria de GPU/RAM, comportamiento aceptable para laboratorios con hardware de gama alta.
- Conversaciones de texto en ingles y chino con contexto largo (32K en el ejemplo de la model card) para atencion al cliente o asistencia tecnica bilingue.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base DeepSeek-V4.1-Flash-1214, publicados por DeepSeek y reproducidos en la model card de la cuantizacion. No se han medido sobre estos archivos GGUF concretos.

| Benchmark | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3* | 74,9* | 80,0 | 79,6 | 75,5* | 87,2* |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

* Sobre el subconjunto oficial offline (82 tareas).

La model card advierte de que la compresion fuerte reduce la calidad y que no se ha medido cuanto en estos archivos.

## Requisitos de hardware

- VRAM/RAM estimada: 139,8 GB en GPU/RAM para los archivos 1 a 4; la tabla de busqueda de 84,5 GB se lee desde SSD durante la ejecucion.
- Espacio en disco: 224,3 GB para los 5 archivos; se recomienda NVMe rapido porque llama.cpp lee la tabla mientras ejecuta.
- GPU recomendadas: 2x RTX PRO 6000 (192 GB) si cabe. Mac de 192 GB si cabe con el limite GPU por defecto.
- Combinaciones consumer: 24 GB de VRAM + 128 GB de RAM es ajustado (mayoria de expertos en RAM); 24 GB + 192 GB de RAM cabe.
- Maquinas que NO caben: Strix Halo o DGX Spark con 128 GB (los pesos superan la memoria).
- Opciones de despliegue: llama.cpp en version del 26 de octubre de 2026 o posterior (`llama-server`). No se reportan soporte para vLLM, Ollama ni TGI.
- Parametro clave: `--n-cpu-moe 40` deja los expertos (~132 GB) en RAM y unos 6,4 GiB en GPU; reducir el numero hasta llenar la tarjeta.
- Compatibilidad con endpoints: tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card de la cuantizacion incluye una tabla comparativa con otros modelos frontier del mismo periodo. A modo de resumen con Parametros no disponibles para los comparadores:

| Modelo | Terminal-Bench 4.1 | SWE-sweep | OSWorld V2.1 | THU-ResearchMath | Licencia |
|---|---:|---:|---:|---:|---|
| DeepSeek-V4.1-Flash-1214 | 61,1 | 13,1 | 83,3* | 65,7 | MIT |
| DeepSeek-V4.1-Flash-1017 | 39,2 | 4,9 | 74,9* | 42,7 | no disponible |
| Minimax M4 | 56,6 | 3,9 | 80,0 | 44,3 | no disponible |
| Kimi K3.1 Pro | 68,2 | 2,9 | 79,6 | 53,9 | no disponible |
| GPT 6.2 Sol | 61,5 | 11,6 | 75,5* | 86,2 | propietario |
| Claude Opus 5.5 | 66,4 | 10,1 | 87,2* | 81,3 | propietario |

Parametros totales de los comparadores: no disponibles.

## Limitaciones y advertencias

- La cuantizacion es UD-IQ1_M, la mas agresiva de la familia: la model card advierte explicitamente de que la compresion fuerte degrada la calidad y no ha medido en cuanto.
- El autor no ha ejecutado inferencia completa con estos archivos: solo verifico integridad, estructura de archivos y filas muestreadas. No hay datos de velocidad ni de calidad percibida.
- Requiere llama.cpp del 26 de octubre de 2026 o posterior; versiones anteriores no soportan el modelo.
- La tabla de busqueda (84,5 GB) se lee de SSD, por lo que es imprescindible NVMe rapido; un disco lento degradara gravemente la latencia.
- Uso limitado a texto: no hay proyector de vision en este repositorio.
- Idiomas soportados limitados a ingles y chino.
- Licencia MIT, heredada del modelo base, pero DeepSeek, Unsloth y merve conservan su atribucion.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no cuantificado en esta cuantizacion.
- La etiqueta "hybrid" sugiere arquitectura mixta MoE, pero no se detalla el esquema de atencion; no inventar comparaciones con versiones anteriores.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ1_M-Engram-Q3_K-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Backbone GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Fuente de la tabla de busqueda Engram: https://huggingface.co/merve/DeepSeek-V4.1-Flash-1214-GGUF
