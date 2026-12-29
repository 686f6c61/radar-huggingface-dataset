# unNyx/MiniMax-H3-Image-Uncensored-GGUF.MLX

## Resumen

MiniMax-H3-Image-Uncensored-GGUF.MLX es una cuantizacion en formato GGUF del transformer de difusion (DiT) MiniMax-H3-Image, publicado por el usuario unNyx y derivado del modelo base MiniMaxAI/MiniMax-H3-Image. El objetivo es permitir la generacion texto-a-imagen y la edicion de imagenes en GPUs, Apple Silicon y CPU que no pueden alojar el DiT original en bf16 (66 GB). El paquete sustituye unicamente el transformer y sus cabezas por paso; el VAE y el codificador de texto (Qwen3-VL-32B) se cargan por separado.

El modelo cuenta con unos 20.113.670.232 parametros de pesos segun los metadatos del Hub, un repositorio de 185,1 GB y licencia MiniMax-H3-Image Community License Agreement. La variante destacada es `UD-Q4_K_XL` (13,61 GB), con LPIPS 0,172 frente al bf16 y un pico de 14,8 GiB de VRAM en A100; la opcion `Q8_0` (22,03 GB) alcanza LPIPS 0,083. Es relevante porque habilita un modelo de difusion de gran tamano en hardware de consumo y flujos de despliegue local con `stable-diffusion.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para generacion texto-a-imagen; cabezas de modulacion temporal almacenadas en forma de curva |
| Parametros totales | 20.113.670.232 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, UD-Q2_K_XL, Q3_K_S, Q3_K_M, UD-Q3_K_XL, Q4_K_S, Q4_K_M, UD-Q4_K_XL, Q5_K_S, Q5_K_M, UD-Q5_K_XL, Q6_K, UD-Q6_K_XL, Q8_0 (los `UD-` son cuantizaciones dinamicas de Unsloth) |
| Idiomas soportados | en |
| Licencia | MiniMax-H3-Image Community License Agreement (`license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de una cuantizacion GGUF del modelo de difusion MiniMax-H3-Image, un transformer de difusion (DiT) orientado a texto-a-imagen y edicion de imagenes. Cada archivo GGUF sustituye al transformer en bf16 y a sus cabezas por paso; la modulacion temporal se almacena en forma de curva. El VAE corresponde al VAE de imagen de la version original (`vae/diffusion_pytorch_model.safetensors`) y el codificador de texto es el encoder MiniMax-H3 Qwen3-VL-32B, disponible tambien en GGUF en unsloth/MiniMax-H3-GGUF (`qwen3vl_32b_minimax_h3-Q4_K_M.gguf`, 18,2 GB).

No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La carga de los GGUF no ejecuta codigo arbitrario. La inferencia se plantea con 6 pasos, `--cfg-scale 1.0`, `--sampling-method euler`, el perfil de sigmas `minimax-h3-image` y RNG en CPU.

## Capacidades

- Generacion de texto-a-imagen a partir de prompts descriptivos en ingles (paisajes, carteles con texto, manos y detalles anatomicos en los ejemplos de la model card).
- Edicion de imagenes mediante imagenes de referencia pasadas con `-r` o `--ref-image`, referenciadas en el prompt como `<Picture 1>`, `<Picture 2>`, etc.
- Generacion a resoluciones de 1024x1024 y 2048 (los benchmarks LPIPS incluyen ambas).
- Renderizado determinista: con `--max-vram 12` se reproduce la misma imagen byte a byte a 3,9 s por paso.
- Ejecucion en GPU, Apple Silicon y solo CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking.

## Casos de uso

- Generacion de imagenes en equipos consumer: con `UD-Q4_K_XL` (13,61 GB) se puede renderizar a 1024x1024 en una GPU de 24 GB como la L4 a unos 1,2 s por paso con `sd-cli`, sin necesidad de una A100 para el DiT en bf16.
- Edicion de imagenes asistida por referencia: cargando una o varias imagenes con `-r` y un prompt que las cite como `<Picture 1>`, se realizan ediciones sobre imagenes existentes sin entrenamiento adicional.
- Despliegue local en Apple Silicon y CPU: los mismos GGUF se cargan en `stable-diffusion.cpp`, lo que permite prototipado en portatiles o servidores sin GPU; en CPU pura, 512x512 tarda unos 47 s por imagen.
- Prototipado rapido de prompts a bajo coste: el perfil de 6 pasos y cfg 1.0 reduce el coste por imagen, adecuado para iterar descripciones antes de lanzar generaciones de mayor calidad con `Q8_0` (LPIPS 0,083).
- Pipelines de generacion por lotes en servidores modestos: con `--max-vram 12` se fija un techo de memoria de 12 GiB y se mantiene una salida reproducible byte a byte, util en entornos de CI o produccion con memoria acotada.
- Investigacion sobre cuantizacion de DiT: la tabla de LPIPS y PSNR por nivel de cuantizacion permite medir el compromiso calidad-memoria de forma controlada con la misma semilla.
- Generacion de imagenes con requisitos de memoria estrictos: `UD-Q2_K_XL` (8,68 GB, 10,2 GiB de pico) permite ejecutar en GPUs de 10-12 GB, con una perdida de calidad conocida (LPIPS 0,347).

## Benchmarks y rendimiento

Datos publicados en la model card frente al DiT en bf16 (LPIPS mas bajo es mejor; intervalo del 95 % en 1024):

| Archivo | Tamano | LPIPS 1024 | PSNR 1024 | LPIPS 2048 | VRAM pico 1024x1024 |
|---|---|---|---|---|---|
| Q2_K | 7,75 GB | 0,438 (0,375-0,481) | 13,9 dB | 0,435 | 9,4 GiB |
| UD-Q2_K_XL | 8,68 GB | 0,347 (0,261-0,414) | 16,1 dB | 0,332 | 10,2 GiB |
| Q3_K_S | 8,77 GB | 0,347 (0,262-0,414) | 16,1 dB | 0,385 | 10,3 GiB |
| Q3_K_M | 10,42 GB | 0,271 (0,199-0,339) | 17,5 dB | 0,288 | 11,9 GiB |
| UD-Q3_K_XL | 11,36 GB | 0,242 (0,164-0,324) | 18,1 dB | 0,233 | 12,7 GiB |
| Q4_K_S | 11,54 GB | 0,225 (0,150-0,308) | 18,5 dB | 0,211 | 12,9 GiB |
| Q4_K_M | 12,72 GB | 0,195 (0,136-0,246) | 19,2 dB | 0,196 | 14,0 GiB |
| UD-Q4_K_XL (recomendado) | 13,61 GB | 0,172 (0,110-0,235) | 20,4 dB | 0,171 | 14,8 GiB |
| Q5_K_S | 13,93 GB | 0,173 (0,107-0,242) | 21,0 dB | 0,197 | 15,2 GiB |
| Q5_K_M | 14,60 GB | 0,157 (0,098-0,210) | 21,4 dB | 0,133 | 15,8 GiB |
| UD-Q5_K_XL | 15,47 GB | 0,154 (0,092-0,211) | 22,2 dB | 0,113 | 16,8 GiB |
| Q6_K | 16,60 GB | 0,134 (0,076-0,194) | 22,8 dB | 0,158 | 17,6 GiB |
| UD-Q6_K_XL | 17,58 GB | 0,130 (0,072-0,185) | 23,2 dB | 0,128 | 18,8 GiB |
| Q8_0 | 22,03 GB | 0,083 (0,039-0,129) | 26,8 dB | 0,048 | 23,0 GiB |

Rendimiento: unos 1,2 s por paso a 1024x1024 en una L4 de 24 GB con `sd-cli` (1,7 s mediante Unsloth Studio), 3,9 s por paso con `--max-vram 12`, y aproximadamente 47 s por imagen a 512x512 en CPU.

## Requisitos de hardware

- VRAM pico del DiT a 1024x1024: desde 9,4 GiB (Q2_K) hasta 23,0 GiB (Q8_0); 14,8 GiB con el recomendado UD-Q4_K_XL.
- Debe sumarse la memoria del codificador de texto Qwen3-VL-32B en GGUF `Q4_K_M` (18,2 GB) y el VAE, cargados aparte.
- GPUs probadas en la documentacion: A100 (14,8 GiB de pico con UD-Q4_K_XL) y L4 de 24 GB (1,2 s/paso a 1024x1024).
- Cabe en GPU consumer de 16-24 GB con cuantizaciones entre UD-Q2_K_XL y UD-Q4_K_XL; con Q5 y superiores se recomienda 24 GB o mas.
- Despliegue: `stable-diffusion.cpp` upstream (soporte MiniMax-H3-Image desde el PR #2324), `unslothai/stable-diffusion.cpp` y Unsloth Desktop; comandos `sd-cli` con `--diffusion-model`, `--vae`, `--llm`, `-W`, `-H`, `--cfg-scale`, `--steps`, `--sampling-method`, `--sigmas` y `--rng`.
- Opcion `--max-vram 12` para limitar la memoria a 12 GiB manteniendo salida identica byte a byte.
- CPU sin GPU: alrededor de 47 s por imagen a 512x512.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de otros DiT cuantizados.

## Limitaciones y advertencias

- Solo se declara soporte de ingles (`en`); no hay datos sobre otros idiomas.
- Los prompts con texto dentro de la imagen dependen del codificador Qwen3-VL-32B y de la cuantizacion elegida; la fidelidad cae de forma medible en cuantizaciones bajas (LPIPS 0,438 en Q2_K frente a 0,083 en Q8_0).
- No se dispone de informacion sobre sesgos, tasas de alucinacion del modelo base ni comportamiento fuera del dominio de la model card.
- El nombre del repositorio incluye "Uncensored", pero no se documenta ninguna modificacion de los pesos ni de las salvaguardas; el archivo no debe asumirse libre de filtros sin verificacion propia.
- La licencia es la MiniMax-H3-Image Community License Agreement (no una licencia permisiva estandar) y los archivos se declaran "Model Derivatives"; hay que revisar los terminos de uso comercial antes de produccion.
- El repo ocupa 185,1 GB; la descarga selectiva de un unico GGUF es lo recomendable.
- Requiere descargar tambien el VAE y el GGUF del codificador de texto desde fuentes distintas; una configuracion incorrecta de esos dos componentes invalida la generacion.
- La comunidad y el uso del repo son incipientes (0 descargas, 0 likes en el momento de la consulta); no hay validacion independiente de la calidad de las imagenes.
- La etiqueta del repo indica `.MLX` en el nombre, pero el formato y la libreria declarados son GGUF y `gguf`; no se documenta soporte de MLX.

## Enlaces

- Hugging Face: https://huggingface.co/unNyx/MiniMax-H3-Image-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- VAE del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/tree/main/vae
- Codificador de texto GGUF: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- PR de soporte MiniMax-H3-Image: https://github.com/leejet/stable-diffusion.cpp/pull/2324
- Fork de Unsloth: https://github.com/unslothai/stable-diffusion.cpp
- Documentacion de Unsloth: https://unsloth.ai/docs/models/minimax-h3-image
