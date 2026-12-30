# sync-strata/Sync-v2-shared

## Resumen

Sync-v2-shared es el paquete de pesos compartidos de la familia Sync v2 (formato FITQ v2.0.0), una cuantizacion derivada del modelo Qwen3.8-Flash-Next de Qwen. Lo publica el usuario sync-strata en Hugging Face y no es un modelo autonomo: contiene el tronco compartido (trunk Mix4), la tabla PLE/n-gram, la cabeza de borrador MTP, el tokenizador de Qwen3.8 y un proyector de vision BF16 opcional, que se combinan con los pesos especificos de cada variante (Sync-v2-S, -M, -L y -XL) para ejecutar el modelo completo.

El objetivo es reducir el peso en disco y en memoria de los modelos de la familia mediante un tronco comun compartido entre variantes, una tabla PLE/n-gram cuantizada a IQ4_NL de un solo tensor y una cabeza MTP para decodificacion especulativa. El payload total del repositorio es de 33,99 GB (31,65 GiB) y los metadatos del Hub declaran 4.947.698.560 parametros en los pesos completos.

Su relevancia es de nicho: requiere el motor Sync-Strata v0.3.0 o superior (fork de Strata, licencia MIT) y esta orientado a despliegues locales o autoalojados que quieran ejecutar un modelo MoE derivado de Qwen3.8-Flash-Next con huella reducida. El repositorio no registra descargas ni likes y su model card no documenta evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (herencia de Qwen3.8-Flash-Next); tronco Mix4 FITQ v2.0.0 con capas MTP de borrador |
| Parametros totales | 4.947.698.560 (metadatos del Hub; suma de pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0 Mix4 "safe 4.5-bit" (tronco); IQ4_NL (tabla PLE/n-gram); BF16 (mmproj de vision) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF; binarios MTP propios (`mtp-rt/`); tokenizador JSON/Jinja; mmproj GGUF |
| Tamano del repositorio | 34,0 GB (payload 33,99 GB / 31,65 GiB) |
| Modelo base | Qwen/Qwen3.8-Flash-Next (relacion: quantized) |
| Motor requerido | Sync-Strata v0.3.0 o superior |
| Pipeline | no disponible |

Detalle de ficheros principales:

| Fichero | Tamano | Descripcion |
|---|---:|---|
| `sync-v2-trunk-mix4-safe4p5.gguf` | 3.445.291.072 B (3,21 GiB) | Tronco compartido Mix4 safe 4.5-bit |
| `ple/sync-v2-ple-iq4nl.gguf` | 28.800.138.432 B (26,82 GiB) | Tabla PLE/n-gram IQ4_NL (ahorra 3,63 GiB frente al GGUF comun heredado) |
| `mtp-rt/dense.bin` | 116.099.072 B (110,72 MiB) | Pesos densos de la capa MTP |
| `mtp-rt/experts.bin` | 707.788.800 B (675,00 MiB) | Expertos de la capa MTP |
| `mtp-rt/draft_vocab.bin` | 425.196 B | Vocabulario de borrador (de Strata, MIT) |
| `tokenizer/` | 5,47 MiB (vocab) + 3,43 MiB (merges) | Tokenizador y plantilla de chat de Qwen3.8 |
| `mmproj-Qwen3.8-Flash-Next-BF16.gguf` | 907.543.008 B (865,50 MiB) | Proyector de vision BF16 opcional |

## Arquitectura y entrenamiento

El paquete es una cuantizacion, no un entrenamiento nuevo: no hay datos sobre corpus, numero de tokens, composicion del dataset ni fases de RLHF/DPO. La arquitectura base es la de Qwen3.8-Flash-Next, que la model card etiqueta como MoE; los ficheros `mtp-rt/experts.bin` confirman capas con mezcla de expertos y la existencia de una cabeza de prediccion multi-token (MTP).

La innovacion del paquete es la organizacion de los pesos en tres componentes: un tronco comun Mix4 "safe 4.5-bit" compartido por todas las variantes (S, M, L, XL), una tabla PLE/n-gram cuantizada a IQ4_NL que concentra 26,82 GiB del payload y una cabeza MTP separada para decodificacion especulativa, mas un proyector de vision BF16 tomado de ISTA-DASLab para cuando se necesita entrada multimodal. Los checksums SHA-256 de todos los ficheros se publican en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto por herencia de Qwen3.8-Flash-Next, con plantilla de chat Jinja incluida (`tokenizer/chat_template.jinja`).
- Razonamiento y codigo: capacidades del modelo base; no se detallan en la model card.
- Vision: opcional, mediante el `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (865,50 MiB); requiere soporte del motor para proyectores multimodales.
- Decodificacion especulativa: la cabeza MTP (`mtp-rt/`) se usa como borrador para acelerar la generacion.
- Capacidad multilingue: no disponible (la model card no lista idiomas).
- Tool calling, agentes y multi-step reasoning: no documentados en la informacion disponible.

## Casos de uso

- Inferencia local con varias variantes de tamano: el tronco compartido evita duplicar 3,21 GiB por cada variante (S, M, L, XL) en disco y en cache, lo que resulta util para equipos que sirven varios perfiles en un mismo nodo.
- Autoalojamiento en servidores propios con requisitos de red estrictos: al ser pesos GGUF cuantizados a ~4,5 bits con checksums verificables, se puede desplegar sin conexion a servicios externos y comprobar la integridad del artefacto antes de cargarlo.
- Aceleracion de generacion con MTP: la cabeza de borrador permite decodificacion especulativa en el motor Sync-Strata, reduciendo el coste por token en latencia interactiva.
- Procesamiento de imagenes en local: activando el mmproj BF16 el modelo pasa a ser multimodal para tareas de descripcion o extraccion de informacion de documentos escaneados.
- Experimentacion con cuantizacion de familias MoE: el repositorio sirve como referencia reproducible (con SHA-256 por fichero) para comparar FITQ v2.0.0 Mix4 e IQ4_NL frente a alternativas GGUF del mismo base model.
- Integracion en pipelines de agentes conversacionales: la plantilla de chat de Qwen3.8 y las etiquetas `conversational` y `endpoints_compatible` sugieren uso como backend de chat, siempre que el motor exponga la API esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El payload completo ocupa 31,65 GiB en disco; la tabla PLE/n-gram (26,82 GiB) domina el consumo de memoria y debe residir junto al tronco (3,21 GiB) y la cabeza MTP (~0,78 GiB).
- VRAM estimada: superior a los 32 GiB para carga completa con contexto moderado; no se dispone de medidas oficiales de VRAM pico ni de offload.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs de 48 GB; en GPUs de 24 GB (RTX 4090, 3090) la carga completa no cabe y requeriria particionado o offload a RAM.
- No se confirma que quepa en GPU de consumo sin offload; no hay datos de latencia ni throughput publicados.
- Opciones de despliegue: Sync-Strata v0.3.0 o superior (obligatorio segun la model card). No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Requiere un fichero `mmproj` adicional (865,50 MiB) solo si se usan capacidades de vision.

## Comparativa con modelos similares

| Aspecto | Sync-v2-shared | Qwen/Qwen3.8-Flash-Next | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
|---|---|---|---|
| Naturaleza | Pesos compartidos cuantizados (FITQ v2.0.0) | Modelo base original | Cuantizacion GGUF alternativa con mmproj BF16 |
| Tamano | 33,99 GB de payload | No disponible | No disponible |
| Cuantizacion | Mix4 safe 4.5-bit + IQ4_NL | Pesos originales | GSQ-RCO |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Qwen Community License 1.0 | Qwen Community License 1.0 | No disponible |
| Motor | Sync-Strata >= v0.3.0 | Segun ecosistema Qwen | GGUF estandar |
| Uso previsto | Variantes S/M/L/XL con tronco comun | Referencia y ajuste | Vision en GGUF |

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos especificos de una variante (S, M, L, XL) y sin Sync-Strata v0.3.0 o superior, no se puede ejecutar.
- Restriccion clara de motor: la model card solo cita Sync-Strata; el uso con llama.cpp, Ollama o vLLM no esta documentado.
- Licencia Qwen Community License 1.0 marca `license: other`; conviene revisar los terminos comerciales en el fichero `LICENSE` de 3.235 bytes antes de produccion.
- Cuantizacion agresiva (~4,5 bits en el tronco e IQ4_NL en la tabla PLE/n-gram): cabe esperar degradacion respecto al base model en tareas sensibles a precision, sin datos publicados que la cuantifiquen.
- Sin evaluaciones publicadas: no hay benchmarks, longitud de contexto ni lista de idiomas, por lo que la calidad no se puede verificar desde la informacion disponible.
- Repositorio con 0 descargas y 0 likes y creado el 30-12-2026: no hay evidencia de uso en comunidad ni de mantenimiento.
- Riesgo de alucinacion y sesgos del base model: no evaluado ni reportado en la model card.
- Los enlaces devueltos por la busqueda web (sync.com, sync.so, sync.top) no guardan relacion con este modelo; no se han usado como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Sync-v2-shared
- Licencia: https://huggingface.co/sync-strata/Sync-v2-shared/blob/main/LICENSE
- Checksums: https://huggingface.co/sync-strata/Sync-v2-shared/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fuente del mmproj BF16: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata (origen del fork): https://github.com/Niko1221/Strata
