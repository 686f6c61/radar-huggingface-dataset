# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es una versión compacta y cuantizada del modelo MiniMax-H3 FL2VA de MiniMaxAI, especializada en generación conjunta de vídeo y audio estéreo a 32 kHz a partir de texto, imagen o pares de primer y último fotograma. El checkpoint ocupa 9,29 GiB, frente a los modelos completos de la familia, y está diseñado para ejecutarse en GPU de consumo con 16 GB de VRAM (y hasta 12 GB con el codificador de texto ligero Plato's Key, o 10 GB para clips cortos de 0,9 s con el adaptador pi-H3).

La versión v1.1 corrige problemas de cadencia en cámara lenta mediante una redestilización con pérdidas de velocidad y aceleración temporal, y garantiza compatibilidad completa con LoRA y adaptadores pi-H3 en el ancho FFN de 14336. El modelo emplea cuantización SVDQuant de ancho completo con formato mixto W3A8/W4A8 y requiere el runtime OrbitX2V (no es compatible con el cargador estándar de ComfyUI).

Su relevancia radica en que permite generar vídeo con audio sincronizado de forma local en hardware de consumo, algo habitualmente reservado a GPUs de datacenter, manteniendo la arquitectura y las capacidades del modelo base MiniMax-H3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivado cuantizado de MiniMax-H3 (DiT de difusión para vídeo y audio); ancho FFN de 14336 en 50 bloques |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | SVDQuant de ancho completo, formato mixto W3A8/W4A8 |
| Idiomas soportados | no disponible (la model card menciona inglés y mandarín para el habla) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (9,29 GiB) |

## Arquitectura y entrenamiento

MiniMini-H3-FL2VA deriva del modelo base MiniMax-H3 FL2VA mediante cuantización SVDQuant de ancho completo, manteniendo el ancho FFN de 14336 en los 50 bloques del modelo. El formato mixto W3A8/W4A8 reduce el peso del checkpoint a 9,29 GiB conservando la estructura completa del DiT, lo que permite aplicar LoRA y adaptadores sin saltos de capa. El pipeline combina un codificador de texto (por defecto un modelo de 32B, o el ligero Plato's Key con Qwen3.5-9B INT8/2B), el DiT cuantizado, un VAE de vídeo (fp16 o la variante rápida no causal de 24 capas en bf16) y un VAE de audio en fp32.

La versión v1.1 se redestilizó con pérdidas de velocidad y aceleración temporal para corregir la cadencia en cámara lenta: en la escena `cyberpunk_rain`, la ratio de movimiento pasó de 0,768× a 0,965× y el PSNR de 12,02 a 13,20 dB. El entrenamiento verificado incluye compatibilidad con LoRA sin capas omitidas (`zero_skipped_lora: true`) en RTX 4090, RTX 3080 20GB y RTX 5060 Ti 16GB (Blackwell con cu130). No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de vídeo a partir de texto (T2V), imagen (I2V) y pares de primer y último fotograma (FL2VA).
- Generación conjunta de audio estéreo a 32 kHz sincronizado con el vídeo.
- Generación de clips de 5 s a 1024×576 y 124 fotogramas en configuraciones de 16–20 GB de VRAM.
- Inferencia acelerada de 4 pasos mediante el adaptador `Lakonik/pi-H3` DWD, con clips cortos de 0,9 s a 640×384 y 22 fotogramas en 10 GB.
- Compatibilidad con LoRA y adaptadores pi-H3 mediante `OrbitX2VLoRALoader` y `OrbitX2VApplyPiH3Adapter`.
- Soporte de habla en mandarín con el codificador de texto de 32B; con Plato's Key el rendimiento es mejor en visuales, efectos de sonido e inglés.
- Ejecución multi-GPU verificada en RTX 4090, RTX 3080 20GB y RTX 5060 Ti 16GB.

## Casos de uso

- Generación de vídeo publicitario local: con 16 GB de VRAM se pueden producir clips de 5 s a 1024×576 con audio sincronizado, suficiente para prototipos y piezas cortas sin depender de servicios en la nube.
- Interpolación entre fotogramas clave: el modo FL2VA permite generar transiciones entre una imagen inicial y una final, útil para animar storyboards o crear transiciones en edición de vídeo.
- Creación de contenido para redes sociales: clips de 0,9 s con pi-H3 en 10 GB permiten iterar rápidamente en portátiles o equipos con GPU de gama media.
- Efectos de sonido y audio ambiental: la generación de audio estéreo a 32 kHz sincronizado con el vídeo sirve para escenas con efectos sonoros y ambiente, especialmente con el codificador Plato's Key.
- Prototipado de pipelines de vídeo con LoRA: la compatibilidad completa con LoRA y adaptadores permite ajustar estilos o movimientos concretos sobre el modelo cuantizado sin perder capas.
- Investigación en difusión de vídeo en hardware de consumo: el checkpoint permite reproducir experimentos de la familia MiniMax-H3 en una sola RTX 4090 o RTX 5060 Ti 16GB, con pesos y workflows públicos.
- Integración en ComfyUI: los workflows incluidos (16 GB, 12 GB y 10 GB) permiten montar un nodo de generación de vídeo con audio dentro de una interfaz visual para equipos de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la corrección de movimiento en v1.1: ratio de movimiento 0,768× → 0,965× y PSNR 12,02 → 13,20 dB en la escena `cyberpunk_rain`, además de picos de VRAM de 10,45 / 10,22 GiB en la comparativa oficial INT8 frente a v1.1.

## Requisitos de hardware

- VRAM para inferencia: 16–20 GB para clips completos de 5 s (1024×576 × 124f) en T2V/I2V/FL2VA, con `--reserve-vram 3.5` en GPU físicas de 16 GB; 12 GB para el pipeline completo con el codificador Plato's Key; 10 GB para clips cortos de 0,9 s (640×384 × 22f) con pi-H3.
- GPU recomendadas: RTX 4090, RTX 3080 20GB y RTX 5060 Ti 16GB (verificadas en v1.1); se requiere GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, desde 10 GB en configuraciones reducidas y 16 GB para clips completos.
- Opciones de despliegue: ComfyUI con el plugin `ComfyUI-OrbitX2V` (>= 0.5.1, >= 0.5.4 recomendado) y `comfy-kitchen >= 0.2.42`, o el CLI `orbit-x2v` (>= 0.5.1). No es compatible con el cargador estándar `Load Diffusion Model` de ComfyUI.
- Memoria de sistema: al menos 24 GB de RAM en la configuración de 12 GB con Plato's Key.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FL2VA v1.1 | no disponible (checkpoint 9,29 GiB) | no disponible | SVDQuant W3A8/W4A8 | minimax-h3-community-license-agreement | Hugging Face, ModelScope |
| MiniMax-H3 FL2VA (base) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI) |
| MiniMax-H3 (familia completa) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | Comfy-Org/MiniMax-H3 (modelos complementarios) |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime específico: no funciona con el cargador estándar de ComfyUI; es obligatorio usar OrbitX2V >= 0.5.1 (>= 0.5.4 recomendado) y `comfy-kitchen >= 0.2.42`.
- La licencia `minimax-h3-community-license-agreement` es de tipo "other" y no es una licencia open source estándar; conviene revisar sus términos antes de uso comercial.
- El habla en mandarín pierde calidad con el codificador ligero Plato's Key; para ese caso se recomienda el codificador de 32B, que exige 16 GB o más de VRAM.
- El modelo está cuantizado a W3A8/W4A8, por lo que puede presentar pérdida de calidad frente al modelo base sin cuantizar.
- La generación de vídeo con audio puede producir artefactos temporales o desincronización entre audio y vídeo; la corrección de cadencia de v1.1 solo se ha verificado en escenas concretas.
- Riesgo de alucinación visual y de contenido no fiel al prompt, inherente a los modelos de difusión.
- No hay información sobre sesgos, idiomas soportados ni límites de contexto.
- El tamaño del repo (20 GB) incluye archivos auxiliares, workflows y demos además del checkpoint de 9,29 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
