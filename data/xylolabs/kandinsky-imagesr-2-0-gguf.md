# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la version cuantizada en formato GGUF del modelo Kandinsky-ImageSR-2.0, desarrollado por KandinskyLab y cuantizado por Xylolabs. Se trata de un modelo de superresolucion de imagen (image-to-image) basado en un transformer de difusion (DiT) que realiza mejora a resolucion nativa (x1) y escalado x2/x4 sobre imagenes de entrada. El paquete original incluye 26 pasos temporales precalculados con condicionamiento de texto cero y modulacion visual.

El modelo base tiene 3.958.950.976 parametros (~4.000 millones) y un transformer BF16 de 7,39 GiB en disco. Esta version ofrece builds GGUF desde Q8_0 hasta Q2_K, cuantizados mediante OBS/GPTQ, lo que permite desplegar el modelo en hardware con VRAM limitada manteniendo una calidad de reconstruccion medida en PSNR, SSIM y LPIPS.

Su relevancia radica en que permite ejecutar un modelo de superresolucion de ~4.000 millones de parametros en GPUs de consumo mediante cuantizacion agresiva (Q4_K_M ocupa 2,28 GB), con degradacion controlada y medible, y con integracion directa en ComfyUI-GGUF y en el paquete oficial `kandinsky-image-sr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con 26 pasos temporales precalculados |
| Parametros totales | 3.958.950.976 (~4.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo principal); safetensors en el modelo base |
| Tamano del repo | 20,1 GB |
| Pipeline | image-to-image |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) disenado para superresolucion de imagen. El transformer BF16 del modelo base incluye condicionamiento de texto cero precalculado y modulacion visual para 26 pasos temporales, lo que elimina la necesidad de un codificador de texto en inferencia y simplifica el pipeline. El transformer ocupa 7,39 GiB en disco en precision BF16.

Las builds GGUF de esta ficha se han generado mediante cuantizacion OBS/GPTQ, cubriendo desde Q8_0 hasta Q2_K. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card proporcionada no detalla el proceso de entrenamiento del modelo base. La innovacion principal de esta release es la disponibilidad de cuantizaciones GGUF con metricas de calidad publicadas por nivel de cuantizacion, lo que permite elegir el compromiso tamano/calidad de forma informada.

## Capacidades

- Superresolucion de imagen con escalado x1 (resolucion nativa), x2 y x4.
- Mejora de detalle y reconstruccion de texturas en imagenes de entrada.
- Pipeline image-to-image compatible con Diffusers.
- Integracion con el paquete oficial `kandinsky-image-sr` (>= 1.1.3) mediante `load_quantized_pipeline`.
- Compatibilidad con ComfyUI-GGUF para uso en flujos de trabajo visuales.
- Ejecucion en GPU con dtype bfloat16 y carga de pesos cuantizados GGUF.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo exclusivamente de imagen).

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo puede tomar una imagen degradada y aplicar escalado x2 o x4 para recuperar detalle, usando la build Q8_0 o Q6_K cuando la fidelidad es critica.
- Mejora de imagenes para impresion: ampliar imagenes de producto o ilustraciones a x2/x4 antes de enviarlas a imprenta, eligiendo Q4_K_M o Q5_K_M para equilibrar tamano y calidad.
- Pipeline de e-commerce: automatizar el escalado de imagenes de catalogo a resolucion de alta calidad en un servidor con GPU de consumo, integrondo el modelo via `kandinsky-image-sr` en un proceso batch.
- Post-procesado en flujos de ComfyUI: incorporar el nodo GGUF en un grafo de generacion de imagen para aplicar superresolucion al resultado final sin salir del entorno visual.
- Restauracion de capturas o frames de video: aplicar el modelo frame a frame para mejorar resolucion de material grabado, usando builds Q4_K_M o Q3_K_M si la VRAM es limitada.
- Prototipado en equipos sin GPU de datacenter: desplegar la build Q2_K (1,36 GB) o Q3_K_S (1,76 GB) en GPUs de consumo para pruebas de concepto, aceptando la perdida de PSNR documentada.
- Escalado de imagenes medicas o tecnicas de baja resolucion: usar x2 con Q8_0 para preservar detalle fino en imagenes donde la fidelidad estructural es prioritaria.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de reconstruccion (DiT MSE, Cosine, PSNR, SSIM, LPIPS) por build. Se muestran las builds GGUF de esta ficha y, como referencia, las builds de otras familias del mismo autor:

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

Referencia de otras familias del mismo autor (mismo modelo base): Tensix-bfp8 (4,260 GB, PSNR 45,19), MLX-8bit (4,244 GB, PSNR 45,35), MLX-6bit (3,261 GB, PSNR 40,38), Tensix-bfp4 (2,293 GB, PSNR 30,94), NVFP4-W4A16 (2,278 GB, PSNR 32,41), MLX-4bit (2,278 GB, PSNR 32,01), NVFP4-W4A4 (2,278 GB, PSNR 28,18). No se han publicado benchmarks de tareas como MMLU o HumanEval porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del build GGUF mas overhead de activaciones y buffers de imagen. Para Q8_0 (~4,24 GB de pesos) se recomienda al menos 6-8 GB de VRAM; para Q4_K_M (~2,28 GB) unos 4 GB; para Q2_K (~1,36 GB) unos 3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion de alta calidad con Q8_0/Q6_K; RTX 4090 o RTX 3090 para Q8_0/Q6_K con margen; RTX 4070 Ti / 4080 para Q4_K_M; GPUs de 4-6 GB como RTX 3060 o RTX 4060 para Q3_K_M/Q2_K.
- Cabe en GPU de consumo: si, en builds Q4_K_M y menores; Q8_0 requiere al menos 6 GB de VRAM.
- Opciones de despliegue: paquete oficial `kandinsky-image-sr` (>= 1.1.3) con `load_quantized_pipeline`, ComfyUI-GGUF, y el Model Zoo run guide de Xylolabs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de superresolucion en la informacion proporcionada. Como referencia interna del mismo modelo base, se comparan las builds GGUF de esta ficha con las builds alternativas del mismo autor:

| Modelo | Formato | Tamano (GB) | PSNR (dB) | SSIM | LPIPS | Licencia |
|---|---|---:|---:|---:|---:|---|
| Kandinsky-ImageSR-2.0-GGUF Q8_0 | GGUF | 4,244 | 45,41 | 0,99787 | 0,00072 | MIT |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | Tenstorrent-Tensix | 4,260 | 45,19 | 0,99772 | 0,00077 | MIT |
| Kandinsky-ImageSR-2.0-MLX-8bit | MLX | 4,244 | 45,35 | 0,99780 | 0,00075 | MIT |
| Kandinsky-ImageSR-2.0-GGUF Q4_K_M | GGUF | 2,283 | 33,41 | 0,97082 | 0,00973 | MIT |
| Kandinsky-ImageSR-2.0-NVFP4-W4A16 | NVFP4 | 2,278 | 32,41 | 0,96370 | 0,01202 | MIT |
| Kandinsky-ImageSR-2.0-GGUF Q2_K | GGUF | 1,362 | 25,57 | 0,86944 | 0,04541 | MIT |

No se conocen alternativas de otros autores comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion degrada la calidad de reconstruccion de forma medible: Q2_K baja a PSNR 25,57 y SSIM 0,86944, frente a 45,41 y 0,99787 en Q8_0. Para uso en produccion se recomienda Q6_K o superior.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento en la documentacion proporcionada.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede inventar detalle inexistente en la imagen de entrada, especialmente en builds muy cuantizadas.
- Limitaciones de contexto e idioma: no aplica, es un modelo de imagen sin entrada de texto.
- Restricciones de licencia: MIT, permite uso comercial, pero se recomienda revisar la licencia del modelo base `kandinskylab/Kandinsky-ImageSR-2.0` para confirmar compatibilidad.
- El proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requiere el paquete `kandinsky-image-sr` >= 1.1.3 o ComfyUI-GGUF para cargar los pesos correctamente.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-gguf/
- GitHub kandinsky-image-sr: https://github.com/kandinskylab/kandinsky-image-sr
- Demo HF: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF Q8_0 oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- ComfyUI node: https://registry.comfy.org/nodes/kandinsky-imagesr
- Tensix-bfp8: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Kandinsky 6.0 VSR modelo: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Web KandinskyLab: https://kandinskylab.ai/
