# xThr45hx/SD15-Hyper4-Tensor_G6

## Resumen

SD15-Hyper4-Tensor_G6 es un paquete de programas compilados para la NPU del Google Tensor G6 (Pixel 11, 11 Pro, 11 Pro XL y Fold) que ejecuta Stable Diffusion 1.5 con la LoRA Hyper-SD de 4 pasos ya fusionada. Lo publica el usuario xThr45hx en Hugging Face y deriva de los pesos de Stable Diffusion 1.5 y de ByteDance/Hyper-SD, exportados mediante litert-torch y compilados con el compilador AOT de Tensor (SDK beta 2.3) a ficheros `program.dgc0`.

El objetivo es la generacion de imagenes de 512x512 en el propio dispositivo, sin CFG, en cuatro pasos de muestreo DDIM y con todos los componentes (codificador CLIP, UNet y decodificador VAE) ejecutandose en la NPU a traves de `libnpu_g6`, un runtime directo sobre DarwinnApi2 sin LiteRT en tiempo de ejecucion. La relevancia practica esta en la latencia medida: unos 3,8 s por imagen completa con VAE en un Pixel 11 Pro XL, y unos 2,7 s usando el decodificador TAESD.

No es un modelo de pesos abiertos en formato convencional: el repositorio (2,1 GB) contiene artefactos binarios compilados especificos del Tensor G6, no safetensors ni GGUF, por lo que no puede cargarse en GPUs de escritorio ni en otros aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP text encoder) con LoRA Hyper-SD de 4 pasos fusionada; programas compilados para NPU Tensor G6 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto CLIP; limite tipico de 77 tokens en SD 1.5, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (artefactos compilados para NPU; no se documentan precisiones por tensor) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso del Anexo A) y licencia de ByteDance para modelos SD (Hyper-SD) |
| Formato de pesos | programas NPU compilados (`program.dgc0`, `desc.bin`, `p*.bin`, `io.txt`), mas `vocab.json` y `merges.txt` para el tokenizador BPE de CLIP |
| Resolucion de salida | 512x512 |
| Pasos de muestreo | 4 (DDIM, sin CFG) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

La base es Stable Diffusion 1.5 en su variante text-to-image: un UNet de difusion, un decodificador VAE y un codificador de texto CLIP. Sobre el UNet se fusiona la LoRA Hyper-SD15-4steps de ByteDance, que permite reducir el muestreo a cuatro pasos sin classifier-free guidance. El pipeline de construccion es: diffusers SD 1.5 + LoRA Hyper-SD fusionada, exportacion con litert-torch, compilacion AOT con el SDK beta 2.3 de Google Tensor y generacion de `program.dgc0`.

La innovacion tecnica documentada es un parche en la atencion: la exportacion original de litert-torch alimentaba una mascara de atencion fp32 todo ceros a cada self-attention de 64x64, cuyas puntuaciones [8, 4096, 4096] no caben en el chip. Exportar sin mascara y con troceado de consultas en bloques de 512 redujo un bloque transformer de 340 ms a 90 ms y una pasada completa del UNet de 2217 ms a 638 ms. El UNet fusionado se ejecuta con batch 1 y sampler DDIM de 4 pasos y eta 1.0. Los programas base de codificador de texto y VAE siguen la build LiteRT NPU de timmyboy26/stable-diffusion-v1-5-LiteRT-NPU. No se documentan datos de entrenamiento adicionales, numero de tokens ni procesos de RLHF o DPO, ya que el modelo no se reentrena: solo se fusiona una LoRA y se compila.

## Capacidades

- Generacion de imagenes text-to-image a 512x512 en cuatro pasos, sin CFG.
- Ejecucion completa en la NPU del Tensor G6: CLIP (46 ms), UNet (638 ms por pasada con los cuatro pasos), VAE completo (~1,15 s) o TAESD (27 ms, ~2,7 s de imagen total).
- Decodificacion rapida de vista previa mediante TAESD (`--vae taesd`).
- Generacion por lotes de semillas en un mismo proceso (`--count N`).
- Fidelidad frente a la referencia fp32 de diffusers en CPU: coseno latente por paso de 0,99994 / 0,99928 / 0,99786 / 0,99480 y PSNR de imagen de 29,8 dB.
- Filtro integrado en `sd_gen` que rechaza prompts que sexualicen a menores.
- No soporta tool calling, agentes, vision de entrada, audio ni razonamiento multi-paso: es exclusivamente un pipeline de difusion texto-imagen.

## Casos de uso

- Generacion de imagenes en el propio movil sin conexion: el pipeline completo cabe en la NPU del Pixel 11 y produce una imagen en ~3,8 s, lo que permite crear ilustraciones o avatares localmente sin enviar prompts a la nube.
- Previsualizacion rapida en aplicaciones de edicion: usando el decodificador TAESD (~2,7 s por imagen) se pueden iterar prompts y semillas antes de lanzar la decodificacion VAE completa.
- Prototipado de interfaces generativas en Android: `sd_gen` acepta prompt, semilla y ruta de salida por linea de comandos, por lo que se integra en scripts y apps de demostracion que necesiten text-to-image en dispositivo.
- Evaluacion de compilacion de modelos de difusion en NPU: el repositorio sirve como referencia reproducible del flujo litert-torch -> compilador AOT de Tensor para investigadores que quieran portar otros modelos de difusion al Tensor G6.
- Generacion por lotes de variaciones: con `--count N` se producen N imagenes con semillas distintas en un solo proceso, util para exploracion creativa o seleccion de candidatos.
- Aplicaciones con requisitos de privacidad: al ejecutarse en el dispositivo y sin LiteRT en tiempo de ejecucion, los prompts y las imagenes no salen del terminal, lo que encaja en escenarios con datos sensibles.
- Benchmarking de rendimiento en dispositivo: las cifras documentadas (638 ms de UNet, 46 ms de CLIP, 949 ms por pasada con el TPU a 64 C y sin cargador) permiten comparar el impacto termico y de bateria en el Pixel 11.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las mediciones en dispositivo del autor:

| Medicion (Pixel 11 Pro XL) | Valor |
|---|---|
| Pasada UNet (4 pasos en NPU) | 638 ms |
| Decodificador VAE completo (NPU) | ~1,15 s |
| Codificador de texto CLIP (NPU) | 46 ms |
| Imagen completa con VAE | ~3,8 s (cargando, frio; +0,4-0,6 s de carga en la primera imagen) |
| Imagen con decodificador TAESD | ~2,7 s |
| Pasada UNet sin cargador y en caliente (TPU a 64 C) | 949 ms |
| Coseno latente por paso frente a fp32 CPU | 0,99994 / 0,99928 / 0,99786 / 0,99480 |
| PSNR de imagen frente a fp32 CPU | 29,8 dB |

## Requisitos de hardware

- Hardware obligatorio: NPU del Google Tensor G6 en Pixel 11, 11 Pro, 11 Pro XL o Fold. No hay soporte documentado para GPU de escritorio, CUDA, ROCm ni otros aceleradores.
- VRAM estimada: no disponible (no aplica; la ejecucion es en memoria y NPU del dispositivo, con el repositorio de 2,1 GB en almacenamiento).
- GPU recomendadas: no disponible; el modelo no se ejecuta en GPU.
- Cabe en GPU consumer: no, al ser artefactos compilados para NPU.
- Opciones de despliegue: `sd_gen` del repositorio https://github.com/xThr45hx-npu/pixel-tensor-npu (directorio `apps/imggen`), ejecutado como root con las variables `G6_MPS=6`, `G6_WL_TPU=6`, `G6_WL_MEM=6` y `LD_LIBRARY_PATH=/vendor/lib64:/system/lib64`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~3,8 s por imagen con VAE completo y ~2,7 s con TAESD; 949 ms por pasada de UNet en caliente y sin cargador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD15-Hyper4-Tensor_G6 | no disponible | 512x512, 4 pasos | ~3,8 s por imagen en Pixel 11 Pro XL (medido por el autor) | CreativeML Open RAIL-M + licencia Hyper-SD | Hugging Face, solo NPU Tensor G6 |
| ByteDance/Hyper-SD (LoRA SD 1.5 4 pasos) | no disponible | 512x512, 4 pasos | no disponible | Licencia ByteDance para modelos SD | Hugging Face, pesos difusers |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | no disponible | 512x512, 20-50 pasos tipicos | no disponible | CreativeML Open RAIL-M | Hugging Face, safetensors/diffusers |
| timmyboy26/stable-diffusion-v1-5-LiteRT-NPU | no disponible | 512x512 | no disponible | CreativeML Open RAIL-M | Hugging Face, build LiteRT NPU |

La comparativa se limita a los modelos citados en la ficha; no hay datos de benchmarks publicados para establecer diferencias cuantitativas de calidad entre ellos.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en la NPU del Tensor G6; no es portable a GPU ni a otros SoC.
- Artefactos binarios compilados: no se distribuyen pesos en safetensors ni GGUF, lo que impide inspeccionar, reentrenar o recuantizar el modelo.
- Licencia CreativeML Open RAIL-M con restricciones de uso del Anexo A, que se aplican tanto a los programas como a las imagenes generadas; ademas se anade la licencia de ByteDance para modelos SD (Hyper-SD).
- Los ficheros son derivados compilados y modificados de los pesos originales, no los pesos originales.
- Resolucion fija de 512x512 y muestreo de 4 pasos sin CFG: la calidad queda limitada por el compromiso de velocidad de Hyper-SD.
- Riesgo de alucinacion visual y de artefactos propio de SD 1.5, sin datos de evaluacion de sesgos en la informacion disponible.
- Idiomas soportados no documentados; el tokenizador es el BPE de CLIP de SD 1.5.
- El autor indica que `sd_gen` rechaza prompts que sexualicen a menores, pero no se documentan otras salvaguardas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Repositorio del runtime `sd_gen`: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base Hyper-SD: https://huggingface.co/ByteDance/Hyper-SD
- Build LiteRT NPU de referencia: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
