# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Xylolabs/Pine-1-Preview, desarrollada por Xylolabs. Se trata de un modelo de 56.376.690.560 parametros (unos 56,4 mil millones) orientado a tareas de imagen-texto-a-texto, es decir, acepta tanto entradas visuales como textuales y genera texto. Esta version esta pensada para su ejecucion con llama.cpp y anade elementos tecnicos poco habituales en el ecosistema GGUF, como decodificacion especulativa MTP nativa embebida, proyectores de vision multimodales y tablas de n-gramas (engram) intercambiables.

La relevancia de esta publicacion radica en que empaqueta un modelo grande con cuantizaciones Q8_0 y Q4_K_M, incluye el cabezal MTP dentro de cada archivo principal y ofrece sidecars de precision variable para el borrador especulativo, lo que permite acelerar la inferencia sin cambiar el tronco del modelo. Ademas, incorpora una tabla de n-gramas por capas que puede residir en disco o en RAM del sistema, reduciendo el consumo de memoria residente en GPU.

El modelo base se distribuye bajo licencia Apache 2.0 y se relaciona con la familia Qwen4 segun las etiquetas del autor. Esta ficha se centra en la version GGUF, que es la que se publica en este repositorio, aunque se referencian datos del modelo base cuando la model card los aporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto) con cabezal MTP nativo y tablas de n-gramas por capas (PLE); familia Qwen4 segun etiquetas del autor |
| Parametros totales | 56.376.690.560 (unos 56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M; tablas PLE en Q8_0 e IQ4_NL; proyectores de vision en BF16 y Q8_0; borradores MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible (la model card menciona datos de evaluacion en coreano, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj, mtp, ple e imatrix |

## Arquitectura y entrenamiento

La model card describe la version GGUF como una cuantizacion del modelo base Xylolabs/Pine-1-Preview realizada por Xylolabs. El tronco es un transformer multimodal de tipo imagen-texto-a-texto, con un cabezal MTP (multi-token prediction) nativo embebido en cada archivo GGUF principal bajo los tensores `blk.40.*` y el parametro `qwen4exp.nextn_predict_layers=1`. Este cabezal actua como borrador para decodificacion especulativa y se puede sustituir por sidecars MTP de mayor o menor precision. Ademas, el modelo incorpora tablas de n-gramas por capas (engram, referidas como PLE) que se pueden intercambiar y ubicar en RAM del sistema o en disco.

El proceso de cuantizacion emplea Full-Hessian Block-OBS, GPTQ intra-bloque y alineacion KL de RMSNorm, segun indica el autor. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no se detallan en la informacion proporcionada. La model card si menciona que la evaluacion de precision se hizo con `llama-perplexity --kl-divergence` frente a log-probabilidades de referencia en BF16 exacto, sobre WikiText-2, chat retenido y datos retenidos de coreano y codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante proyectores de vision `mmproj` en BF16 o Q8_0.
- Decodificacion especulativa nativa mediante cabezal MTP embebido, activable con `--spec-type draft-mtp`.
- Uso de tablas de n-gramas por capas (PLE) intercambiables para reducir memoria en GPU, con precision Q8_0 o IQ4_NL.
- Compatibilidad con llama.cpp a partir de la build `b12969`, que incluye soporte de `--ple` y `draft-mtp`.
- Capacidades multilingues: no declaradas explicitamente; la model card solo cita evaluacion en coreano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imagenes junto con texto y mantener conversaciones multi-turno, lo que lo hace adecuado para interfaces de atencion al cliente donde el usuario adjunta capturas o fotos.
- Analisis de documentos con imagenes: al combinar entrada visual y textual, se puede usar para extraer informacion de capturas, diagramas o formularios y generar resumenes o respuestas.
- Despliegue en estaciones de trabajo con GPU de 32 GB: la cuantizacion Q4_K_M (35,73 GB) con `--lazy-mode auto` permite ejecutar el modelo en GPUs de 32 GB o Macs de 36-48 GB, segun la tabla de hardware del autor.
- Inferencia acelerada en produccion: el cabezal MTP embebido permite activar decodificacion especulativa sin descargar un borrador aparte, lo que reduce latencia en servicios de generacion de texto.
- Servidores con memoria limitada: las tablas PLE en IQ4_NL (11,52 GB) se pueden ubicar en RAM del sistema o en disco, liberando VRAM para el tronco del modelo en entornos con GPU de 80 GB o menos.
- Evaluacion y ajuste de cuantizaciones: la inclusion de la matriz de importancia (imatrix) y de los datos de KL permite a investigadores reproducir o comparar el impacto de distintas cuantizaciones sobre la calidad.
- Prototipado local con llama.cpp: el formato GGUF y las instrucciones de `llama-server` y `llama-cli` facilitan pruebas rapidas en entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card incluye datos de divergencia KL y acuerdo top-1 frente a la referencia BF16, medidos con `llama-perplexity --kl-divergence` en GPU completa (`-ngl 99`, contexto 512). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Retenido KL / top-1 | Verificacion de respuesta |
|---|---:|---:|---|---|---|---|
| Q8_0 | 59,99 GB | 0,014724 | 0,018401 / 93,91% | 0,006530 / 96,96% | 0,019241 / 94,51% | 7/7 |
| Q4_K_M | 35,73 GB | 0,025100 | 0,029135 / 92,55% | 0,011420 / 96,09% | 0,034744 / 92,91% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 59,99 GB en disco; Q4_K_M ocupa 35,73 GB. Con `--lazy-mode auto`, la tabla de n-gramas de 20B por capas permanece en disco y la memoria residente es aproximadamente 11-13 GB inferior al tamano total del archivo.
- GPU recomendadas segun el autor: GPU de 32 GB o Mac de 36-48 GB para Q4_K_M; GPU de 80 GB o mas o Mac de 96 GB o mas para Q8_0.
- Cabe en GPU de consumo: Q4_K_M con `--lazy-mode auto` esta indicado para GPU de 32 GB (por ejemplo, RTX 5090 o configuraciones equivalentes); Q8_0 requiere 80 GB o mas.
- Opciones de despliegue: llama.cpp (build `b12969` o superior), mediante `llama-server` o `llama-cli`. No se mencionan vLLM, TGI, Ollama ni otros motores en la informacion proporcionada.
- Componentes adicionales: proyectores de vision `mmproj` (903 MB en BF16, 614 MB en Q8_0), borradores MTP (3,76 GB BF16, 2,01 GB Q8_0, 1,27 GB Q4_K_M) y tablas PLE (21,76 GB Q8_0, 11,52 GB IQ4_NL).
- Latencia y throughput: no disponibles; la model card menciona benchmarks de aceptacion MTP en `BENCHMARKS.md`, pero no se aportan cifras en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa fiable con modelos de la misma categoria. La model card no incluye comparaciones con alternativas y no se han proporcionado cifras de rendimiento en tareas estandar. Se indica "no disponible".

## Limitaciones y advertencias

- No se declara la lista de idiomas soportados; la evaluacion solo cita datos retenidos en coreano y codigo, por lo que el rendimiento en castellano no esta documentado.
- No se publican resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos conocidos: no documentados en la model card.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con contextos largos.
- Requiere una build especifica de llama.cpp (`b12969` o superior) con soporte de `--ple` y `draft-mtp`; versiones anteriores no podran cargar estos archivos correctamente.
- El uso de `--lazy-mode auto` mantiene la tabla PLE en disco, lo que puede afectar a la latencia si el almacenamiento es lento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por si incluyen avisos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Pagina del autor: https://xylolabs.com/en/
- Perfil de Hugging Face del autor: https://huggingface.co/Xylolabs
- GitHub del autor: https://github.com/XylolabsInc
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Benchmarks del repositorio: `BENCHMARKS.md`
- Datos de precision por tamano: `accuracy-by-size.csv`
