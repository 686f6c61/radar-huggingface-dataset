# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la distribucion cuantizada en formato GGUF del modelo de superresolucion de imagen Kandinsky ImageSR 2.0, desarrollado por KandinskyLab y empaquetado por Xylolabs. Resuelve la mejora de resolucion nativa (x1), el reescalado x2 y x4 de imagenes mediante un pipeline de image-to-image con el paquete oficial `kandinsky-image-sr` (>= 1.1.3) o `ComfyUI-GGUF`. El repo incluye builds GPTQ/GGUF desde Q8_0 hasta Q2_K con los 26 timesteps precalculados para los factores x1, x2 y x4.

El modelo base tiene 3.958.950.976 parametros (aproximadamente 4.000 millones), se distribuye bajo licencia MIT y ocupa 20,1 GB el repositorio completo con todas las variantes. Es relevante ahora porque permite ejecutar superresolucion de alta fidelidad en hardware de consumo con cuantizaciones de 1,4 a 4,2 GB segun el nivel de calidad seleccionado, manteniendo PSNR de hasta 45,41 dB en Q8_0.

La cuantizacion Q4_K_M (2,283 GB) se presenta como el punto de equilibrio recomendado en el quickstart oficial, con PSNR de 33,41 dB y SSIM de 0,97082.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion (bundle Diffusers, pipeline image-to-image); detalles internos no disponibles |
| Parametros totales | 3.958.950.976 (aproximadamente 4,0 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | No disponible (modelo de imagen, sin idiomas textuales) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors y diffusers en el repo) |

## Arquitectura y entrenamiento

El modelo es un bundle de Diffusers para mejora de imagen a resolucion nativa (x1) y superresolucion x2 y x4. La model card no detalla la arquitectura interna (tipo de backbone, atencion o mecanismo de difusion) ni los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO). No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Las cuantizaciones GGUF se han generado mediante GPTQ/OBS, e incluyen los 26 timesteps precalculados (baked) para los factores x1, x2 y x4. El modelo es compatible con el paquete oficial `kandinsky-image-sr` (>= 1.1.3) y con `ComfyUI-GGUF`, lo que permite integrarlo en flujos de trabajo de difusion.

## Capacidades

- Superresolucion de imagen x2 y x4.
- Mejora de imagen a resolucion nativa (x1).
- Pipeline image-to-image compatible con Diffusers.
- Control del parametro `creativity` en la generacion (valor 4 en el ejemplo del quickstart).
- Soporte de cuantizacion GGUF para despliegue con recursos limitados.
- Integracion con ComfyUI-GGUF.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Restauracion de fotografias antiguas: el modelo puede ampliar imagenes de baja resolucion a x2 o x4, mejorando nitidez y detalle en fotografias escaneadas o antiguas.
- Preparacion de assets para impresion: ampliar imagenes para impresion a mayor tamano manteniendo calidad mediante los factores x2/x4 del modelo.
- Mejora de imagenes generadas por IA: aplicar superresolucion a imagenes de baja resolucion procedentes de modelos generativos para obtener resultados de mayor calidad.
- Upscaling en produccion de contenido: procesar catalogo de imagenes para e-commerce o galerias usando Q4_K_M (2,283 GB) en GPUs de consumo.
- Integracion en pipelines de ComfyUI: incorporar el modelo como nodo de superresolucion en flujos de trabajo de generacion de imagen.
- Mejora de frames en video: aplicar el modelo por lotes a fotogramas de baja resolucion para aumentar su tamano en flujos de restauracion de video.
- Desarrollo con recursos limitados: ejecutar la version Q2_K (1,362 GB) en equipos con poca VRAM para experimentacion o prototipado.

## Benchmarks y rendimiento

La model card publica metricas de calidad por nivel de cuantizacion (comparadas dentro de la propia familia Xylolabs). Condiciones de medicion en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

| Build | Formato | Tamano (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Q8_0 | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| MLX-8bit | MLX | 4,244 | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Q6_K | GGUF | 3,296 | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| MLX-6bit | MLX | 3,261 | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Q5_K_M | GGUF | 2,774 | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| Q4_K_M | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| NVFP4-W4A16 | NVFP4 | 2,278 | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| MLX-4bit | MLX | 2,278 | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |
| NVFP4-W4A4 | NVFP4 | 2,278 | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |
| IQ4_XS | GGUF | 2,155 | 0,023113 | 0,995979 | 32,93 | 0,96778 | 0,01054 |
| Q3_K_M | GGUF | 2,042 | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| Q3_K_S | GGUF | 1,761 | 0,075855 | 0,986832 | 28,90 | 0,92965 | 0,02370 |
| Q2_K | GGUF | 1,362 | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

No se han publicado resultados de benchmarks generalistas (tipo MMLU, HumanEval o GSM8K), dado que es un modelo de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K) hasta 4,2 GB (Q8_0) para los pesos; se requiere memoria adicional para activaciones y el resto del pipeline.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (el quickstart usa `torch` con CUDA 12.8 y `dtype=torch.bfloat16`). No se especifican modelos concretos.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores (2,283 GB o menos).
- Opciones de despliegue: paquete oficial `kandinsky-image-sr` (>= 1.1.3) con extra `[gguf]`; ComfyUI-GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-GGUF (este) | 3.958.950.976 | No aplica (imagen) | MIT | Hugging Face, GGUF, ComfyUI | Cuantizaciones GGUF de 8 bits a 2 bits |
| Kandinsky-ImageSR-2.0 base (kandinskylab) | No disponible | No aplica | MIT (segun repo) | Hugging Face, Diffusers | Modelo original sin cuantizar |
| Otros modelos de superresolucion | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos para este modelo de imagen.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad: PSNR cae hasta 25,57 dB en Q2_K frente a 45,41 dB en Q8_0.
- No hay informacion sobre limitaciones de contexto o idioma porque es un modelo de imagen sin capacidades textuales.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Para produccion se recomienda Q4_K_M o superior; Q2_K y Q3_K_S presentan perdidas de calidad significativas (LPIPS 0,04541 en Q2_K).
- No se dispone de informacion sobre latencia, throughput ni requisitos exactos de memoria adicional para activaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-gguf/
- Repositorio GitHub kandinsky-image-sr: https://github.com/kandinskylab/kandinsky-image-sr
- Demo Hugging Face: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Web KandinskyLab: https://kandinskylab.ai/
- Variante Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante NVFP4-W4A16: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF/blob/main/accuracy-by-size.csv
