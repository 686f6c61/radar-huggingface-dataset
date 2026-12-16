# roundhouse-is/Qwen-Image-2.1-Turbo-loom

## Resumen

Qwen-Image-2.1-Turbo-loom es un paquete de despliegue para AMD Loom del modelo de generacion de imagenes Qwen/Qwen-Image-2.1-Turbo, publicado por el usuario roundhouse-is. No es un modelo nuevo: es un port que incluye programas `.loom`, kernels tensoriales duales para RDNA 4 y RDNA 3, y una tarjeta `model.json` que permite servir el modelo mediante `loom-serve` como endpoint compatible con la API de OpenAI `/v1/images/generations`.

El modelo subyacente combina un codificador de texto Qwen3-VL-8B con cache KV de prefijo compartido, un transformer de difusion de flujo unico de 7B destilado en ocho pasos y un decodificador VAE nativo RGBA NHWC. Todos los pesos BF16 y el tokenizador se leen sin modificar del repositorio original de Qwen en la revision `fc13ba1`.

Su relevancia es practica: permite ejecutar generacion de imagenes de alta calidad en GPUs AMD consumer y de estacion de trabajo (Radeon AI PRO R9700 con 32 GB y Strix Halo con 128 GB de memoria unificada) con un rendimiento medido de 6,25 s/imagen a 1024x1024, frente a 35,34 s/imagen de diffusers con offload en la misma GPU. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de flujo unico (single-stream DiT) de 7B destilado en 8 pasos, con codificador de texto Qwen3-VL-8B y decodificador VAE RGBA NHWC |
| Parametros totales | 7B (transformer de difusion) + 8B (codificador de texto Qwen3-VL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos nativos); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 safetensors leidos del repositorio base; paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El pipeline consta de tres componentes: un codificador de texto Qwen3-VL-8B con cache KV de prefijo compartido, un transformer de difusion de flujo unico de 7B destilado para generar imagenes en ocho pasos sin classifier-free guidance (`true_cfg_scale = 1.0`), y un decodificador VAE nativo en formato RGBA NHWC que produce PNG con canal alfa. El paquete Loom anade kernels tensoriales compilados para AMD RDNA 4 (`amdgpu:gfx12-generic`) y RDNA 3 (`amdgpu:gfx11-generic`), seleccionados por arquitectura mediante `template.def` y wrappers `target(@device)`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable del paquete es la portabilidad a hardware AMD: los pesos BF16 se cargan sin modificar desde Qwen/Qwen-Image-2.1-Turbo (revision `fc13ba1`) y se ejecutan con `--pool_backing=fixed`, que reserva los pools residentes por adelantado (27,88 GiB en reposo y 30,51 GiB de pico en R9700 a 1024x1024). El mismo seed produce los mismos bytes de PNG en `gfx1201`; en RDNA 3 el orden de acumulacion WMMA genera digests SHA-256 ligeramente distintos.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural.
- Salida nativa RGBA con transparencia real (rango de alfa [0, 255]), adecuada para stickers y recortes.
- Resoluciones flexibles: multiplos de 16 en el rango [64, 8192]; presets documentados como 1024x1024 y 768x1344.
- Generacion determinista: el mismo seed produce los mismos bytes de PNG.
- Generacion en ocho pasos sin classifier-free guidance, lo que reduce el coste computacional por imagen.
- Servicio HTTP compatible con la API de OpenAI (`/v1/images/generations`, `/v1/status`, `/v1/models`).
- Soporte de multiples GPUs AMD RDNA 4 (32 GB o mas) y RDNA 3 con memoria unificada (64 GB o mas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del que soporte el codificador de texto.

## Casos de uso

- Generacion de stickers y assets con transparencia: el VAE nativo RGBA produce PNG con canal alfa real, por lo que sirve para stickers, iconos y recortes sin postprocesado de mascaras.
- Servicio de generacion de imagenes autoalojado: `loom-serve` expone un endpoint compatible con OpenAI, de modo que aplicaciones existentes que usan `/v1/images/generations` pueden apuntar a la GPU local sin cambiar el codigo cliente.
- Prototipado en estacion de trabajo AMD: con 6,25 s/imagen en una R9700 de 32 GB, un equipo individual puede iterar sobre prompts y seeds en tiempos interactivos sin depender de la nube.
- Pipeline de contenido editorial: la generacion determinista por seed permite reproducir exactamente una imagen aprobada en builds posteriores, lo que facilita la trazabilidad de assets.
- Despliegue en equipos con memoria unificada: en Strix Halo con 128 GiB, el modelo cabe completo en memoria unificada (28,08 GiB en reposo, 30,70 GiB de pico), habilitando inferencia local en portatiles o mini-PC.
- Evaluacion comparativa de backends: el paquete incluye benchmarks frente a diffusers en la misma GPU, lo que permite validar el rendimiento antes de integrarlo en produccion.
- Generacion de imagenes de formato no cuadrado: la geometria configurable (por ejemplo 768x1344) cubre banners, posters y formatos verticales.

## Benchmarks y rendimiento

Rendimiento en AMD Radeon AI PRO R9700 (`gfx1201`), 1024x1024, 8 pasos, `true_cfg_scale = 1.0`, salida RGBA BF16 nativa:

| Backend | Pesos | s/imagen (media) | s/imagen (p50) | Aceleracion Loom | Arranque en frio (s) | Warmup (s) | Energia GPU (kJ/img) | VRAM pico (GiB) | SHA-256 unicos (de 3) |
|---|---|---|---|---|---|---|---|---|---|
| Loom (este paquete), HTTP extremo a extremo | bf16 | 6,25 | 6,25 | - | 0,76 | 8,05 | 1,67 | 30,51 | 1/3 |
| diffusers (PyTorch ROCm, `--offload model`), HTTP extremo a extremo | bf16 | 35,34 | 35,98 | 5,65x | 9,95 | 67,79 | 3,09 | 17,27 | 2/3 |
| diffusers (PyTorch ROCm, `--offload none`), computo en proceso | bf16 | 6,72 (`warm-8`) / 7,36 (`all-9`) | - | 1,08x / 1,18x | - | - | - | 24,20 | - |

En AMD Radeon 8060S Graphics (Strix Halo, `gfx1151`) con 128 GiB de memoria unificada, los pools BF16 residentes ocupan 28,08 GiB en reposo y 30,70 GiB de pico a 1024x1024. No se publican cifras de latencia para esta configuracion en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo es de generacion de imagenes.

## Requisitos de hardware

- VRAM estimada: 30,51 GiB de pico en R9700 a 1024x1024 con pools fijos; 27,88 GiB en reposo. En Strix Halo, 28,08 GiB en reposo y 30,70 GiB de pico en memoria unificada.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`, 32 GB) y AMD Radeon 8060S Graphics (Strix Halo, `gfx1151`, 128 GiB de memoria unificada). Se soportan otras GPUs RDNA 4 con 32 GB o mas y RDNA 3 con 64 GB o mas de memoria unificada compatibles con `hrx-loom 0.3.0`.
- GPU consumer: el modelo no cabe en GPUs consumer de 24 GB o menos con los pools BF16 residentes documentados; requiere las configuraciones AMD citadas.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y `loom-serve` para servir la API HTTP. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,25 s/imagen de media en R9700 a 1024x1024, 8 pasos, con arranque en frio de 0,76 s y warmup de 8,05 s. El consumo medio de placa es de 267,34 W frente a 87,74 W de diffusers con offload, pero la energia total por imagen es menor (1,67 kJ frente a 3,09 kJ).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-loom (este paquete) | 7B DiT + 8B text encoder | no disponible | 6,25 s/imagen en R9700 (HTTP) | Apache 2.0 | AMD RDNA 4 / RDNA 3 via Loom |
| Qwen/Qwen-Image-2.1-Turbo (base) | 7B DiT + 8B text encoder | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, revision `fc13ba1` |
| diffusers con PyTorch ROCm (`--offload model`) | 7B DiT + 8B text encoder | no disponible | 35,34 s/imagen en R9700 (HTTP) | Apache 2.0 (herramienta) | Multiplataforma, con offload a RAM |

La comparativa se limita al modelo base y al backend de referencia medido en la model card; no se dispone de datos de otros modelos de generacion de imagenes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo de difusion, puede generar contenido visual inexacto o no solicitado; no se han publicado evaluaciones de fidelidad al prompt.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el codificador de texto es Qwen3-VL-8B, pero no se especifica la cobertura linguistica del pipeline completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el paquete depende de `hrx-loom 0.3.0` y de los pesos del repositorio base, cuyas condiciones deben verificarse por separado.
- Caveats para produccion: el modelo solo se ha probado en R9700 (`gfx1201`) y Strix Halo (`gfx1151`); otras GPUs AMD compatibles pueden requerir ajustes. En RDNA 3 los digests SHA-256 de los PNG difieren de la referencia de `gfx1201` por el orden de acumulacion WMMA, por lo que la verificacion de hashes locales exige regenerar la referencia con `test/image_check.py --preset image --update-reference`.
- El listener HTTP arranca antes de que termine la compilacion; hay que consultar `/v1/status` para conocer el progreso.
- El paquete no incluye los pesos: `loom-fetch` los descarga del repositorio de Qwen en la revision `fc13ba1`, por lo que la disponibilidad depende de ese repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/roundhouse-is/Qwen-Image-2.1-Turbo-loom
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- diffusers (backend de referencia): https://github.com/huggingface/diffusers
