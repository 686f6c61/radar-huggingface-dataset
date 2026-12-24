# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Moss-Image-ConvRot-INT8

## Resumen

Hybrid-Sensitivity-Weighted-Quantization (HSWQ) ConvRot INT8 es una cuantizacion de alta fidelidad del modelo de difusion texto-a-imagen MOSS-Image, publicada por el usuario ussoewwin. Parte del checkpoint ajustado OneObsession_MOSS BASE v2 (derivado de OpenMOSS-Team/MOSS-Image-Base, licencia Apache-2.0) y aplica una receta que combina rotacion ortogonal de Hadamard (ConvRot) sobre los canales de entrada con cuantizacion INT8 tensorwise por grupos de 256, mas una proteccion inversa de capas de alto impacto que devuelve a BF16/FP16 los 100 estratos mas sensibles para preservar la fidelidad de la trayectoria de generacion.

El resultado es un unico safetensors de ~7,84 GB (7,30 GiB) frente a los ~10,16 GB (9,47 GiB) del checkpoint BF16 original, orientado a inferencia en ComfyUI mediante el nodo estandar Load Diffusion Model, que lee de forma nativa los metadatos int8_tensorwise y convrot. Es relevante ahora porque permite ejecutar checkpoints MOSS-Image en GPUs con menos VRAM manteniendo comportamientos sensibles al ajuste estetico, especialmente en estilos anime, donde la cuantizacion naive degrada detalles finos.

La ficha documenta la cuantizacion y su receta, no la arquitectura interna del modelo base (no disponible en la informacion proporcionada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen; base MOSS-Image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise con grupos de 256, rotacion ConvRot (Hadamard ortogonal) en canales de entrada y hasta 100 capas retenidas en BF16/FP16 |
| Idiomas soportados | no disponible (prompts en texto natural; sin lista publicada) |
| Licencia | other (Civitai Custom para el ajuste: atribucion obligatoria, uso comercial permitido, derivados y licencias distintas prohibidos; base MOSS-Image bajo Apache-2.0) |
| Formato de pesos | safetensors (archivo unico `OneObsession_BASE_v2_hswq_1off_r100.safetensors`, ~7,84 GB) |

## Arquitectura y entrenamiento

La informacion disponible describe la receta de cuantizacion, no la arquitectura del modelo de difusion. HSWQ v1.1 aplica ConvRot INT8 completo (rotacion ortogonal de Hadamard en los canales de entrada, grupos de 256, int8_tensorwise) y despues ejecuta un analisis de impacto en la trayectoria (`moss/diag_impact.py` → `moss/gen_reverse_int8.py`) que selecciona las capas con mayor impacto y las devuelve a precisión BF16/FP16, hasta 100 capas en la variante `1off_r100`. Esta combinacion busca preservar la fidelidad de trayectoria en checkpoints afinados, donde la cuantizacion uniforme introduce deriva acumulada.

No hay informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni etapas de RLHF/DPO o tecnicas de muestreo. El checkpoint proviene del ajuste OneObsession_MOSS BASE v2, creado por maxfeifei8 y publicado en Civitai, sobre OpenMOSS-Team/MOSS-Image-Base. La cuantizacion se implementa en el repositorio Hybrid-Sensitivity-Weighted-Quantization, con scripts bajo AGPL-3.0 y un cargador adicional para ComfyUI.

## Capacidades

- Generacion de imagen a partir de texto (pipeline text-to-image) con especial enfasis en estilos anime.
- Compatibilidad nativa con ComfyUI a traves del nodo Load Diffusion Model (UNetLoader), que lee metadatos ConvRot INT8 sin dequantizacion manual.
- Ejecucion con `comfy_kitchen` para operaciones ConvRot INT8 y cargador opcional ComfyUI-HSWQ-Loader-and-Tools.
- Carga separada de codificador de texto (Qwen3.5-9B, tipo moss_image) y VAE (`flux2-vae.safetensors`), ya que MOSS-Image no embebe VAE.
- Inferencia reducida en memoria: ~7,84 GB de pesos frente a ~10,16 GB en BF16.
- No constan capacidades de tool calling, razonamiento por pasos, vision, audio ni otras modalidades.

## Casos de uso

- Generacion de ilustraciones anime en ComfyUI: uso directo del checkpoint en flujos existentes sin cambiar el nodo de carga, aprovechando la recepcion nativa de metadatos ConvRot INT8.
- Despliegue en GPUs con poca VRAM: la reduccion de ~10,16 GB a ~7,84 GB permite mantener el modelo en memorias de 12-16 GB junto con VAE y codificador, sujeto a la VRAM total necesaria (no disponible).
- Prototipado rapido en entornos de investigacion: validar ajustes esteticos sobre MOSS-Image con un coste de memoria menor que el checkpoint BF16.
- Produccion de contenido visual con requisitos estrictos de terminos Civitai: el uso comercial esta permitido, pero no la creacion de derivados ni la redistribucion bajo otra licencia.
- Comparacion de calidad entre cuantizaciones: usar este checkpoint como referencia ConvRot INT8 con `1off_r100` frente a cuantizaciones uniformes, consultando las tablas publicadas en el repositorio.
- Pipelines automatizados de generacion en lote: el formato safetensors y la separacion de codificador/VAE simplifican la orquestacion con scripts propios o con el cargador de ComfyUI-HSWQ-Loader-and-Tools.

## Benchmarks y rendimiento

En la informacion proporcionada se enlazan tablas de resultados en `benchmark result/benchmark_moss_int8.md`, pero no se incluyen las cifras. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo de pesos ocupa ~7,84 GB, a los que deben sumarse el codificador de texto Qwen3.5-9B, el VAE y las activaciones.
- GPU recomendadas: no disponible; por el tamano del checkpoint, se plantea uso en GPUs con 12-16 GB o superiores, pero sin datos oficiales.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: ComfyUI con `comfy_kitchen` y, opcionalmente, ComfyUI-HSWQ-Loader-and-Tools. No consta soporte de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos de lenguaje, no aplicables a este caso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo / cuantizacion | Tamano de pesos | Licencia | Estado |
|---|---|---|---|---|
| OneObsession_MOSS BASE v2 HSWQ ConvRot INT8 (este) | INT8 otorgado con ConvRot y 100 capas en BF16/FP16 | ~7,84 GB | Civitai Custom + Apache-2.0 base | Publicado |
| OneObsession_MOSS BASE v2 (BF16 original) | BF16 | ~10,16 GB | Civitai Custom | Referencia |
| MOSS-Image-Base (OpenMOSS-Team) | Modelo base | no disponible | Apache-2.0 | Publicado |

No hay otros modelos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- La licencia del ajuste Civitai Custom exige atribucion y prohíbe derivados y re-licenciamiento; verificar el cumplimiento antes de uso comercial o redistribucion.
- La licencia de los scripts de cuantizacion es AGPL-3.0, lo que plantea obligaciones de copyleft en la herramienta de cuantizacion (no necesariamente en los pesos resultantes, pero requiere revisar el alcance).
- No hay informacion sobre sesgos, riesgos de alucinacion ni calidad de prompts en idiomas distintos del ingles o del chino (no disponible).
- Al ser una cuantizacion, puede introducir perdida de fidelidad en estilos anime, aunque la tecnica HSWQ busca mitigarla con la proteccion inversa de capas.
- Requiere cargar por separado el codificador de texto (Qwen3.5-9B) y el VAE (`flux2-vae.safetensors`); MOSS-Image no los incluye embebidos.
- No constan garantias de reproducibilidad de resultados con distintos ajustes de sampler o con versiones de ComfyUI no alineadas con `comfy_kitchen`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa publica).

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-Moss-Image-ConvRot-INT8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio tecnico HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia de cuantizacion MOSS-Image: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/How%20to%20quantize%20MOSS-Image.md
- Guia tecnica: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/MOSS_ConvRot_INT8_HSWQ_Technical_Guide.md
- Resultados de benchmark: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/benchmark%20result/benchmark_moss_int8.md
- Codificador de texto complementario: https://huggingface.co/ussoewwin/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Cargador y herramientas para ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Ajuste original OneObsession_MOSS: https://civitai.red/models/3039453?modelVersionId=3515058
