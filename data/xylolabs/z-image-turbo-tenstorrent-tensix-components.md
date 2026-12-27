# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components

## Resumen
Z-Image-Turbo-Tenstorrent-Tensix-Components es un paquete cuantizado en formato BFP8 del modelo de generacion de imagenes text-to-image Tongyi-MAI/Z-Image-Turbo, publicado por Xylolabs y adaptado especificamente para la arquitectura Tensix de Tenstorrent. El modelo base tiene 6B de parametros y emplea un Diffusion Transformer de flujo unico (single-stream DiT); la version Turbo es una variante destilada que opera con 8 evaluaciones de funcion (NFE) y produce imagenes en menos de un segundo en GPUs H800, cabiendo ademas en dispositivos de consumo con 16 GB de VRAM. Esta reconstruccion cuantizada traslada ese modelo al hardware de Tenstorrent, permitiendo ejecutar la generacion completa (codificador de texto Qwen3, DiT de difusion y decodificador VAE) en chips Blackhole/Wormhole sin depender de GPU con CUDA.

La relevancia de esta ficha radica en que es una pieza de despliegue de hardware especifico: 490 matrices de atencion y MLP usan tiles nativos `bfloat8_b`, mientras que embeddings, normas, proyecciones de condicionamiento y VAE se mantienen en BF16. El repositorio ocupa 11,4 GB y ofrece un paquete `bfp8/` de 11,425 GB con pesos de 8,92 bits por peso, obtenido mediante cuantizacion BFP8/GPTQ del modelo base. El proyecto es de caracter comunitario y no tiene afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo unico (single-stream DiT) del modelo base Z-Image-Turbo; codificador de texto Qwen3 + DiT + decodificador VAE |
| Parametros totales | ~6B (familia Z-Image base); peso efectivo del paquete bfp8: 8,92 bits/peso |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) para 490 matrices de atencion y MLP; BF16 para embeddings, normas, proyecciones de condicionamiento y VAE |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,4 GB; carpeta `bfp8/` de 11,425 GB) |

## Arquitectura y entrenamiento
El modelo base Z-Image-Turbo es un modelo de generacion de imagenes de 6B parametros basado en un Diffusion Transformer de flujo unico (single-stream DiT). El paquete de Xylolabs no reentrena el modelo, sino que lo cuantiza y adapta al backend de Tenstorrent: el bundle incluye tokenizer, scheduler, codificador de caption Qwen3, DiT de difusion y decodificador VAE, con las 490 matrices de atencion y MLP convertidas a tiles nativos `bfloat8_b`, manteniendo en BF16 las capas sensibles (embeddings, normas, conditioning y VAE). La ejecucion se realiza a traves de `tensix-runner` (v0.2.0 o posterior) sobre `ttnn 0.83.0`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Segun la model card del autor del modelo base, Z-Image-Turbo es una version destilada que alcanza calidad comparable o superior con 8 NFE, con inferencia subsegundo en H800 y compatibilidad con dispositivos de consumo de 16 GB de VRAM, destacando en generacion fotorrealista y bilingual (en/zh). El procedimiento de cuantizacion combina BFP8 con GPTQ, segun las referencias del proyecto `tensix-bfp-gptq`.

## Capacidades
- Generacion text-to-image, canalizada como pipeline `text-to-image`.
- Generacion de imagenes fotorrealistas en ingles y chino.
- Funcionamiento con pocos pasos de difusion (8-9 NFE como referencia).
- Soporte de resoluciones variables: la model card muestra pruebas y benchmarks a 256x256 y 1024x1024.
- Ejecucion en hardware Tenstorrent (Tensix/Blackhole/Wormhole) mediante `tensix-runner`, incluyendo pipeline completo texto + DiT + VAE.
- No dispone de capacidades de tool calling, agentes ni razonamiento multi-paso, por ser un modelo de generacion de imagenes.

## Casos de uso
- Generacion de imagenes fotorrealistas en entornos sin GPU NVIDIA: el paquete esta pensado para ejecutarse en chips Tenstorrent Blackhole/Wormhole, por lo que permite desplegar text-to-image en infraestructura acelerada no CUDA. Con 1024x1024 y 9 pasos se obtienen 6,3 img/min y 1.142,6 J/img en una Blackhole p300c.
- Prototipado de interfaces y diseno grafico asistido: con latencias de 0,25 s a 256x256 (4 pasos) y 3,99 s a 1024x1024 (4 pasos), se puede iterar rapidamente sobre variaciones de prompts en herramientas de diseno.
- Generacion masiva a baja resolucion para miniaturas, iconos o storyboards: el rendimiento alcanza 237,2 img/min a 256x256 con 4 pasos, adecuado para pipelines por lotes.
- Aplicaciones de contenido bilingue (ingles y chino): al soportar ambas lenguas, puede utilizarse para marketing o catalogos en mercados hispanohablantes y chinos combinando prompts en en/zh.
- Benchmarking y validacion de cuantizacion BFP8: el paquete incluye metricas de PCC de latente, PSNR RGB y CLIP gap frente a la pipeline BF16 de Diffusers, util como referencia para evaluar calidad de cuantizacion.
- Investigacion en despliegue sobre aceleradores propietarios: permite estudiar el rendimiento de tension normativa y planes de ejecucion de Tenstorrent en modelos de difusion, comparando energia (J/img) y potencia (W).
- Integracion como componente de una demo o servicio interno: el modelo se carga con `hf download` y se ejecuta con una sola orden de `tensix-runner image`, lo que simplifica demos reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de MMLU, HumanEval ni similares, porque este es un modelo de generacion de imagenes, no de lenguaje. La informacion disponible incluye metricas de calidad frente a BF16 y benchmarks de inferencia en Blackhole p300c.

Comparacion de la carpeta `bfp8/` frente a la pipeline BF16 de Diffusers (64 prompts retenidos en ingles y chino, semillas 0, 42 y 4294967295; 256x256 y 1024x1024; 9 pasos):

| Metrica | Valor |
|---|---:|
| Tamano | 11,425 GB |
| Bits/peso | 8,92 |
| PCC de latente (mediana) | 0,9750 |
| PSNR RGB (mediana, dB) | 23,25 |
| CLIP gap medio | -0,0009 |
| Resultado de comprobacion | PASS |

Benchmarks en una Blackhole p300c (TT-QuietBox 2, pipeline completo, `ttnn 0.83.0`):

| Resolucion | Pasos | Mediana en caliente (s) | Rendimiento (img/min) | Potencia (W) | Energia (J/img) | Paridad vs referencia |
|---|---:|---:|---:|---:|---:|---|
| 256 x 256 | 4 | 0,253 | 237,2 | 80,3 | 20,3 | RGB finito |
| 256 x 256 | 8 | 0,524 | 114,5 | 115,3 | 60,4 | RGB finito |
| 256 x 256 | 9 | 0,569 | 105,4 | 80,8 | 46,0 | PSNR 23,80 dB vs BF16 |
| 1024 x 1024 | 4 | 3,993 | 15,0 | 117,3 | 468,4 | RGB finito |
| 1024 x 1024 | 8 | 8,458 | 7,1 | 126,0 | 1.065,9 | RGB finito |
| 1024 x 1024 | 9 | 9,559 | 6,3 | 119,5 | 1.142,6 | PSNR 24,84 dB; 136 etapas VAE con PCC >= 0,9999 |

## Requisitos de hardware
- Hardware objetivo: chips Tenstorrent Tensix (Blackhole p300c y Wormhole), no GPU NVIDIA/AMD.
- VRAM: no aplica en el sentido convencional; los benchmarks se han medido en una Blackhole p300c (TT-QuietBox 2). El modelo base menciona compatibilidad con dispositivos de consumo de 16 GB de VRAM para la version BF16, pero esta ficha se orienta al despliegue en Tenstorrent.
- Paquete requerido: `tensix-runner` v0.2.0 o posterior y `ttnn 0.83.0`.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner image`), descarga con `hf download` incluyendo la carpeta `bfp8/*`.
- Latencia y throughput: 0,253 s y 237,2 img/min a 256x256 con 4 pasos; 9,559 s y 6,3 img/min a 1024x1024 con 9 pasos; energia entre 20,3 y 1.142,6 J/imagen segun resolucion y pasos.
- No se indican requisitos de RAM de sistema, numero de chips necesarios ni metricas de latencia para GPU CUDA.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / NFE | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components | ~6B (base), 8,92 bits/peso en bfp8 | 8-9 NFE | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Cuantizado para Tenstorrent |
| Tongyi-MAI/Z-Image-Turbo | 6B | 8 NFE | Apache 2.0 | Hugging Face y ModelScope; demo online y movil | Modelo base BF16 de referencia |
| Z-Image (variantes no Turbo) | 6B | no disponible | Apache 2.0 | Repositorio oficial Tongyi-MAI | Version no destilada, mas NFE |
| Otros modelos text-to-image de 6B | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para comparar |

## Limitaciones y advertencias
- Es un modelo de generacion de imagenes: no realiza razonamiento, codigo, matematicas ni tool calling.
- Sesgos conocidos: no hay informacion especifica en la model card; al generarse a partir de datos web, cabe esperar sesgos de representacion y estilo.
- Riesgo de alucinacion visual: como todos los modelos de difusion, puede producir artefactos o contenidos incoherentes con el prompt, especialmente con prompts ambiguos.
- Idiomas: solo ingles y chino; no se garantiza el rendimiento con prompts en castellano.
- Contexto: no disponible; el modelo base no documenta una ventana de contexto de texto en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion; se deben conservar `LICENSE` y `NOTICE`.
- Restricciones tecnicas: requiere hardware Tenstorrent y `tensix-runner` v0.2.0 o posterior; no es ejecutable en GPU CUDA ni con librerias estandar de Diffusers sin adaptacion.
- Calidad cuantizada: el PSNR mediano de 23,25 dB y el PCC de latente de 0,9750 implican una perdida menor pero apreciable frente a BF16; el CLIP gap de -0,0009 apenas varía.
- Proyecto comunitario: no afiliado a Tenstorrent Inc; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo (revision f332072aa78b)
- ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Repositorio GitHub de Z-Image: https://github.com/Tongyi-MAI/Z-Image
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/z-image-turbo-tenstorrent-tensix/
- Blog del proyecto: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Galeria web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
- Paper (Z-Image): https://arxiv.org/abs/2511.22699
- Referencias adicionales citadas en tags: arxiv:2511.22677, arxiv:2511.13649
