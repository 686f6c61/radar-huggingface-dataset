# Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-8bit es una cuantizacion en 8 bits del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado por KandinskyLab y redistribuido en formato MLX por Xylolabs. El modelo original es un transformer de difusion (DiT) orientado a tareas de image-to-image que permite mejorar imagenes a resolucion nativa (x1) y reescalarlas por factores de x2 y x4. Esta version concreta emplea cuantizacion affine de 8 bits con `group_size=64` sobre el transformer, conservando los 26 timesteps precalculados y un VAE FLUX.1 en formato NHWC.

La relevancia de esta build radica en que permite ejecutar el modelo en Apple Silicon mediante el framework MLX, reduciendo el peso del repositorio a 4,4 GB frente al bundle BF16 original (cuyo transformer ocupa 7,39 GiB en disco). Segun la tabla comparativa del autor, la version MLX-8bit mantiene una calidad practicamente identica al modelo original, con un PSNR de 45,35 dB, SSIM de 0,99780 y LPIPS de 0,00075, valores que en algunos casos superan ligeramente a la build BF16 de referencia.

El modelo esta pensado para tareas de restauracion y ampliacion de imagen, no para generacion de texto ni razonamiento. Su licencia MIT facilita el uso comercial, y su integracion con MLX lo hace especialmente atractivo para flujos de trabajo locales en macOS con chips de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, con VAE FLUX.1 en NHWC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 8 bits affine, `group_size=64` (build MLX); existen variantes del autor en 6 y 4 bits, y del modelo base en GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen, sin condicionamiento de texto activo) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con VAE FLUX.1 incluido |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un transformer de difusion disenado especificamente para superresolucion de imagenes. A diferencia de los modelos de difusion texto-a-imagen, utiliza un condicionamiento de texto cero precalculado junto con modulacion visual, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia. El pipeline incluye 26 timesteps precalculados que soportan los factores de escala x1, x2 y x4, y un VAE FLUX.1 en formato NHWC para la codificacion y decodificacion latente.

Esta build de Xylolabs aplica cuantizacion Full-Hessian Block-OBS de 8 bits sobre el transformer, con un tamano de grupo de 64. La cuantizacion Block-OBS (Optimal Brain Surgeon por bloques) utiliza informacion de la matriz Hessiana para minimizar la perdida de calidad al reducir la precision de los pesos, un enfoque mas sofisticado que la cuantizacion uniforme simple. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que se trata de un modelo de imagen y la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Superresolucion de imagenes con factor x1 (mejora a resolucion nativa), x2 y x4.
- Restauracion de detalle y reduccion de artefactos en imagenes de baja calidad.
- Control de "creatividad" mediante el parametro `creativity` (rango 0-8, valor por defecto 4) y el parametro `t` ajustable por escala.
- Procesamiento por tiles con solapamiento configurable (por ejemplo, 25% de overlap) para imagenes de gran tamano.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No incluye modo thinking, vision general ni audio; su unica funcion es image-to-image.

## Casos de uso

- Restauracion de fotografias antiguas o escaneos de baja resolucion: el modelo puede aplicarse con factor x2 o x4 para recuperar detalle en imagenes degradadas, ajustando el parametro `creativity` para equilibrar fidelidad y sintesis de detalle.
- Ampliacion de material grafico para impresion: con factor x4 y procesamiento por tiles, se pueden preparar imagenes para formatos de mayor tamano manteniendo coherencia visual, gracias al PSNR de 45,35 dB medido.
- Mejora de capturas de pantalla y assets de interfaz: el modo x1 a resolucion nativa permite limpiar artefactos de compresion en imagenes de UI sin alterar sus dimensiones.
- Preprocesado en pipelines de vision por computador: mejorar la resolucion de imagenes de entrada antes de tareas de deteccion o segmentacion, reduciendo el ruido y los artefactos que degradan los modelos downstream.
- Flujos de trabajo locales en macOS: al estar en formato MLX 8-bit con 4,4 GB, se puede ejecutar en un Mac con Apple Silicon sin depender de GPU NVIDIA ni de servicios en la nube, lo que facilita prototipado y uso offline.
- Integracion en ComfyUI: aunque esta build es MLX, el modelo base dispone de nodo oficial en el registro de ComfyUI, lo que permite incorporar la superresolucion en grafos de generacion de imagen mas amplios.
- Archivado y digitalizacion: ampliacion controlada de documentos e imagenes historicas con parametros de creatividad bajos para preservar la fidelidad al original.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre las distintas builds de Xylolabs. Los datos corresponden al modelo completo evaluado con las metricas indicadas:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

La build MLX-8bit presenta un rendimiento muy proximo a la build bfp8 de referencia, con una diferencia de PSNR de apenas 0,16 dB a favor de MLX-8bit y un LPIPS ligeramente inferior. No se han publicado en la informacion disponible resultados de benchmarks frente a modelos de superresolucion de otros autores (como Real-ESRGAN o SwinIR).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,4 GB, por lo que se recomienda al menos 6-8 GB de memoria unificada disponible en Apple Silicon para cargar el modelo y procesar tiles de 1024x1024.
- GPU recomendadas: chips Apple M1 Pro o superiores con al menos 16 GB de memoria unificada; para el modelo base BF16 se recomienda una GPU NVIDIA con 16 GB o mas (por ejemplo, RTX 4090 o A100) o una H100 para maximizar throughput.
- Cabe en GPU consumer: si, en Apple Silicon de gama media-alta; en el ecosistema NVIDIA, la build MLX no es compatible, pero el modelo base BF16 cabe en RTX 4090 y graficas con 16 GB o mas.
- Opciones de despliegue: MLX (esta build), PyTorch con el paquete `kandinsky-image-sr` (modelo base), ComfyUI mediante el nodo oficial, y variantes GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot del modelo base para otros runtimes.
- Latencia y throughput: la model card menciona mediciones en H100 80 GB con entrada de 1024x1024, 25% de solapamiento y un tile por llamada, pero el texto proporcionado se interrumpe antes de ofrecer las cifras concretas de tiempo. No disponible el dato numerico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no aplica | DiT de difusion para SR, cuantizado 8 bits MLX | MIT | Hugging Face (Xylolabs) |
| Kandinsky-ImageSR-2.0 (base) | no disponible | no aplica | DiT de difusion para SR en BF16 | MIT | Hugging Face (kandinskylab) |
| Kandinsky-ImageSR-2.0-MLX-4bit | no disponible | no aplica | Misma arquitectura, cuantizacion 4 bits | MIT | Hugging Face (Xylolabs) |
| Kandinsky-ImageSR-2.0-GGUF | no disponible | no aplica | Misma arquitectura, formato GGUF Q8_0 | MIT | Hugging Face (kandinskylab) |

No se dispone de datos de benchmarks comparativos frente a modelos de superresolucion de otros autores en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Al ser un modelo de difusion, puede sintetizar detalle inexistente en la imagen original, especialmente con valores altos de `creativity`; para aplicaciones forenses o de preservacion documental conviene usar valores bajos.
- La cuantizacion a 8 bits introduce una perdida minima pero medible respecto al BF16 (DiT MSE de 0,001108 frente a 0,001086 en la build bfp8), aceptable para la mayoria de usos pero a considerar en pipelines de altisima fidelidad.
- No es un modelo de texto ni multimodal general: no procesa prompts, no soporta tool calling ni razonamiento, por lo que no debe evaluarse con metricas de LLM.
- El rendimiento esta ligado al hardware: la build MLX solo funciona en Apple Silicon; en otros entornos debe usarse el modelo base o sus variantes GGUF/INT8.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes (VAE FLUX.1) por si tuvieran terminos adicionales no reflejados en la model card.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos potenciales del modelo base, lo que limita la evaluacion de riesgos en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Modelo base INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Modelo base W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Web de KandinskyLab: https://kandinskylab.ai/
- Superresolucion de video Kandinsky 6.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video SR: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de video SR: https://github.com/kandinskylab/kandinsky-video-sr
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
