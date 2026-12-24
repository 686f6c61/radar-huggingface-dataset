# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen

Kandinsky-ImageSR-2.0-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits para GPU Blackwell de NVIDIA) del modelo Kandinsky-ImageSR-2.0, un modelo de superresolucion de imagenes basado en un transformer de difusion (DiT) desarrollado por KandinskyLab. La cuantizacion la firma Xylolabs, un proyecto de comunidad independiente no afiliado a Tenstorrent Inc. ni al autor original.

El modelo resuelve el problema de reescalado de imagen: mejora la resolucion nativa (x1) y realiza upscaling x2 y x4 sobre fotografias y otras imagenes de entrada, empleando un VAE de FLUX.1 incluido en el bundle. Consta de 2.238.631.576 parametros (unos 2.240 millones) y el repo ocupa 2,4 GB. El transformer almacena 26 pasos de tiempo (timesteps) precalculados para x1, x2 y x4, junto con el acondicionamiento de texto vacio y la modulacion visual, de modo que la inferencia no necesita el modelo de texto original.

Su relevancia actual es practica: reduce el peso de los pesos del transformer BF16 (7,39 GiB en disco) hasta aproximadamente 2,278 GB en NVFP4, manteniendo pocas perdidas de calidad medibles (PSNR de 32,41 dB en la variante W4A16), lo que permite ejecutar superresolucion de alta calidad en tarjetas con poca memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) con modulacion visual y 26 timesteps precalculados, VAE de FLUX.1 incluido |
| Parametros totales | 2.238.631.576 (aproximadamente 2,24 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en variantes W4A16 (pesos 4 bits, activaciones BF16) y W4A4; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors NVFP4); variantes alternativas en GGUF y MLX 8/6/4-bit |
| Tamano del repositorio | 2,4 GB |
| Tamano del build NVFP4 | 2,278 GB |
| Pipeline | image-to-image (super-resolution) |
| Libreria | diffusers (con loader propio `kandinsky_nvfp4_loader`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de difusion (DiT) para superresolucion de imagen, con un bundle de diffusers que incluye 26 pasos de tiempo precalculados y el VAE de FLUX.1. El transformer incorpora acondicionamiento de texto vacio precalculado y modulacion visual horneada en los pesos, por lo que no requiere cargar el codificador de texto durante la inferencia. El modelo soporta tres factores de escala: x1 (mejora a resolucion nativa), x2 y x4.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si se empleo RLHF, DPO o tecnicas de ajuste por preferencias. La cuantizacion NVFP4 se aplica en formato compressed-tensors: los pesos quedan empaquetados a 4 bits persistentemente en memoria de GPU, pero cada capa calcula en BF16 para la variante W4A16 (una variante W4A4 de activaciones tambien esta disponible). El repo incluye un cargador propio (`kandinsky_nvfp4_loader`) porque diffusers no lee este formato directamente. El autor indica que en una H200, ampliando una foto de 320 x 208 por dos y tres mas de tamano similar, el uso de memoria llego a 6,9 GB.

## Capacidades

- Superresolucion de imagenes con factores de escala x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de detalle y restauracion de imagenes de baja resolucion como tarea image-to-image.
- Integracion con diffusers mediante loader propio para NVFP4 y con ComfyUI mediante el nodo oficial `kandinsky-imagesr`.
- Distribucion en multiples formatos: NVFP4 (W4A16 y W4A4), GGUF, MLX 8/6/4-bit y Tenstorrent-Tensix.
- No dispone de soporte de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente generativo de imagen.
- Capacidades multilingues: no aplica ni estan documentadas.

## Casos de uso

- Restauracion de fotografia historica o de archivo: procesar imagenes escaneadas de baja resolucion con x2 o x4 para recuperar detalle antes de catalogarlas o almacenarlas en un archivo digital.
- Preparacion de miniaturas para catalogo de comercio electronico: ampliar imagenes de producto pequenas o recortadas a la resolucion necesaria para la ficha web sin volver a fotografiar.
- Reencuadre y zoom sobre capturas de video: aplicar x2 sobre fotogramas o capturas para obtener versiones de mayor resolucion de un unico fotograma sin degradacion apreciable (PSNR 32,41 dB en NVFP4-W4A16).
- Mejora de entradas para modelos generativos: ampliar imagenes bases antes de usarlas en pipelines de img2img o inpainting, reduciendo el coste de generar desde cero.
- Procesado por lotes en servidor con GPU: con un consumo de hasta 6,9 GB en H200 para varias imagenes de 320 x 208 con x2, se puede procesar un lote grande por tarjeta, y en Blackwell el formato NVFP4 reduce aun mas la huella.
- Integracion en flujos de trabajo de diseno grafico mediante ComfyUI: usar el nodo `kandinsky-imagesr` dentro de nodos de composicion para preparar recursos graficos a resolucion final.
- Escenario de privacidad: todas las imagenes se procesan en local con pesos empaquetados a 4 bits, sin depender de servicios en la nube de upscaling.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de reconstruccion de las variantes NVFP4 del autor:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | NVFP4 | 2,278 | si | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| NVFP4-W4A4 | NVFP4 | 2,278 | si | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de imagen) ni comparaciones contra modelos de superresolucion alternativos en la informacion disponible. Los detalles completos de medicion estan en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de hasta 6,9 GB en una H200 ampliando cuatro imagenes de aproximadamente 320 x 208 con factor x2; el consumo crece con la resolucion de salida y el factor de escala.
- GPU recomendadas: NVIDIA H200 (medido), y en general GPUs Blackwell de NVIDIA que soportan instrucciones NVFP4 de forma nativa (aunque la variante W4A16 realiza los calculos en BF16 y puede ejecutarse en otras GPUs NVIDIA compatibles con el loader; esto no esta explicitamente documentado).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (no se documentan pruebas en RTX 4090, 5090 u otras).
- Opciones de despliegue: script propio de diffusers con `kandinsky_nvfp4_loader`; ComfyUI mediante el nodo oficial `kandinsky-imagesr`; variantes GGUF para llama.cpp/entornos GGUF; MLX 8/6/4-bit para hardware Apple; Tenstorrent-Tensix para aceleradores Tenstorrent.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Escalas | PSNR | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Kandinsky-ImageSR-2.0-NVFP4 W4A16 | NVFP4 | 2,278 GB | x1, x2, x4 | 32,41 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-NVFP4 W4A4 | NVFP4 | 2,278 GB | x1, x2, x4 | 28,18 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0 (BF16) | safetensors | 7,39 GiB (transformer) | x1, x2, x4 | no disponible en esta ficha | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | GGUF | no disponible | x1, x2, x4 | no disponible en esta ficha | MIT | Hugging Face / repo de KandinskyLab |
| Kandinsky-ImageSR-2.0 INT8 / W4A8 ConvRot | safetensors cuantizado | no disponible | x1, x2, x4 | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de modelos de superresolucion externos (como ESRGAN, Real-ESRGAN o similares) en la informacion proporcionada para comparar de forma rigurosa.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede inventar detalle inexistente en las zonas de bajo contraste o texto pequeno; el LPIPS de 0,01202 (W4A16) indica calidad cercana al original, pero no garantiza fidelidad absoluta al contenido de la imagen.
- La variante W4A4 tiene una calidad significativamente menor (PSNR 28,18 dB, SSIM 0,91985) que la W4A16 y no es recomendable si se prioriza la fidelidad.
- Requiere un cargador propio: diffusers no lee nativamente el formato compressed-tensors NVFP4 de este repositorio; es necesario instalar `kandinsky-image-sr` desde el repositorio de GitHub y usar `kandinsky_nvfp4_loader`.
- Soporte real de NVFP4: aunque el codigo afirma ejecutar en BF16 (W4A16), las instrucciones NVFP4 dependen de hardware NVIDIA Blackwell; no se documenta compatibilidad con GPUs anteriores ni con AMD/ROCm.
- El modelo es de imagen y no soporta texto, por lo que no se le pueden aplicar expectativas de capacidades linguisticas ni multilingues.
- No se documentan sesgos conocidos (al no existir componente de texto) ni restricciones adicionales de licencia: licencia MIT, uso comercial permitido segun la licencia, aunque no se detallan condiciones especificas del modelo base mas alla de la licencia MIT declarada.
- Es un proyecto comunitario independiente: el autor declara explicitamente no estar afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a dicha empresa.

## Enlaces

- Modelo en Hugging Face (NVFP4): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base (Kandinsky-ImageSR-2.0): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Repositorio de carga y cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de Kandinsky Image SR: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Web de KandinskyLab: https://kandinskylab.ai/
- GGUF oficial del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Modelo hermano de superresolucion de video (Kandinsky 6.0 VSR): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de Kandinsky 6.0 VSR: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio de Kandinsky Video SR: https://github.com/kandinskylab/kandinsky-video-sr
