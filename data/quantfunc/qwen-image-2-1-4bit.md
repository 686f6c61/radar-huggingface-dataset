# QuantFunc/Qwen-Image-2.1-4bit

## Resumen
Qwen-Image-2.1-4bit es una versión cuantizada a 4 bits del modelo de generación y edición de imágenes Qwen-Image-2.1, original de Alibaba Qwen, preparada por QuantFunc (autor comunitario) y publicada en Hugging Face en septiembre de 2026. El modelo resuelve el cuello de botella de memoria y velocidad de inferencia de los modelos de difusión de alta calidad: reduce los pesos a 3,51–3,91 GiB (entre un 42 y un 48 % menos que la variante INT8 de referencia, y aproximadamente 4× menos que 16 bits) e incorpora una aceleración de muestreo de 4 pasos dentro del propio checkpoint, sin necesidad de aplicar LoRA externos.

Su relevancia actual radica en la combinación de la cuantización y la inferencia acelerada: los usuarios obtienen generación texto-a-imagen y edición multi-referencia (hasta 3 imágenes de referencia) en GPUs de consumo. La model card reporta hasta 22,67× de aceleración en una RTX 5060 Ti de 8 GB con el formato NVFP4 de Blackwell, y datos de rendimiento por generación de GPU (SM75, SM86, SM89 y SM120) medidos contra la línea base nativa de ComfyUI con `INT8 ConvRot`. El repositorio pesa 17,0 GB y se distribuye bajo la licencia de investigación de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión; pipeline `QwenImagePipeline` de `diffusers`, con variante `custom_qwen_image`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 v3 (`_int4`, SM75/SM86/SM89) y NVFP4 (`_nvfp4`, SM120) |
| Idiomas soportados | no disponibles (soporte declarado de tipografía bilingüe chino/inglés por el autor) |
| Licencia | `qwen-research` (licencia de investigación de Qwen, "free for non-commercial research") |
| Formato de pesos | no disponible (repositorio de 17,0 GB; pesos cuantizados integrados en el checkpoint) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base Qwen-Image-2.1 (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización de QuantFunc: un esquema INT4 v3 dirigido a arquitecturas Turing (SM75), Ampere (SM86) y Ada (SM89), y un esquema NVFP4 para Blackwell (SM120), que comprimen los pesos del modelo original a 3,51–3,91 GiB. La aceleración de 4 pasos está integrada en el checkpoint (sampling en 4 pasos con CFG = 1,0 y scheduler `res_multistep`/`simple`), por lo que no debe apilarse un LoRA de 4 pasos externo.

QuantFunc también incorpora una función de "Multi-Reference Acceleration" (`refs_speedup`, activada por defecto en los flujos de trabajo v0.0.30), que acelera la edición con múltiples imágenes de referencia. Las mediciones de la model card se realizaron contra la línea base nativa de ComfyUI `UNETLoader` con `INT8 ConvRot` (6,76 GiB de pesos), al que se le adjuntó el LoRA oficial de 4 pasos para una comparación equitativa.

## Capacidades
- Generación de imagen texto-a-imagen en 4 pasos integrados (sin LoRA adicional).
- Edición de imagen con múltiples referencias: hasta 3 imágenes de referencia.
- Renderizado de tipografía bilingüe chino/inglés con calidad de detalle (según el autor, "crisp Chinese/English text rendering").
- Fidelidad consistente del sujeto en tareas de edición.
- Formatos alternativos según GPU: INT4 v3 para SM75/SM86/SM89 y NVFP4 para SM120.
- Integración nativa con `diffusers` (`QwenImagePipeline`) y flujos de ComfyUI.

## Casos de uso
- Generación de creatividades para publicidad: el modelo produce carteles y anuncios (por ejemplo, el ejemplo de diseño floral de la model card) en 4 pasos, lo que permite iterar sobre variantes en segundos dentro de un flujo de producción de marketing.
- Edición de producto con referencias múltiples: hasta 3 imágenes de referencia permiten insertar, sustituir o combinar objetos manteniendo la fidelidad del sujeto, útil para catálogos de comercio electrónico.
- Generación de tipografía bilingüe: carteles y materiales con texto chino e inglés con calidad de renderizado, aplicable a diseño gráfico y localización de campañas.
- Prototipado en GPU de consumo: con 3,51–3,91 GiB de pesos y 5,14 GiB de VRAM pico en una RTX 5060 Ti de 8 GB, es viable ejecutar generación y edición localmente en equipos de desarrollador sin acceso a datacenter.
- Reducción de costes en inferencia por lotes: un 42–48 % menos de peso y un 1,59–8,47× de aceleración reducen el tiempo de ejecución de pipelines de generación masiva en GPUs Ampere o Ada.
- Investigación con licencia de uso no comercial: estabilidad y fidelidad superiores en edición multi-referencia con una huella de memoria baja, adecuado para experiments académicos que no requieren despliegue comercial.

## Benchmarks y rendimiento
La model card reporta mediciones de tiempo y VRAM frente a la línea base nativa de ComfyUI con `INT8 ConvRot` (6,76 GiB de pesos) con condiciones, semillas y schedules idénticos. Los datos son ratios de aceleración, no métricas de calidad (no se publican MMLU, HumanEval, FID ni similares):

| Arquitectura GPU | Formato 4-bit | `t2i_1k` (4 pasos) | `edit_2ref` (sin pérdida / `refs_speedup`) | `edit_3ref` (sin pérdida / `refs_speedup`) | VRAM pico nativo → 4-bit (`t2i` / `rs1` / lossless `edit_3ref`) |
|---|---|---:|---:|---:|---:|
| Turing (SM75, RTX 20 / T4 15 GB) | INT4 v3 (`_int4`) | 4,21× (19,93 s → 4,73 s) | 7,59× (8,25 s) / 10,20× (6,14 s) | 8,47× (11,05 s) / 10,96× (8,53 s) | 12,86 → 6,59 / 10,26 / 12,70 GiB |
| Ampere (SM86, RTX 30 / A10 24 GB) | INT4 v3 (`_int4`) | 1,70× (2,68 s → 1,58 s) | 2,00× (3,07 s) / 2,63× (2,34 s) | 2,07× (4,01 s) / 2,58× (3,22 s) | 9,03 → 6,62 / 10,40 / 12,80 GiB |
| Ada (SM89, RTX 40 / L40S 48 GB) | INT4 v3 (`_int4`) | 1,59× (0,83 s → 0,52 s) | 1,60× (1,04 s) / 2,12× (0,78 s) | 1,66× (1,35 s) / 2,04× (1,10 s) | 17,08 → 6,83 / 10,59 / 13,02 GiB |
| Blackwell (SM120, RTX 50 / RTX PRO 6000) | NVFP4 (`_nvfp4`) | 1,60× (0,52 s → 0,33 s) | 1,65× (0,63 s) / 2,21× (0,47 s) | 1,77× (0,78 s) / 2,16× (0,64 s) | 17,32 → 7,16 / 10,95 / 13,37 GiB |
| Consumo Windows (SM120, RTX 5060 Ti 8 GB) | NVFP4 (`_nvfp4`) | 22,67× (30,34 s → 1,34 s) | 5,79× (6,56 s) / 9,23× (4,12 s) | — | 6,39–6,95 → 5,14 GiB (−1,82 GiB) |

Nota del autor: las mediciones se realizaron con `QuantFunc PC Engine >= 0.0.30`; no deben apilarse LoRA de 4 pasos adicionales sobre estos checkpoints.

## Requisitos de hardware
- VRAM agrupada: 5,14 GiB de pico en RTX 5060 Ti 8 GB (NVFP4); 6,59–6,83 GiB para `t2i` en INT4 v3; 10,26–10,95 GiB con `refs_speedup`; 12,70–13,37 GiB para edición sin pérdida con 3 referencias.
- GPU recomendadas: NVIDIA T4 (Turing SM75), RTX 30-series o A10 (Ampere SM86), RTX 40-series o L40S (Ada SM89), RTX 50-series o RTX PRO 6000 (Blackwell SM120).
- GPUs de consumo: encaja en 8 GB (RTX 5060 Ti 8 GB, con NVFP4); también es viable en GPUs de 12 o 16 GB con INT4/NVFP4 según arquitectura.
- Despliegue: `diffusers` con `QwenImagePipeline`, ComfyUI con el plugin `ComfyUI-QuantFunc`, y `QuantFunc PC Engine >= 0.0.30`.
- Latencia/throughput: 4 pasos por imagen con CFG = 1,0; ejemplo de referencia: 1,34 s en RTX 5060 Ti 8 GB para `t2i_1k` y 0,33 s en RTX 50/PRO 6000 sin la penalización de VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Peso aprox. | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (base, 16-bit) | Difusión texto-a-imagen | ~4× mayor que 4-bit | no disponible | qwen-research | Hugging Face `Qwen/Qwen-Image-2.1` |
| Línea base nativa ComfyUI `INT8 ConvRot` | Difusión cuantizada 8-bit | 6,76 GiB | no disponible | según su distribuidor | ComfyUI nativo |
| Qwen-Image-2.1-4bit (este modelo) | Difusión cuantizada 4-bit | 3,51–3,91 GiB | no disponible | qwen-research | Hugging Face, 1.905 descargas |

No se dispone de comparativas de calidad (FID, CLIP score, etc.) frente a otros modelos de la misma categoría, por lo que la comparación se limita a peso, formato y licencia.

## Limitaciones y advertencias
- Licencia de investigación (`qwen-research`): uso no comercial; cualquier despliegue en producción o comercial requiere una licencia aparte de Qwen.
- No se documentan sesgos, cobertura de idiomas ni riesgos de alucinación visual del modelo base; los idiomas soportados figuran como no disponibles.
- La aceleración de 4 pasos está integrada en el checkpoint: no debe apilarse un LoRA de 4 pasos externo (puede degradar la calidad o romper el resultado).
- Los formatos dependen de la arquitectura de GPU: INT4 v3 en SM75/SM86/SM89 y NVFP4 en SM120; usar el formato incorrecto puede penalizar velocidad o rendimiento.
- Las cifras de rendimiento son del autor y se midieron con `QuantFunc PC Engine >= 0.0.30` y la línea base INT8 de ComfyUI; no son comparables con otros esquemas de cuantización.
- El esquema de cuantización a 4 bits puede introducir pérdidas de calidad frente al modelo en 16 bits; no se publican métricas de calidad en la información disponible.
- Requiere la integración de QuantFunc (plugin de ComfyUI o SDK de Python) para aprovechar la aceleración multi-referencia.

## Enlaces
- Hugging Face: https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Plugin ComfyUI: https://github.com/QuantFunc/ComfyUI-QuantFunc
- SDK Python: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Web oficial: https://www.quantfunc.com/
- Perfil Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
