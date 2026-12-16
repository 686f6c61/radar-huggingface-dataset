# Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix

## Resumen

MiniMax-H3-Image-Tenstorrent-Tensix es una cuantizacion comunitaria del modelo de generacion de imagenes MiniMax-H3-Image, publicada por Xylolabs y empaquetada especificamente para la arquitectura Tensix de Tenstorrent. El modelo base, desarrollado por MiniMax, es un modelo text-to-image de pesos abiertos que emplea un codificador de texto Qwen3-VL-32B junto con un VAE, y genera imagenes a partir de descripciones textuales y permite edicion de imagenes.

Esta variante redistribuye los pesos en formato de tiles empaquetados `tensix-bfp-tiles` v1, con dos carpetas: `bfp8/` (208 matrices en `bfloat8_b`, 21,449 GB) y `bfp4-mixed/` (50 matrices `mlp.fc2` en `bfloat4_b` mediante OBS+CD y 158 en `bfloat8_b`, 19,522 GB). El repositorio completo ocupa 41,0 GB. Es relevante para desarrolladores que quieran desplegar generacion de imagenes sobre hardware Tenstorrent, aunque el runner de Xylolabs (`tensix-runner`) todavia no ejecuta MiniMax-H3-Image, por lo que el uso practico actual se limita a la verificacion y desempaquetado de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image con codificador de texto Qwen3-VL-32B y VAE (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y `bfloat4_b` mixto (bfp4-mixed); normas, AdaLN, patch y PDD en BF16/F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix-bfp-tiles` v1) |

## Arquitectura y entrenamiento

MiniMax-H3-Image es un modelo de generacion de imagenes por difusion que combina un codificador de texto Qwen3-VL-32B con un VAE para producir imagenes a partir de prompts. La variante de Xylolabs no modifica la arquitectura: convierte los pesos a tiles Tensix mediante cuantizacion de bloques en coma flotante (`bfloat8_b` y `bfloat4_b`). En la receta `bfp4-mixed`, 50 matrices `mlp.fc2` se cuantizan a 4 bits usando OBS+CD (Optimization-Based Scaling con Coordinate Descent) y el resto permanece en 8 bits.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se evaluo en NVIDIA H200 con PyTorch 2.15.0+cu132, a 1024x1024, 6 pasos PDD y 8 prompts reservados, comparando contra BF16 podado y sin podar.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes, segun la documentacion de la API del modelo base.
- Expansion de prompts (prompt expansion), segun la documentacion de la API.
- Codificador de texto basado en Qwen3-VL-32B, lo que implica comprension de prompts textuales complejos.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible (es un modelo de generacion de imagenes, no un LLM conversacional).
- Ejecucion sobre hardware Tenstorrent Tensix: los pesos estan empaquetados para ello, pero `tensix-runner` todavia no soporta MiniMax-H3-Image.

## Casos de uso

- Generacion de imagenes para marketing y contenidos: el modelo produce imagenes 1024x1024 a partir de prompts en 6 pasos PDD, adecuado para prototipado rapido de creatividades.
- Edicion de imagenes asistida: la API del modelo base incluye endpoints de edicion, util para retoques y variaciones sobre imagenes existentes.
- Evaluacion de cuantizacion en hardware Tenstorrent: la carpeta `bfp8/` y `bfp4-mixed/` permite medir el impacto de la cuantizacion en PSNR/SSIM antes de integrar el modelo en un runner.
- Investigacion en cuantizacion de modelos de difusion: las recetas OBS+CD sobre `mlp.fc2` documentadas en `BENCHMARKS.md` sirven como referencia reproducible para experimentos de compresion.
- Despliegue en entornos con aceleradores Tenstorrent: cuando `tensix-runner` anada soporte, estos pesos permitiran inferencia en Blackhole o Wormhole sin conversion adicional.
- Verificacion de integridad de pesos: el script `packed.py` permite validar los tiles descargados antes de usarlos en pipelines de produccion.
- Generacion de imagenes mediante API gestionada: para equipos que no quieran desplegar el modelo, la API de MiniMax ofrece text-to-image y edicion con el mismo modelo base.

## Benchmarks y rendimiento

Medido en NVIDIA H200 (PyTorch 2.15.0+cu132, 1024x1024, 6 pasos PDD, 8 prompts reservados) desde shards desempaquetados contra BF16:

| Carpeta | Receta | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM vs podado | MSE latente vs podado | PSNR vs BF16 sin podar (dB) | SSIM vs sin podar |
|---|---|---:|---:|---:|---:|---:|---:|
| bfp8/ | 208 matrices `bfloat8_b`; normas/AdaLN/patch/PDD en BF16/F16/F32 | 21,449 | 21,687 | 0,86543 | 0,050978 | 21,707 | 0,85385 |
| bfp4-mixed/ | 50 `mlp.fc2` OBS+CD `bfloat4_b` + 158 `bfloat8_b` | 19,522 | 18,881 | 0,80939 | 0,080837 | 19,267 | 0,80330 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base usa un codificador Qwen3-VL-32B, lo que implica requisitos elevados.
- GPU recomendadas: la evaluacion de precision se realizo en NVIDIA H200; no se especifican otras GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: los pesos estan empaquetados para Tenstorrent Tensix (`tensix-bfp-tiles` v1); `tensix-runner` todavia no ejecuta MiniMax-H3-Image. Existe una variante NVFP4 en `Xylolabs/MiniMax-H3-Image-NVFP4`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-Tenstorrent-Tensix (esta ficha) | no disponible | no disponible | PSNR 21,687 dB (bfp8) / 18,881 dB (bfp4-mixed) vs BF16 podado | MiniMax-H3-Image Community License | Hugging Face, 41,0 GB |
| MiniMax-H3-Image (base) | no disponible | no disponible | Referencia BF16 | MiniMax-H3-Image Community License | Hugging Face, API MiniMax, ModelScope |
| MiniMax-H3-Image-NVFP4 | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- `tensix-runner` no ejecuta MiniMax-H3-Image todavia: los pesos no son utilizables de extremo a extremo en hardware Tenstorrent en el momento de la publicacion.
- La cuantizacion bfp4-mixed degrada la calidad frente a bfp8: PSNR baja de 21,687 a 18,881 dB y SSIM de 0,86543 a 0,80939 respecto a BF16 podado.
- La licencia MiniMax-H3-Image Community License Agreement restringe uso y redistribucion segun la Seccion V y el Exhibit A (Acceptable Use Policy); revisar antes de uso comercial.
- El proyecto es comunitario e independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sesgos conocidos, riesgo de alucinacion visual y limitaciones de idioma: no disponibles en la informacion proporcionada.
- El codigo `packed.py` se distribuye bajo Apache-2.0, distinta de la licencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante NVFP4: https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- Documentacion text-to-image (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-generations
- Documentacion edicion (EN): https://platform.minimax.io/docs/api-reference/image-generation-h3-edits
- Hailuo AI: https://hailuoai.video
- Web MiniMax: https://www.minimax.io
- Discord: https://discord.com/invite/dbMxutw7tP
