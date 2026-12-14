# SUSSYEATING/SDXL-Refiner-1.0-ConvRot

## Resumen

SDXL Refiner 1.0 ConvRot es una familia de checkpoints cuantizados de un solo archivo derivados de stabilityai/stable-diffusion-xl-refiner-1.0, el modelo de refinado de la familia Stable Diffusion XL publicado por Stability AI. La publica el usuario SUSSYEATING y su proposito es reducir el peso en disco y el coste de inferencia del refiner manteniendo una fidelidad visual alta respecto al modelo original en FP16. Incluye tres variantes (INT8, INT6 y INT4) empaquetadas como archivos safetensors que se cargan directamente en ComfyUI.

El modelo resuelve un problema practico: el refiner de SDXL ocupa unos 6,08 GB en FP16 y exige una GPU con memoria suficiente para convivir con el modelo base durante el handoff. Estas versiones reducen el tamano hasta un 33,9 % (4,02 GB en INT4) y se ejecutan con los kernels nativos `comfy-kitchen` de ComfyUI, sin nodos adicionales. La cuantizacion se aplica solo a las capas lineales de la U-Net; las convoluciones, el text encoder y el VAE se mantienen en FP16.

Es relevante para quienes despliegan pipelines SDXL en hardware con VRAM limitada o quieren acelerar el refinado sin reentrenar ni convertir formatos. La fidelidad medida es muy alta en INT8 e INT6 (SSIM superior a 0,99 respecto a FP16) y algo menor en INT4 (SSIM medio de 0,9766), lo que permite elegir el nivel de compresion segun la tolerancia a artefactos. La licencia es CreativeML Open RAIL++-M, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (SDXL Refiner 1.0) con capas lineales cuantizadas; convoluciones, text encoder y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion nativa 1024x1024) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, principalmente ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors de un solo archivo (diffusion-single-file) |
| Tamano en disco | 4,64 GB (INT8), 4,37 GB (INT6), 4,02 GB (INT4); FP16 de referencia: 6,08 GB |
| Modelo base | stabilityai/stable-diffusion-xl-refiner-1.0 |
| Pipeline | image-to-image |
| Compatibilidad | ComfyUI >= v0.45.0 con GPU CUDA y kernels `comfy-kitchen` |

## Arquitectura y entrenamiento

El modelo original es el refiner de SDXL: una U-Net de difusion que opera sobre latentes y se usa en la segunda fase de un pipeline de dos etapas, recibiendo la salida del modelo base en un punto de handoff (por ejemplo, al 80 % del proceso de muestreo) y completando los pasos restantes. Esta publicacion no entrena ni afina el modelo: aplica cuantizacion post-entrenamiento con una tecnica denominada ConvRot sobre los pesos del refiner. Las capas convolucionales, el text encoder y el VAE se conservan en FP16, de modo que el ruido introducido se concentra en las proyecciones lineales.

No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset ni uso de RLHF), ya que corresponden a Stability AI y no se reproducen en esta model card. La innovacion tecnica de esta version es el esquema de cuantizacion: tres niveles con precisiones de pesos y activaciones distintas (W8A8 tensorwise, W6A8 e W4A8 asimetrico), empaquetados como single-file para carga nativa en ComfyUI. El autor proporciona informes de metricas por variante en formato JSON dentro del repositorio.

## Capacidades

- Refinado de imagenes en pipelines SDXL de dos etapas (base + refiner) con handoff configurable.
- Generacion y mejora de detalle en imagenes de 1024x1024 a partir de latentes del modelo base.
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint`, sin nodos personalizados.
- Tres niveles de compresion seleccionables segun el equilibrio deseado entre VRAM y fidelidad.
- Compatibilidad con flujos image-to-image y con el resto del ecosistema SDXL (LoRAs, controlnets y samplers habituales, sujeto a validacion).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.
- Capacidades multilingues limitadas al text encoder de SDXL; la model card no documenta idiomas soportados.

## Casos de uso

- Refinado en produccion con VRAM ajustada: usar la variante INT8 en una GPU de 8-12 GB permite ejecutar el pipeline base + refiner con menos presion de memoria que el FP16, manteniendo SSIM medio de 0,9928 frente al original.
- Iteracion rapida en ComfyUI: cargar el checkpoint INT6 directamente con `Load Checkpoint` reduce el tiempo de carga y el uso de disco sin cambiar el grafo existente.
- Despliegue en servidores multiusuario: la variante INT4 (4,02 GB) permite alojar mas instancias concurrentes por GPU, a costa de un PSNR medio de 37,68 dB y artefactos mas visibles en texturas finas.
- Prototipado de pipelines de imagen: comparar las tres variantes con los JSON de metricas del repositorio para elegir el nivel de cuantizacion adecuado antes de fijar la configuracion definitiva.
- Generacion de arte conceptual y assets: usar el refiner para mejorar detalle en caras, manos y materiales tras la pasada del modelo base.
- Automatizacion por lotes: integrar el checkpoint en scripts que renderizan muchas imagenes con presupuesto de memoria fijo, aprovechando que el formato single-file simplifica la gestion de artefactos.
- Educacion y demostraciones: mostrar el efecto de la cuantizacion en difusion con ejemplos visuales comparativos incluidos en el repositorio.

## Benchmarks y rendimiento

Mediciones del autor sobre RTX PRO 6000 Blackwell (96 GB), 8 prompts a 1024x1024, comparadas con el refiner FP16 sin cuantizar:

| Variante | Cosine medio / min | SSIM medio / min | PSNR medio / min | Tiempo caliente por imagen |
|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | 0,56 s |
| BF16 | 0,99991 / 0,99987 | 0,99072 / 0,98573 | 42,85 / 39,97 dB | 0,56 s |
| INT8 ConvRot | 0,99992 / 0,99985 | 0,99280 / 0,98939 | 43,72 / 41,02 dB | 0,53 s |
| INT6 ConvRot | 0,99985 / 0,99973 | 0,99041 / 0,98686 | 42,08 / 40,52 dB | 0,56 s |
| INT4 ConvRot | 0,99904 / 0,99849 | 0,97662 / 0,96690 | 37,68 / 35,40 dB | 0,57 s |

No se han publicado resultados de benchmarks estandar de generacion de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa entre 4,02 y 4,64 GB en disco y requiere ademas el modelo base y el VAE en memoria durante el handoff.
- GPU recomendadas: el autor valida en RTX PRO 6000 Blackwell (96 GB); cualquier GPU CUDA con memoria suficiente para base + refiner deberia funcionar.
- Cabe en GPU de consumo: previsiblemente en RTX 3090/4090 (24 GB) y en tarjetas de 12-16 GB si se combina con un base cuantizado, aunque no hay datos confirmados.
- Despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia: 0,53-0,57 s por imagen en caliente en la GPU de referencia, practicamente identica al FP16 (0,56 s).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Fidelidad vs FP16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Refiner 1.0 ConvRot INT8 | Cuantizado | 4,64 GB | SSIM 0,9928 | Open RAIL++-M | Hugging Face |
| SDXL Refiner 1.0 ConvRot INT6 | Cuantizado | 4,37 GB | SSIM 0,9904 | Open RAIL++-M | Hugging Face |
| SDXL Refiner 1.0 ConvRot INT4 | Cuantizado | 4,02 GB | SSIM 0,9766 | Open RAIL++-M | Hugging Face |
| stabilityai/stable-diffusion-xl-refiner-1.0 | FP16 original | 6,08 GB | referencia | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Base-1.0-ConvRot | Cuantizado (base) | no disponible | no disponible | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Lightning-ConvRot | Cuantizado (Lightning) | no disponible | no disponible | Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce perdida de fidelidad medible (SSIM medio 0,9766, PSNR 37,68 dB); puede producir artefactos en texturas finas y detalles pequenos.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels `comfy-kitchen`; no funciona en CPU ni en versiones antiguas.
- Solo se cuantizan las capas lineales; el ahorro de VRAM es menor que el ahorro en disco, ya que convoluciones, text encoder y VAE siguen en FP16.
- No hay datos publicados sobre sesgos, alucinacion visual ni comportamiento en idiomas distintos del ingles.
- Licencia Open RAIL++-M con restricciones de uso basadas en casos de uso; toda redistribucion debe incluir LICENSE.md y NOTICE.
- El repositorio tiene 0 likes y 260 descargas, por lo que la validacion de la comunidad es escasa.
- No se documentan resultados con LoRAs, controlnets ni otros samplers; la compatibilidad con el ecosistema SDXL no esta verificada por el autor.
- El modelo es exclusivamente de refinado; no sustituye al modelo base en la primera fase del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio relacionado (base): https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Repositorio relacionado (Lightning): https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/NOTICE
