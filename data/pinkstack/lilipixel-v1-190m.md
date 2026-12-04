# Pinkstack/LiliPixel-V1-190M

## Resumen

LiliPixel-V1-190M es un modelo de difusion de pesos abiertos desarrollado por Pinkstack, entrenado desde cero para generar arte pixelado y sprites a resoluciones nativas de 16x16, 32x32 y 64x64 pixeles. Se trata de un diffusion transformer (DiT) de un solo flujo con 190,58 millones de parametros, disenado especificamente para la generacion text-to-image en el dominio del pixel art, un nicho que los modelos generativos de proposito general suelen cubrir de forma deficiente.

El modelo emplea un transformer compartido de 24 capas, anchura 768 y 16 cabezas de atencion, con objetivos de entrenamiento basados en rectified flow matching y prediccion de velocidad. El texto se codifica mediante un encoder congelado (MongoDB/voyage-4-nano, ~346M parametros, descargado aparte) cuyas caracteristicas se proyectan a la anchura del modelo, con un maximo de 96 tokens de prompt. Los pesos distribuidos son los de media movil exponencial (EMA) y son compatibles con la libreria diffusers mediante un pipeline personalizado.

Su relevancia actual radica en que ofrece una alternativa ligera (~1 GB de memoria en inferencia BF16 sin perdida) y de licencia permisiva para tareas de generacion de sprites y assets pixelados, un caso de uso frecuente en desarrollo de videojuegos indie, prototipado rapido y herramientas de creacion de contenido. Con 1083 descargas y 71 likes en Hugging Face, el modelo se posiciona como una opcion especializada frente a modelos de imagen generalistas mucho mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de un solo flujo con atencion propia completa; flow matching rectificado |
| Parametros totales | 190.580.500 (190M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens de texto (prompts mas largos se truncan) |
| Tipos de cuantizacion | No disponible (la model card solo menciona inferencia BF16 sin perdida) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (compatible con diffusers) |
| Capas / anchura / cabezas | 24 / 768 / 16 |
| Tamano de parche | 1 para 16x16 y 32x32; 2 para 64x64 (transformer compartido, capas patch-in/out separadas) |
| Pixeles | RGBA, valores en [-1, 1] |
| Objetivo | Rectified flow matching, timesteps logit-normal, target de velocidad |
| Sampler | Euler, 30/50 pasos, CFG 3.0 por defecto |
| Encoder de texto | MongoDB/voyage-4-nano congelado (~346M parametros, no incluido en los pesos) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

LiliPixel-V1 es un diffusion transformer de un solo flujo en el que los tokens de caption y los tokens de imagen comparten una unica secuencia con atencion propia completa. El transformer consta de 24 capas con anchura 768 y 16 cabezas de atencion. Para las resoluciones de 16x16 y 32x32 se emplea un tamano de parche de 1, mientras que para 64x64 se usa un parche de 2, manteniendo un transformer compartido pero con capas de entrada y salida de parche separadas. La salida son pixeles RGBA con valores normalizados en [-1, 1].

El entrenamiento utiliza rectified flow matching con timesteps muestreados de una distribucion logit-normal y un objetivo de prediccion de velocidad. El texto se codifica con un encoder congelado (MongoDB/voyage-4-nano) cuyas caracteristicas se proyectan a la anchura del modelo, con un maximo de 96 tokens y un caption nulo aprendido para classifier-free guidance. Los pesos publicados son los de media movil exponencial (EMA). El modelo se entreno sobre los datasets Pinkstack/LiliPixel-710K-Flux-64pixelart, Angais/pixel-art-atlas-1.4m, azygod/pixelart-172k y Chan-Y/pixelart-308k. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

Una innovacion destacable es el uso de un unico transformer compartido para tres resoluciones distintas mediante capas de parche separadas, lo que reduce el coste parametrico. Ademas, el modelo incorpora un modo de realismo a 64x64 activado al anteponer "realistic photo, " al prompt, y la generacion por lotes (4 imagenes o mas) para seleccionar la mejor, dado el caracter estocastico de la difusion.

## Capacidades

- Generacion de sprites y arte pixelado a resoluciones nativas de 16x16, 32x32 y 64x64 pixeles.
- Generacion con fondo transparente (RGBA) a 16x16 y 32x32, usando la frase exacta ", transparent background" al final del prompt.
- Generacion de escenas opacas a 64x64 (solo RGB, sin transparencia) con estructura de prompt sujeto, accion y "on <color> background".
- Modo de realismo a 64x64 anteponiendo "realistic photo, " al prompt.
- Generacion por lotes con semillas incrementales (seed + i) para seleccionar la mejor imagen.
- Comprension de prompts descriptivos de composicion (sujeto y disposicion) a 64x64.
- Integracion con ComfyUI mediante un nodo personalizado que envuelve el pipeline.
- No soporta tool calling, function calling, agentes, vision ni audio; es exclusivamente text-to-image.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de sprites para videojuegos indie: el modelo produce sprites de 16x16 y 32x32 con fondo transparente listos para integrarse en motores como Godot o Unity, gracias a su salida RGBA y a la instruccion exacta ", transparent background" que replica el formato de entrenamiento.
- Prototipado rapido de assets visuales: equipos de diseno pueden generar lotes de 4 a 16 imagenes por prompt con semillas distintas y seleccionar la mejor, reduciendo el tiempo de iteracion en la fase conceptual.
- Creacion de iconos y elementos de interfaz pixelados: a 32x32 el modelo genera objetos simples (flechas, animales, objetos) adecuados para iconografia de menus o inventarios en juegos retro.
- Generacion de fondos y escenas pixeladas: a 64x64 con prompts del tipo "on <color> background" se obtienen escenas opacas para pantallas de carga, tiles de fondo o ilustraciones de tarjetas.
- Ilustracion de contenido para redes y comunidades retro: el modo de realismo a 64x64 permite generar imagenes con estetica fotografica pixelada para publicaciones o avatares.
- Automatizacion de pipelines de contenido en ComfyUI: el nodo personalizado permite encadenar LiliPixel con otros nodos (upscaling por vecino mas cercano, guardado de PNG transparente) para flujos de produccion repetibles.
- Educacion y experimentacion con modelos de difusion ligeros: con ~1 GB de memoria en BF16, sirve como banco de pruebas para estudiar flow matching y DiT de un solo flujo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB de memoria con inferencia BF16 sin perdida, segun la model card.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre; el modelo es apto para GPUs de consumo modernas (serie RTX 30/40, RTX 4090, etc.) e incluso para GPUs de gama baja.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo con soporte BF16; el cuello de botella principal es el encoder de texto congelado (~346M parametros) que se descarga en el primer uso.
- Opciones de despliegue: diffusers con pipeline personalizado (`DiffusionPipeline.from_pretrained` con `custom_pipeline` y `trust_remote_code=True`), ComfyUI mediante nodo personalizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles de forma explicita; la model card indica 30 pasos para 16/32 y 50 pasos para 64, con generacion por lotes recomendada de 4 imagenes (8-16 a 64x64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiliPixel-V1-190M | 190M | 96 tokens; 16/32/64 px | openmdw-1.1 | Hugging Face, ModelScope, ComfyUI |
| Modelos text-to-image generalistas (p. ej. SDXL, Flux) | Miles de millones | Contexto de texto amplio; resoluciones altas | Varía segun modelo | Hugging Face, ecosistema amplio |
| Modelos especializados en pixel art | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada. La comparativa cualitativa se limita a senalar que LiliPixel es mucho mas pequeno y ligero que los modelos generativos generalistas, a costa de un dominio de aplicacion restringido (pixel art) y una ventana de texto de solo 96 tokens.

## Limitaciones y advertencias

- Entrenado con un conjunto de imagenes limitado y un tamano parametrico reducido (190M): no se deben esperar escenas complejas ni objetos o lugares poco comunes.
- Los prompts muy largos no funcionan bien; cualquier texto mas alla de 96 tokens se trunca.
- La transparencia solo se ha visto en entrenamiento a 16x16 y 32x32; las salidas a 64x64 son opacas y solo RGB, no RGBA.
- El modelo solo entiende ingles; los prompts en otros idiomas no estan soportados oficialmente.
- Requiere `trust_remote_code=True` y conexion a internet en la primera carga para descargar el encoder de texto, lo que implica ejecutar codigo personalizado del autor.
- ComfyUI no puede abrirlo con los cargadores de checkpoints integrados; necesita un nodo personalizado.
- Riesgo de alucinacion y de artefactos propios de la difusion: se recomienda generar lotes de al menos 4 imagenes y seleccionar la mejor.
- La licencia openmdw-1.1 debe revisarse para uso comercial; la model card no detalla restricciones adicionales en la informacion proporcionada.
- No apto para tareas de razonamiento, codigo, agentes, vision o audio; es exclusivamente text-to-image.

## Enlaces

- Hugging Face: https://huggingface.co/Pinkstack/LiliPixel-V1-190M
- ModelScope: https://www.modelscope.cn/models/Pinkstack/LiliPixel-V1-190M
- Encoder de texto: https://huggingface.co/MongoDB/voyage-4-nano
- Dataset Pinkstack/LiliPixel-710K-Flux-64pixelart: https://huggingface.co/datasets/Pinkstack/LiliPixel-710K-Flux-64pixelart
- Dataset Angais/pixel-art-atlas-1.4m: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Dataset azygod/pixelart-172k: https://huggingface.co/datasets/azygod/pixelart-172k
- Dataset Chan-Y/pixelart-308k: https://huggingface.co/datasets/Chan-Y/pixelart-308k
- Nodo ComfyUI: comfyui-workflow/ComfyUI_LiliPixel.py (incluido en el repositorio)
- Workflow ComfyUI: comfyui-workflow/LiliPixel_V1.json (incluido en el repositorio)
