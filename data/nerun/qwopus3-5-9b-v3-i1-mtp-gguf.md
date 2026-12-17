# nerun/Qwopus3.5-9B-v3-i1-MTP-GGUF

## Resumen

Qwopus3.5-9B-v3-i1-MTP-GGUF es una cuantizacion GGUF publicada por el usuario nerun que empaqueta el modelo Qwopus3.5-9B-v3 (derivado de Qwen3.5-9B, con variante i1 de imatrix) junto con un bloque MTP (Multi-Token Prediction) incrustado para habilitar decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`. El modelo base Qwopus3.5-9B-v3 esta orientado a tareas agenticas, generacion de codigo, tool calling, razonamiento y vision, segun las etiquetas declaradas en la model card.

La particularidad tecnica de esta publicacion es que el bloque MTP no se ha entrenado sobre Qwopus3.5-9B-v3, sino que se ha trasplantado tensor a tensor desde a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, un subconjunto MTP extraido del Qwen3.5-9B original. Aun asi, el autor reporta tasas de aceptacion de aproximadamente 0,6-0,7 en sus pruebas, lo que permite acelerar la generacion sin cargar un modelo borrador separado y con un incremento de tamano de unos 0,2 GiB por archivo.

La relevancia practica reside en que ofrece una via sencilla de obtener decodificacion especulativa en un modelo de 9B cuantizado a partir de IQ2_XS (3,2 GiB) hasta Q6_K (7,1 GiB), con proyectores de vision incluidos (mmproj) tomados de mradermacher/Qwopus3.5-9B-v3-GGUF, lo que facilita su despliegue en GPUs de consumo de 8 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (arquitectura `qwen35` en llama.cpp), con bloque MTP adicional (`blk.32.*`) incrustado |
| Parametros totales | 9B (segun la denominacion del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-fitc 32768` |
| Tipos de cuantizacion | i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (bloque MTP en Q4_K_M, Q5_K_M o Q6_K segun archivo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyectores de vision mmproj incluidos) |

## Arquitectura y entrenamiento

El modelo principal es Qwopus3.5-9B-v3, una variante de Qwen3.5-9B publicada por Jackrong, cuantizada por mradermacher con el metodo i1 (imatrix) y copiada tensor a tensor sin cambios en este repositorio. Sobre esa base se ha injertado un bloque MTP (`blk.32.*`) procedente de a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, que a su vez se extrajo del Qwen3.5-9B original. El trasplante se realizo con el script `convert.py` de @buzz, siguiendo el "Metodo 2" descrito en el README de a4lg, y requirio una modificacion del script para extender los arrays por capa de la arquitectura `qwen35` (por ejemplo, `qwen35.attention.recurrent_layers`), anadiendo una entrada `False` para el bloque MTP, que es una capa de atencion completa (`attn_q/k/v/output`, sin `ssm_*`).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ni para Qwopus3.5-9B-v3 ni para el bloque MTP. La innovacion tecnica destacable es la decodificacion especulativa con MTP incrustado: el bloque comparte `token_embd` y `output` con el modelo principal, de modo que cada archivo crece solo unos 0,2 GiB y consume menos VRAM que cargar un modelo borrador independiente. El autor advierte que la cabeza MTP se entreno sobre Qwen3.5-9B y no sobre Qwopus3.5-9B-v3, por lo que no es un borrador especifico de este modelo. Ademas, se han eliminado algunas cuantizaciones (IQ1_S, IQ1_M, IQ2_XXS por degradacion excesiva; Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL y Q4_1 por estar igualadas o superadas por cuantizaciones mas pequenas) basandose en pruebas de divergencia KL realizadas sobre Qwen3.5-9B-Unloop, que comparte arquitectura.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas `conversational` y `reasoning`.
- Generacion de codigo y asistencia de programacion (`code`).
- Tool calling y function calling (`tool-use`).
- Flujos agenticos y razonamiento multi-paso (`agentic`).
- Capacidades de vision mediante los proyectores mmproj incluidos, entrenados para este modelo.
- Decodificacion especulativa integrada mediante bloque MTP, con tasa de aceptacion reportada de aproximadamente 0,6-0,7.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales mediante llama-server y aprovechar el tool calling para ejecutar comandos, leer archivos y aplicar parches, con la ventaja de que la decodificacion especulativa MTP acelera la generacion de codigo en GPUs de consumo.
- Agentes autonomos multi-paso: gracias a las etiquetas `agentic` y `tool-use`, puede orquestar llamadas a herramientas en cadenas de razonamiento, y el bloque MTP reduce la latencia en respuestas largas, algo critico en bucles agenticos.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto configurable (el ejemplo de uso fija `-fitc 32768`), aunque la longitud de contexto oficial no esta documentada.
- Analisis de imagenes y documentos con vision: los proyectores mmproj permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o soporte a preguntas sobre contenido visual, todo en un unico archivo GGUF.
- Despliegue en estaciones de trabajo con 8 GB de VRAM: las cuantizaciones IQ2_XS a Q3_K_L (3,2-4,7 GiB) permiten ejecutar el modelo en GPUs de consumo, con el autor indicando que en 8 GB conviene mantener `-ub 512` para no degradar el rendimiento con MTP.
- Prototipado de investigacion en razonamiento y evaluacion de cuantizaciones: el repositorio incluye informes de divergencia KL y multiples niveles de cuantizacion, lo que facilita estudiar el impacto de la compresion en tareas de razonamiento y codigo.
- Servidor de inferencia local con llama.cpp: el ejemplo de uso con `-ngl auto -fa on -ctk q8_0 -ctv q8_0` y `--spec-type draft-mtp --spec-draft-n-max 2` sirve como plantilla para desplegar un endpoint compatible con la API de llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la tasa de aceptacion del bloque MTP, aproximadamente 0,6-0,7, y observaciones cualitativas: `--spec-draft-n-max 2` rindio consistentemente algo mejor que 3, y valores de 1 o 4 o superiores fueron mas lentos; en 8 GB de VRAM, con `-ub 1024` o `-ub 2048`, la generacion con MTP cayo a aproximadamente 22 t/s.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,2 GiB (IQ2_XS) y 7,1 GiB (Q6_K) solo para los pesos; hay que anadir el coste de la cache KV (el ejemplo usa `-ctk q8_0 -ctv q8_0`) y del buffer de computo.
- GPU recomendadas: el autor menciona explicitamente pruebas en 8 GB de VRAM; por encima de ese umbral, cuantizaciones Q4_K_M (5,4 GiB) o Q5_K_M (6,2 GiB) son opciones razonables en GPUs de 12-16 GB. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con cuantizaciones bajas (IQ2_XS a IQ3_M); para Q4_K_M o superiores se recomienda al menos 8-12 GB.
- Opciones de despliegue: llama.cpp con soporte de MTP draft (`--spec-type draft-mtp`), a traves de `llama-server`; el archivo injertado se usa como modelo principal y no debe pasarse tambien con `--model-draft`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: el autor reporta aproximadamente 22 t/s en 8 GB de VRAM cuando se usan micro-batches grandes (`-ub 1024` o `-ub 2048`); no se dan cifras de throughput para la configuracion recomendada (`-ub 512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerun/Qwopus3.5-9B-v3-i1-MTP-GGUF | 9B | no disponible | tasa de aceptacion MTP ~0,6-0,7; sin benchmarks publicados | apache-2.0 | GGUF en Hugging Face |
| mradermacher/Qwopus3.5-9B-v3-i1-GGUF | 9B | no disponible | sin datos en la informacion disponible | no disponible en la informacion | GGUF en Hugging Face |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | no disponible (subconjunto MTP) | no disponible | no disponible | no disponible en la informacion | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible en la informacion | pesos originales en Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El bloque MTP se entreno sobre Qwen3.5-9B, no sobre Qwopus3.5-9B-v3; la tasa de aceptacion (~0,6-0,7) es inferior a la que cabria esperar de un borrador especifico del modelo.
- El trasplante se hizo copiando tensores sin entrenamiento, y el script original de @buzz no funcionaba para la arquitectura `qwen35` sin modificaciones; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; el modelo base es un fine-tune de Qwen3.5-9B sin documentacion de datos de entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto: no documentada oficialmente; el ejemplo de uso configura 32768 tokens, pero no se confirma cual es el maximo nativo.
- Restricciones de licencia: apache-2.0 en este repositorio, pero la licencia del modelo base Qwopus3.5-9B-v3 y del Qwen3.5-9B original no se detalla en la informacion disponible; conviene verificarlas antes de uso comercial.
- En 8 GB de VRAM, el uso de micro-batches grandes (`-ub 1024` o `-ub 2048`) degrada el rendimiento con MTP hasta aproximadamente 22 t/s; el autor recomienda mantener `-ub 512`.
- El archivo injertado no debe pasarse con `--model-draft`, ya que el bloque MTP va incrustado; hacerlo duplicaria la carga y consumiria VRAM innecesaria.
- El repositorio ocupa 115,7 GB en total por incluir multiples cuantizaciones y proyectores de vision; descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nerun/Qwopus3.5-9B-v3-i1-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/Qwopus3.5-9B-v3-i1-GGUF
- Modelo Qwopus3.5-9B-v3 original: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de vision (mmproj): https://huggingface.co/mradermacher/Qwopus3.5-9B-v3-GGUF
- Script de trasplante de @buzz: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Informe de divergencia KL (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe de divergencia KL (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
