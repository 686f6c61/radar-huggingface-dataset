# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la version cuantizada en formato GGUF del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. Se trata de un modelo de difusion basado en transformer (DiT) disenado para mejora de resolucion nativa (x1) y escalado x2 y x4 de imagenes, con 26 pasos temporales precalculados y condicionamiento de texto cero integrado en el propio transformer.

El modelo resuelve el problema de la restauracion y ampliacion de imagenes con alta fidelidad, ofreciendo metricas de calidad muy elevadas en las cuantizaciones superiores (PSNR de 45,41 dB y SSIM de 0,99787 en Q8_0). La relevancia de esta version GGUF radica en que permite ejecutar el modelo en hardware con VRAM limitada mediante cuantizacion de 8 a 2 bits, manteniendo un equilibrio controlado entre tamano en disco (desde 4,24 GB hasta 1,36 GB) y calidad de reconstruccion.

Con aproximadamente 3.959 millones de parametros, licencia MIT y compatibilidad con la libreria oficial `kandinsky-image-sr` y con ComfyUI-GGUF, es una opcion practica para pipelines de mejora de imagen en produccion y para flujos de trabajo en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con condicionamiento visual y de texto cero precalculado |
| Parametros totales | 3.958.950.976 (~3,96 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible (modelo de imagen sin entrada de texto libre) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base en safetensors/diffusers) |
| Pasos temporales | 26 timesteps precalculados |
| Escalas soportadas | x1 (mejora nativa), x2, x4 |
| Tamano del repo | 20,1 GB |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) que opera como pipeline image-to-image para superresolucion. Incluye condicionamiento de texto cero precalculado y modulacion visual para 26 pasos temporales, lo que elimina la necesidad de un codificador de texto externo en inferencia. El transformer en BF16 ocupa 7,39 GiB en disco.

La version GGUF ha sido generada mediante cuantizacion OBS/GPTQ por Xylolabs, produciendo builds desde Q8_0 hasta Q2_K. Todos los builds incluyen los 26 timesteps precalculados y soportan las tres escalas (x1, x2, x4). No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card proporcionada no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Superresolucion de imagen con escalas x1 (mejora de resolucion nativa), x2 y x4.
- Restauracion de detalle fino en imagenes de baja resolucion.
- Pipeline image-to-image compatible con la libreria oficial `kandinsky-image-sr` (>= 1.1.3).
- Integracion con ComfyUI mediante el nodo `kandinsky-imagesr` y ComfyUI-GGUF.
- Ejecucion con cuantizacion GGUF en GPU con VRAM limitada.
- Inferencia en BF16 sobre CUDA (segun el ejemplo de uso de la model card).
- No soporta generacion de texto, codigo, tool calling ni agentes (es un modelo puramente de imagen).
- No dispone de modo de razonamiento ni capacidades multilingues de texto.

## Casos de uso

- Mejora de imagenes de baja resolucion en pipelines de produccion: el modelo puede ampliar imagenes x2 o x4 con PSNR superior a 45 dB en Q8_0, adecuado para restaurar material fotografico o capturas de pantalla antes de publicacion.
- Restauracion de archivo fotografico: con la escala x1 de mejora nativa, se pueden recuperar detalles perdidos en imagenes comprimidas o degradadas sin cambiar la resolucion original.
- Integracion en ComfyUI para flujos creativos: el nodo oficial permite encadenar el modelo con otros nodos de generacion o edicion, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y VRAM.
- Procesamiento de imagenes medicas o satelitales de baja resolucion: la escala x4 y las metricas de fidelidad (SSIM 0,99787 en Q8_0) permiten ampliar imagenes tecnicas manteniendo estructura y bordes.
- Mejora previa a OCR o analisis por vision artificial: ampliar x2 o x4 imagenes de documentos o escenas antes de pasarlas a un modelo de vision puede mejorar la legibilidad y la deteccion.
- Despliegue en hardware consumer: las cuantizaciones Q3_K_M (2,04 GB) o Q2_K (1,36 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, aunque con perdida notable de calidad (PSNR 31,89 dB y 25,57 dB respectivamente).
- Procesamiento por lotes en servidores con GPU de gama media: Q6_K (3,30 GB) o Q5_K_M (2,77 GB) ofrecen un compromiso razonable para ampliar lotes de imagenes en produccion.

## Benchmarks y rendimiento

Los datos de calidad provienen de la tabla comparativa de la model card de Xylolabs, medida sobre el conjunto de evaluacion del autor:

| Build | Formato | Tamano (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| Q6_K | GGUF | 3,296 | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| Q5_K_M | GGUF | 2,774 | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Q4_K_M | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| IQ4_XS | GGUF | 2,155 | 0,023113 | 0,995979 | 32,93 | 0,96778 | 0,01054 |
| Q3_K_M | GGUF | 2,042 | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| Q3_K_S | GGUF | 1,761 | 0,075855 | 0,986832 | 28,90 | 0,92965 | 0,02370 |
| Q2_K | GGUF | 1,362 | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

La model card referencia tambien comparativas con builds de otros formatos (Tenstorrent-Tensix, MLX, NVFP4) en `BENCHMARKS.md` y `accuracy-by-size.csv`, no incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks de referencia como MMLU o HumanEval, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en Q2_K hasta 4,3 GB en Q8_0 solo para los pesos; hay que anadir la memoria de activaciones y del pipeline de difusion (no cuantificada en la informacion disponible).
- GPU recomendadas: el ejemplo oficial usa `device="cuda"` con `dtype=torch.bfloat16`; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU consumer: si, las cuantizaciones Q3_K_S (1,76 GB) y Q2_K (1,36 GB) caben en GPUs consumer con 4-6 GB de VRAM; Q4_K_M (2,28 GB) y Q5_K_M (2,77 GB) caben en GPUs de 8 GB o mas.
- Opciones de despliegue: libreria oficial `kandinsky-image-sr` (>= 1.1.3) mediante `load_quantized_pipeline`, y ComfyUI-GGUF con el nodo `kandinsky-imagesr`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | ~3,96 mil millones | GGUF | 4,24 GB | MIT | PSNR 45,41 dB, SSIM 0,99787 |
| Kandinsky-ImageSR-2.0-GGUF (Q4_K_M) | ~3,96 mil millones | GGUF | 2,28 GB | MIT | PSNR 33,41 dB, SSIM 0,97082 |
| Kandinsky-ImageSR-2.0-MLX-8bit | ~3,96 mil millones | MLX | 4,24 GB | MIT | PSNR 45,35 dB, SSIM 0,99780 |
| Kandinsky-ImageSR-2.0-NVFP4-W4A16 | ~3,96 mil millones | NVFP4 | 2,28 GB | MIT | PSNR 32,41 dB, SSIM 0,96370 |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | ~3,96 mil millones | Tenstorrent-Tensix | 4,26 GB | MIT | PSNR 45,19 dB, SSIM 0,99772 |

Las alternativas directas son los otros builds del mismo modelo base en distintos formatos (MLX, NVFP4, Tenstorrent-Tensix), todos con licencia MIT. No se dispone de informacion sobre modelos de superresolucion de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion degrada la calidad de forma significativa por debajo de Q6_K: Q4_K_M pierde mas de 12 dB de PSNR respecto a Q8_0, y Q2_K cae a 25,57 dB con SSIM de 0,86944, lo que puede producir artefactos visibles.
- El modelo esta disenado para superresolucion de imagen; no es un modelo de lenguaje y no admite prompts de texto libre ni conversacion.
- No se dispone de informacion sobre sesgos del modelo base ni sobre sesgos introducidos por la cuantizacion.
- Riesgo de alucinacion de detalle: como modelo generativo de difusion, puede inventar texturas o estructuras que no estaban en la imagen original, especialmente en cuantizaciones bajas.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base `kandinskylab/Kandinsky-ImageSR-2.0` y de los datasets de entrenamiento originales.
- El repo ocupa 20,1 GB en total; descargar solo el archivo GGUF necesario, no el repositorio completo.
- No se especifican requisitos de VRAM para las activaciones del pipeline de difusion, por lo que la VRAM real necesaria puede superar el tamano de los pesos.
- El modelo solo soporta las escalas x1, x2 y x4; no se documentan otras escalas arbitrarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- GGUF oficial del autor del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Build INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Build W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Builds MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Builds MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Builds MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Builds NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Builds Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Repositorio Tensix-bfp-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
