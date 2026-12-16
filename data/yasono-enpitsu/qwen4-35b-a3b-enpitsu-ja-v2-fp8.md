# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2-FP8 es una variante en punto flotante de 8 bits (FP8) de un ajuste fino en japones realizado sobre el modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario yasono-enpitsu. El modelo parte de la version sin censura `nokeepai/Qwen4-35B-A3B-Unbound-FP8` (Unbound v1.4) y aplica un parche de una columna sobre la capa de salida (`lm_head.weight`, con escala 1,15) para reducir la mezcla de ingles y chino en las respuestas en japones.

Se trata de una modificacion personal no oficial, distribuida bajo licencia Apache 2.0, con pesos en formato safetensors y cuantizacion FP8. El repositorio ocupa 101,1 GB y los metadatos del Hub reportan 56.823.261.843 parametros totales, coherentes con un modelo MoE de aproximadamente 35.000 millones de parametros activos. La ficha se orienta a desarrolladores e investigadores que quieran evaluar rapidamente su idoneidad para despliegues en japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 35.000 millones (por el sufijo A3B del nombre base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este repositorio); tambien existen versiones GGUF Q4_K_M con Basalt NVFP4 y BF16 en repositorios hermanos |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 particiones, segun la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4_moe` del Qwen4-35B-A3B, un transformer con capas de mezcla de expertos. Sobre esa base se aplico primero el ajuste sin censura Unbound v1.4 de nokeep.ai y despues un parche japones de una columna en la matriz de proyeccion final `lm_head.weight` (archivo `unbound_ja1col_patch.npz`, escala 1,15), disenado para reducir la contaminacion con ingles y chino en las respuestas en japones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del parche de salida. La model card indica que la generacion de texto se verifico expandiendo los pesos FP8 a BF16 en CPU, y que la ejecucion nativa en FP8 sobre GPU no ha sido validada por el autor.

## Capacidades

- Generacion de texto en japones e ingles, con un ajuste especifico para reducir la mezcla de idiomas en respuestas en japones.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades concretas en esta ficha.
- Comportamiento sin censura (uncensored) heredado de la base Unbound v1.4.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (se espera herencia del modelo base, pero no esta confirmado).
- Capacidades multilingues limitadas a japones e ingles segun las etiquetas del repositorio.
- Modo de pensamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Asistentes conversacionales en japones: el parche sobre `lm_head` reduce la mezcla de ingles y chino, lo que lo hace adecuado para atencion al cliente o chatbots en japones donde la pureza idiomatica es critica.
- Generacion de contenido creativo sin restricciones editoriales: la base Unbound permite escenarios de escritura donde se requiere menor filtrado, siempre que se cumplan las politicas de uso del despliegue.
- Traduccion y reescritura japones-ingles: el soporte bilingue permite tareas de traduccion y adaptacion de estilo entre ambos idiomas.
- Investigacion sobre ajustes de salida en modelos MoE: el parche de una columna en `lm_head` es un caso de estudio reproducible (el repositorio incluye `REPRODUCE.md` y sumas SHA-256) para estudiar como modificar el sesgo idiomatico sin reentrenar.
- Evaluacion comparativa de cuantizaciones: al existir versiones FP8, BF16 y GGUF Q4_K_M del mismo modelo, sirve para medir el impacto de la cuantizacion en calidad y latencia.
- Despliegue en servidores con vLLM o SGLang: el formato safetensors FP8 es compatible con estos motores, aunque el autor advierte que la ejecucion nativa en FP8 no esta verificada.
- Prototipado en entornos de investigacion: la licencia Apache 2.0 facilita su uso en proyectos academicos y comerciales sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones en japones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 56,8 GB (101,1 GB de repositorio con 33 particiones), por lo que se necesita al menos una GPU con 80 GB de VRAM (A100 80 GB, H100 80 GB) para cargar el modelo completo en FP8.
- La version GGUF Q4_K_M del repositorio hermano reduce el peso a un rango estimado de 20-25 GB, lo que permitiria ejecucion en GPUs consumer de 24 GB (RTX 4090) o en configuraciones con memoria unificada.
- La version BF16 requiere aproximadamente 113 GB de VRAM, fuera del alcance de una sola GPU consumer.
- Opciones de despliegue: vLLM, SGLang y Transformers para FP8/BF16; llama.cpp, Ollama y Strata para la version GGUF; el autor menciona Basalt NVFP4 para GPUs RTX serie 5000.
- Latencia y throughput estimados: no disponible. El autor solo confirma generacion de texto expandiendo FP8 a BF16 en CPU, sin mediciones de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-v2-FP8 (este) | 56,8 B totales, ~35 B activos | no disponible | Apache 2.0 | safetensors FP8 | Ajuste japones sin censura sobre Unbound v1.4 |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base original de Qwen |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | no disponible | no disponible | no disponible | safetensors FP8 | Base sin censura sobre la que se aplica el parche japones |
| Qwen4-35B-A3B-Enpitsu-JA (GGUF Q4_K_M) | mismo modelo base | no disponible | Apache 2.0 | GGUF Q4_K_M + Basalt NVFP4 | Version cuantizada para llama.cpp y GPUs consumer |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada mas alla de lo indicado; no se dispone de resultados de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Es una modificacion personal no oficial y sin garantia; el autor lo indica explicitamente en la model card.
- La ejecucion nativa en FP8 sobre GPU no ha sido verificada por el autor; solo se confirmo la generacion expandiendo a BF16 en CPU.
- El parche japones es un ajuste heuristico de una columna en `lm_head` con escala 1,15; puede introducir sesgos o degradar el rendimiento en ingles u otras tareas respecto al modelo base.
- El modelo es uncensored, por lo que puede generar contenido inapropiado o no alineado con politicas de seguridad; requiere filtros adicionales en produccion.
- Soporte idiomatico limitado a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye avisos de atribucion adicionales (`NOTICE`, `NOTICE-Unbound-JA-LPFja1c.txt`) que deben revisarse antes de redistribuir.
- El repositorio ocupa 101,1 GB en 33 particiones; hay que descargar y mantener coherentes todas las particiones de una misma revision al actualizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8
- Version GGUF Q4_K_M: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Version BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Unbound FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Revision v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8/tree/v2.1
- Revision v2.0: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8/tree/v2.0
- Sitio de nokeep: https://nokeep.ai
