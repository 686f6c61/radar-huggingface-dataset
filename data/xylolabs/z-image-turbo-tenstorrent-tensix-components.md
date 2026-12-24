# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components

## Resumen

Z-Image-Turbo-Tenstorrent-Tensix-Components es un paquete de cuantizacion en BFP8 del modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (en concreto, chips Blackhole). No es un modelo nuevo, sino una reempaquetacion del checkpoint original en bloques de tiles `bfloat8_b` nativos del hardware Tensix, con el tokenizador, el planificador, el codificador de texto Qwen3, el transformer de difusion y el decodificador VAE incluidos en un unico bundle de safetensors.

El modelo base pertenece a la familia Z-Image: un diffusion transformer de flujo unico (single-stream) de 6B parametros, destilado para generar imagenes con un numero reducido de evaluaciones de funcion (NFE), lo que permite inferencia por debajo del segundo en GPUs H800 y en dispositivos de consumo con 16 GB de VRAM. La version cuantizada reduce el peso a 8,92 bits por peso y ocupa 11,425 GB en disco.

La relevancia de esta publicacion es que demuestra que un modelo de difusion de 6B puede ejecutarse de forma completa (texto + DiT + VAE) en hardware Tenstorrent con latencias competitivas: 0,569 s por imagen a 256x256 y 9 pasos, o 9,559 s a 1024x1024 con los mismos pasos, manteniendo una fidelidad PSNR de 23,25 dB y PCC de 0,9750 frente a la referencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de flujo unico (single-stream DiT), derivado de Tongyi-MAI/Z-Image-Turbo; componentes encoder de texto Qwen3, DiT y decoder VAE |
| Parametros totales | 6B (modelo base Z-Image-Turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en 490 matrices de atencion y MLP; embeddings, normas, proyecciones de condicionamiento y VAE en BF16 |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 (`LICENSE`, `NOTICE` incluidos) |
| Formato de pesos | safetensors (carpeta `bfp8/`) |

Datos adicionales del repo: tamano total 11,4 GB; 8,92 bits/weight; libreria declarada `pytorch`; pipeline `text-to-image`; creado el 2026-11-15 y actualizado el 2026-12-22; 0 descargas y 0 likes en el momento de consulta.

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un diffusion transformer de flujo unico de 6B parametros, disenado para generar imagenes fotorrealistas con pocos pasos de muestreo. La familia Z-Image incluye cuatro variantes; Z-Image-Turbo es la version destilada que iguala o supera a modelos de referencia con solo 8 NFE. El repo de Xylolabs contiene la ruta completa de inferencia: tokenizador, planificador, codificador de texto Qwen3, transformer de difusion y decoder VAE.

La cuantizacion aplicada por Xylolabs es BFP8 (`bfloat8_b`), el formato de bloque soportado de forma nativa por los tiles Tensix de Tenstorrent. Se cuantizan 490 matrices de atencion y MLP en BFP8, mientras que los embeddings, las capas de normalizacion, las proyecciones de condicionamiento y el VAE se mantienen en BF16 para preservar la calidad numerica. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos detalles no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante diffusion transformer de flujo unico.
- Inferencia con pocos pasos de muestreo: los benchmarks miden 4, 8 y 9 pasos; la model card de referencia habla de 8 NFE.
- Renderizado bilingue de texto en ingles y chino dentro de la imagen.
- Adherencia a instrucciones (instruction following) en prompts descriptivos.
- Generacion fotorrealista y generacion de alta calidad estetica (variante base Z-Image).
- Resoluciones evaluadas: 256x256 y 1024x1024.
- El bundle incluye el pipeline completo (texto + DiT + VAE) para ejecutarse mediante `tensix-runner`.
- No se indican capacidades de tool calling, agentes, vision de entrada, audio o razonamiento multi-paso: es un modelo puramente de texto-a-imagen.

## Casos de uso

- Generacion on-premise de imagenes en infraestructura Tenstorrent: el bundle es autocontenido (tokenizer, Qwen3, DiT, VAE) y se invoca con una sola orden `tensix-runner image`, por lo que es adecuado para despliegues aislados sin GPU NVIDIA.
- Prototipado rapido de imagenes a baja resolucion: con 0,253 s por imagen a 256x256 y 4 pasos, sirve para iterar prompts y disenos en bucles interactivos.
- Produccion de imagenes finales a 1024x1024: 9,559 s por imagen con PSNR 24,84 dB frente a BF16, suficiente para lotes offline donde la fidelidad importa mas que la latencia.
- Renderizado de carteles o anuncios con texto en chino e ingles: la familia Z-Image destaca por su renderizado bilingue de texto, util para material editorial con rotulos en ambos idiomas.
- Evaluacion comparativa de hardware IA: los datos de potencia (80,3-126,0 W) y energia por imagen (20,3-1.142,6 J) permiten medir eficiencia energetica frente a GPUs como la H800.
- Investigacion en cuantizacion BFP8: el paquete documenta PCC, PSNR y CLIP gap sobre 64 prompts retenidos, lo que lo convierte en material de referencia para estudiar el efecto de BFP8 en modelos de difusion.
- Despliegue en el borde (edge) o en cuadernos compactos TT-QuietBox 2: el perfil de consumo (80-126 W) encaja en entornos con presupuesto termico limitado.

## Benchmarks y rendimiento

Benchmarks de hardware en un chip Blackhole p300c (TT-QuietBox 2, pipeline completo texto+DiT+VAE, `tensix-runner` v0.2.0 o superior, `ttnn` 0.83.0):

| Resolucion | Pasos | Mediana en caliente (s) | Throughput (img/min) | Potencia (W) | Energia (J/img) | Paridad vs referencia |
|---|---:|---:|---:|---:|---:|---|
| 256 x 256 | 4 | 0,253 | 237,2 | 80,3 | 20,3 | RGB finito |
| 256 x 256 | 8 | 0,524 | 114,5 | 115,3 | 60,4 | RGB finito |
| 256 x 256 | 9 | 0,569 | 105,4 | 80,8 | 46,0 | PSNR 23,80 dB vs BF16 |
| 1024 x 1024 | 4 | 3,993 | 15,0 | 117,3 | 468,4 | RGB finito |
| 1024 x 1024 | 8 | 8,458 | 7,1 | 126,0 | 1.065,9 | RGB finito |
| 1024 x 1024 | 9 | 9,559 | 6,3 | 119,5 | 1.142,6 | PSNR 24,84 dB; 136 etapas VAE con PCC >= 0,9999 |

Calidad de la cuantizacion frente al pipeline Diffusers BF16, sobre 64 prompts retenidos en ingles y chino (semillas 0, 42 y 4294967295; 256x256 y 1024x1024, 9 pasos):

| Metrica | Valor |
|---|---|
| Tamano (GB) | 11,425 |
| Bits/weight | 8,92 |
| Mediana de PCC en el latente | 0,9750 |
| Mediana de PSNR RGB (dB) | 23,25 |
| CLIP gap medio | -0,0009 (negativo favorece a BFP8) |
| Estado de la comprobacion | PASS |

El CLIP gap se calcula como BF16 menos BFP8 en cosine ViT-L/14 sobre 30 prompts en ingles. No se han publicado resultados de benchmarks estandar de generacion de imagenes (FID, CLIP score, GenEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix; los benchmarks se midieron en un chip Blackhole p300c integrado en un TT-QuietBox 2.
- VRAM: no aplica en el sentido de GPU; el bundle ocupa 11,425 GB en disco y se ejecuta sobre la memoria del chip Tensix. No se especifica el requisito minimo de memoria del dispositivo.
- GPU NVIDIA: el paquete esta orientado a Tenstorrent; no se indica compatibilidad con A100, H100 o RTX 4090. El modelo base Z-Image-Turbo si cabe en dispositivos de consumo con 16 GB de VRAM y logra latencia inferior al segundo en H800.
- Despliegue: `tensix-runner` v0.2.0 o superior, con `ttnn` 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,253-9,559 s por imagen segun resolucion y pasos; 237,2 img/min a 256x256 con 4 pasos y 6,3 img/min a 1024x1024 con 9 pasos.
- Consumo: entre 80,3 W y 126,0 W segun configuracion; energia de 20,3 a 1.142,6 J por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Tenstorrent-Tensix (este) | 6B | 256x256 y 1024x1024 evaluadas | PSNR 23,25 dB y PCC 0,9750 vs BF16; 0,569 s a 256x256 | Apache 2.0 | Hugging Face (Xylolabs) |
| Tongyi-MAI/Z-Image-Turbo (base BF16) | 6B | 256x256 y 1024x1024 | Referencia BF16; latencia sub-segundo en H800 | Apache 2.0 | Hugging Face y ModelScope |
| Z-Image (variante base) | 6B | No disponible | Orientado a calidad estetica alta; sin datos numericos en la informacion | No disponible | Hugging Face / ModelScope |
| Otros modelos de difusion de 6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la familia Z-Image porque la informacion proporcionada no incluye datos de otros modelos de difusion comparables.

## Limitaciones y advertencias

- El paquete esta atado al hardware Tenstorrent Tensix y a `tensix-runner` v0.2.0 o superior; no funciona en GPUs NVIDIA ni en CPUs convencionales sin conversion adicional.
- Solo se evaluan dos resoluciones (256x256 y 1024x1024) y dos idiomas (ingles y chino); el comportamiento en otras resoluciones o idiomas no esta documentado.
- La cuantizacion BFP8 introduce una perdida medible de fidelidad: PSNR mediano de 23,25 dB y PCC de 0,9750 frente a BF16. Para aplicaciones con requisitos estrictos de fidelidad numerica conviene usar el modelo base en BF16.
- Riesgo de alucinacion visual y de adherencia imperfecta a prompts complejos, inherente a los modelos de difusion; no se documentan tasas especificas.
- No hay datos sobre sesgos demograficos o culturales del modelo base ni de la version cuantizada.
- El proyecto es una comunidad independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components
- Carpeta de pesos BFP8: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix/tree/main/bfp8
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Revision del checkpoint base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/z-image-turbo-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web oficial de Z-Image: https://tongyi-mai.github.io/Z-Image-blog/
- Repositorio Z-Image: https://github.com/Tongyi-MAI/Z-Image
- Demo online en Hugging Face Spaces: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Checkpoint en ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Demo en ModelScope: https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image-Turbo%3Frevision%3Dmaster
- Novelty documentada en BENCHMARKS.md: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components/blob/main/BENCHMARKS.md (ruta relativa segun la model card recomendada)
- Papers: https://arxiv.org/abs/2511.22699, https://arxiv.org/abs/2511.22677, https://arxiv.org/abs/2511.13649
