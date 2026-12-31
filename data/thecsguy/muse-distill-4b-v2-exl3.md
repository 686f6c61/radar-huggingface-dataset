# thecsguy/Muse-Distill-4B-V2-EXL3

## Resumen

Muse-Distill-4B-V2-EXL3 es una destilación del modelo `meta-models/Muse-Glimmer-1.5-30B` sobre la base `Qwen/Qwen3-4B-Thinking-2507`, cuantizada en EXL3 con tasas mixtas y publicada por el usuario thecsguy en Hugging Face. El autor indica que la destilación se realizó con trazas de cadena de razonamiento verificadas por ejecución, lo que orienta el entrenamiento hacia tareas de razonamiento matemático y generación de código con resultados comprobables.

El artefacto combina pesos EXL3 (formato trellis) con embeddings `HAD128_IQ2_XXS` y un borrador especulativo DFlash-2 de 3 capas compartido, distribuido como GGUF de 113 MiB. Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento de ~4B parámetros en hardware de consumo con decodificación especulativa, manteniendo licencia Apache 2.0 heredada del modelo base.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no consta documentación adicional, evaluación independiente ni resultados de benchmarks fuera de los publicados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Thinking-2507, con cuantización trellis EXL3 y embeddings HAD128_IQ2_XXS; el borrador especulativo DFlash-2 es un modelo auxiliar de 3 capas |
| Parametros totales | 248.918.784 (metadatos de pesos completos del Hub, según el campo proporcionado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 con tasas mixtas: variante 4b-1.94g con K3.5/K4 (3,90 bpw) y variante 4b-1.10g con K2/K2.5/K3 (2,07 bpw); embeddings HAD128_IQ2_XXS; borrador especulativo en GGUF Q3_K-MIX |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (formato trellis EXL3) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Thinking-2507` y ha sido destilado desde `meta-models/Muse-Glimmer-1.5-30B` mediante trazas de cadena de razonamiento verificadas por ejecución. La cuantización posterior emplea EXL3 con tasas mixtas: la variante 4b-1.94g usa `K3.5`/`K4` (3,90 bpw) y la variante 4b-1.10g usa `K2`/`K2.5`/`K3` (2,07 bpw), ambas con embeddings `HAD128_IQ2_XXS`, según indica el autor.

Se acompaña de un borrador especulativo DFlash-2 de 3 capas, compartido y entrenado con divergencia KL on-policy, distribuido en `dflash-muse-v2-4b-3L-Q3_K-MIX.gguf` (113 MiB). No consta en la documentación disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento posteriores a la destilación.

## Capacidades

- Generación de texto con modo de razonamiento, heredado de la base Qwen3-Thinking y reforzado por la destilación con trazas de cadena de razonamiento.
- Razonamiento matemático: el autor reporta 78 % en GSM8K y 65 % en MATH-500 para la variante 4b-1.94g.
- Generación de código: 64 % en HumanEval (4b-1.94g) y 44 % en HumanEval (4b-1.10g).
- Seguimiento de restricciones de instrucción: 93,3 % en el subconjunto de restricciones de instrucción del compuesto de 290 prompts reportado por el autor.
- Decodificación especulativa mediante el borrador DFlash-2 de 3 capas, orientada a aumentar el throughput en inferencia local.
- Capacidades multilingües: no disponibles en la documentación del modelo.
- Soporte de tool calling, agentes y visión: no documentados.

## Casos de uso

- Inferencia local en equipos Apple Silicon con Metal: las variantes EXL3 están pensadas para el motor trellis y el autor reporta 100-145 tok/s en Apple M6 con Metal 4 NAX usando DFlash-2, lo que permite ejecución interactiva de un modelo de razonamiento de ~4B sin GPU dedicada.
- Prototipado de razonamiento matemático en entornos con poca memoria: la variante 1.10 GiB (2,07 bpw) ocupa poco espacio en disco y memoria, manteniendo 77 % en GSM8K, lo que la hace útil para pruebas de pipelines de resolución de problemas aritméticos.
- Generación de código con verificación por ejecución: los datos de HumanEval (64 %) sugieren un uso razonable como asistente de completado de funciones cortas en local, aunque conviene validar el output con tests antes de integrarlo en producción.
- Evaluación y experimentación con decodificación especulativa: el borrador DFlash-2 (3 capas, 113 MiB) permite reproducir experimentos de draft-model speculative decoding sobre el modelo cuantizado.
- Aplicaciones con requisitos de restricción de formato de salida: el dato de 93,3 % de cumplimiento de restricciones de instrucción apunta a escenarios donde se fuerzan formatos estrictos (JSON, plantillas), aunque el dato proviene de un subconjunto interno del autor.
- Investigación sobre destilación con trazas verificadas: el modelo sirve de referencia para estudiar cómo transfieren capacidades las trazas de cadena de razonamiento ejecutadas sobre una base instructiva más pequeña.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card, sobre un compuesto interno de 290 prompts:

| Metrica | 4b-1.94g (3,90 bpw) | 4b-1.10g (2,07 bpw) |
|---|---|---|
| Compuesto 290 prompts | 62,1 % | 46,5 % |
| GSM8K | 78 % | 77 % |
| MATH-500 | 65 % | No disponible |
| HumanEval | 64 % | 44 % |
| Restricciones de instrucción | 93,3 % | No disponible |
| Throughput (Apple M6, Metal 4 NAX con DFlash-2) | 100-145 tok/s | 100-130 tok/s |

No hay comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM/espacio en disco: 4b-1.94g ocupa 1,94 GiB; 4b-1.10g ocupa 1,10 GiB; el borrador DFlash-2 ocupa 113 MiB.
- GPU recomendadas: el autor cuantifica el rendimiento en Apple M6 con Metal 4 NAX. No hay datos para GPUs AMD, NVIDIA ni Intel en la documentación disponible.
- Cabe en hardware de consumo: el tamaño de los artefactos (1,10-1,94 GiB) es compatible con GPU de consumo con 4 GB o más de VRAM, aunque no hay cifras medidas en esas plataformas.
- Opciones de despliegue: el Hub lista la librería `trellis`; la decodificación especulativa requiere cargar el borrador DFlash-2 adicional. No consta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: 100-145 tok/s (4b-1.94g) y 100-130 tok/s (4b-1.10g) en Apple M6 Metric, medidos con DFlash-2 activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Distill-4B-V2-EXL3 (4b-1.94g) | ~4B base, 3,90 bpw | No disponible | Apache 2.0 | Destilado de Muse-Glimmer-1.5-30B; 62,1 % en compuesto de 290 prompts del autor |
| Qwen/Qwen3-4B-Thinking-2507 | ~4B | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base sin cuantizar |
| Modelos comparables de ~3-4B | No disponible | No disponible | No disponible | Sin datos verificados en la informacion disponible |

## Limitaciones y advertencias

- Los resultados publicados proceden del autor y de un compuesto de 290 prompts no auditado; no hay evaluación independiente.
- Las cifras de parámetros en metadatos del Hub (248.918.784) no coinciden con lo esperable para un modelo etiquetado como 4B; conviene verificar el campo al cargar el modelo.
- La cuantización agresiva (2,07 bpw en la variante ligera) degrada de forma notable HumanEval (44 % frente a 64 %), por lo que no es adecuada para tareas de código.
- No hay documentación sobre sesgos, idiomas soportados ni robustez frente a contenido sensible.
- La longitud de contexto no está indicada; no debe asumirse la ventana de la base Qwen3-4B-Thinking-2507 sin comprobarla en el checkpoint.
- La decodificación especulativa con DFlash-2 requiere cargar un artefacto adicional y un motor compatible; no se documentan requisitos de versión.
- Licencia Apache 2.0: en principio permite uso comercial, pero no consta aclaración del autor sobre condiciones adicionales de la destilación desde Muse-Glimmer-1.5-30B.
- El número de descargas y likes es 0 en el momento de la ficha; no hay señal de comunidad ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/thecsguy/Muse-Distill-4B-V2-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Modelo fuente de la destilación (referenciado en la model card): `meta-models/Muse-Glimmer-1.5-30B` (sin URL confirmada en la informacion disponible)
