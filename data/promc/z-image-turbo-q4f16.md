# promc/z-image-turbo-q4f16

## Resumen
`promc/z-image-turbo-q4f16` es una cuantizacion en Q4F16 del transformer de `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen. La publica el usuario promc con licencia Apache 2.0 y un unico fichero de pesos safetensors de 3,52 GB que contiene solo el transformer; el codificador de texto y el VAE se distribuyen por separado.

El checkpoint esta disenado especificamente para inferencia en WebGPU nativa (WGSL), con un empaquetado de pesos personalizado que no es compatible directamente con Diffusers, ComfyUI, GGUF ni ONNX. Su interes radica en que permite ejecutar generacion de imagenes enteramente en el navegador (Chrome con matrices de subgrupo experimentales) sobre GPU de consumo, como demuestra la prueba del autor en una DGX Spark (NVIDIA GB10) con 2,708 s de generacion en caliente a 512 x 512.

Al ser una cuantizacion de un modelo base con licencia Apache 2.0 y un formato muy especifico, resulta relevante para desarrolladores que quieran prototipar text-to-image en cliente sin backend, pero no para pipelines estandar de produccion con Difussers o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de difusion (base Z-Image-Turbo), pesos cuantizados |
| Parametros totales | no disponible (tamano del transformer: 3,52 GB en Q4F16) |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | Q4F16 asimetrico: atencion y feed-forward en 4 bits, group size 32, low nibble first, escalas FP16 y zero points empaquetados en 4 bits; tensores pequenos en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout empaquetado personalizado (`z-image-turbo-q4f16-g32.safetensors`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del transformer de Z-Image-Turbo. Los pesos de atencion y feed-forward se almacenan en 4 bits asimetricos con grupo de 32, orden "low nibble first", escalas en FP16 y zero points empaquetados en 4 bits. Las matrices se alimentan en FP16 con acumulacion FP32 en la ruta WebGPU probada; el resto de tensores pequenos conservan su precision original del modelo base.

El checkpoint incorpora ademas la modulacion de timesteps precomputada y fija el schedule a una Euler de ocho pasos con shift 3. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones tecnicas mas alla de la especializacion del schedule y el layout cuantizado para WebGPU.

## Capacidades
- Generacion de imagenes texto-a-imagen (pipeline `text-to-image`).
- Inferencia en navegador mediante WebGPU nativa (WGSL), con el runtime `gpu-inference` de Blackboard Studio (no publico).
- Ejecucion en ocho pasos fijos de Euler con shift 3; no admite otras schedulers.
- Resoluciones restringidas a multiplos de 16 en ancho y alto; probado a 512 x 512 y 640 x 432.
- No se documentan capacidades de vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue ni idiomas.

## Casos de uso
- Generacion de imagenes en el navegador sin backend: el checkpoint esta disenado para WebGPU nativa y permite generar una imagen 512 x 512 en aproximadamente 2,7 s en caliente en una DGX Spark con GB10.
- Prototipado de UIs creativas: util para demos Web de generacion de imagenes con recursos locales, ya que evita enviar prompts a un servidor.
- Aplicaciones offline en escritorio: al ser un modelo de 3,52 GB que cabe en memoria de una GPU de consumo, puede integrarse en apps de escritorio con motor WebGPU.
- Generacion de miniaturas o assets 512 x 512 en pipelines de contenido: el coste de 8 pasos y el tamano reducido lo hacen adecuado para assets pequeños.
- Investigacion en cuantizacion de transformers de difusion: el layout Q4F16 con group size 32 y low nibble first sirve como referencia para estudios de compresion y precision.
- Validacion de runtimes WebGPU personalizados: el manifest y los benchmarks publicados permiten reproducir la evaluacion de un runtime propio frente a tiempos de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta tiempos de inferencia en WebGPU a 512 x 512 con ocho pasos:

| Metrica | Tiempo |
|---|---:|
| Generacion en caliente (mediana) | 2,708 s |
| Primera generacion en frio, incluyendo setup (mediana) | 8,381 s |

No hay datos comparativos con otros modelos ni metricas de calidad (FID, CLIP score, etc.).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el fichero del transformer ocupa 3,52 GB y el VAE 167,67 MB, ademas del codificador de texto `promc/qwen3-4b-q4` que debe sumarse.
- GPU recomendadas: el autor solo lo ha probado en DGX Spark (NVIDIA GB10) con Linux y Chrome 159 con matrices de subgrupo experimentales; el resto de GPU y navegadores no se han probado.
- GPU de consumo: cabe en GPU de sobremesa con al menos 8-12 GB de VRAM, aunque no esta confirmado por el autor.
- Opciones de despliegue: no soporta Diffusers, ComfyUI, GGUF ni ONNX; requiere un runtime WebGPU compatible con el layout empaquetado (el runtime `gpu-inference` de Blackboard Studio no es publico).
- Latencia y throughput: 2,708 s en caliente y 8,381 s en frio a 512 x 512 con ocho pasos en la DGX Spark.

## Comparativa con modelos similares
No se ha proporcionado informacion suficiente sobre modelos comparables para elaborar una tabla cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| promc/z-image-turbo-q4f16 | no disponible (3,52 GB en Q4F16) | no aplica | Apache 2.0 | Hugging Face, formato personalizado |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no aplica | no especificado en la informacion | Hugging Face |
| Comfy-Org/Z-Image-Turbo (BF16 repack) | no disponible | no aplica | no especificado en la informacion | Hugging Face |

## Limitaciones y advertencias
- Formato propietario de pesos: no es un drop-in para Diffusers, ComfyUI, GGUF ni ONNX; requiere el runtime WebGPU especifico del autor.
- Schedule fijo: solo soporta Euler con shift 3 y ocho pasos; otras configuraciones no estan soportadas.
- Resoluciones restringidas a multiplos de 16 y limitadas por los recursos del modelo y la GPU.
- Compatibilidad de navegador limitada: probado solo con Chrome 159 y matrices de subgrupo experimentales en Linux.
- No se han probado otras GPU ni navegadores, por lo que el rendimiento fuera del entorno del autor es incierto.
- Este checkpoint solo incluye el transformer: hay que obtener por separado el codificador de texto y el VAE con las revisiones indicadas en `manifest.json`.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, aunque son inherentes a modelos de generacion de imagenes.
- Dependencia de un runtime no publico (`gpu-inference` de Blackboard Studio), lo que complica su uso reproduccible.
- 0 descargas y 0 likes en el momento de la ficha: modelo muy reciente (creado el 2026-12-24) sin validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/promc/z-image-turbo-q4f16
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repack BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/Z-Image-Turbo/tree/6fc90a3b1b653e935a0d175e260736de25b84df5
- Codificador de texto y tokenizer: https://huggingface.co/promc/qwen3-4b-q4/tree/081c8438c7d68ff8a54b19e6beb75f341ed18ecb
- VAE oficial BF16: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6/vae
- Manifest del repositorio: manifest.json (referenciado en el README)
- Ejemplos y benchmarks: examples/cases.json, benchmarks/original-prompts-webgpu.json, benchmarks/original-prompts-replay.zip (referenciados en el README)
