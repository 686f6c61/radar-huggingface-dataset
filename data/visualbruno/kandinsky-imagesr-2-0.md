# visualbruno/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky-ImageSR-2.0 es un modelo de superresolucion de imagen basado en difusion de un solo paso (one-step diffusion), desarrollado por Kandinsky Lab y redistribuido por el usuario visualbruno en formato de fichero unico para su uso en ComfyUI. El modelo realiza reescalado x2 y x4 sobre imagenes de entrada mediante un pipeline image-to-image, empleando un transformer de difusion y el VAE estandar de FLUX.1.

Esta publicacion concreta no incluye el modelo completo, sino unicamente los pesos del transformer empaquetados en dos variantes: una en bfloat16 (10,3 GB) y otra cuantizada en FP8 (4,0 GB), esta ultima con escalas por tensor y modulacion temporal precalculada para los 19 timesteps del pipeline de referencia. El VAE debe obtenerse por separado (FLUX.1 VAE, licencia Apache-2.0).

Su relevancia radica en que reduce los requisitos de VRAM para inferencia de superresolucion de alta calidad: la variante FP8 puede ejecutarse en GPUs consumer con 6 GB de VRAM (4-5 GB con `--disable-pinned-memory`), manteniendo una fidelidad de 52 dB PSNR en x2 y 44 dB en x4 respecto al pipeline original en bfloat16. La licencia MIT facilita su integracion en flujos de trabajo de produccion y en nodos personalizados de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (one-step diffusion) para superresolucion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`, escalas por tensor) y bfloat16 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT (VAE FLUX.1: Apache-2.0) |
| Formato de pesos | safetensors (fichero unico para ComfyUI) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion de un solo paso orientada a superresolucion de imagen, con un transformer como denoiser y el VAE estandar de FLUX.1 para la codificacion y decodificacion latente. El pipeline de referencia opera con 19 timesteps horneados en la modulacion temporal, lo que permite precalcular las salidas de las capas de time modulation y simplificar la inferencia.

Los ficheros distribuidos en este repositorio se derivan del bundle original de kandinskylab/Kandinsky-ImageSR-2.0: la variante bf16 es una fusion sin perdida de los shards originales, mientras que la variante FP8 sustituye las capas de modulacion temporal por sus salidas precalculadas y almacena cada capa lineal en FP8 con una escala FP32 por tensor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Superresolucion de imagen x2 y x4 mediante pipeline image-to-image.
- Difusion de un solo paso, lo que reduce el coste computacional frente a modelos de difusion multi-paso.
- Control de "creatividad" mediante un parametro de nivel 0-8 (4 por defecto) en el nodo de ComfyUI.
- Ejecucion en GPUs CUDA consumer gracias a la cuantizacion FP8 con dequantizacion a bfloat16 por matmul.
- Integracion nativa con ComfyUI mediante los nodos personalizados ComfyUI-Kandinsky-Image-SR-2-0.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo exclusivamente de imagen).

## Casos de uso

- Restauracion y ampliacion de fotografias antiguas o de baja resolucion: el modelo permite reescalar x2 o x4 imagenes de entrada, mejorando detalle sin requerir un pipeline de difusion multi-paso, lo que resulta adecuado para archivos fotograficos y digitalizacion.
- Preparacion de assets para impresion o visualizacion en alta resolucion: a partir de una imagen 1024x1024 se obtiene una salida 2048x2048 (x2) o 4096x4096 (x4) con un coste de ~26 s en una RTX 3080 Laptop, viable para flujos de produccion de diseno grafico.
- Integracion en pipelines de ComfyUI para artistas digitales: los nodos personalizados permiten encadenar el upscaler con otros modelos de generacion o edicion, ajustando el nivel de creatividad (0-8) segun se priorice fidelidad o detalle generado.
- Mejora de miniaturas y previews en plataformas de contenido: el modelo puede ampliar imagenes de baja resolucion a resoluciones de visualizacion estandar manteniendo coherencia estructural, con fidelidad de 52 dB PSNR en x2 respecto al pipeline original.
- Procesado por lotes en entornos con VRAM limitada: la variante FP8 funciona con 6 GB de VRAM (4-5 GB con `--disable-pinned-memory`), lo que permite desplegar el upscaler en estaciones de trabajo modestas o en GPUs de portatil.
- Restauracion de capturas y frames de video: al ser un modelo de un solo paso, puede aplicarse frame a frame en tareas de postproduccion donde el coste por imagen debe ser bajo y predecible.
- Evaluacion e investigacion en superresolucion: la disponibilidad de pesos en bf16 y FP8 con licencia MIT facilita reproducir resultados y comparar fidelidad entre cuantizaciones (52 dB PSNR en x2, 44 dB en x4 para FP8 frente a bf16).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PSNR x2 (FP8 vs. pipeline bf16 original) | 52 dB |
| PSNR x4 (FP8 vs. pipeline bf16 original) | 44 dB |
| Pixeles con diferencia <= 6/255 en x2 | 99,9 % |
| Tiempo de upscale 1024x1024 -> 2048x2048 (RTX 3080 Laptop, FP8) | ~26 s |
| VRAM minima observada (FP8, con offload) | 6 GB (4-5 GB con `--disable-pinned-memory`) |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de imagen) en la informacion disponible. Las metricas anteriores son comparativas internas frente al pipeline bf16 de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6 GB con la variante FP8 y offload de pesos a RAM del sistema; ~4-5 GB si ComfyUI se inicia con `--disable-pinned-memory`. La variante bf16 (10,3 GB de pesos) requiere mas VRAM o offload adicional.
- GPU recomendadas: cualquier GPU CUDA; los pesos FP8 se dequantizan a bfloat16 por matmul, por lo que no se requiere hardware con soporte nativo FP8.
- Cabe en GPU consumer: si, con la variante FP8 en GPUs de 6 GB o superiores (probado en RTX 3080 Laptop).
- Opciones de despliegue: ComfyUI con los nodos personalizados ComfyUI-Kandinsky-Image-SR-2-0 (carga desde `models/diffusion_models` y VAE FLUX.1 en `models/vae`). No se mencionan otros backends como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: ~26 s por upscale 1024x1024 -> 2048x2048 en RTX 3080 Laptop con FP8. No se dispone de datos de throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Tipo | Escalado | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0 (esta publicacion, FP8) | Difusion one-step | x2 / x4 | MIT | safetensors FP8 | 4,0 GB, ~6 GB VRAM, integracion ComfyUI |
| Kandinsky-ImageSR-2.0 (original, bf16) | Difusion one-step | x2 / x4 | MIT | safetensors bf16 | 10,3 GB, pipeline Diffusers de referencia |
| FLUX.1 VAE | VAE | no aplica | Apache-2.0 | safetensors | Componente auxiliar, no es un upscaler comparable |

No se dispone de informacion sobre otros modelos de superresolucion comparables en la documentacion proporcionada; los datos de parametros y contexto no aplican a esta categoria.

## Limitaciones y advertencias

- El repositorio solo contiene el transformer; es imprescindible descargar el VAE de FLUX.1 (`ae.safetensors` o `flux1_vae_bf16.safetensors`) por separado para que el pipeline funcione.
- La variante FP8 introduce perdida de precision respecto a bf16: aunque la fidelidad es alta (52 dB PSNR en x2, 44 dB en x4), el 0,1 % de pixeles en x2 difiere en mas de 6/255, lo que puede ser relevante en aplicaciones medicas o forenses.
- El parametro de creatividad (0-8) puede generar detalle no presente en la imagen original; en contextos donde la fidelidad factica sea critica conviene usar valores bajos.
- No se dispone de informacion sobre sesgos, alucinaciones visuales especificas ni limitaciones de idioma (el modelo no procesa texto).
- La licencia MIT permite uso comercial, pero el VAE FLUX.1 esta bajo Apache-2.0 y debe cumplirse tambien esa licencia.
- El modelo esta empaquetado especificamente para ComfyUI; su uso fuera de ese entorno requeriria adaptar la carga de pesos FP8 y la modulacion temporal precalculada.
- El repositorio tiene 0 descargas en el momento de la consulta y fue creado el 2026-11-26; se trata de una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/visualbruno/Kandinsky-ImageSR-2.0
- Modelo base original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- VAE FLUX.1 (black-forest-labs/FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
