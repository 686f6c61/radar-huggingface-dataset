# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-FP8 es una version cuantizada en FP8 de un ajuste fino en japones del modelo MoE Qwen4-35B-A3B, publicado por el usuario yasono-enpitsu. Se construye sobre el modelo base no censurado `nokeepai/Qwen4-35B-A3B-Unbound-FP8` (v1.4), al que se le ha incrustado un parche de una columna en la capa de salida (`lm_head.weight`, via `unbound_ja1col_patch.npz` con escala 1.15) para reducir la mezcla de ingles y chino en respuestas en japones.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con 56.823.261.843 parametros totales en pesos (segun metadatos del Hub) y aproximadamente 3B activos por token segun la nomenclatura A3B. El repositorio pesa 101.1 GB y esta dividido en 33 shards safetensors en formato FP8. La licencia es Apache 2.0 y el autor lo declara como modificacion personal no oficial, sin garantias.

Su relevancia es limitada pero concreta: es una de las pocas variantes en japones de un MoE grande con pesos FP8 listos para vLLM, SGLang o Transformers, y ofrece una alternativa "uncensored" para desarrolladores que necesitan generacion en japones con menos rechazos. El autor indica que la generacion se verifico expandiendo los pesos FP8 a BF16 en CPU, pero que la ejecucion nativa en FP8 sobre GPU no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (safetensors); versiones alternativas en GGUF Q4_K_M + Basalt NVFP4 y BF16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), 33 shards, 101.1 GB de repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts de la familia Qwen4, con pesos almacenados en FP8 y divididos en 33 archivos safetensors. La model card no detalla el numero de capas, dimensiones ocultas, numero de expertos ni la composicion del dataset de entrenamiento. Tampoco se documenta si el ajuste fino original uso RLHF, DPO u otra tecnica de alineamiento; el etiquetado "uncensored" sugiere que se ha trabajado sobre una version sin filtros de rechazo, pero no hay metodologia publicada.

La innovacion tecnica declarada es el parche `unbound_ja1col_patch.npz` con escala 1.15 aplicado directamente a `lm_head.weight`. Se trata de una modificacion de una columna en la matriz de proyeccion final que sesga la distribucion de tokens hacia vocabulario japones, reduciendo la contaminacion con ingles y chino en respuestas. El modelo base es `nokeepai/Qwen4-35B-A3B-Unbound-FP8` v1.4, y el autor documenta que la generacion se valido expandiendo FP8 a BF16 en CPU, sin verificar la inferencia FP8 nativa en GPU.

## Capacidades

- Generacion de texto en japones e ingles, con enfasis en reducir mezcla de idiomas en respuestas japonesas.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se documentan evaluaciones especificas).
- Capacidad multilingue limitada a ja y en segun los metadatos; no se declaran otros idiomas.
- Comportamiento "uncensored": el autor indica que el modelo base Unbound reduce rechazos, aunque no se especifica el alcance.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Generacion de contenido en japones con menos mezcla de idiomas: el parche en `lm_head` reduce la aparicion de ingles y chino en respuestas, util para asistentes conversacionales en japones donde la pureza del idioma es critica.
- Despliegue en vLLM o SGLang: al estar en FP8 safetensors, encaja en pipelines de inferencia de alto rendimiento con cuantizacion nativa, siempre que se valide la ejecucion FP8 en GPU (no verificada por el autor).
- Investigacion sobre ajuste de sesgo lexico en capas de salida: el parche de una columna con escala 1.15 es un caso reproducible y documentado (incluye `REPRODUCE.md` y `SHA256SUMS.txt`) para estudiar como modificar `lm_head` afecta la distribucion de idiomas.
- Experimentacion con modelos "uncensored" en japones: util para equipos que evaluan el impacto de eliminar filtros de rechazo en tareas creativas o de analisis, con la advertencia de que es una modificacion personal sin garantias.
- Fine-tuning posterior: existe una version BF16 en el mismo perfil del autor, pensada para reentrenamiento o recuantizacion, lo que facilita adaptar el modelo a dominios japoneses especificos.
- Evaluacion comparativa de cuantizaciones: al ofrecer FP8, GGUF Q4_K_M + Basalt NVFP4 y BF16, permite medir degradacion de calidad entre formatos en un mismo modelo base.
- Prototipado en local con llama.cpp u Ollama: la variante GGUF Q4_K_M del repositorio hermano permite ejecutar el modelo en hardware consumer, aunque esta ficha cubre la version FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia FP8: aproximadamente 57 GB solo de pesos (56.8B parametros a 1 byte), mas overhead de KV cache y activaciones; en la practica se necesitan del orden de 70-80 GB para contexto moderado.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090 24 GB con tensor parallelism si el runtime lo soporta).
- No cabe en una GPU consumer individual de 24 GB en FP8; para ese escenario el autor ofrece la variante GGUF Q4_K_M.
- Opciones de despliegue: vLLM, SGLang y Transformers para FP8 safetensors; llama.cpp y Ollama para la variante GGUF; el autor menciona Strata y RTX 5000 series para el formato Basalt NVFP4.
- Latencia y throughput: no disponibles. El autor solo confirma generacion de texto expandiendo FP8 a BF16 en CPU, sin mediciones de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-FP8 (este) | 56.8B totales, ~3B activos | no disponible | Apache 2.0 | safetensors FP8 | Ajuste japones uncensored sobre Unbound v1.4 |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Modelo base oficial |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | no disponible en la informacion | no disponible | no disponible en la informacion | safetensors FP8 | Base no censurada v1.4 sin parche japones |
| yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA (GGUF) | mismo modelo | no disponible | Apache 2.0 | GGUF Q4_K_M + Basalt NVFP4 | Variante para llama.cpp y RTX 5000 |
| yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16 | mismo modelo | no disponible | Apache 2.0 | safetensors BF16 | Variante para reentrenamiento y recuantizacion |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Modificacion personal no oficial y sin garantias, segun declara el propio autor; no apta para produccion sin validacion propia.
- La inferencia nativa en FP8 sobre GPU no ha sido verificada por el autor; solo se confirmo generacion expandiendo a BF16 en CPU.
- El etiquetado "uncensored" implica que el modelo puede producir contenido que otros modelos rechazan; requiere filtros y politicas de uso en cualquier despliegue publico.
- Idiomas limitados a japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- El parche en `lm_head` con escala 1.15 es una modificacion heuristica; puede sesgar la distribucion de tokens y afectar tareas fuera del japones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Unbound y sus terminos deben revisarse por separado (el autor incluye `NOTICE` y `NOTICE-Unbound-JA-LPFja1c.txt`).
- Repositorio de 101.1 GB en 33 shards: la descarga y el almacenamiento requieren planificacion; hay que mantener consistencia de revision entre configuracion, indice y pesos.
- Solo 78 descargas y 3 likes en el momento de la consulta: ecosistema muy pequeno, sin validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Revision v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8/tree/v2.1
- Revision v2.0: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8/tree/v2.0
- Repositorio principal (GGUF): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Repositorio BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Modelo base no censurado: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Revision v1.4 del base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8/tree/v1.4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
