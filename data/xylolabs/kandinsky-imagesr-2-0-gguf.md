# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la coleccion de builds cuantizados en formato GGUF del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. El modelo resuelve la mejora de resolucion nativa (factor x1) y el reescalado x2 y x4 de imagenes mediante un transformer de difusion (DiT) con 3.958.950.976 parametros totales. La relevancia de esta publicacion radica en que ofrece el modelo upstream en multiples niveles de cuantizacion (desde Q8_0 hasta Q2_K) con metricas de fidelidad medidas para cada build, lo que permite desplegarlo en hardware con VRAM limitada.

El paquete incluye los 26 pasos de tiempo (timesteps) precalculados de acondicionamiento de texto cero y modulacion visual, de modo que la inferencia no requiere un codificador de texto ni un prompt: es un modelo image-to-image puro. La integracion es directa con el paquete oficial `kandinsky-image-sr` (version >= 1.1.3) y con el nodo de ComfyUI-GGUF, lo que facilita su uso en pipelines de restauracion y escalado de imagen.

La licencia MIT y la disponibilidad de variantes ligeras (Q4_K_M de 2,283 GB, Q2_K de 1,362 GB) hacen de esta ficha un candidato practico para tareas de upscaling en produccion, especialmente cuando se necesita un equilibrio entre calidad (PSNR, SSIM, LPIPS) y consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con acondicionamiento de texto cero y modulacion visual precalculados para 26 timesteps |
| Parametros totales | 3.958.950.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo tambien incluye safetensors y diffusers como tags) |

## Arquitectura y entrenamiento

El modelo upstream es un transformer de difusion (DiT) orientado a superresolucion de imagen, con 3.958.950.976 parametros. Segun la model card, el transformer en BF16 ocupa 7,39 GiB en disco e incorpora acondicionamiento de texto cero y modulacion visual precalculados para 26 timesteps, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia. El modelo soporta tres modos: mejora a resolucion nativa (x1) y reescalado x2 y x4.

Los builds GGUF de Xylolabs emplean tecnicas de cuantizacion avanzadas: Full-Hessian Block-OBS, Intra-Block GPTQ y Schur-CD, aplicadas sobre los pesos del modelo base `kandinskylab/Kandinsky-ImageSR-2.0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, ya que la model card no los detalla. La innovacion destacable de esta publicacion es la preservacion de los 26 timesteps en todas las builds cuantizadas, junto con la publicacion de metricas de fidelidad por tamano de cuantizacion.

## Capacidades

- Superresolucion de imagen con factores x1 (resolucion nativa), x2 y x4.
- Mejora de detalle y restauracion de imagenes de baja resolucion mediante difusion.
- Inferencia image-to-image sin necesidad de prompt de texto (acondicionamiento cero precalculado).
- Compatibilidad con el paquete oficial `kandinsky-image-sr` (>= 1.1.3) y con ComfyUI-GGUF.
- Ejecucion en GPU con `dtype=torch.bfloat16` y dispositivo configurable (CUDA).
- Multiples niveles de cuantizacion para adaptarse a distintos presupuestos de VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo aplica superresolucion x2 o x4 para recuperar detalle en imagenes escaneadas, usando la build Q8_0 cuando la calidad es prioritaria y Q4_K_M cuando se busca un equilibrio.
- Escalado de assets en produccion de videojuegos: se puede integrar en pipelines automatizados para generar texturas de mayor resolucion a partir de originales de baja resolucion, eligiendo la cuantizacion segun la VRAM disponible en el servidor.
- Mejora de imagenes en flujos de fotografia y diseno grafico: el modo x1 a resolucion nativa permite refinar detalle sin cambiar el tamano, util para previsualizaciones y correccion de artefactos.
- Preprocesado para modelos de vision por computador: aumentar la resolucion de imagenes de entrada antes de pasarlas a detectores o clasificadores que se benefician de mas detalle.
- Upscaling en ComfyUI: mediante el nodo ComfyUI-GGUF, el modelo se puede encadenar con otros nodos de generacion y postprocesado en flujos de trabajo visuales.
- Despliegue en hardware consumer: con la build Q2_K (1,362 GB) o Q3_K_S (1,761 GB) se puede ejecutar en GPUs con VRAM limitada, permitiendo superresolucion local sin infraestructura dedicada.
- Restauracion de imagenes medicas o satelitales (con validacion previa): el modelo puede aumentar la resolucion de capturas de baja calidad, aunque requiere evaluacion especifica del dominio antes de uso clinico o cientifico.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad por build (DiT MSE, Cosine, PSNR, SSIM, LPIPS) medidas en las condiciones descritas en `BENCHMARKS.md`. Se reproduce la tabla de la familia Xylolabs:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | GGUF | 4,244 | si | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| Xylolabs Q6_K | GGUF | 3,296 | si | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| Xylolabs Q5_K_M | GGUF | 2,774 | si | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Xylolabs Q4_K_M | GGUF | 2,283 | si | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| Xylolabs IQ4_XS | GGUF | 2,155 | si | 0,023113 | 0,995979 | 32,93 | 0,96778 | 0,01054 |
| Xylolabs Q3_K_M | GGUF | 2,042 | si | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| Xylolabs Q3_K_S | GGUF | 1,761 | si | 0,075855 | 0,986832 | 28,90 | 0,92965 | 0,02370 |
| Xylolabs Q2_K | GGUF | 1,362 | si | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

La model card indica que las comparaciones completas frente a checkpoints de la comunidad (`kandinskylab`, `Abiray`, `realrebelai`, `vanch007`, `typealias`), las graficas y las condiciones de medicion estan en `BENCHMARKS.md` y `accuracy-by-size.csv`. No se han publicado resultados de benchmarks estandar de vision (por ejemplo, en datasets publicos de superresolucion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del build GGUF mas el overhead de activaciones y del pipeline. Los builds van de 1,362 GB (Q2_K) a 4,244 GB (Q8_0).
- El transformer upstream en BF16 ocupa 7,39 GiB en disco, por lo que la version sin cuantizar requiere del orden de 8 GB o mas de VRAM.
- GPU recomendadas: para Q8_0 y Q6_K se recomienda una GPU con al menos 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Para Q4_K_M e inferiores, GPUs consumer con 4-6 GB de VRAM pueden ser suficientes.
- Cabe en GPU consumer: si, especialmente las builds Q2_K, Q3_K_S, Q3_K_M, IQ4_XS y Q4_K_M.
- Opciones de despliegue: paquete oficial `kandinsky-image-sr` (>= 1.1.3) con `load_quantized_pipeline`, ComfyUI-GGUF, y el ecosistema GGUF general (llama.cpp no aplica por ser modelo de difusion; se usa el cargador especifico del pipeline).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye una comparativa directa con otros modelos de superresolucion fuera de la familia Xylolabs. La model card menciona comparaciones frente a checkpoints de la comunidad (`kandinskylab`, `Abiray`, `realrebelai`, `vanch007`, `typealias`), pero sin datos numericos en el texto proporcionado. Se indica "no disponible" para una comparativa con alternativas externas.

## Limitaciones y advertencias

- Es un modelo de imagen, no de texto: no soporta generacion de lenguaje, razonamiento, codigo ni tool calling.
- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar detalles plausibles pero inexistentes en la imagen original, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S) donde el PSNR cae a 25,57 dB y 28,90 dB respectivamente.
- Las cuantizaciones bajas degradan notablemente la fidelidad: Q2_K presenta un LPIPS de 0,04541 frente a 0,00072 de Q8_0, por lo que no se recomienda para produccion donde la calidad sea critica.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base `kandinskylab/Kandinsky-ImageSR-2.0` y de los pesos subyacentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre estos builds.
- Para video upscaling se debe usar Kandinsky 6.0 Video Super-Resolution, no este modelo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Modelo base GGUF oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Version INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Version W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Build Tensix-bfp8: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Build MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Build NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Demo en HF Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del paquete: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Video Super-Resolution (Kandinsky 6.0): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo VSR: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
