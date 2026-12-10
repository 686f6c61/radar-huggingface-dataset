# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una compilación cuantizada del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y adaptado por Xylolabs para su ejecución sobre aceleradores Tenstorrent (arquitecturas Blackhole y Wormhole) mediante el stack TT-NN. El modelo resuelve tareas de mejora de resolución nativa (×1) y reescalado ×2 y ×4 sobre imágenes de entrada, empleando una arquitectura de transformer de difusión (DiT) con acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de tiempo.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una compilación de pesos optimizada para hardware no-GPU: los pesos se han cuantizado a `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) con técnicas de cuantización post-entrenamiento basadas en Hessiano completo (Block-OBS y Schur-CD), manteniendo idempotencia total sobre la rejilla de tiles. El transformer original en BF16 ocupa 7,39 GiB en disco; las compilaciones Tenstorrent reducen el peso a 4,260 GB (bfp8) y 2,293 GB (bfp4).

El repositorio incluye un VAE `AutoencoderKL` de FLUX.1 empaquetado, lo que permite ejecutar el pipeline completo de superresolución dentro del ecosistema Tenstorrent sin dependencias externas de PyTorch para la parte de decodificación. La licencia es MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con acondicionamiento de texto cero y modulacion visual; VAE AutoencoderKL de FLUX.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) para TT-NN; el modelo base admite BF16, GGUF, MLX, NVFP4, INT8 ConvRot |
| Idiomas soportados | no disponible (el acondicionamiento de texto es cero, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors con layout TILE_LAYOUT para TT-NN; el modelo base en safetensors/diffusers |
| Tamano del repo | 16,0 GB |
| Tamano de pesos bfp8 | 4,260 GB |
| Tamano de pesos bfp4 | 2,293 GB |
| Hardware objetivo | Tenstorrent Blackhole y Wormhole (TT-NN) |
| Pasos de difusion | 26 timesteps con modulacion precalculada |
| Factor de escala | ×1 (resolucion nativa), ×2, ×4 |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un transformer de difusion (DiT) para superresolucion de imagenes. A diferencia de los modelos de difusion clasicos con UNet, emplea atencion sobre parches de imagen y un esquema de acondicionamiento simplificado: el texto de condicionamiento se fija a cero y la modulacion visual se precalcula para 26 timesteps, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia. El transformer en BF16 ocupa 7,39 GiB, y el pipeline se completa con un VAE `AutoencoderKL` de FLUX.1 que decodifica las representaciones latentes a pixeles.

La adaptacion de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con metodos de segundo orden (Hessiano completo, Block-OBS y Schur-CD) para producir pesos `bfloat8_b` y `bfloat4_b` compatibles con el formato de tiles de Tenstorrent. La innovacion tecnica destacable es la idempotencia del grid de tiles al 100%, es decir, la cuantizacion preserva la alineacion de los tensores con la rejilla de tiles del hardware sin necesidad de padding adicional ni reordenamientos en tiempo de ejecucion. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Superresolucion de imagenes con factores ×1 (mejora de resolucion nativa), ×2 y ×4.
- Restauracion de detalle fino y reduccion de artefactos en imagenes de baja calidad, medible mediante PSNR, SSIM y LPIPS.
- Generacion image-to-image dentro del pipeline `KandinskyImageSRPipeline` de diffusers.
- Ejecucion sobre aceleradores Tenstorrent Blackhole y Wormhole mediante TT-NN, con pesos en formato de tiles.
- Decodificacion VAE integrada (FLUX.1 `AutoencoderKL`) empaquetada en el repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No procesa texto ni mantiene capacidades multilingues; el acondicionamiento de texto es cero por diseno.

## Casos de uso

- Restauracion de fotografia historica o de baja resolucion: el modelo aplica ×2 o ×4 sobre escaneos antiguos, recuperando detalle fino con PSNR superior a 45 dB en la compilacion bfp8, adecuado para archivos digitales.
- Mejora de imagenes medicas o satelitales: el factor ×1 permite aumentar la resolucion nativa sin reescalado artificial, preservando la estructura espacial original, lo que resulta util en pipelines de analisis donde el reescalado introduce artefactos.
- Preprocesado para modelos de vision por computador: imagenes de entrada de baja resolucion se reescalan ×2 o ×4 antes de pasarlas a detectores o segmentadores que requieren una resolucion minima, mejorando la precision aguas abajo.
- Despliegue en infraestructura Tenstorrent: el formato bfp8/bfp4 con idempotencia de tiles permite ejecutar el pipeline completo en aceleradores Blackhole o Wormhole sin GPU NVIDIA, reduciendo el coste energetico en centros de datos con hardware Tenstorrent.
- Generacion de assets para videojuegos o contenido digital: a partir de texturas de baja resolucion se generan versiones ×4 con SSIM de 0,99772 (bfp8), adecuadas para materiales de produccion.
- Restauracion en flujos de trabajo con diffusers: al mantener la interfaz `KandinskyImageSRPipeline`, el modelo se integra en pipelines existentes de Python que ya usan diffusers, sustituyendo la carga de pesos BF16 por los tensores TT-NN.
- Procesamiento por lotes en entornos con memoria limitada: la compilacion bfp4 (2,293 GB) permite cargar el modelo en dispositivos con menos memoria que los 7,39 GiB del transformer BF16, a costa de una caida de PSNR hasta 30,94 dB.

## Benchmarks y rendimiento

Los datos de la model card comparan las compilaciones de Xylolabs sobre el modelo base. No se dispone de resultados frente a modelos de superresolucion de otros autores (p. ej. Real-ESRGAN, SwinIR) en la informacion proporcionada.

| Build | Formato | Tamano (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| GGUF Q8_0 | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| MLX-8bit | MLX | 4,244 | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| GGUF Q6_K | GGUF | 3,296 | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| MLX-6bit | MLX | 3,261 | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| GGUF Q5_K_M | GGUF | 2,774 | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| GGUF Q4_K_M | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| NVFP4-W4A16 | NVFP4 | 2,278 | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| MLX-4bit | MLX | 2,278 | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |
| NVFP4-W4A4 | NVFP4 | 2,278 | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |
| IQ4_XS | GGUF | 2,155 | 0,023113 | 0,995979 | 32,93 | 0,96778 | 0,01054 |
| GGUF Q3_K_M | GGUF | 2,042 | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| GGUF Q3_K_S | GGUF | 1,761 | 0,075855 | 0,986832 | 28,90 | 0,92965 | 0,02370 |
| GGUF Q2_K | GGUF | 1,362 | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

La compilacion bfp8 de Tenstorrent queda ligeramente por debajo de GGUF Q8_0 y MLX-8bit en PSNR (45,19 frente a 45,41 y 45,35 dB), mientras que bfp4 cae a 30,94 dB, por debajo de GGUF Q4_K_M (33,41 dB) y NVFP4-W4A16 (32,41 dB). El resto de comparaciones con checkpoints de la comunidad (`Abiray`, `realrebelai`, `vanch007`, `typealias`) se remiten a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta sobre aceleradores Tenstorrent, no sobre GPU NVIDIA o AMD. El transformer BF16 de referencia ocupa 7,39 GiB.
- Memoria en dispositivo Tenstorrent: la compilacion bfp8 ocupa 4,260 GB de pesos y la bfp4 2,293 GB, a los que se suma el VAE de FLUX.1 empaquetado.
- Hardware soportado: Tenstorrent Blackhole y Wormhole con TT-NN y soporte de `bfloat8_b` / `bfloat4_b` en layout TILE_LAYOUT.
- GPU consumer: no aplica; para GPU consumer se recomienda usar las compilaciones GGUF o MLX del mismo autor (Q8_0 4,244 GB, Q4_K_M 2,283 GB), que si caben en GPUs con 6-8 GB de VRAM.
- Opciones de despliegue: TT-NN sobre Tenstorrent; para GPU, llama.cpp/Ollama con los GGUF, MLX en Apple Silicon, o diffusers con el modelo base BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR (mejor build) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | no disponible | no aplica | 45,19 dB | MIT | Tenstorrent Blackhole/Wormhole |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | no disponible | no aplica | 45,41 dB | MIT | GPU consumer via llama.cpp/Ollama |
| Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no aplica | 45,35 dB | MIT | Apple Silicon |
| Kandinsky-ImageSR-2.0-NVFP4 (W4A16) | no disponible | no aplica | 32,41 dB | MIT | GPU NVIDIA con soporte NVFP4 |

No se dispone de datos comparativos frente a modelos de superresolucion de otros autores (Real-ESRGAN, SwinIR, etc.) en la informacion proporcionada; la comparativa se limita a las distintas compilaciones del mismo modelo base.

## Limitaciones y advertencias

- La compilacion bfp4 pierde calidad de forma notable: PSNR de 30,94 dB frente a 45,19 dB de bfp8, con LPIPS de 0,01575 frente a 0,00077. Para produccion se recomienda bfp8 salvo que la memoria sea critica.
- El modelo esta disenado exclusivamente para Tenstorrent TT-NN; no es ejecutable en GPU convencional sin recurrir a las compilaciones GGUF, MLX o NVFP4 del mismo autor.
- El acondicionamiento de texto es cero por diseno: el modelo no acepta prompts ni instrucciones en lenguaje natural, solo imagen de entrada y factor de escala.
- No se dispone de informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos demograficos o culturales en la restauracion.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede inventar detalle fino no presente en la imagen original, especialmente en texturas y bordes, lo que es problematico en contextos forenses o medicos.
- La licencia MIT permite uso comercial, pero el VAE de FLUX.1 empaquetado puede estar sujeto a su propia licencia (no especificada en la informacion disponible); conviene verificar antes de desplegar en produccion.
- No hay datos publicados de latencia ni throughput en hardware Tenstorrent, lo que dificulta el dimensionamiento de infraestructura.
- El repositorio tiene 18 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Compilacion GGUF del mismo autor: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Compilacion MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Compilacion MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Compilacion MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Compilacion NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF Q8_0 de KandinskyLab: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
