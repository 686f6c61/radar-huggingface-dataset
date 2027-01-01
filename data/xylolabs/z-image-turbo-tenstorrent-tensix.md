# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix

## Resumen

Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix es un paquete de pesos cuantizados en formato BFP8 (`bfloat8_b`) del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, adaptado para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole, Wormhole). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de llevar un difusor de texto a imagen de última generación a hardware no-GPU mediante cuantización nativa: 490 matrices de atención y MLP usan teselas `bfloat8_b` mientras embeddings, normas, proyecciones de condicionamiento y el VAE permanecen en BF16. El bundle incluye tokenizer, scheduler, codificador de texto Qwen3, transformer de difusión y decodificador VAE, lo que permite un pipeline completo de texto a imagen en una sola descarga de 11,4 GB.

Es relevante ahora porque Z-Image-Turbo es la variante destilada de la familia Z-Image (6B parámetros, transformer de difusión de flujo único) capaz de generar en muy pocos pasos (8 NFEs en la versión original) y este port demuestra inferencia en chip Tenstorrent con 9,56 s por imagen 1024x1024 a 9 pasos en un único Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de flujo unico (single-stream DiT) con codificador de texto Qwen3 y VAE |
| Parametros totales | 6B (familia Z-Image); desglose del bundle no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; usa prompts de texto, no ventana conversacional) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en Tensix) para 490 matrices de atencion y MLP; BF16 para embeddings, normas, proyecciones de condicionamiento y VAE |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`, 11,425 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image-Turbo de Tongyi-MAI, un transformer de difusión de flujo único (single-stream DiT) de 6B parámetros y versión destilada de la familia Z-Image. La destilación reduce el número de evaluaciones de función necesarias a 8 NFEs en el modelo original, lo que habilita latencia sub-segundo en hardware adecuado. El pipeline completo combina un codificador de texto Qwen3, el DiT de difusión, el scheduler y un decodificador VAE.

Xylolabs aplica una cuantización a BFP8 orientada a las teselas nativas de Tensix: 490 matrices de atención y MLP se almacenan en `bfloat8_b`, mientras que las capas sensibles a precisión (embeddings, normas, proyecciones de condicionamiento y VAE) se mantienen en BF16. No se proporciona información sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO en el entrenamiento de Z-Image-Turbo.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con prompts en inglés y chino.
- Inferencia rápida con destilación de pasos: válido desde 4 pasos (salida RGB finita) hasta 9 pasos con paridad de referencia.
- Resoluciones probadas de 256x256 y 1024x1024; resolución configurable mediante flag `--size`.
- Pipeline completo integrado: tokenizer, scheduler, codificador de captions Qwen3, transformer de difusión y decodificador VAE.
- Ejecución nativa en aceleradores Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- No dispone de tool calling, function calling ni capacidades de agentes (es un modelo de difusión, no un LLM conversacional).
- No dispone de visión de entrada ni audio; la entrada es texto y la salida es imagen.

## Casos de uso

- Generación de ilustraciones rápidas en equipos de diseño: con 0,253 s por imagen 256x256 a 4 pasos en un Blackhole p300c, el modelo sirve para iteración visual exploratoria casi interactiva antes de refinar prompts.
- Prototipado de assets para videojuegos en servidores sin GPU NVIDIA: el bundle BFP8 se ejecuta íntegramente en Tenstorrent, evitando dependencia de CUDA para generar sprites, fondos y texturas a 256x256.
- Generación de imágenes de alta resolución bajo demanda (1024x1024 a 9 pasos en 9,559 s): adecuado para pipelines donde la GPU está saturada y se busca offload a aceleradores Tensix con consumo medido de 119,5 W.
- Demostraciones de inferencia energéticamente eficiente: el port publica métricas de energía (20,3 J por imagen a 256x256/4 pasos; 1.142,6 J a 1024x1024/9 pasos), útil para estudios comparativos de eficiencia por vatio.
- Localización de generación en mercado asiático: el soporte nativo de prompts en chino e inglés permite generar contenido para aplicaciones dirigidas a ambos idiomas sin traducción previa.
- Validación cuantitativa de pipelines de cuantización: las métricas de paridad (PCC de latente 0,9750, PSNR RGB 23,25 dB, gap CLIP -0,0009 en 64 prompts retenidos) sirven como referencia para benchmarking de cuantización BFP8 en otros modelos.

## Benchmarks y rendimiento

Calidad comparada contra el pipeline Diffusers BF16 desde el mismo latente FP32, sobre 64 prompts retenidos en inglés y chino (semillas 0, 42, 4294967295; 256x256 y 1024x1024; 9 pasos):

| Carpeta | Tamano (GB) | PCC latente mediana | PSNR RGB mediano (dB) | Gap CLIP medio | Check |
|---|---:|---:|---:|---:|---|
| Xylolabs BFP8 (`bfp8/`) | 11,425 | 0,9750 | 23,25 | -0,0009 | PASS |

El gap CLIP es BF16 menos BFP8 (coseno ViT-L/14 sobre 30 prompts en inglés); valor negativo favorece a BFP8.

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, pipeline completo texto+DiT+VAE, `tensix-runner` v0.4.0+, `ttnn` 0.83.0):

| Resolucion | Pasos | Mediana en caliente (s) | Throughput (img/min) | Potencia (W) | Energia (J/img) | Paridad vs referencia |
|---|---:|---:|---:|---:|---:|---|
| 256 x 256 | 4 | 0,253 | 237,2 | 80,3 | 20,3 | RGB finito |
| 256 x 256 | 8 | 0,524 | 114,5 | 115,3 | 60,4 | RGB finito |
| 256 x 256 | 9 | 0,569 | 105,4 | 80,8 | 46,0 | PSNR 23,80 dB vs BF16 |
| 1024 x 1024 | 4 | 3,993 | 15,0 | 117,3 | 468,4 | RGB finito |
| 1024 x 1024 | 8 | 8,458 | 7,1 | 126,0 | 1.065,9 | RGB finito |
| 1024 x 1024 | 9 | 9,559 | 6,3 | 119,5 | 1.142,6 | PSNR 24,84 dB; 136 etapas VAE PCC >= 0,9999 |

No se han publicado resultados de benchmarks de generación (FID, CLIP score absoluto, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c probado; Wormhole referenciado por el proyecto). No está diseñado para GPU NVIDIA/AMD.
- Repo de 11,4 GB: el almacenamiento debe prever al menos ese espacio más la caché del runtime.
- VRAM equivalente: no aplica; requiere memoria On-Chip (SRAM) de Tenstorrent y DRAM del dispositivo, cuyos requisitos exactos no están disponibles.
- Con GPU de consumo (RTX 4090, etc.): el bundle BFP8 no está pensado para ese hardware; no se documenta compatibilidad.
- Despliegue: `tensix-runner` v0.4.0 o superior. Ejemplo: `tensix-runner image Z-Image-Turbo-Tenstorrent-Tensix/bfp8 "A red apple on a wooden table" --size 1024x1024 --steps 9 --out out.png`.
- Primera ejecución: compila los kernels y tarda más que las ejecuciones posteriores (en caliente).
- Latencia y throughput medidos: 237,2 img/min a 256x256/4 pasos y 6,3 img/min a 1024x1024/9 pasos en un Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix | Difusion de flujo unico cuantizado BFP8 | 6B (base) | Apache 2.0 | Tenstorrent Tensix | Port BFP8, 11,4 GB, 9,56 s por 1024x1024 a 9 pasos en p300c |
| Tongyi-MAI/Z-Image-Turbo | Difusion de flujo unico, BF16 original | 6B | Apache 2.0 | GPU (Diffusers) | Modelo base; 8 NFEs; suele ejecutarse en GPU CUDA |
| Z-Image (variante no Turbo) | Difusion de flujo unico | 6B | No disponible en la informacion | GPU (Diffusers) | Requiere mas pasos que la variante Turbo |
| Otros text-to-image de 6B (FLUX, SDXL) | Difusion / MMDiT | Distintos | Distintas | GPU (CUDA) | No comparecidos numericamente en la informacion disponible |

## Limitaciones y advertencias

- Es un port comunitario; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Funciona únicamente en hardware Tenstorrent Tensix con `tensix-runner` v0.4.0+; no es portable a GPU sin reconvertir los pesos.
- La cuantización BFP8 introduce pérdida frente a BF16: PSNR RGB mediano de 23,25 dB y PCC de latente de 0,9750. Aunque el check de paridad es PASS, hay degradación objetiva de fidelidad.
- El gap CLIP medio es -0,0009 (favorable a BFP8), pero se midió sobre solo 30 prompts en inglés: muestra pequeña.
- A 4 pasos o 8 pasos no se reporta PSNR/paridad numérica, solo "RGB finito": la calidad a pocos pasos está menos validada.
- El soporte de idiomas se limita a inglés y chino; el rendimiento con prompts en otros idiomas no está documentado.
- Riesgo de alucinación visual y de error de composición propio de los difusores de texto a imagen; no se publican métricas de fidelidad compositiva.
- Al ser modelo de difusión no hay ventana de contexto conversacional, tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso; consultar `LICENSE` y `NOTICE` del repo.
- Los datos de latencia provienen de un solo chip Blackhole p300c en TT-QuietBox 2; no se asegura el mismo rendimiento en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo (revision `f332072aa78be7aecdf3ee76d5c247082da564a6`)
- Carpeta `bfp8/`: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix/tree/main/bfp8
- Repo del runtime: https://github.com/XylolabsInc/tensix-runner
- Repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/z-image-turbo-tenstorrent-tensix/
- Paper 1: https://arxiv.org/abs/2511.22699
- Paper 2: https://arxiv.org/abs/2511.22677
- Paper 3: https://arxiv.org/abs/2511.13649
- Blog oficial de Z-Image: https://tongyi-mai.github.io/Z-Image-blog/
- GitHub de Z-Image: https://github.com/Tongyi-MAI/Z-Image
- Demo online: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo mobile: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Galeria (PDF): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/resolve/f332072aa78be7aecdf3ee76d5c247082da564a6/assets/Z-Image-Gallery.pdf
