# SUSSYEATING/SDXL-Lightning-ConvRot

## Resumen

SDXL-Lightning-ConvRot es un conjunto de checkpoints de difusion cuantizados en un solo fichero para ComfyUI, derivados de ByteDance/SDXL-Lightning, un modelo de texto-a-imagen basado en la arquitectura Stable Diffusion XL optimizado para generar imagenes en solo 4 pasos de muestreo. El autor de la cuantizacion es el usuario de Hugging Face SUSSYEATING, mientras que el modelo original procede de ByteDance. El repositorio ofrece tres niveles de precision (INT8, INT6 y INT4) generados con la tecnica ConvRot, manteniendo Conv2d, los codificadores de texto CLIP-L y OpenCLIP-G y el VAE en FP16 sin cuantizar.

El objetivo del modelo es reducir el peso y el coste de memoria de SDXL-Lightning sin degradar de forma significativa la calidad de imagen, aprovechando kernels CUDA nativos del ecosistema comfy-kitchen. Frente a los 6,94 GB del checkpoint FP16 original, las versiones cuantizadas ocupan entre 3,77 GB (INT4) y 4,72 GB (INT8), lo que facilita su uso en GPUs de consumo y reduce el tiempo de carga.

La relevancia actual reside en la combinacion de generacion rapida (4 pasos) con cuantizacion agresiva y compatibilidad directa con ComfyUI estandar (version 0.45.0 o superior), sin necesidad de nodos adicionales. Es un modelo especializado en inferencia de imagenes 1024x1024, con licencia Open RAIL++-M heredada de SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SDXL) con cuantizacion ConvRot; codificadores CLIP-L y OpenCLIP-G y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | INT8 (W8A8), INT6 (w6a8_int8), INT4 (asym_w4a8_int8) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista oficial) |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors (diffusion-single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es SDXL-Lightning de ByteDance, una destilacion de SDXL orientada a reducir el numero de pasos de muestreo necesarios. La arquitectura subyacente es la UNet de SDXL con sus bloques de atencion y convolucion, acompanada de los codificadores de texto CLIP-L y OpenCLIP-G y un VAE. La innovacion del checkpoint consiste en la cuantizacion ConvRot aplicada a las capas lineales de la UNet: en la variante INT8 se cuantizan las 739 capas lineales; en INT6 e INT4 se cuantizan 658 capas y las 81 restantes (con K=640 o de deteccion de arquitectura) se mantienen en INT8 porque los kernels w6a8/w4a8 de comfy-kitchen requieren K multiplo de 256.

El proceso de cuantizacion no incluye un reentrenamiento completo, sino una transformacion post-entrenamiento con la tecnica ConvRot. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de difusion y no de lenguaje. La evaluacion se realizo comparando contra el checkpoint FP16 sin cuantizar sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 en 4 pasos de muestreo.
- Tres niveles de precision para equilibrar calidad y uso de memoria (INT8, INT6, INT4).
- Carga directa en ComfyUI estandar mediante el nodo Load Checkpoint (version 0.45.0 o superior).
- Compatibilidad con kernels CUDA nativos de comfy-kitchen, sin nodos adicionales.
- Mantiene los codificadores de texto y el VAE en FP16 para preservar la fidelidad de la condicion textual.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusion).
- Capacidad multilingue de prompts: no documentada explicitamente en la informacion disponible.
- No dispone de modo thinking ni capacidades de audio o vision de entrada.

## Casos de uso

- Generacion rapida de imagenes en produccion: con solo 4 pasos y tiempos de aproximadamente 0,4 s por imagen en el hardware de evaluacion, es adecuado para pipelines que requieren throughput alto con baja latencia.
- Despliegue en GPUs de consumo: la variante INT4 (3,77 GB) permite cargar el modelo en tarjetas con 8 GB de VRAM, ampliando el acceso a equipos no profesionales.
- Prototipado en ComfyUI: al cargarse con el nodo nativo Load Checkpoint, se integra sin configuracion adicional en flujos de trabajo existentes de SDXL.
- Servicios de generacion de imagenes bajo demanda: el menor peso del checkpoint reduce el tiempo de carga en arranques en frio de contenedores o instancias serverless.
- Iteracion creativa con control de calidad: la variante INT8 ofrece una fidelidad cercana al FP16 (SSIM 0,956) para trabajos donde la calidad visual es prioritaria.
- Investigacion sobre cuantizacion de modelos de difusion: sirve como referencia para comparar el impacto de INT8, INT6 e INT4 en la calidad de imagen con metricas objetivas.
- Educacion y demos: el tamano reducido y la ejecucion en ComfyUI facilitan talleres y demostraciones en equipos modestos.

## Benchmarks y rendimiento

Metricas medidas sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3, comparadas contra el checkpoint FP16 sin cuantizar (sdxl_lightning_4step.safetensors). Referencia BF16 sin cuantizar frente a FP16: coseno 0,99348, SSIM 0,94868, PSNR 32,76 dB.

| Nivel de precision | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | Velocidad en caliente |
|---|---|---|---|---|
| INT8 ConvRot | 0,99498 / 0,98800 | 0,95632 / 0,91929 | 33,38 / 27,99 dB | 0,39 s/imagen |
| INT6 ConvRot | 0,98989 / 0,95676 | 0,93520 / 0,84038 | 32,03 / 26,34 dB | 0,44 s/imagen |
| INT4 ConvRot | 0,96818 / 0,93316 | 0,85894 / 0,78216 | 25,44 / 22,99 dB | 0,43 s/imagen |

No se han publicado resultados de benchmarks estandar de generacion de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: INT8 aproximadamente 4,72 GB de pesos; INT6 aproximadamente 4,31 GB; INT4 aproximadamente 3,77 GB, mas el coste de activaciones y del VAE y codificadores en FP16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para INT4; 10-12 GB para INT8 con margen.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: ComfyUI (version 0.45.0 o superior) con kernels comfy-kitchen; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: aproximadamente 0,39-0,44 s por imagen a 1024x1024 en el hardware de evaluacion del autor (modelo no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Lightning-ConvRot (INT4/INT6/INT8) | no disponible | no aplica | SSIM 0,86-0,96; ~0,4 s/imagen | openrail++ | Hugging Face, ComfyUI |
| ByteDance/SDXL-Lightning (FP16) | no disponible | no aplica | Referencia sin cuantizar; mayor peso (6,94 GB) | openrail++ | Hugging Face |
| SUSSYEATING/SDXL-Turbo-ConvRot | no disponible | no aplica | no disponible | Stability AI Community License | Hugging Face |
| SUSSYEATING/SDXL-Base-1.0-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion INT4 degrada de forma apreciable la calidad (SSIM medio 0,859, PSNR 25,44 dB), con minimos de SSIM 0,782; no es recomendable para produccion con alta exigencia visual.
- La variante INT6 pierde fidelidad en el peor caso (SSIM minimo 0,840), aunque la media se mantiene alta.
- Riesgo de artefactos y desviaciones en prompts complejos no cubiertos por los 8 prompts de evaluacion; las metricas son limitadas en alcance.
- Sesgos conocidos: hereda los sesgos del modelo base SDXL y de sus datos de entrenamiento, no documentados en esta ficha.
- Restricciones de licencia: Open RAIL++-M incluye clausulas de uso aceptable; es obligatorio redistribuir LICENSE.md y NOTICE con cualquier copia.
- Dependencia de ComfyUI 0.45.0 o superior y de los kernels comfy-kitchen; no funciona en versiones anteriores ni en otros frameworks sin conversion.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.
- Idiomas de prompt no documentados oficialmente.

## Enlaces

- [Hugging Face: SUSSYEATING/SDXL-Lightning-ConvRot](https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot)
- [Modelo base: ByteDance/SDXL-Lightning](https://huggingface.co/ByteDance/SDXL-Lightning)
- [SUSSYEATING/SDXL-Base-1.0-ConvRot](https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot)
- [SUSSYEATING/SDXL-Refiner-1.0-ConvRot](https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot)
- [SUSSYEATING/SDXL-Turbo-ConvRot](https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot)
