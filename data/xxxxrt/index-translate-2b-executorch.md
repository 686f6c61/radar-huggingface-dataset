# XXXXRT/Index-Translate-2B-ExecuTorch

## Resumen

Index-Translate-2B-ExecuTorch es un conjunto de exportaciones del modelo de traduccion Index-Translate-2B, publicado por el usuario XXXXRT el 26 de diciembre de 2026. El original pertenece a IndexTeam y esta orientado a la tarea de traduccion automatica; esta variante no es un entrenamiento nuevo, sino una conversion a programas ejecutables con ExecuTorch 1.7.0, reproducible en GPUs NVIDIA, CPUs, Apple silicon y GPUs con Vulkan bajo licencia Apache-2.0.

La relevancia practica reside en la oferta de pesos preempaquetados en las distribuciones y cuantizaciones que cada backend consume: ocho carpetas con int4, bfloat16, int4 con activaciones int8 y float32, con tamanos que van de 1,1 GB a 9,6 GB. El repositorio ocupa 23,9 GB en total y no incluye la parte de traduccion de imagenes del modelo original.

La model card reporta valores de chrF++ cercanos al original (44,17 con int4 CUDA y 44,53 con bfloat16 CUDA, frente a 44,53 del checkpoint en Transformers) y latencias concretas por token, lo que permite evaluar el compromiso entre precision, memoria y velocidad antes de integrar el modelo en un sistema real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de traduccion, sin detalle arquitectonico en la model card) |
| Parametros totales | No disponible (el nombre del base model sugiere 2B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens prompt+traduccion en los programas CUDA; 4096 tokens en el resto de backends |
| Tipos de cuantizacion | int4 (embeddings int8 en CUDA), int4 con activaciones int8, int4 con aritmetica fp16, bfloat16, float32 |
| Idiomas soportados | No disponible (la model card solo documenta chino, ingles, japones y aleman en la evaluacion WMT24++) |
| Licencia | Apache-2.0 |
| Formato de pesos | Programas ExecuTorch (etags .pte) por backend: cuda, cpu (XNNPACK), mlx y vulkan |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni fases de RLHF o DPO del modelo base. Lo que documenta es el proceso de exportacion: el modelo de texto de IndexTeam/Index-Translate-2B se exporto con ExecuTorch 1.7.0 a programas especificos por backend y por precision (cuda-int4, cuda-bf16, cpu-8da4w, cpu-fp32, mlx-4w, mlx-bf16, vulkan-4w y vulkan-4w-fp16), escribiendo los pesos en el layout que cada runtime espera.

La unica innovacion documentada en esta variante es el propio empaquetado multi-backend y su tokenizer ajustado. El autor advierte que el tokenizer.json original omite las etiquetas think y otros tokens que solo figuran en tokenizer_config.json; el tokenizer incluido en este repositorio las incorpora, de modo que los runtimes que leen unicamente tokenizer.json no fragmentan esas marcas y no producen saltos de linea o razonamiento en ingles al inicio de la traduccion. La model card tambien indica que los programas Vulkan leen el prompt token a token, por lo que el tiempo hasta el primer token crece con la longitud del prompt.

## Capacidades

- Traduccion automatica de texto en el pipeline `translation`, con la direccion y el idioma destino indicados en el prompt.
- El prompt original del modelo usa el nombre del idioma destino en chino (por ejemplo, "英语" para ingles); `Translator.chat` en `run.py` permite enviar otras instrucciones, como un glosario.
- Evaluacion independiente realizada por el autor sobre 240 segmentos de WMT24++: ingles a chino, chino a ingles, ingles a japones e ingles a aleman, 60 segmentos por direccion.
- No incluye traduccion de imagenes; la model card lo indica explicitamente.
- No se documenta soporte de tool calling, agentes, modos de razonamiento ni capacidades de vision o audio.
- No se documenta el conjunto completo de idiomas, aunque el tokenizer admita otros; la model card no lo especifica.

## Casos de uso

- Traduccion de documentos tecnicos en lotes: usar `cuda-int4` o `cuda-bf16` para traducir segmentos de hasta 8192 tokens combinados con el prompt, manteniendo la latencia por token en 1,38 ms (int4) o 2,20 ms (bf16) sobre H200.
- Traduccion en servidores sin GPU: desplegar `cpu-8da4w` (1,6 GB) con XNNPACK sobre CPU con AVX2, con 179 ms hasta el primer token y 32 ms por token en un Xeon 8480C con 8 hilos; adecuado para procesamiento offline o en contenedores sin aceleracion.
- Traduccion en portatiles Apple silicon: usar `mlx-4w` (1,1 GB) en macOS con MLX, con 89 ms hasta el primer token y 17,7 ms por token en M4.
- Traduccion con GPU AMD, Intel o mobile: los programas `vulkan-4w` y `vulkan-4w-fp16` son la unica opcion en esos dispositivos, aunque con 1,9-2,2 s hasta el primer token y 45-52 ms por token, y solo validados en H200 bajo Linux.
- Integracion con glosarios: `Translator.chat` permite anadir instrucciones como un glosario al prompt, util para terminologia consistente en documentacion tecnica o localizacion de productos.
- Traduccion de subtitulos o segmentos cortos en tiempo casi real: con `cuda-int4` y prompts de 69 tokens de media, 1,38 ms por token permiten generar segmentos cortos con latencias bajas siempre que la precision chrF++ de 44,17 sea aceptable.
- Prototipado de pipelines de traduccion: el empaquetado por backend permite comparar quantizaciones y backends con el mismo código Python, antes de elegir el despliegue definitivo.

## Benchmarks y rendimiento

Los valores de chrF++ corresponden a una media sobre 240 segmentos de WMT24++ en greedy y una peticion a la vez. El modelo original en Transformers obtiene 44,53; las tracciones indicadas corrieron solo cada cuarto segmento, donde el original obtiene 41,46 y `cuda-int4` 40,08.

| Backend / formato | Tamano | chrF++ | Primer token | Token adicional | Medido en |
|---|---:|---:|---:|---:|---|
| cuda-int4 | 1,7 GB | 44,17 | 3,6 ms | 1,38 ms | H200, 2,4 GB VRAM |
| cuda-bf16 | 3,9 GB | 44,53 | 3,1 ms | 2,20 ms | H200, 4,3 GB VRAM |
| cpu-8da4w | 1,6 GB | 44,83 | 179 ms | 32 ms | Xeon 8480C, 8 hilos |
| cpu-fp32 | 9,6 GB | 41,30 (cada cuarto segmento) | 507 ms | 145 ms | Xeon 8480C, 6 hilos |
| mlx-4w | 1,1 GB | 44,18 | 89 ms | 17,7 ms | M4 |
| mlx-bf16 | 3,8 GB | No ejecutado | No ejecutado | No ejecutado | No ejecutado |
| vulkan-4w | 1,3 GB | 40,73 (cada cuarto segmento) | 1,9 s | 45 ms | H200, 1,7 GB VRAM |
| vulkan-4w-fp16 | 1,1 GB | 40,60 (cada cuarto segmento) | 2,2 s | 52 ms | H200, 1,5 GB VRAM |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la model card: 2,4 GB con `cuda-int4`, 4,3 GB con `cuda-bf16`, 1,7 GB con `vulkan-4w` y 1,5 GB con `vulkan-4w-fp16`; los programas de CPU y MLX no usan VRAM.
- GPU CUDA recomendadas: NVIDIA RTX 30 (sm_86), RTX 40 (sm_89), RTX 50 (sm_120) y H100/H200 (sm_90); los programas incluyen codigo nativo para esas arquitecturas y PTX de RTX 30 para GPUs mas nuevas. No soportan RTX 20 o anteriores.
- GPU Vulkan: cualquier GPU con soporte Vulkan, pero requiere un runtime de ExecuTorch compilado desde fuente (el paquete Linux de ExecuTorch 1.7.0 no incluye ese backend) y `glslc` en el PATH; `ETVK_DEVICE_INDEX` selecciona la GPU.
- Consumer GPU: los programas CUDA int4 y bf16 caben en cualquier RTX 30/40/50 con al menos 2,4-4,3 GB de memoria; los Vulkan requieren 1,5-1,7 GB.
- Apple silicon: `mlx-4w` (1,1 GB) y `mlx-bf16` (3,8 GB) requieren macOS sobre Apple silicon.
- Software: `executorch==1.7.0`, `torch==2.16.0` y `tokenizers==0.23.3`; CUDA necesita la build de CUDA de torch y de ExecuTorch, Linux x86-64 con glibc 2.34 o superior (Ubuntu 22.04) y CPU con AVX2.
- Latencia y throughput estimados: 1,38 ms/token con `cuda-int4` en H200 y prompts de 69 tokens de media; 17,7 ms/token en M4 con `mlx-4w`; 32 ms/token en CPU con `cpu-8da4w`. El throughput maximo no esta publicado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Index-Translate-2B-ExecuTorch | No disponible | 8192 tokens (CUDA) / 4096 (resto) | Apache-2.0 | Hugging Face, descargas 0, likes 0 | Empaquetado ExecuTorch multi-backend |
| IndexTeam/Index-Translate-2B | No disponible | No disponible | Apache-2.0 (heredada) | Hugging Face | Checkpoint original en Transformers, chrF++ 44,53 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No constan en la busqueda web |

## Limitaciones y advertencias

- El autor no disponia de ninguna GPU RTX para probar la ejecucion directa; el codigo RTX 30 se compilo a partir de su PTX en una H200 y tradujo los 240 segmentos alli (44,00 en int4, 44,59 en bfloat16), pero el codigo nativo para RTX 30, 40 y 50 no se ha ejecutado en esas tarjetas.
- `mlx-bf16` se exporto pero no se ha llegado a ejecutar.
- Los programas Vulkan solo se han probado en H200 bajo Linux; no se han validado en GPUs AMD, Intel ni mobile.
- La traduccion de imagenes del modelo base no esta incluida en este repositorio.
- El tokenizer debe tomarse del repositorio; con el `tokenizer.json` del checkpoint original las traducciones pueden empezar con saltos de linea, etiquetas answer o razonamiento en ingles.
- Los programas Vulkan leen el prompt token a token: el tiempo hasta el primer token crece con la longitud del prompt, y en GPUs NVIDIA los programas CUDA son mucho mas rapidos.
- Los idiomas realmente soportados no estan documentados: la model card solo evalua chino, ingles, japones y aleman, y la evaluacion adicional de `cpu-fp32`, `vulkan-4w` y `vulkan-4w-fp16` se hizo solo cada cuarto segmento.
- La licencia Apache-2.0 permite uso comercial, pero la variante no documenta los sesgos, el riesgo de alucinacion ni las condiciones de uso originales del modelo base.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XXXXRT/Index-Translate-2B-ExecuTorch
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B
- Modo de uso rapido en la model card (descarga de `cuda-int4/*` y `run.py`): https://huggingface.co/XXXXRT/Index-Translate-2B-ExecuTorch (seccion Use)
- Repositorio de ExecuTorch (tag `v1.7.0` para compilar el backend Vulkan): no se proporciona URL en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la busqueda web
