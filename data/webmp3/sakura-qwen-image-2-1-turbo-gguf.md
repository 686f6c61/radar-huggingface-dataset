# webmp3/Sakura-Qwen-Image-2.1-Turbo-GGUF

## Resumen

Sakura-Qwen-Image-2.1-Turbo-GGUF es una cuantizacion comunitaria en formato GGUF del modelo de generacion de imagenes Qwen/Qwen-Image-2.1-Turbo, publicado por el usuario webmp3. Se trata de una destilacion de 8 pasos de un modelo DiT (Diffusion Transformer) de 7B de parametros, reempaquetada en tres niveles de cuantizacion (Q8_0, Q5_K_M y Q4_K_M) para su uso en stable-diffusion.cpp y ComfyUI.

El modelo resuelve el problema de ejecutar un generador text-to-image de 7B de parametros en hardware con VRAM limitada, reduciendo el peso del modelo desde aproximadamente 7,07 GiB (Q8_0) hasta 3,77 GiB (Q4_K_M), lo que permite inferencia en GPUs de gama consumer. El repositorio incluye 9 imagenes de ejemplo generadas con prompts detallados y metadatos completos del pipeline de ejecucion.

Es relevante ahora porque Qwen-Image-2.1-Turbo es un modelo destilado de pocos pasos (8 pasos, CFG 1.0) que reduce drasticamente el coste computacional frente a modelos de difusion clasicos de 20-50 pasos, y esta cuantizacion comunitaria facilita su despliegue local. El modelo base tiene 7.115.124.736 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen-Image-2.1-Turbo, un Diffusion Transformer (DiT) de 7B de parametros destilado para generar imagenes en 8 pasos con CFG 1.0 y sigmas Turbo oficiales. La cuantizacion comunitaria mantiene la arquitectura DiT intacta y solo reduce la precision de los pesos a traves de los formatos GGUF Q8_0, Q5_K_M y Q4_K_M.

El pipeline completo requiere tres componentes: el modelo de imagen (este repositorio), un text encoder oficial de Comfy-Org (`qwen3vl_8b_int8_convrot.safetensors`, 8,71 GiB, tipo `qwen_image`) y un VAE (`qwen_image_2.1_vae_bf16.safetensors`, 0,63 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor indica que las imagenes de ejemplo se generaron con Q8_0 y el text encoder int8 oficial en stable-diffusion.cpp (Vulkan, Radeon 8060S), a 1024x1024, 8 pasos, CFG 1.0, sampler `euler`.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural, con soporte para prompts largos y detallados (los ejemplos incluyen descripciones de mas de 40 palabras).
- Generacion de arte conceptual, ilustracion, fotografia realista, estilos artisticos (ukiyo-e, poster de pelicula, key visual de anime) y escenas complejas con multiples elementos.
- Ejecucion en 8 pasos de difusion con CFG 1.0, lo que reduce el coste computacional frente a modelos de 20-50 pasos.
- Integracion con stable-diffusion.cpp (via `sd-cli` / `sd-server`, opcion `--diffusion-model`) y con ComfyUI (nodo Unet Loader GGUF).
- Compatibilidad con cuantizaciones de 8, 5 y 4 bits para adaptarse a distintos presupuestos de VRAM.
- No se dispone de informacion sobre soporte de tool calling, agentes, modo thinking, vision de entrada o audio en la informacion proporcionada.

## Casos de uso

- Generacion de arte conceptual para videojuegos y cine: el modelo produce escenas detalladas (ciudades flotantes, mechas, paisajes) en 8 pasos, adecuado para iteracion rapida de conceptos con prompts descriptivos.
- Ilustracion editorial y de libros: los ejemplos muestran capacidad para estilos artisticos especificos (ukiyo-e, poster de fantasia de los anos 80) con control por prompt, util para portadas y material grafico.
- Prototipado de assets en estudios pequenos: la cuantizacion Q4_K_M (3,77 GiB) permite ejecutar el modelo en GPUs consumer, facilitando la generacion local sin depender de servicios en la nube.
- Generacion de fondos y key visuals para proyectos de anime o manga: los ejemplos incluyen key visuals de pelicula de anime con iluminacion y composicion complejas.
- Fotografia sintetica para maquetas y moodboards: el modelo genera retratos y escenas fotograficas realistas (retrato de pescador, leopardo de las nieves) utiles para referencias visuales.
- Integracion en pipelines de ComfyUI para flujos de trabajo con post-procesado: el modelo se carga con el nodo Unet Loader GGUF y puede encadenarse con otros nodos de ComfyUI para upscaling, inpainting o control de estilo.
- Despliegue en servidor local con stable-diffusion.cpp: `sd-server` permite exponer el modelo como servicio HTTP para aplicaciones internas con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta un tiempo de aproximadamente 70 segundos por imagen (1024x1024, 8 pasos, CFG 1.0, Q8_0, Radeon 8060S con Vulkan), incluyendo la carga del modelo, con un pico de 17,6 GiB de memoria GPU en uso (contador de Windows para toda la GPU, con 1,6 GiB ya en uso antes de la ejecucion).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 17,6 GiB de memoria GPU en uso con Q8_0 (7,07 GiB) mas el text encoder int8 (8,71 GiB) y el VAE (0,63 GiB) en una Radeon 8060S. Con Q4_K_M (3,77 GiB) el requisito de VRAM se reduce proporcionalmente, aunque no se proporcionan cifras exactas para las cuantizaciones menores.
- GPU recomendadas: el autor uso una Radeon 8060S (GPU integrada) con Vulkan. No se proporcionan recomendaciones especificas para A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, segun el autor, con Q8_0 en una Radeon 8060S (17,6 GiB de pico). Con Q4_K_M (3,77 GiB) mas text encoder (8,71 GiB) el total ronda los 13 GiB, lo que cabe en GPUs consumer de 16 GB o mas.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli` / `sd-server`, commit `228c707` con Vulkan) y ComfyUI (con nodo ComfyUI-GGUF que soporte Qwen-Image 2.1).
- Latencia y throughput estimados: aproximadamente 70 segundos por imagen a 1024x1024 con 8 pasos y Q8_0 en Radeon 8060S, incluyendo carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Qwen-Image-2.1-Turbo-GGUF | 7,1B (DiT) | no disponible | 8 pasos, CFG 1.0; ~70 s/imagen en Radeon 8060S | qwen-research (no comercial) | Hugging Face, GGUF |
| Qwen/Qwen-Image-2.1-Turbo (base) | 7,1B (DiT) | no disponible | 8 pasos, CFG 1.0 | qwen-research | Hugging Face, safetensors |
| Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF | 7,1B (DiT) | no disponible | 8 pasos, CFG 1.0 | qwen-research | Hugging Face, GGUF (text encoders abliterados) |
| Otros modelos text-to-image comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial. Cualquier uso comercial requiere licencia adicional de Alibaba/Qwen.
- El modelo es una cuantizacion comunitaria independiente, no oficial de Alibaba/Qwen; el autor no esta afiliado ni respaldado por el fabricante.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir artefactos, incoherencias anatomicas o textos mal renderizados en las imagenes (el ejemplo del poster incluye texto, que puede degradarse).
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto en la informacion proporcionada.
- El pipeline requiere el text encoder oficial de Comfy-Org (`qwen3vl_8b_int8_convrot.safetensors`) que no esta incluido en este repositorio, anadiendo 8,71 GiB adicionales al despliegue.
- Requiere versiones recientes de stable-diffusion.cpp (commit `228c707` o posterior) o de ComfyUI con soporte nativo para Qwen-Image 2.1 y un nodo ComfyUI-GGUF compatible.
- El tamano del repositorio es de 17,3 GB, lo que implica una descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Variante uncensored: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Text encoder oficial: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE oficial: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
