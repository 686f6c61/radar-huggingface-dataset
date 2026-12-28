# Xylolabs/Qwen-Image-2.1-Turbo-GGUF

## Resumen

Xylolabs/Qwen-Image-2.1-Turbo-GGUF es la version cuantizada en formato GGUF del modelo de generacion y edicion de imagenes Qwen-Image-2.1-Turbo, desarrollado originalmente por Qwen (Alibaba). Se trata de una conversion y cuantizacion del transformer de difusion del modelo base a formato GGUF, pensada para ejecutarse en entornos locales mediante stable-diffusion.cpp y ComfyUI, con soporte de cuantizacion con matrices de importancia (imatrix).

El modelo original es un checkpoint acelerado de Qwen-Image-2.1 que genera o edita imagenes en 8 pasos de denoising, empleando una arquitectura de generacion visual de aproximadamente 7B de parametros (7.115.124.736 parametros segun los metadatos del Hub). El repositorio GGUF contiene unicamente el transformer de imagenes; el codificador de texto (por ejemplo Qwen3-VL-8B-Instruct en GGUF) y el VAE (qwen_image_2.1_vae_bf16.safetensors) se descargan por separado.

Su relevancia radica en que permite ejecutar un modelo de difusion de calidad con 8 pasos en hardware de consumo mediante cuantizaciones que van desde Q8_0 (7,61 GB) hasta Q3_K_M (3,17 GB), con metricas publicadas de error de prediccion, LPIPS y PSNR frente al modelo BF16. No obstante, la licencia qwen-research restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (generacion visual), cuantizado a GGUF con imatrix |
| Parametros totales | 7.115.124.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | qwen-research (Qwen RESEARCH LICENSE AGREEMENT, solo uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene el transformer de imagenes de Qwen-Image-2.1-Turbo convertido a GGUF. El modelo base usa una arquitectura de generacion visual de 7B de parametros capaz de text-to-image y edicion de imagenes, con un checkpoint Turbo acelerado que reduce el proceso a 8 pasos de denoising. El checkpoint original incluye su propia secuencia de sigmas recomendada (seleccionable en stable-diffusion.cpp con `--sigmas qwen-image-2.1-turbo`), lo que evita configurar manualmente el scheduler. La generacion emplea CFG=1 por defecto y usa cache KV de prefijo para reutilizar el contexto de texto e imagen de referencia entre pasos de denoising.

La cuantizacion realizada por Xylolabs convierte los pesos a GGUF, une el `gate_layer` y el `proj` de cada bloque en un unico tensor, y cuantiza el resultado. Los pesos se corresponden con el commit `fc13ba1986` del modelo base Qwen/Qwen-Image-2.1-Turbo. No se dispone de informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset ni de si se aplico RLHF o DPO).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con 8 pasos de denoising.
- Edicion de imagenes mediante contexto de imagen de referencia.
- Generacion en multiples relaciones de aspecto (el banco de pruebas usa cuatro relaciones de aspecto).
- Soporte de prompt en ingles y chino.
- Ejecucion local en stable-diffusion.cpp (build `master-1282-96eeca1` o posterior) y en ComfyUI.
- Compatibilidad del modelo base con Diffusers mediante `QwenImage21Pipeline` (el repo GGUF se orienta a stable-diffusion.cpp).
- Generacion con CFG=1 y cache KV de prefijo para reutilizar contexto entre pasos.

## Casos de uso

- Generacion local de imagenes en estaciones de trabajo sin GPU de datacenter: con la cuantizacion Q4_K_M (4,20 GB) o Q3_K_M (3,17 GB) el transformer cabe en tarjetas de consumo, permitiendo crear ilustraciones 1024x1024 mediante `sd-cli`.
- Prototipado artistico en ComfyUI: el archivo GGUF se puede cargar en flujos de ComfyUI con Qwen3-VL-8B-Instruct como codificador de texto y el VAE bf16, facilitando composicion visual iterativa con 8 pasos por imagen.
- Edicion de imagenes de producto desde prompts: el modelo base soporta edicion con imagen de referencia y cache KV de prefijo, lo que agiliza variantes de una misma imagen manteniendo coherencia.
- Investigacion academica y experimental no comercial: la licencia qwen-research permite uso en investigacion, y el repo incluye metricas comparativas (error de prediccion, LPIPS, PSNR) que sirven para estudiar el impacto de la cuantizacion en modelos de difusion.
- Automatizacion en pipelines de CI o scripts: mediante `sd-cli` y la linea de comandos documentada es posible generar lotes de imagenes en entornos sin Python, util para pruebas de regresion de prompts o generacion de recursos en repositorios.
- Despliegue con memoria limitada: la cuantizacion Q3_K_M (3,17 GB) esta pensada para configuraciones con poca memoria, permitiendo ejecutar el modelo en equipos modestos aunque con mayor error de prediccion (6,3%).

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion sobre 16 prompts, 4 relaciones de aspecto y el mismo ruido inicial que el modelo BF16:

| Cuantizacion | Tamano | Error de prediccion | LPIPS | PSNR |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 7,61 GB | 0,8% | 0,014 | 35,35 dB |
| Xylolabs Q6_K | 6,27 GB | 1,1% | 0,029 | 32,8 dB |
| Xylolabs Q5_K_M | 5,39 GB | 1,5% | 0,043 | 29,9 dB |
| Xylolabs Q4_K_M | 4,20 GB | 3,1% | 0,118 | 23,8 dB |
| Xylolabs Q3_K_M | 3,17 GB | 6,3% | 0,219 | 19,9 dB |

El error de prediccion mide la distancia de un paso de denoising respecto a BF16 partiendo del mismo latente; LPIPS y PSNR comparan las imagenes finales. El autor advierte que, con 16 imagenes, LPIPS y PSNR son demasiado ruidosos para ordenar archivos de tamano similar. Q3_K_M esta por debajo de 4,5 bpw y se recomienda solo para configuraciones con memoria limitada. No se han publicado benchmarks estandar (MMLU, HumanEval, etc.) por tratarse de un modelo de generacion de imagenes.

## Requisitos de hardware

- VRAM estimada para el transformer: aproximadamente 7,61 GB (Q8_0), 6,27 GB (Q6_K), 5,39 GB (Q5_K_M), 4,20 GB (Q4_K_M) y 3,17 GB (Q3_K_M), a lo que hay que sumar el codificador de texto GGUF (Qwen3-VL-8B-Instruct, con una variante Q4_K_M) y el VAE bf16.
- GPU recomendadas: no disponible de forma explicita; por el tamano de los archivos, las cuantizaciones Q4_K_M y Q3_K_M son aptas para GPU de consumo con 8-12 GB de VRAM, mientras que Q8_0 y Q6_K requieren mas memoria (16 GB o superior para el conjunto completo).
- Cabe en GPU de consumo: si, con Q4_K_M o Q3_K_M, segun el tamano de los pesos y el codificador de texto adicional.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`, build `master-1282-96eeca1` o posterior) y ComfyUI. El modelo base Qwen-Image-2.1-Turbo tambien es compatible con Diffusers (`QwenImage21Pipeline`), aunque el repo GGUF esta orientado a stable-diffusion.cpp.
- Latencia y throughput: no disponibles; el modelo base genera en 8 pasos de denoising y usa cache KV de prefijo para reutilizar contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen-Image-2.1-Turbo-GGUF | 7,115B (transformer) | No disponible | 8 pasos; error 0,8%-6,3% segun cuantizacion | qwen-research (no comercial) | Hugging Face (GGUF) |
| Qwen/Qwen-Image-2.1-Turbo (base) | 7B visual | No disponible | 8 pasos, BF16 de referencia | qwen-research | Hugging Face, ModelScope, Diffusers |
| Qwen/Qwen-Image-2.1 | 7B visual | No disponible | No turbo, mas pasos de denoising | qwen-research | Hugging Face |

No se dispone de datos de otros modelos de generacion de imagenes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: solo permite uso no comercial; cualquier uso comercial requiere una licencia separada de Qwen.
- La cuantizacion introduce degradacion: Q4_K_M alcanza 3,1% de error de prediccion y Q3_K_M 6,3%, con LPIPS y PSNR notablemente peores que Q8_0.
- El repo solo contiene el transformer; es obligatorio descargar por separado el codificador de texto (Qwen3-VL-8B-Instruct GGUF) y el VAE (qwen_image_2.1_vae_bf16.safetensors) para ejecutarlo.
- Idiomas limitados a ingles y chino; no hay soporte documentado de otros idiomas.
- Se requiere stable-diffusion.cpp en version `master-1282-96eeca1` o posterior y usar `--sigmas qwen-image-2.1-turbo` para la secuencia de muestreo entrenada.
- Riesgo de alucinacion visual y sesgos del modelo base no documentados en la informacion disponible.
- Las metricas LPIPS y PSNR se calcularon sobre solo 16 imagenes y el propio autor advierte que son demasiado ruidosas para ordenar archivos de tamano similar.
- No se dispone de informacion sobre datos de entrenamiento, contexto maximo ni limitaciones de resolucion mas alla de los 1024x1024 del ejemplo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen-Image-2.1-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1-Turbo
- GitHub Qwen-Image-2.1: https://github.com/QwenLM/Qwen-Image-2.1
- Blog Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen-image-2.1-turbo-gguf/
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de Diffusers: https://github.com/huggingface/diffusers/pull/14950
- Discord: https://discord.gg/BEYSk3pkSu
- WeChat: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/assets/qr.png
