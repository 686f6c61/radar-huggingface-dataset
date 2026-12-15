# nokkela-ai/Nanbeige4.3-3B-FP8

## Resumen

Nanbeige4.3-3B-FP8 es la version cuantizada en FP8 del modelo Nanbeige4.3-3B, un LLM de 3.000 millones de parametros no de embedding (4.169.800.704 parametros totales registrados en los metadatos del Hub) desarrollado por Nanbeige. Esta publicacion concreta, `nokkela-ai/Nanbeige4.3-3B-FP8`, es un fork independiente de `Nanbeige/Nanbeige4.3-3B-FP8` realizado por Nokkela.AI, que conserva la licencia Apache 2.0 y el formato de cuantizacion del original.

El modelo emplea cuantizacion FP8 (E4M3) por bloques de 128x128 con cuantizacion dinamica de activaciones y soporte de KV cache en `fp8_e4m3`. Su principal atractivo es la combinacion de un tamano reducido (checkpoint de 4,84 GiB) con una ventana de contexto de hasta 524.288 tokens (512K), lo que lo hace adecuado para despliegues en una sola GPU con motores de inferencia como SGLang o vLLM.

Es relevante ahora porque los modelos de 3B con contexto de 512K y soporte nativo de tool calling y modo de razonamiento permiten construir agentes y pipelines de codigo en hardware de gama media-alta (Hopper, Ada Lovelace, Blackwell), sin necesidad de clusters multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia Nanbeige; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 3B no de embedding segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | FP8 (E4M3), bloques 128x128, activaciones dinamicas; KV cache `fp8_e4m3`. Existen variantes BF16, INT8, INT4, GGUF y DFlash2 del modelo base |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB; checkpoint de 4,84 GiB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Nanbeige4.3-3B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado en esta publicacion es el proceso de cuantizacion: pesos FP8 E4M3 con bloques de 128x128 y cuantizacion dinamica de activaciones, disenado para GPUs con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell, SM89+). El checkpoint ocupa 4,84 GiB.

El modelo expone un template de chat con tres opciones de control: `enable_thinking` para activar o desactivar trazas de razonamiento (activado por defecto), `preserve_thinking` para conservar el razonamiento de turnos anteriores del asistente en conversaciones multi-turno, y `tools` / `tool_call_format` para habilitar tool calling (formato `"xml"` recomendado, `"json"` tambien soportado). La model card recomienda `preserve_thinking=True` para uso de herramientas multi-turno, tareas de oficina y agentes de codigo, y `False` para chat y QA general.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo de razonamiento activable mediante la opcion `enable_thinking` del template de chat (etiquetas think), con posibilidad de desactivarlo para respuestas rapidas.
- Tool calling / function calling con formatos `xml` y `json`.
- Uso en agentes y razonamiento multi-paso, con `preserve_thinking` para mantener el contexto de razonamiento entre turnos.
- Ventana de contexto de hasta 512K tokens, adecuada para documentos largos y sesiones extensas.
- Ajustes de inferencia diferenciados por escenario: para tareas agenticas y de tool use se recomienda temperatura 1.0, top_p 0.95, top_k 20 y hasta 65.536 tokens nuevos; para razonamiento y chat, temperatura 0.6, top_p 0.95, top_k 20 y hasta 131.072 tokens nuevos.
- Soporte de despliegue en SGLang y vLLM con parsers especificos (`--reasoning-parser nanbeige` / `qwen3` y `--tool-call-parser nanbeige` / `qwen3_coder`).

## Casos de uso

- Agentes de codigo multi-turno: el modelo soporta tool calling y `preserve_thinking=True`, lo que permite mantener trazas de razonamiento entre turnos en sesiones de edicion de codigo o ejecucion de herramientas, con hasta 65.536 tokens nuevos por turno recomendados por el autor.
- Analisis de documentos largos: con 512K tokens de contexto, puede procesar informes extensos, contratos o bases de codigo completas en una sola pasada, sin necesidad de chunking agresivo.
- Atencion al cliente automatizada: el template de chat y el modo no-thinking (`enable_thinking=False`) permiten respuestas rapidas en conversaciones multi-turno, con la opcion de activar razonamiento cuando la consulta lo requiera.
- Asistentes de oficina y automatizacion de tareas: la model card menciona explicitamente tareas de oficina entre los escenarios recomendados para `preserve_thinking=True`, lo que encaja con flujos que encadenan varias llamadas a herramientas.
- Despliegue en produccion con SGLang o vLLM: el checkpoint FP8 con KV cache `fp8_e4m3` esta pensado para servirse en una sola GPU con `--tp-size 1` / `--tensor-parallel-size 1`, reduciendo coste de infraestructura frente a modelos mayores.
- Razonamiento y chat en ingles y chino: el modelo declara soporte para ambos idiomas, lo que lo hace util en productos bilingues o en mercados donde el chino es idioma principal.
- Evaluacion comparativa de cuantizaciones: al existir variantes BF16, FP8, INT8, INT4 y GGUF del mismo modelo base, puede usarse para medir el impacto de la cuantizacion en calidad y latencia dentro de un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 4,84 GiB, por lo que la inferencia requiere al menos esa cantidad mas el espacio de KV cache. La model card no proporciona cifras de VRAM total para contextos largos.
- GPU recomendadas: NVIDIA Hopper (H100, H800, H20), Ada Lovelace (L40S, RTX 4090) y Blackwell (SM89+), es decir, GPUs con Tensor Cores FP8 nativos.
- Cabe en GPU de consumo: si, en RTX 4090 (Ada Lovelace) segun la lista de GPUs soportadas por el autor.
- Opciones de despliegue: SGLang y vLLM son los motores soportados oficialmente, con ejemplos de lanzamiento en la model card (incluido `--kv-cache-dtype fp8_e4m3` en SGLang y `--kv-cache-dtype fp8` en vLLM). No se menciona soporte de llama.cpp u Ollama para esta variante FP8; para ello existe la variante GGUF del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FP8 (nokkela-ai, este repo) | 4.169.800.704 totales (3B no de embedding) | 524.288 tokens | FP8 E4M3, bloques 128x128 | apache-2.0 | Hugging Face (35 descargas, 0 likes) |
| Nanbeige4.3-3B (BF16) | 3B no de embedding | 512K | BF16 | apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-INT8 | 3B no de embedding | 512K | INT8 | apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-INT4 | 3B no de embedding | 512K | INT4 | apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-GGUF | 3B no de embedding | 512K | GGUF | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino segun la model card; no hay declaracion de soporte para castellano ni otros idiomas.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- La cuantizacion FP8 puede degradar la calidad respecto al modelo BF16 original; no se documenta la magnitud de esa perdida.
- Requiere GPUs con Tensor Cores FP8 nativos (Hopper, Ada Lovelace, Blackwell, SM89+); no es compatible con GPUs anteriores en el modo FP8.
- Es un fork independiente de Nokkela.AI, no la publicacion oficial de Nanbeige; conviene verificar que el contenido coincide con el original antes de usarlo en produccion.
- El modelo es de 3B parametros, por lo que cabe esperar mayor riesgo de alucinacion y menor capacidad de razonamiento que modelos de mayor tamano, aunque no se documenta explicitamente.
- La model card no detalla sesgos conocidos ni restricciones adicionales de uso; la licencia Apache 2.0 permite uso comercial sin restricciones declaradas.
- El repositorio tiene un historial minimo (35 descargas, 0 likes) y fue creado y actualizado el mismo dia (2026-12-12), lo que reduce la evidencia de validacion por la comunidad.
- No se documentan requisitos de VRAM para contextos de 512K; el KV cache en FP8 puede consumir una cantidad significativa de memoria en ventanas muy largas.

## Enlaces

- Repositorio Hugging Face (este fork): https://huggingface.co/nokkela-ai/Nanbeige4.3-3B-FP8
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- FP8 original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
