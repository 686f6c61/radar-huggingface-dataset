# xThr45hx/SD15-Hyper4-Tensor_G6

## Resumen

SD15-Hyper4-Tensor_G6 es un paquete de programas NPU compilados para el acelerador Tensor G6 de Google (integrado en los Pixel 11, 11 Pro, 11 Pro XL y 11 Fold), que permite ejecutar generacion de imagenes texto-a-imagen completamente en el dispositivo. El modelo subyacente es Stable Diffusion 1.5 con el LoRA de destilacion Hyper-SD de ByteDance de 4 pasos ya fusionado en el UNet, lo que reduce el muestreo a 4 pasos sin CFG (clasificador libre de guia) y 512x512 de resolucion.

Lo publica el usuario xThr45hx y no distribuye pesos en formato PyTorch o safetensors, sino artefactos compilados con la herramienta AOT de Google Tensor (SDK beta 2.3) en archivos `program.dgc0`, junto con binarios del codificador de texto CLIP, el decodificador VAE y una variante rápida con TAESD. La inferencia se realiza mediante un binario en C (`sd_gen`) del repositorio `pixel-tensor-npu`, que carga las librerias `libnpu_g6` directamente sobre DarwinnApi2 sin LiteRT en tiempo de ejecucion.

Es relevante porque documenta una integracion real de difusion en NPU movil con tiempos medidos: un pase completo del UNet en 638 ms, el VAE en torno a 1,15 s y una imagen completa con VAE en unos 3,8 s en un Pixel 11 Pro XL. Incluye ademas una correccion tecnica concreta (eliminacion de la mascara de atencion todo-ceros en la self-attention de 64x64 y troceado en bloques de 512 consultas) que reduce el pase del UNet de 2217 ms a 638 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 1.5) con LoRA Hyper-SD de 4 pasos fusionado, mas CLIP text encoder y VAE decoder; compilada como programas NPU para Tensor G6 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de texto limitada por el tokenizador CLIP BPE (512 tokens, segun SD 1.5) |
| Tipos de cuantizacion | no disponible; los artefactos son programas compilados (`.dgc0`), no pesos cuantizados en GGUF o similar |
| Idiomas soportados | no disponible; el texto de los prompts se codifica con el tokenizador CLIP de SD 1.5 |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso del Anexo A); Hyper-SD bajo la licencia de ByteDance para modelos derivados de SD |
| Formato de pesos | Programas NPU compilados `program.dgc0` (`unet/`, `vae/`, `clip/`, `taesd/`) con archivos `io.txt`; tokenizador en `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

La base es Stable Diffusion 1.5 en su variante text-to-image con UNet, CLIP text encoder y VAE decoder. Sobre esa base se ha fusionado el LoRA Hyper-SD15-4steps de ByteDance, que destila el muestreo a 4 pasos, sin CFG, manteniendo 512x512 de resolucion. El proceso de construccion, segun la model card, es: exportacion con litert-torch del modelo diffusers con el LoRA ya fusionado, parcheo del mecanismo de atencion, compilacion con el compilador AOT de Google Tensor (beta SDK 2.3) y generacion del archivo `program.dgc0`. Los programas base del text encoder y el VAE siguen la construccion LiteRT NPU de `timmyboy26/stable-diffusion-v1-5-LiteRT-NPU`.

La innovacion tecnica principal documentada es la eliminacion de la mascara de atencion fp32 todo-ceros que la exportacion litert-torch de SD suministra a cada self-attention de 64x64 (una matriz de puntuaciones de dimension [8, 4096, 4096] que no cabe en el chip). La exportacion sin mascara y con bloques de 512 consultas reduce un bloque transformer de 340 ms a 90 ms y el UNet completo de 2217 ms a 638 ms por pase. La fidelidad frente a la referencia de diffusers en CPU fp32 (mismo prompt, semilla y latentes iniciales) se mide en coseno latente por paso de 0,99994 / 0,99928 / 0,99786 / 0,99480 y un PSNR de imagen de 29,8 dB, considerado visualmente identico. No se documenta entrenamiento adicional propio del autor, ni datos de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion 512x512 con 4 pasos de muestreo y sin CFG, mediante el UNet con Hyper-SD fusionado.
- Ejecucion completamente en el dispositivo sobre la NPU del Tensor G6, sin depender de servicios en la nube ni de LiteRT en tiempo de ejecucion (runtime directo DarwinnApi2, libreria `libnpu_g6`).
- Decodificacion VAE completa en NPU (unos 1,15 s) o decodificacion rapida con TAESD como previsualizacion (27 ms por decodificacion).
- Codificacion de texto con el CLIP text encoder en NPU (46 ms), con tokenizador BPE en C implementado en `sd_gen`.
- Generacion por lotes de varias semillas en un mismo proceso con la opcion `--count N`.
- Filtro en el binario `sd_gen` que rechaza prompts que sexualizan a menores.
- No soporta, segun la informacion disponible, tool calling, uso como agente, vision de entrada, audio ni generacion de video.

## Casos de uso

- Generacion de imagenes privada en el movil: el usuario escribe un prompt y obtiene una imagen en unos 3,8 s sin salir del dispositivo, lo que evita enviar prompts a un servidor y cumple escenarios de privacidad estricta.
- Previsualizacion interactiva en la propia aplicacion: el decodificador TAESD reduce la imagen a unos 2,7 s, util para iterar prompts antes de la decodificacion VAE definitiva.
- Exploracion de estilos y semillas: el comando `sd_gen --count N` permite generar un lote de N semillas en un unico proceso, aprovechando la carga del modelo una sola vez.
- Integracion en aplicaciones Android personalizadas para Pixel 11: el binario `sd_gen` y `libnpu_g6` sirven como referencia para llamar a los programas `clip/`, `unet/` y `vae/` desde una app que necesite generacion local de imagenes.
- Prototipado de funciones de imagen en el dispositivo sin nube: utilidad para equipos que evalúan capacidades generativas on-device antes de invertir en servidores GPU.
- Divulgacion tecnica y reproduccion de resultados: los artefactos y el codigo permiten verificar las mediciones de latencia y la similitud numerica frente a la referencia CPU, sirviendo como caso de estudio de compilacion de difusion en NPU.

## Benchmarks y rendimiento

| Medicion (Pixel 11 Pro XL) | Valor |
|---|---|
| Pase UNet (4 pasos completos en NPU) | 638 ms |
| Decodificador VAE completo (NPU) | ~1,15 s |
| Codificador de texto CLIP (NPU) | 46 ms |
| Imagen completa con VAE | ~3,8 s (cargando, en frio; +0,4-0,6 s de carga en la primera imagen) |
| Imagen con decodificador TAESD | ~2,7 s |
| Pase UNet con el telefono desenchufado y a 64 °C de TPU | 949 ms |
| Coseno latente frente a diffusers CPU fp32 (por paso) | 0,99994 / 0,99928 / 0,99786 / 0,99480 |
| PSNR de imagen frente a la referencia CPU | 29,8 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Google Tensor G6, es decir, Pixel 11, Pixel 11 Pro, Pixel 11 Pro XL y Pixel 11 Fold. Para el Pixel 9 existe la variante SD15-Hyper4-Tensor_G4.
- VRAM o memoria: el paquete de programas ocupa 2,1 GB en el repositorio; no se detalla el consumo de memoria en ejecucion. Las variables de entorno de ejemplo (`G6_WL_MEM=6`) sugieren una particion de entorno limitada de nivel 6, sin mas detalle publicado.
- GPU de escritorio: no aplica; los artefactos son programas compilados para Tensor G6 y no se pueden ejecutar en GPU NVIDIA o AMD.
- Opciones de despliegue: el binario `sd_gen` del repositorio `xThr45hx-npu/pixel-tensor-npu` (`apps/imggen`), cargando los directorios `clip/`, `unet/`, `vae/` y, opcionalmente, `taesd/`. No hay soporte publicado para vLLM, llama.cpp, Ollama, TGI ni diffusers para estos artefactos.
- Permisos: segun la model card, se requieren permisos de root; una prueba sin root del 27 de diciembre de 2026 se detuvo en el codificador de texto porque el cargador sin root aun no admite ese tipo de programas.
- Latencia: las cifras de la tabla de benchmarks; el rendimiento empeora de 638 ms a 949 ms por pase con el telefono desenchufado y caliente (TPU a 64 °C).

## Comparativa con modelos similares

| Modelo | Formato y destino | Pasos y resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| SD15-Hyper4-Tensor_G6 (este) | Programas NPU `.dgc0` para Tensor G6 | 4 pasos, 512x512, sin CFG | CreativeML Open RAIL-M + licencia Hyper-SD | Repo de 2,1 GB; requiere root y hardware Pixel 11 |
| SD15-Hyper4-Tensor_G4 | Programas NPU para Tensor G4 (Pixel 9) | No disponible en la informacion | CreativeML Open RAIL-M | Repo publicado por el mismo autor |
| stable-diffusion-v1-5-LiteRT-NPU (timmyboy26) | Runtime LiteRT NPU | No disponible en la informacion | Licencia del modelo base SD 1.5 | Publico en Hugging Face |
| ByteDance/Hyper-SD (Hyper-SD15-4steps) | LoRA y checkpoints PyTorch/diffusers | 4 pasos, multiplataforma | Licencia de ByteDance para modelos SD | Publico en Hugging Face |

## Limitaciones y advertencias

- Dependencia total del hardware: los artefactos solo se ejecutan en la NPU del Tensor G6; no son portables a GPU de escritorio ni a generadores compatibles con PyTorch, diffusers, ComfyUI o A1111.
- Requiere root en el dispositivo segun la propia model card, lo que limita su uso en produccion para el usuario final.
- El paquete es una derivacion compilada y modificada de los pesos originales; las restricciones de uso de CreativeML Open RAIL-M (Anexo A) se aplican tanto a los programas como a las imagenes generadas.
- Se suman las condiciones de la licencia de ByteDance para modelos derivados de SD aplicables a Hyper-SD.
- La resolucion esta fijada en 512x512 y el muestreo en 4 pasos sin CFG, lo que limita el control fino de la composicion frente a pipelines con CFG y mas pasos.
- Riesgo de alucinacion visual inherente a SD 1.5: anatomia, manos y texto en imagenes suelen ser poco fiables, y no se han publicado evaluaciones cuantitativas de calidad.
- El rendimiento depende de la temperatura y del estado de carga del telefono (de 638 ms a 949 ms por pase UNet en caliente y desenchufado).
- No hay informacion sobre sesgos, cobertura de idiomas del tokenizador CLIP en prompts en castellano ni evaluaciones de seguridad mas alla del filtro de prompts del binario.
- No hay datos sobre el comportamiento con prompts largos o con personajes concretos; la ventana de tokens del tokenizador CLIP BPE de SD 1.5 es de 512 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G6
- Variante para Pixel 9 (Tensor G4): https://huggingface.co/xThr45hx/SD15-Hyper4-Tensor_G4
- Repositorio con el binario `sd_gen` y `libnpu_g6`: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LoRA Hyper-SD de ByteDance: https://huggingface.co/ByteDance/Hyper-SD
- Programas base LiteRT NPU: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
