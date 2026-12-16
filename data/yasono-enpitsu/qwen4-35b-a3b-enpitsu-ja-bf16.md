# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-BF16 es un ajuste fino (fine-tune) en japones del modelo MoE Qwen4-35B-A3B de Qwen, desarrollado por el usuario independiente yasono-enpitsu. La variante v2.1 toma como base el modelo intermedio nokeepai/Qwen4-35B-A3B-Unbound (v1.4) y aplica un parche de una columna sobre la capa de salida (`lm_head.weight`, archivo `unbound_ja1col_patch.npz`, escala 1.15) para reducir la mezcla de ingles y chino en las respuestas en japones.

El modelo se distribuye en BF16 safetensors, dividido en 33 fragmentos, con un total de 56.823.261.843 parametros de pesos segun los metadatos del Hub y un tamano de repositorio de 188,9 GB. Esta pensado para servir de base a procesos de re-cuantizacion, entrenamiento adicional o despliegue con vLLM y Transformers. El autor publica ademas variantes GGUF (Q4_K_M) y FP8 en repositorios hermanos.

Su relevancia actual radica en ser un ejemplo de ajuste comunitario orientado al idioma japones sobre una arquitectura MoE de ultima generacion, con licencia Apache 2.0 y pesos abiertos, aunque se trata de una modificacion personal no oficial y sin garantias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), transformer con mezcla de expertos |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8 y GGUF Q4_K_M en repositorios hermanos; Basalt NVFP4 mencionado |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 fragmentos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos (MoE) de la familia Qwen4, segun los tags del Hub (`qwen4_moe`, `qwen4`). El modelo parte de Qwen/Qwen4-35B-A3B y se ajusta sobre la variante nokeepai/Qwen4-35B-A3B-Unbound v1.4, una version sin censura del modelo base. Sobre esa base, el autor aplica un parche directo en la capa `lm_head.weight` mediante el archivo `unbound_ja1col_patch.npz` con escala 1.15, cuyo objetivo declarado es reducir la contaminacion de ingles y chino en las respuestas en japones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El autor indica que verifico la generacion de texto cargando los pesos BF16 capa por capa en CPU. El proceso de reproduccion y los cambios respecto a versiones anteriores estan documentados en los archivos USAGE.md, CHANGES.md y REPRODUCE.md del repositorio.

## Capacidades

- Generacion de texto en japones e ingles, con enfasis en reducir mezcla de idiomas en respuestas en japones.
- Ajuste sobre una base "uncensored" (Unbound), orientado a reducir rechazos en dominios sensibles.
- Capacidades inherentes al modelo base Qwen4-35B-A3B: razonamiento, codigo y matematicas (no detalladas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ja y en segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de contenido en japones: el parche sobre `lm_head.weight` reduce la aparicion de caracteres chinos o palabras en ingles en respuestas japonesas, lo que resulta util para redaccion, resumen y traduccion EN-JA en productos orientados al mercado japones.
- Re-cuantizacion y despliegue optimizado: al distribuirse en BF16, sirve como punto de partida para generar versiones GGUF (Q4_K_M), FP8 o NVFP4 adaptadas a distintos runtimes (llama.cpp, vLLM, SGLang).
- Fine-tuning adicional: el formato safetensors BF16 es adecuado para continuar el entrenamiento o aplicar nuevos LoRA/parches sobre el modelo.
- Investigacion sobre ajustes de idioma: el mecanismo de parche de una columna en la capa de salida es un caso de estudio reproducible (REPRODUCE.md) para estudiar como modificar la distribucion de idiomas sin reentrenar.
- Despliegue en servidores de inferencia: compatible con vLLM, SGLang y Transformers, segun indica la tabla de formatos del autor.
- Evaluacion comparativa de modelos MoE abiertos: util como referencia en pruebas de calidad en japones frente al modelo base Qwen4-35B-A3B y a la variante Unbound.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona mediciones propias en el repositorio principal (GGUF), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros x 2 bytes), mas overhead de KV cache y activaciones; no cabe en GPU de consumo.
- GPU recomendadas para BF16: configuraciones multi-GPU de clase A100/H100 (por ejemplo, 2x H100 80GB o 4x A100 80GB) o GPUs con mayor memoria.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; seria necesario usar las variantes cuantizadas (GGUF Q4_K_M o FP8) publicadas en repositorios hermanos.
- Opciones de despliegue: vLLM, SGLang, Transformers (segun la tabla de formatos del autor); llama.cpp para las variantes GGUF; Strata y GPUs RTX 5000 para Basalt NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-BF16 | 56,8B (metadatos), 35B-A3B nominal | no disponible | ja, en | apache-2.0 | Fine-tune japones con parche en lm_head |
| Qwen/Qwen4-35B-A3B | 35B-A3B nominal | no disponible | no disponible | no disponible | Modelo base oficial |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B nominal | no disponible | no disponible | no disponible | Base sin censura usada por Enpitsu |

## Limitaciones y advertencias

- Es una modificacion personal no oficial y sin garantias, segun declara el propio autor.
- Al estar basado en una variante "uncensored" (Unbound), puede producir contenido que otros modelos rechazarian; requiere filtros y politicas de uso en produccion.
- El parche de una columna sobre `lm_head.weight` es una intervencion minima; no hay garantia de que elimine por completo la mezcla de idiomas ni de que preserve todas las capacidades del modelo base.
- Idiomas soportados limitados a japones e ingles; no hay evidencia de buen rendimiento en castellano.
- No hay benchmarks publicados que permitan verificar la calidad frente al modelo base.
- El repositorio ocupa 188,9 GB en 33 fragmentos; hay que descargar y alinear configuracion, indice y pesos de la misma revision (v2.1) para evitar errores.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones incluidas en LICENSE, NOTICE y CREDITS.md.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Revision v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16/tree/v2.1
- Revision v2.0: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16/tree/v2.0
- Repositorio principal (GGUF Q4_K_M + Basalt NVFP4): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Variante FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base intermedio (Unbound v1.4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Sitio del autor de Unbound: https://nokeep.ai
