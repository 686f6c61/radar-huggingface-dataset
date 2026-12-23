# xThr45hx/SD15-Hyper4-Tensor_G4

## Resumen

SD15-Hyper4-Tensor_G4 es un paquete de programas NPU compilados para ejecutar Stable Diffusion 1.5 con el LoRA Hyper-SD de 4 pasos fusionado sobre el NPU del Google Tensor G4, el SoC que equipa los Pixel 9, Pixel 9 Pro, Pixel 9 Pro XL, Pixel 9 Pro Fold y Pixel 9a. Lo publica el usuario xThr45hx y deriva de los grafos fp16 de LiteRT de timmyboy26/stable-diffusion-v1-5-LiteRT-NPU, a los que se ha fusionado el LoRA Hyper-SD15-4steps, junto con el decoder TAESD.

El modelo resuelve la generacion de imagenes 512x512 completamente en local en un telefono, sin LiteRT en tiempo de ejecucion: se ejecuta con la herramienta `sd_gen` del repositorio pixel-tensor-npu a traves de `libnpu_g4`, y requiere root. En un Pixel 9 Pro XL mide unos 4,9 s por imagen con el UNet dividido en 22 programas enlazados (mas 1-3 s de carga), con 4 pasos y sin CFG, lo que lo hace relevante para inferencia de difusion on-device con latencias de segundos.

El repositorio ocupa 3,9 GB y contiene CLIP, UNet (en dos variantes), TAESD y los ficheros del tokenizer. No incluye el VAE completo porque no compila para el Tensor G4 todavia. La licencia es CreativeML Open RAIL-M con las restricciones de uso de su Anexo A, mas la licencia de ByteDance para modelos SD de Hyper-SD y MIT para TAESD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 1.5) con LoRA Hyper-SD 4-step fusionado, encoder CLIP y decoder TAESD |
| Parametros totales | No disponible (el repo pesa 3,9 GB; cada carpeta de UNet ocupa 1,8-1,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image); el prompt se codifica con 77 tokens CLIP, con keys/values padded a 80 |
| Tipos de cuantizacion | No disponible; los programas NPU compilados derivan de grafos fp16 de LiteRT |
| Idiomas soportados | No disponibles (prompts en ingles por el tokenizer CLIP) |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso del Anexo A); Hyper-SD bajo licencia ByteDance para modelos SD; TAESD MIT |
| Formato de pesos | Programas NPU compilados (`program.dgc0`, `p00.dgc0`-`p21.dgc0`), `tokemb.bin`, `vocab.json`, `merges.txt`, `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de Stable Diffusion 1.5 (UNet + CLIP text encoder + VAE) con el LoRA Hyper-SD15-4steps fusionado en los pesos, de modo que la generacion se realiza en 4 pasos DDIM con escala 1.0 y sin classifier-free guidance. El decoder de imagenes es TAESD en lugar del VAE completo, que no compila para el Tensor G4. Los grafos de origen son los ficheros fp16 de LiteRT de timmyboy26/stable-diffusion-v1-5-LiteRT-NPU con el LoRA ya fusionado, y TAESD de madebyollin.

La compilacion se hizo con el SDK x86 de Google Tensor (beta 2.3) ejecutado bajo FEX en el propio telefono para `unet/`, `clip/` y `taesd/`; `unet_one/` se exporto desde diffusers con el LoRA fusionado y se compilo en Colab (33,5 GB de RAM). El compilador del G4 exigio tres adaptaciones: la atencion con 77 keys daba valores incorrectos y se padeo a 80 keys/values con mascara (issue LiteRT #13462); la self-attention 64x64 se ejecuta en slices de 1.024 queries (4.096 tokens en total); y un bloque ResNet de 960 canales a 64x64 no compilaba, por lo que `unet/` lo parte en dos mitades de 480 canales y `unet_one/` divide sus tres transposiciones grandes. Ambas variantes son matematicamente equivalentes al original: cosine 0.99998 tras el paso 1 y 0.998 tras el paso 4 entre ellas, y cosine 0.99998 del primer pase UNet en NPU frente a CPU.

## Capacidades

- Generacion de imagenes text-to-image a 512x512 en 4 pasos, sin CFG, con prompt y semilla reproducibles.
- Ejecucion integra en el NPU del Tensor G4 mediante `libnpu_g4` y la herramienta `sd_gen`, sin LiteRT en tiempo de ejecucion.
- Encoder de texto CLIP compilado para NPU (36 ms por prompt) y decoder TAESD en NPU (54 ms).
- Dos variantes de UNet: `unet/` (22 programas enlazados, mas rapida) y `unet_one/` (un solo programa, mas simple de integrar).
- Filtro integrado en `sd_gen` que rechaza prompts que sexualizan a menores.
- No soporta tool calling, agentes, vision ni audio; es exclusivamente un pipeline de difusion.

## Casos de uso

- Generacion de imagenes offline en el telefono: con `sd_gen` y root, el usuario obtiene una imagen 512x512 en unos 4,9 s en un Pixel 9 Pro XL, sin conexion ni servidores externos.
- Prototipado de pipelines de difusion on-device: desarrolladores que quieran medir latencias reales de UNet y CLIP en el NPU del G4 pueden usar los programas como referencia frente a ejecuciones en CPU.
- Integracion en aplicaciones Android con root: `libnpu_g4` permite llamar a los programas compilados desde codigo propio, usando `unet_one/` si se prefiere una carga mas sencilla a costa de unos 6,1 s por imagen.
- Investigacion sobre compilacion NPU: los parches documentados (padding de keys a 80, slices de 1.024 queries, division de bloques de 960 canales) sirven como guia reproducible para portar otros modelos de difusion al Tensor G4.
- Comparacion entre generaciones de hardware: el mismo prompt y semilla produce imagenes equivalentes a la build de Tensor G6 (correlacion de pixeles 0,986), util para validar ports entre chips.
- Generacion de imagenes en entornos sin GPU dedicada: al ejecutarse en el SoC del telefono, evita depender de hardware de escritorio o de servicios en la nube.

## Benchmarks y rendimiento

| Metrica (Pixel 9 Pro XL, en bateria) | Valor |
|---|---|
| CLIP text encoder (NPU) | 36 ms |
| UNet pass (NPU), 4 por imagen, `unet/` (22 programas) | 1.175 ms |
| UNet pass (NPU), 4 por imagen, `unet_one/` (un programa) | 1.470 ms |
| TAESD decoder (NPU) | 54 ms |
| Imagen completa con `unet/` | unos 4,9 s, mas 1-3 s de carga |
| Imagen completa con `unet_one/` | unos 6,1 s, mas 1-2 s de carga |
| Cosine primer pase UNet NPU vs CPU | 0,99998 |
| Cosine latente entre `unet/` y `unet_one/` | 0,99998 (paso 1), 0,998 (paso 4) |
| Correlacion de pixeles con la build de Tensor G6 | 0,986 |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G4, presente en Pixel 9, 9 Pro, 9 Pro XL, 9 Pro Fold y 9a. Solo probado en Pixel 9 Pro XL.
- Requiere root en el dispositivo para ejecutar `sd_gen` mediante `libnpu_g4`.
- Almacenamiento: repositorio de 3,9 GB; basta una de las dos carpetas de UNet (1,8-1,9 GB cada una).
- VRAM: no aplica; la inferencia ocurre en el NPU del telefono. Para recompilar `unet_one/` se usaron 33,5 GB de RAM en Colab.
- No cabe ni esta pensado para GPU de consumo (RTX 4090, A100, H100); los formatos `.dgc0` son especificos del compilador del Tensor G4.
- Despliegue: `sd_gen_g4` del repositorio pixel-tensor-npu (apps/imggen/g4), con `--models`, `--unet`, `--vae` y `--clip`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 4,9 s por imagen con `unet/` y unos 6,1 s con `unet_one/`, mas 1-3 s de carga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD15-Hyper4-Tensor_G4 | No disponible (repo 3,9 GB) | 512x512, 4 pasos, sin CFG | ~4,9 s/imagen en Pixel 9 Pro XL | CreativeML Open RAIL-M + ByteDance + MIT | Hugging Face, requiere root y Pixel 9 |
| SD15-Hyper4-Tensor_G6 | No disponible | 512x512, 4 pasos | No disponible (build para Tensor G6) | CreativeML Open RAIL-M | Hugging Face |
| timmyboy26/stable-diffusion-v1-5-LiteRT-NPU | No disponible | 512x512 | No disponible (grafos LiteRT fp16) | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 original | ~860 M en UNet | 512x512, 20-50 pasos | No disponible | CreativeML Open RAIL-M | Hugging Face |

## Limitaciones y advertencias

- Solo probado en un Pixel 9 Pro XL; el resto de modelos Pixel 9 tienen el mismo chip pero no hay validacion publicada.
- Requiere root y un binario especifico (`sd_gen_g4`); no es un checkpoint portable a otras plataformas.
- El VAE completo no esta incluido porque no compila para el Tensor G4: se usa TAESD, que produce algo menos de detalle fino.
- La atencion con 77 keys da valores incorrectos en el G4 y se padea a 80 con mascara; cualquier modificacion del pipeline debe respetar ese parche.
- Calidad limitada por el modelo base SD 1.5, la resolucion fija de 512x512 y la generacion en 4 pasos sin CFG.
- Licencia CreativeML Open RAIL-M con restricciones de uso del Anexo A, aplicables tanto a los programas como a las imagenes generadas; Hyper-SD anade la licencia de ByteDance para modelos SD.
- Riesgo de sesgos y alucinaciones visuales propio de SD 1.5; no hay evaluaciones de sesgo publicadas en la informacion disponible.
- `sd_gen` rechaza prompts que sexualizan a menores, pero no se documentan otras salvaguardas.
- Los ficheros son derivados compilados y modificados de los pesos originales, lo que puede complicar su redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G4
- Build para Tensor G6: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Repositorio de ejecucion: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Grafos LiteRT de origen: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
- TAESD: https://huggingface.co/madebyollin/taesd
- Issue LiteRT #13462: https://github.com/google-ai-edge/LiteRT/issues/13462
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LoRA Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
