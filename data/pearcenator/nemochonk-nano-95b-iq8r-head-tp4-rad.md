# Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD

## Resumen

NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD es un contenedor de pesos cuantizados en formato `.rad` para el modelo multimodal Mistral 5 NemoChonk Nano (95,2B parámetros totales y 6,7B activos), un modelo de mezcla de expertos con torre de visión Pixtral de 30 capas. Lo publica el usuario Pearcenator en Hugging Face y está específicamente optimizado para servirse con Radiance v2.13.0 y TP4-Lab sobre GPUs AMD RDNA4 (`gfx1201`, por ejemplo, Radeon R9700). El problema que resuelve es ofrecer una versión de pesos con precisión reducida pero casi equivalente al modelo nativo BF16, lista para paralelismo tensorial de 4 vías en hardware AMD.

El contenedor ocupa 54,93 GiB y combina un tronco cuantizado IQ8R rotado (`w8a8`, transformada FWHT de 128), una cabeza LM en `int8` sin rotar, expertos enrutados nativos MXFP4 y la torre de visión intacta. El autor reporta una divergencia KL media de 0,008149 nats y una coincidencia top-1 del 94,25 % frente a un oráculo BF16, además de 300/300 respuestas deterministas bit a bit en TP4. Es relevante porque demuestra una vía viable para ejecutar modelos MoE de ~95B con contexto de 512K en cuatro GPUs de consumo profesional AMD de 32 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con torre de visión Pixtral de 30 capas; detalles internos de la arquitectura no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 512K (contexto FP8 KV según la model card); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ8R (`w8a8` con FWHT-128, grupo 256 en tronco y bloque MTP; grupo 128 en `gdp_out`), LM head en `int8` sin rotar (grupo 128), expertos enrutados nativos MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other` de Mistral) |
| Formato de pesos | `.rad` (Radiance, ABI 53) |
| Tamaño del contenedor | 54,93 GiB (58.977.361.920 bytes), SHA-256 `0a5e90b081a9a8c8df6fdb9b4270dd9c294374c89314732d33a174415e939fb1` |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Biblioteca | radiance |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 95,2B parámetros totales y 6,7B activos, multimodal (entrada de imagen y texto) y con una torre de visión Pixtral de 30 capas. El contenedor distribuido por Pearcenator aplica cuantización selectiva por componente: el tronco y el bloque MTP usan IQ8R con rotación FWHT-128 en grupos de 256 (y grupos de 128 en `gdp_out` para que el cociente `K / 4 = 384` divida de forma exacta en TP1, TP2 y TP4), la cabeza de salida `output.weight` queda en `int8` sin rotar con grupos de 128 y los expertos enrutados permanecen en MXFP4 nativo bit a bit. Incluye además una lista corta de vocabulario para decodificación especulativa mediante predicción multi-token (MTP) con `nemochonk-draft-vocab.txt`, de 65.536 IDs sobre el vocabulario Tekken v15 de 262.144 tokens.

Respecto al entrenamiento, no se detalla en la información disponible el número de tokens, la composición del dataset, ni si hubo las fases de ajuste típicas como RLHF o DPO. El autor sí documenta que el contenedor está pensado para runtime Radiance v2.13.0 y TP4-Lab con paralelismo tensorial de 4 vías, y que la fidelidad se valida frente a un oráculo BF16 con KLD media de 0,008149 nats, perplejidad de 14,2059 frente a 14,0727 (factor 1,0095×) y 94,25 % de coincidencia top-1 en 539 posiciones de 16 documentos reservados.

## Capacidades

- Generación de texto multimodal: entrada image-text-to-text con torre de visión Pixtral de 30 capas ya integrada.
- Razonamiento y resolución de problemas: el benchmark del autor mide separadamente cargas de razonamiento, matemáticas y redacción, con 403,4 tok/s en matemáticas y 337,5 tok/s en razonamiento.
- Generación de código y edición de ficheros: el autor reporta 397,6 tok/s en código y 410,0 tok/s en `file_edit` en su conjunto de pruebas.
- Salida estructurada y `tool calling`: llamadas a herramientas estructuradas `[TOOL_CALLS]` verificadas en TP4.
- Agentes y razonamiento de varios pasos: la model card menciona control de esfuerzo de razonamiento mediante `reasoning_effort` (valores `low`, `high`, `max`).
- Decodificación especulativa MTP: lista corta de vocabulario de 65.536 IDs y verificación exacta del tronco, con coincidencia exacta de tokens en modo especulativo.
- Multilingüismo: no disponible (no se documentan los idiomas soportados).

## Casos de uso

- Servicio de inferencia multimodal sobre GPUs AMD RDNA4: el contenedor está listo para TP4 con `placement: all_vram` en 4× R9700, de modo que un equipo con hardware AMD puede servir un MoE de ~95B en local sin depender de CUDA.
- Atención al cliente con contexto muy largo: con una ventana de 512K tokens en KV FP8, el modelo puede mantener conversaciones extensas o procesar expedientes completos como contexto previo a la respuesta.
- Edición y mantenimiento de código asistido: la carga `file_edit` se mide explícitamente y la llamada a herramientas estructuradas permite integrar el modelo en agentes que aplican parches a ficheros.
- Generación de documentación y resúmenes técnicos: la carga `summarization` alcanza 404,6 tok/s con el runtime recomendado, suficiente para procesar grandes volúmenes de texto en streaming.
- Automatización con formularios de salida JSON: la carga `json` puntúa 431,0 tok/s y el modelo está verificado para devolver respuestas estructuradas conformes al esquema, útil en pipelines de extracción de datos.
- Análisis de imágenes con texto asociado: al incluir la torre Pixtral, sirve para clasificar, describir o extraer campos de capturas, documentos escaneados o gráficos.
- Evaluación de modelos en entorno de laboratorio: la coincidencia bit a bit de 300/300 respuestas greedies en TP4 permite reproducibilidad exacta en comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales conocidos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad frente al oráculo BF16 y cifras de throughput en su conjunto de pruebas BetterBench `26.12.2.2` con 4× R9700 en TP4, límite estricto de 210 W y `-70 mV`, contexto 512K:

| Métrica | Valor |
|---|---:|
| KLD media (frente a BF16) | 0,008149 nats |
| Coincidencia top-1 | 94,25 % |
| Perplejidad | 14,2059 vs 14,0727 (1,0095×) |
| Respuestas deterministas (TP4) | 300 / 300 bit-idénticas |
| Decode ponderado combinado | 382,1 tok/s |
| TTFT p50 / update p99 | 43,4 ms / 9,6 ms |
| Concurrencia c=8 (agregado) | 943,6 tok/s |
| Decode `json` / `file_edit` / `summarization` | 431,0 / 410,0 / 404,6 tok/s |
| Decode `math` / `code` / `reasoning` | 403,4 / 397,6 / 337,5 tok/s |
| Decode `chat` / `prose` | 335,8 / 328,2 tok/s |
| Prefill en frío 2K / 8K / 16K / 32K / 64K | 11.018,9 / 13.402,0 / 13.607,5 / 13.749,5 / 13.490,1 tok/s |

La comparativa histórica con la base v2.10.1 (`IQ8R-Head EP4` frente a referencias BF16) muestra mejoras de decodificación de entre el +48,7 % y el +55,6 % en cargas como `math`, `json` o `file_edit`, y reducciones de TTFT (41 ms frente a 54 ms) y de latencia de actualización (9,1 ms frente a 13,2 ms).

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa exactamente 54,93 GiB. Con `placement: all_vram` en TP4 el autor indica unos 13,0 GiB por tarjeta de pesos (torre de visión en RAM fijada) más KV FP8 para 512K de contexto.
- Configuración recomendada: 4× Radeon R9700 de 32 GB (RDNA4, `gfx1201`) en paralelismo tensorial de 4 vías, con Radiance v2.13.0 + TP4-Lab (ABI 53). Alternativa de 2× R9700 de 32 GB más 128 GB de RAM usando `expert_tiered`, con decodificación aproximada de 50,0 tok/s y 7,83 GiB por tarjeta de KV en TP2.
- ¿Cabe en GPU de consumo? No en una sola tarjeta: el contenedor supera 54 GiB. Sí en un conjunto de 2 o 4 GPUs humor profesional AMD de 32 GB como las R9700 mencionadas; no se documenta compatibilidad con GPUs de consumo NVIDIA (el runtime y los kernels son específicos de ROCm/RDNA4).
- Opciones de despliegue: Radiance v2.13.0 con TP4-Lab (kernels `libr4d,spechub,libavx,libgeneric,libref`), servidor HTTP en el puerto 8000 y configuración `configs/nemochonk-nano-tp4-allvram.yaml`. No se documentan otras rutas de despliegue tipo vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: con 4× R9700 TP4 a 210 W, decode ponderado de 382,1 tok/s en un flujo, 943,6 tok/s en c=8 y prefill en frío de hasta 13.749,5 tok/s en 32K.

## Comparativa con modelos similares

No se dispone de una comparación con modelos de misma categoría en la información proporcionada; el único modelo que cita el autor es el Mistral 5 Flash 422B-A24B en una versión podada, de un tamaño muy distinto.

| Modelo | Parámetros (total/activo) | Contexto | Rendimiento (reportado) | Licencia | Hardware |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95,2B / 6,7B | 512K (KV FP8) | 382,1 tok/s decode ponderado, 943,6 tok/s en c=8 (4× R9700 TP4) | mistral-5-ecosystem-open-weight-license | 4× R9700 32 GB (52 KiB pesos; 13 GiB/tarjeta con visión en RAM) o 2× R9700 + 128 GB RAM |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | no disponible (versión podada de 422B-A24B) | no disponible | 162,0 tok/s decode ponderado, 371,6 tok/s en c=8, 4.668,4 tok/s prefill 64K en TP4; 50,0 tok/s en TP2 de 192 GiB | licencia Mistral (según el autor) | 4× R9700 en TP4; TP2 requiere 192 GiB de memoria total |
| Referencia BF16 TP4 de NemoChonk Nano (misma base) | 95,2B / 6,7B | no disponible | 214,7 tok/s ponderado en la versión v2.10.1 (mejora del +48,7 % en IQ8R-Head) | mesma licencia | 4× R9700 TP4 |

## Limitaciones y advertencias

- Formato propietario: el peso está en `.rad` de Radiance; no es directamente utilizable en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA. Requiere runtime específico y kernels ROCm para RDNA4 (`gfx1201`).
- Licencia: `mistral-5-ecosystem-open-weight-license`, de tipo `other`; hay que revisar los términos para uso comercial y distribución, además del requisito de incluir aviso de licencia en distribución.
- Idiomas: la model card no documenta los idiomas soportados; no se puede asumir cobertura multilingüe amplia sin verificación.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgo ni de robustez frente a alucinaciones en la información disponible.
- Cuantización: aunque el KLD medio frente a BF16 es de 0,008149 nats, es una cuantización con pérdida; conviene validar en el dominio propio antes de pasar a producción.
- Configuración sensible del servidor: el autor advierte de que la plantilla `mistrallarge5.jinja` solo admite `low`, `high` y `max` en `reasoning_effort` (otros valores provocan HTTP 400 si no se mapean) y recomienda desactivar `shortcut-overlap` y `weight-prefetch` en multiprocesador RDNA4 para evitar bloqueos de arbitraje de MES.
- Contexto: la ventana de 512K depende de KV en FP8 y de la configuración `all_vram`; en el modo `expert_tiered` de 2 tarjetas el rendimiento baja notablemente (50 tok/s reportados para el modelo Flash en TP2, dato que no debe extrapolarse directamente a este contenedor).

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración TP4 all-VRAM: https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-nemochonk-nano-allvram.yaml
- Contenedor relacionado NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Sumas de comprobación del contenedor: `SHA256SUMS.txt` en el repositorio de Hugging Face
