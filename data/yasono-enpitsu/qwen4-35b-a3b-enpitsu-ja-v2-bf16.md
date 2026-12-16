# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16

## Resumen

Qwen4-35B-A3B-Enpitsu-JA v2.1 (BF16) es un ajuste fino en japones del modelo MoE Qwen4-35B-A3B, desarrollado por el usuario independiente yasono-enpitsu. Parte del modelo base Qwen/Qwen4-35B-A3B y del ajuste intermedio nokeepai/Qwen4-35B-A3B-Unbound v1.4, sobre el que aplica un parche directo en la capa de salida (`lm_head.weight`) con una columna japonesa (escala 1,15) para reducir la mezcla de ingles y chino en las respuestas en japones.

El modelo se distribuye en formato BF16 safetensors (33 particiones, 188,9 GB en el repositorio) y esta pensado para re-cuantizacion, entrenamiento posterior o inferencia con vLLM y Transformers. Su relevancia radica en que ofrece una variante "uncensored" orientada al japones sobre una arquitectura MoE de ultima generacion, con licencia Apache 2.0, aunque se trata de una modificacion personal no oficial y sin garantias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub; el nombre indica 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8 y GGUF Q4_K_M / Basalt NVFP4 en repos hermanos |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 particiones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (etiqueta `qwen4_moe` en el Hub), con 56,8 mil millones de parametros totales segun los metadatos y una designacion de 3B parametros activos por token segun el nombre del modelo. No se detalla en la informacion disponible el numero de expertos, la dimension de las capas ni la longitud de contexto nativa.

El proceso de ajuste consiste en tomar `nokeepai/Qwen4-35B-A3B-Unbound` v1.4 (una variante "uncensored" del base) e incorporar directamente en `lm_head.weight` un parche de una columna japonesa (`unbound_ja1col_patch.npz`, scale=1.15). El objetivo declarado es reducir la contaminacion con ingles y chino en las respuestas en japones. No se especifican en la model card el volumen de datos de ajuste, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que ha verificado la generacion de texto cargando las capas BF16 en CPU.

## Capacidades

- Generacion de texto en japones e ingles, con especial enfasis en reducir la mezcla de idiomas en respuestas en japones.
- Comportamiento "uncensored" heredado del modelo Unbound, orientado a reducir rechazos en contenido sensible.
- Capacidades de razonamiento y codigo heredadas del Qwen4-35B-A3B base (no detalladas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto en japones para productos y documentacion: el parche en `lm_head` reduce la aparicion de fragmentos en ingles o chino, lo que mejora la coherencia de textos largos en japones generados para manuales, articulos o correos.
- Chatbots y atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno en japones con un comportamiento menos restrictivo que el base, adecuado para dominios donde el modelo original rechaza consultas legitimas.
- Re-cuantizacion y despliegue optimizado: al estar en BF16 safetensors, sirve como punto de partida para generar versiones FP8, GGUF o NVFP4 adaptadas a distintos runtimes (vLLM, llama.cpp, SGLang).
- Entrenamiento posterior (fine-tuning) en japones: el formato BF16 y la licencia Apache 2.0 facilitan continuar el ajuste con datos propios sin restricciones de uso comercial.
- Investigacion sobre mitigacion de mezcla de idiomas: el parche de una columna en la capa de salida es un caso reproducible (el repo incluye `REPRODUCE.md`) para estudiar como modificar `lm_head` afecta a la deriva linguistica en modelos MoE.
- Evaluacion comparativa de variantes "uncensored": permite comparar el comportamiento del base Qwen4-35B-A3B frente a Unbound v1.4 y frente a esta version con parche japones en tareas de generacion en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 128-140 GB.
- GPU recomendadas para BF16: 2x H100 80 GB, 2x A100 80 GB o configuraciones equivalentes con NVLink; una sola H100 80 GB no es suficiente en BF16.
- GPU consumer: no cabe en tarjetas consumer en BF16. Las variantes cuantizadas del repo hermano (GGUF Q4_K_M y Basalt NVFP4) estan orientadas a llama.cpp, Strata y RTX 5000, segun la model card.
- Opciones de despliegue: vLLM, SGLang y Transformers para BF16/FP8; llama.cpp y Strata para las variantes GGUF/NVFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA v2.1 (BF16) | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | safetensors BF16 | Ajuste japones no oficial, uncensored |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun nombre | no disponible | no disponible | safetensors | Modelo base oficial |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | 35B-A3B segun nombre | no disponible | no disponible | safetensors | Base intermedio uncensored |
| Qwen4-35B-A3B-Enpitsu-JA (GGUF Q4_K_M) | 35B-A3B | no disponible | Apache 2.0 | GGUF | Misma familia, para llama.cpp y RTX 5000 |
| Qwen4-35B-A3B-Enpitsu-JA-FP8 | 35B-A3B | no disponible | Apache 2.0 | safetensors FP8 | Misma familia, para vLLM/SGLang |

## Limitaciones y advertencias

- Modificacion personal no oficial y sin garantia, segun declara el propio autor.
- El ajuste "uncensored" puede producir contenido sensible; requiere filtros y politicas de uso en produccion.
- El parche japones es una modificacion de una sola columna en `lm_head` con escala 1,15; su efecto sobre la calidad general en tareas no japonesas no esta medido en la informacion disponible.
- No hay datos publicados de benchmarks, contexto, tool calling ni capacidades multimodales.
- Los pesos BF16 ocupan 188,9 GB en el repositorio (33 particiones); hay que mantener la coherencia de configuracion, indice y pesos de la misma revision al descargar.
- Licencia Apache 2.0, pero el repo incluye avisos adicionales (`NOTICE`, `NOTICE-Unbound-JA-LPFja1c.txt`) que conviene revisar antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- Repositorio principal (GGUF): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Variante FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Variante BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base intermedio Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
