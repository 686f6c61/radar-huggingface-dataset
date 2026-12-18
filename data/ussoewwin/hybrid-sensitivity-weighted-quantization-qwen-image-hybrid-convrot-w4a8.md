# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Qwen-Image-Hybrid-ConvRot-W4A8

## Resumen

Este repositorio contiene una cuantizacion híbrida de Qwen-Image-Edit, un modelo de difusion para edicion de imagenes a partir de una imagen de entrada y una instruccion textual. El autor, ussoewwin, aplica una metodologia propia denominada Hybrid Sensitivity-Weighted Quantization (HSWQ) sobre una version abliterated del modelo base Qwen/Qwen-Image-Edit (version v1.6-bf16, receta `1off`, `r600`), combinando tres niveles de precision en un unico archivo safetensors de unos 14,18 GB.

El problema que resuelve es el de reducir el peso de un modelo de aproximadamente 40,86 GB en BF16 a menos de la mitad sin degradar de forma apreciable la trayectoria latente de la difusion. Para ello, el autor clasifica las capas segun su impacto en la trayectoria de generacion y mueve primero las de menor impacto a 4 bits (W4A8), mantiene las sensibles en INT8 con rotacion y deja intactos los tensores de frontera criticos para la forma. Es relevante ahora porque permite ejecutar edicion de imagenes de alta fidelidad en GPUs de consumo dentro de ComfyUI, sin necesidad de descomprimir manualmente los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion basado en transformer (Qwen-Image-Edit), con cuantizacion hibrida W4A8 / INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimetrico (`asym_w4a8_int8`, group_size=16, convrot_groupsize=256, codebook Lloyd-Max de 16 entradas, activaciones INT8) e INT8 tensorwise con `convrot` (convrot_groupsize=256) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos de Civitai del modelo base; Apache-2.0 en el modelo base Qwen) |
| Formato de pesos | safetensors (un unico archivo de ~14,18 GB / 13,21 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen-Image-Edit, un modelo de difusion para edicion de imagenes condicionada por texto. No se ha entrenado desde cero: parte de una version abliterated del modelo base (Qwn-Image-Edit-abliterated v1.6-bf16) y aplica un proceso de cuantizacion post-entrenamiento en dos fases. Primero se genera un paquete completo en ConvRot INT8 y despues, mediante un ranking de impacto por trayectoria (`Qwen_Image/diag_impact.py` y `Qwen_Image/gen_reverse_w4a8.py`), se convierten a 4 bits las capas de menor impacto y se conservan en 8 bits las criticas.

El archivo resultante mezcla tres niveles de precision: capas W4A8 (`asym_w4a8_int8`) para las capas de menor impacto seleccionadas con `r600`; capas ConvRot INT8 (`int8_tensorwise` + `convrot`) para el resto de capas elegibles del transformer; y tensores de frontera en su precision original (BF16/FP32), concretamente `img_in`, `txt_in`, `time_text_embed.timestep_embedder.linear_1`, `time_text_embed.timestep_embedder.linear_2`, `norm_out.linear`, `proj_out` y todos los tensores 1D. La innovacion tecnica principal es el criterio de seleccion por impacto en la trayectoria latente, que evita la bifurcacion de semillas observada en la cuantizacion W4A8 nativa de todas las capas.

## Capacidades

- Edicion de imagenes a partir de una imagen y una instruccion textual (pipeline image-to-image).
- Generacion de variaciones y modificaciones locales o globales sobre la imagen de entrada.
- Integracion nativa en ComfyUI mediante los nodos `Load Diffusion Model` o `UNetLoader`, que leen los metadatos `asym_w4a8_int8` e `int8_tensorwise` sin descomprimir manualmente.
- Compatibilidad con el text encoder Qwen2.5-VL-7B y el VAE de Qwen-Image, cargados por separado.
- Version abliterated del modelo base, orientada a reducir rechazos en la generacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Edicion de imagenes en local con ComfyUI: el modelo cabe en GPUs de consumo gracias a sus ~14,18 GB en safetensors, y ComfyUI lo carga directamente con `Load Diffusion Model` sin pasos de descomprimir.
- Retoque fotografico asistido por texto: el modelo permite modificar una imagen existente con instrucciones en lenguaje natural, manteniendo la estructura de la imagen original.
- Prototipado de pipelines de edicion en investigacion: la cuantizacion hibrida reduce el coste de VRAM y permite iterar con el modelo en una sola GPU sin perder fidelidad apreciable respecto al BF16.
- Generacion de variaciones de producto o diseno: a partir de una imagen base se pueden producir multiples ediciones controladas por prompt, utiles en flujos de diseno grafico.
- Flujos creativos en Civitai y comunidades de modelos abliterated: el modelo deriva de una version abliterated con permisos de uso comercial en Civitai, lo que facilita su uso en proyectos creativos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts y benchmarks de trayectoria latente que sirven como referencia para comparar metodos de cuantizacion en modelos de difusion.
- Despliegue en entornos con VRAM limitada: al reducir el peso de ~40,86 GB a ~14,18 GB, el modelo es viable en GPUs de 16-24 GB con el text encoder y el VAE cargados por separado.

## Benchmarks y rendimiento

El autor publica una comparacion determinista de trayectoria latente con 25 semillas sobre Qwn-Image-Edit-abliterated (`1off`, `r600`):

| Modelo | Cosine final medio (↑) | Min / Max cosine | MSE final medio (↓) | Semillas bifurcadas (↓) | Veredicto de trayectoria |
|---|---|---|---|---|---|
| Original FP16 / BF16 | 1,00000 | — | 0,0000 | 0/25 (0 %) | Baseline |
| ConvRot W4A8 nativo (todas las capas) | 0,90523 | 0,73123 / 0,97081 | 0,1904 | 3/25 (12 %) | 0/25 misma imagen, 22/25 derivadas, 3/25 bifurcadas |
| HSWQ Reverse Hybrid W4A8 (`1off`, `r600`) | 0,98122 (+0,07599) | 0,92915 / 0,99841 | 0,0397 (−79 % error) | 0/25 (0 %) | 17/25 misma imagen, 8/25 derivadas (25/25 victorias) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de difusion para imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa ~14,18 GB (13,21 GiB); con el text encoder Qwen2.5-VL-7B y el VAE cargados por separado, se recomienda al menos 16-24 GB de VRAM en funcion de la resolucion y el batch.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion del text encoder (por ejemplo FP8) y resoluciones moderadas.
- Opciones de despliegue: ComfyUI (nodos `Load Diffusion Model` / `UNetLoader`, `CLIPLoader` con tipo `qwen_image`, `VAELoader`); el repositorio incluye un loader propio, ComfyUI-HSWQ-Loader-and-Tools. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ Hybrid ConvRot W4A8 (este) | ~14,18 GB en safetensors | no disponible | Cosine final medio 0,98122 frente a BF16 en 25 semillas | other (terminos de Civitai; Apache-2.0 en el base) | Hugging Face |
| Qwen-Image-Edit original BF16 | ~40,86 GB (38,05 GiB) | no disponible | Baseline (cosine 1,00000) | Apache-2.0 | Hugging Face |
| ConvRot W4A8 nativo (todas las capas) | no disponible | no disponible | Cosine final medio 0,90523; 3/25 semillas bifurcadas | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other" y hereda los terminos de Civitai del modelo base abliterated; es necesario revisar las condiciones de uso comercial del modelo original antes de desplegarlo en produccion.
- El modelo es una version abliterated, lo que puede aumentar la probabilidad de generar contenido no filtrado o inapropiado.
- ComfyUI no aplica deltas de LoRA en float sobre pesos empaquetados en 4 bits (`asym_w4a8_int8`); los LoRA deben aplicarse en FP16/BF16 antes de cuantizar.
- La cuantizacion W4A8 reduce la fidelidad respecto al BF16: el benchmark reporta 8/25 semillas derivadas frente a 17/25 identicas, aunque sin bifurcaciones.
- No se documentan idiomas soportados ni longitud de contexto del text encoder en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- Riesgo de alucinacion visual y sesgos: no se documentan analisis especificos en la informacion disponible; al tratarse de un modelo de difusion, los sesgos del dataset de entrenamiento del modelo base pueden persistir.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Qwen-Image-Hybrid-ConvRot-W4A8
- Repositorio tecnico: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20Qwen%20Image%20Edit%20-%20Hybrid%20ConvRot%20W4A8.md
- Guia tecnica: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/QwenImageEdit_Hybrid_ConvRot_W4A8_Technical_Guide.md
- Resultados de benchmark: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_qwen_image_w4a8.md
- Text encoder complementario: https://huggingface.co/ussoewwin/Qwen2.5-VL-7B-Instruct-abliterated
- ComfyUI Loader & Tools: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Modelo base abliterated en Civitai: https://civitai.red/models/2246542?modelVersionId=2553500
