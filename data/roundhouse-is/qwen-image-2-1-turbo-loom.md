# roundhouse-is/Qwen-Image-2.1-Turbo-loom

## Resumen
Qwen-Image-2.1-Turbo-loom es un paquete de inferencia para AMD Loom, desarrollado por el usuario roundhouse-is, que permite ejecutar el modelo generativo de texto a imagen Qwen/Qwen-Image-2.1-Turbo sobre GPU AMD RDNA 4 y RDNA 3. El paquete incluye kernels tensoriales auto-contenidos de doble destino y una tarjeta model.json, y expone el modelo como un servicio HTTP con una API compatible con el endpoint `/v1/images/generations` de OpenAI mediante la herramienta loom-serve.

El modelo subyacente combina un codificador de texto Qwen3-VL-8B con caché KV de prefijo compartido, un transformador de difusión de 7B en una sola corriente destilado a ocho pasos y un decodificador VAE nativo RGBA NHWC. Los pesos BF16 y el tokenizador se leen sin modificar del repositorio original de Qwen en la revisión fc13ba1. El paquete está probado en AMD Radeon AI PRO R9700 (gfx1201) y en AMD Radeon 8060S Graphics de Strix Halo (gfx1151).

Es relevante ahora porque ofrece una alternativa nativa para ejecutar modelos de difusión de alta calidad en hardware AMD, sin depender de la pila PyTorch ROCm, con una mejora de rendimiento de 5,65 veces frente a diffusers con `--offload model` en el caso de la R9700. El paquete carece por el momento de descargas y likes en Hugging Face, lo que sugiere una adopción muy temprana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador de difusión de 7B en una sola corriente (single-stream) destilado a ocho pasos, con codificador de texto Qwen3-VL-8B y VAE RGBA NHWC nativo |
| Parámetros totales | No disponible (el modelo base suma 8B de codificador de texto y 7B de transformador de difusión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (los pesos se usan en BF16) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia personalizada de Qwen) |
| Formato de pesos | Paquete `.loom` con `model.json`; los pesos BF16 se descargan del modelo base en formato safetensors |

## Arquitectura y entrenamiento
El modelo base Qwen-Image-2.1-Turbo es un modelo de difusión de texto a imagen que combina un codificador de texto multimodal Qwen3-VL-8B con un transformador de difusión de 7B en una sola corriente. La inferencia se realiza en ocho pasos destilados sin guía libre de clasificador (`true_cfg_scale = 1.0`), y el decodificador VAE produce imágenes RGBA nativas con canal alfa. El paquete `loom` de roundhouse-is no reentrena el modelo: traduce su grafo computacional a kernels tensoriales de AMD RDNA 4 (`amdgpu:gfx12-generic`) y RDNA 3 (`amdgpu:gfx11-generic`), seleccionados mediante envoltorios de comando `target(@device)` y selección de plantilla por arquitectura (`template.def`).

Entre las innovaciones del paquete destacan el uso de caché KV de prefijo compartido en el codificador de texto para evitar recalcular el prompt, la decodificación RGBA NHWC nativa sin conversiones intermedias y la reserva fija de memoria (`--pool_backing=fixed`) que mantiene los pesos residentes en BF16 y reduce la fragmentación. Los pesos del modelo base no se modifican y se leen del repositorio de Qwen en la revisión fc13ba1. Los datos de entrenamiento del modelo subyacente no se detallan en la información disponible.

## Capacidades
- Generación de imágenes de texto a imagen en resoluciones múltiples de 16, en el rango de 64 a 8192 píxeles por dimensión.
- Preset de 1024x1024 seleccionado explícitamente con `:image`.
- Salida nativa RGBA en PNG con soporte de transparencia y canal alfa de rango [0, 255], apto para stickers y recortes.
- Reproducibilidad determinista: la misma semilla produce los mismos bytes PNG.
- Clasificador de texto multimodal Qwen3-VL-8B como codificador de prompt.
- Servicio HTTP compatible con el endpoint `/v1/images/generations` de OpenAI, con `response_format` de tipo `b64_json` y campo `seed`.
- Endpoints auxiliares `GET /v1/status` para seguir el progreso de compilación y `GET /v1/models` para listar modelos listos.
- Ejecución en GPU AMD RDNA 4 con 32 GB o más y en GPU RDNA 3 con memoria unificada de 64 GB o más.
- No se documentan capacidades de tool calling, agentes, audio ni visión fuera del codificador de texto.

## Casos de uso
- Generación de stickers y recursos gráficos con transparencia: el decodificador VAE nativo RGBA y el rango de alfa [0, 255] permiten obtener PNG con recorte limpio, útil para catálogos de pegatinas o assets web.
- Servicio de generación de imágenes autogestionado en hardware AMD: con `loom-serve` se levanta un endpoint compatible con OpenAI que cualquier cliente existente puede consumir sin modificar el código de integración.
- Sustitución de la pila PyTorch ROCm en producción: la mejora de 5,65 veces frente a diffusers con `--offload model` en R9700 reduce el tiempo por imagen de 35,34 s a 6,25 s y la energía por imagen de 3,09 kJ a 1,67 kJ.
- Generación de imágenes en un equipo de escritorio con Strix Halo: el paquete está probado en AMD Radeon 8060S con 128 GiB de memoria unificada, sirviendo como estación local de generación con 28,08 GiB residentes y 30,70 GiB de pico.
- Creación de prototipos con salida determinista: la misma semilla produce los mismos bytes PNG, lo que facilita pruebas de regresión y comparación de variaciones en desarrollo.
- Integración en pipelines de publicación de contenidos: el servidor HTTP con `seed` y `size` permite automatizar la producción de ilustraciones a resoluciones como 768x1344 para formato vertical.
- Investigación sobre kernels de difusión en AMD: el paquete incluye kernels tensoriales de doble destino RDNA 4 y RDNA 3 y un script de verificación de hashes (`test/image_check.py`), útil para estudiar portabilidad numérica entre arquitecturas.

## Benchmarks y rendimiento
Rendimiento en AMD Radeon AI PRO R9700 (gfx1201), 1024x1024, 8 pasos, sin guía libre de clasificador (`true_cfg_scale = 1.0`), salida BF16 RGBA nativa:

| Backend | Pesos | s/imagen (media) ↓ | s/imagen (p50) ↓ | Aceleración Loom | Listo en frío (s) ↓ | Calentamiento (s) ↓ | Energía GPU (kJ/img) ↓ | VRAM pico (GiB) ↓ | SHA-256 únicos (de 3) ↓ |
|---|---|---|---|---|---|---|---|---|---|
| Loom (este paquete), HTTP extremo a extremo | bf16 | 6,25 | 6,25 | - | 0,76 | 8,05 | 1,67 | 30,51 | 1/3 |
| diffusers (PyTorch ROCm, `--offload model`), HTTP extremo a extremo | bf16 | 35,34 | 35,98 | 5,65x | 9,95 | 67,79 | 3,09 | 17,27 | 2/3 |
| diffusers (PyTorch ROCm, `--offload none`), en proceso † | bf16 | 6,72 (warm-8) / 7,36 (all-9) | - | 1,08x (warm-8) / 1,18x (all-9) | - | - | - | 24,20 | - |

La diferencia de consumo medio en placa GPU entre diffusers con offload (87,74 W) y Loom (267,34 W) explica que los mode­los con offload tengan mayor energía total por imagen cuando se excluye el coste de transferencia de CPU y RAM. No se han publicado resultados de benchmarks de calidad (FID, CLIP, MMLU u otros) en la información disponible; los datos aportados son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware
- VRAM en R9700 (31,86 GiB): 27,88 GiB en reposo con `--pool_backing=fixed` y pico de 30,51 GiB a 1024x1024.
- Memoria unificada en Strix Halo: 28,08 GiB en reposo y pico de 30,70 GiB entre VRAM y GTT a 1024x1024, con configuración de 128 GiB (124,9 GiB de RAM direccionable en Linux, 116,9 GiB de GTT).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) y AMD Radeon 8060S Graphics de Strix Halo (gfx1151); cualquier GPU RDNA 4 de 32 GB o más y RDNA 3 de memoria unificada de 64 GB o más soportada por `hrx-loom 0.3.0`.
- No cabe en GPU de consumo de 16 GB: el pico de 30,51 GiB en R9700 lo descarta para tarjetas domésticas.
- Opciones de despliegue: `loom-serve` con el paquete `hrx-loom[hf]==0.3.0`, instalado vía pipx; la comparativa incluye diffusers con PyTorch ROCm como alternativa.
- Latencia y rendimiento: 6,25 s/imagen en R9700 a 1024x1024 y 8 pasos; 0,76 s hasta estar listo en frío y 8,05 s de calentamiento. No se proporcionan cifras concretas de Strix Halo en la parte disponible de la ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-loom (este paquete) | 7B difusión + 8B codificador | No disponible | 6,25 s/imagen en R9700 (1024x1024, 8 pasos) | qwen-research | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen-Image-2.1-Turbo (base) | 7B difusión + 8B codificador | No disponible | No disponible | qwen-research | Hugging Face, revisión fc13ba1 |
| diffusers con PyTorch ROCm (`--offload model`) | Igual que el base | No disponible | 35,34 s/imagen en R9700, 17,27 GiB de VRAM pico | Depende de la licencia del modelo | Librería open source |
| diffusers con PyTorch ROCm (`--offload none`) | Igual que el base | No disponible | 6,72 s/imagen (warm-8) en R9700, 24,20 GiB de VRAM pico | Depende de la licencia del modelo | Librería open source |

No se dispone de datos sobre otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias
- Licencia `qwen-research`: es una licencia personalizada de investigación; conviene revisar los términos del archivo LICENSE del modelo base antes de cualquier uso comercial.
- Dependencia exclusiva de hardware AMD: los kernels solo cubren RDNA 4 y RDNA 3; no se indica soporte para NVIDIA ni CPU.
- Requisitos de memoria elevados: pico de 30,51 GiB en R9700 y de 30,70 GiB de memoria unificada en Strix Halo, lo que deja fuera tarjetas de consumo de 16 GB o 24 GB.
- El repositorio no contiene los pesos: se descargan del repositorio de Qwen en la revisión fc13ba1, por lo que la reproducibilidad depende de que esa revisión siga disponible.
- Diferencia numérica en RDNA 3: el orden de acumulación WMMA produce hashes SHA-256 de PNG distintos de la referencia en gfx1201; es necesario ejecutar `test/image_check.py --preset image --update-reference` para verificar en local.
- Riesgo de alucinación visual inherente a los modelos de difusión: el resultado depende del prompt y no hay garantía de fidelidad semántica.
- Idiomas soportados no disponibles: no se indica qué idiomas maneja el codificador de texto más allá del texto de ejemplo en inglés.
- Adopción muy temprana: 0 descargas y 0 likes en el repositorio, sin comunidad que haya reportado incidencias.
- La salida del preset `:image` debe seleccionarse de forma explícita; no hay selección automática de preset.
- No se detalla composición del dataset de entrenamiento ni sesgos conocidos del modelo base.

## Enlaces
- Hugging Face del paquete: https://huggingface.co/roundhouse-is/Qwen-Image-2.1-Turbo-loom
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- diffusers: https://github.com/huggingface/diffusers
