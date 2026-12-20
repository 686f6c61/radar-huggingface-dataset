# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una build cuantizada del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0 (desarrollado por KandinskyLab), preparada por Xylolabs para ejecutarse sobre aceleradores de IA de Tenstorrent (Blackhole y Wormhole) mediante la pila TT-NN. El modelo base es un transformer de difusion (DiT) que realiza mejora a resolucion nativa (x1) y escalado x2/x4 sobre imagenes, e incluye un VAE AutoencoderKL de FLUX.1 empaquetado.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia en hardware no NVIDIA (silicio Tensix de Tenstorrent), con pesos pre-cuantizados en formatos propietarios `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4), disenados para el layout TILE de TT-NN. El repositorio ocupa 16,0 GB e incluye dos carpetas de pesos: `bfp8/` (4,260 GB) y `bfp4/` (2,293 GB). La licencia es MIT y la libreria declarada es diffusers, con pipeline `image-to-image`.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros ni datos de entrenamiento en la documentacion proporcionada; la ficha refleja unicamente los datos verificables de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, con VAE AutoencoderKL de FLUX.1 empaquetado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) para TT-NN; existen variantes GGUF, NVFP4 y MLX 8/6/4-bit en repositorios hermanos |
| Idiomas soportados | no disponible (modelo de imagen, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) en layout TILE de TT-NN |
| Tamano del repositorio | 16,0 GB |
| Tamano de pesos bfp8 | 4,260 GB |
| Tamano de pesos bfp4 | 2,293 GB |
| Hardware objetivo | Tenstorrent Blackhole y Wormhole (TT-NN) |
| Pipeline | image-to-image |
| Libreria | diffusers (`KandinskyImageSRPipeline`) |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un transformer de difusion (DiT) que opera con condicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo (timesteps). El transformer en BF16 ocupa 7,39 GiB en disco. Esta build de Xylolabs no reentrena el modelo, sino que cuantiza los pesos a los formatos nativos de Tenstorrent (`bfloat8_b` y `bfloat4_b`) y los empaqueta junto con el VAE de FLUX.1 para su carga en TT-NN con layout TILE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. La model card no detalla innovaciones tecnicas adicionales mas alla de la cuantizacion para TT-NN y la inclusion del VAE de FLUX.1.

## Capacidades

- Superresolucion de imagen con factores x1 (mejora a resolucion nativa), x2 y x4.
- Procesamiento image-to-image mediante pipeline de diffusers.
- Ejecucion sobre hardware Tenstorrent Blackhole y Wormhole con TT-NN.
- Cuantizacion selectiva: bfp8 para mayor fidelidad, bfp4 para menor huella.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni vision multimodal en el sentido de comprension de imagenes con lenguaje.

## Casos de uso

- Restauracion de imagenes de baja resolucion en pipelines de produccion: el modelo permite escalar x2/x4 con PSNR de 45,19 dB en bfp8, adecuado para recuperar detalle en fotografias y capturas.
- Mejora de miniaturas y assets web: con x1 a resolucion nativa se puede refinar una imagen sin cambiar su tamano, util para limpiar artefactos de compresion antes de publicar.
- Integracion en ComfyUI: existe un nodo oficial de Kandinsky ImageSR que permite encadenar el modelo en flujos de trabajo de generacion y postprocesado de imagen.
- Despliegue en infraestructura Tenstorrent: para entornos que ya operan con Blackhole o Wormhole, esta build evita depender de GPUs NVIDIA y aprovecha la pila TT-NN.
- Prototipado de superresolucion en entornos con restricciones de memoria: la variante bfp4 (2,293 GB) reduce la huella frente a bfp8 (4,260 GB) a costa de menor PSNR (30,94 dB frente a 45,19 dB).
- Evaluacion comparativa de cuantizacion: util para investigadores que miden el impacto de bfp8 frente a bfp4 en tareas de superresolucion sobre hardware Tenstorrent.

## Benchmarks y rendimiento

Calidad de reconstruccion por carpeta de cuantizacion:

| Carpeta | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp8 | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| bfp4 | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, single-step DiT forward, `tensix-runner` 6b7f599, `ttnn` 0.83.0):

| Carpeta | Carga (s) | Resolucion | Mediana en caliente (s) | Potencia (W) | Energia (J/img) | Comprobacion de salida |
|---|---:|---|---:|---:|---:|---|
| bfp8 | 13,5 | 512 x 512 | 0,103 | 53,5 | 5,5 | finite |
| bfp8 | 13,5 | 1024 x 1024 | 0,590 | 121,9 | 71,9 | finite |
| bfp4 | 15,3 | 512 x 512 | 0,103 | 70,5 | 7,3 | finite |
| bfp4 | 15,3 | 1024 x 1024 | 0,573 | 105,0 | 60,2 | finite |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a modelos de superresolucion de otros fabricantes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU NVIDIA; el modelo esta disenado para memoria de aceleradores Tenstorrent. Los pesos ocupan 4,260 GB en bfp8 y 2,293 GB en bfp4, a los que se suma el VAE de FLUX.1 y las activaciones.
- GPU recomendadas: no aplica; el objetivo es Tenstorrent Blackhole y Wormhole. No se documenta soporte para A100, H100 ni RTX 4090 en esta build.
- Cabe en consumer GPU: no disponible para esta build; existen repositorios hermanos GGUF, NVFP4 y MLX orientados a otros entornos.
- Opciones de despliegue: `tensix-runner` (commit 6b7f599 o posterior) sobre TT-NN 0.83.0; descarga con `hf download Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix --include "bfp8/*"`. Carga de `bfp8/diffusion_pytorch_model.safetensors` con `ttnn.bfloat8_b` o `bfp4/diffusion_pytorch_model.safetensors` con `ttnn.bfloat4_b` en layout TILE.
- Latencia y throughput estimados: en Blackhole p300c, mediana en caliente de 0,103 s por paso a 512 x 512 y 0,590 s a 1024 x 1024 (bfp8); 0,103 s y 0,573 s respectivamente en bfp4. Consumo de 53,5 W a 121,9 W en bfp8 y 70,5 W a 105,0 W en bfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | no disponible | no aplica | bfp8 | MIT | Hugging Face, Tenstorrent |
| Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp4) | no disponible | no aplica | bfp4 | MIT | Hugging Face, Tenstorrent |
| Xylolabs/Kandinsky-ImageSR-2.0-GGUF | no disponible | no aplica | GGUF | MIT | Hugging Face |
| Xylolabs/Kandinsky-ImageSR-2.0-NVFP4 | no disponible | no aplica | NVFP4 | MIT | Hugging Face |
| Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit / 6bit / 4bit | no disponible | no aplica | MLX 8/6/4-bit | MIT | Hugging Face |
| kandinskylab/Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | BF16 | MIT | Hugging Face |

No se dispone de datos de benchmarks cruzados con modelos de superresolucion de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La build esta orientada exclusivamente a hardware Tenstorrent (Blackhole y Wormhole) con TT-NN; no es directamente ejecutable en GPU NVIDIA ni en CPU sin adaptacion.
- La cuantizacion bfp4 reduce la calidad de forma notable: PSNR cae de 45,19 dB a 30,94 dB y LPIPS sube de 0,00077 a 0,01575 respecto a bfp8.
- No se documentan sesgos especificos, pero al ser un modelo de imagen hereda los sesgos del dataset de entrenamiento del modelo base, no detallado en la model card.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar detalle inexistente en la imagen de entrada, especialmente en ampliaciones x4.
- No se dispone de informacion sobre idiomas ni capacidades de texto; el modelo no procesa lenguaje.
- Licencia MIT permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La model card no detalla el numero de parametros ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Repositorio NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Repositorio MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Repositorio MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Repositorio MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Demo Kandinsky ImageSR 2.0: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Sitio KandinskyLab: https://kandinskylab.ai/
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Documentacion de benchmarks: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
