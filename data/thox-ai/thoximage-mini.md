# Thox-ai/ThoxImage-Mini

## Resumen
ThoxImage-Mini es un paquete de inferencia de texto a imagen publicado por Thox-ai en Hugging Face, construido sobre el pipeline Qwen-Image-2.1-Turbo. No es un modelo entrenado desde cero: el repositorio empaqueta los pesos GGUF del denoiser DiT destilado de 8 pasos (cuantizacion AD-Q2_K) junto al VAE en bf16, y anade un perfil de ejecucion legible por maquina (`thox-profile.json`) orientado al tier de dispositivo ThoxMini (P4, 4 GB). El footprint local del repositorio es de 3,23 GB y el del denoiser + VAE coincide con ese tamano; el encoder de texto (Qwen3-VL-8B-Instruct u una variante derivada) no se incluye y se sirve remotamente.

El modelo resuelve un problema de despliegue concreto: generar imagenes a 768x768 en 8 pasos con una huella de memoria inferior a 4 GB, cosa imposible con el pipeline completo (el menor set completo ocupa 6,57 GB y solo el encoder mas pequeno ya pesa 3,34 GB). Para ello se usa una arquitectura de pipeline dividida: denoiser y VAE en el dispositivo, encoder en un peer de MeshStack o en un host ThoxKey.

Es relevante ahora porque muestra un patron de distribucion de difusion cuantizada para hardware de borde, pero el propio autor lo marca como EXPERIMENTAL, requiere mesh y no ha sido verificado extremo a extremo en hardware de clase dispositivo. Ademas, la licencia Qwen Research (solo uso no comercial) bloquea el envio comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) destilado por pasos + VAE; encoder de texto Qwen3-VL-8B-Instruct servido aparte |
| Parametros totales | 7.115.124.736 (metadatos del Hub; incluye componentes del pipeline) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion; sin ventana de contexto textual) |
| Tipos de cuantizacion | AD-Q2_K en el denoiser GGUF; VAE en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement, fecha 2026-09-20; solo no comercial) |
| Formato de pesos | GGUF (denoiser) y safetensors (VAE) |
| Pipeline | text-to-image |
| Resolucion maxima del perfil | 768x768 |
| Pasos de muestreo | 8 (esquema Turbo), CFG 1.0, sampler euler |
| Motor de ejecucion | stable-diffusion.cpp (`sd-cli`), build 2026-10-06 o posterior |
| Tamano del repositorio | 3,2 GB (3.228.843.160 bytes de footprint local) |

## Arquitectura y entrenamiento
El componente generativo es un denoiser DiT destilado en 8 pasos de Qwen-Image-2.1-Turbo, ejecutado con una lista fija de sigmas (1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0.0) y CFG 1.0. El VAE proviene de Comfy-Org/Qwen-Image-2.1 en bf16. La condicion textual la produce un encoder Qwen3-VL-8B-Instruct al que se le ha aplicado una edicion de abliteration (proyeccion fuera de la direccion de rechazo) realizada por AtomicChat, y cuantizado tambien por AtomicChat. No hay LoRA en la cadena ni se requiere runtime de Diffusers.

Thox-ai no ha entrenado, afinado, editado ni recuantizado los pesos: los GGUF del denoiser son conversiones de AtomicChat del checkpoint de Qwen en formato Diffusers y los ha verificado por sha256 contra los repositorios upstream. El trabajo de Thox se limita a la seleccion de tier de cuantizacion por componente segun el suelo de memoria del dispositivo, el empaquetado con perfil de ejecucion, los limites de resolucion y pasos, y la documentacion. La lista de sigmas personalizada exige una build de stable-diffusion.cpp con el commit c150a6b o posterior; el upstream se valido en el commit 36f1b1a.

## Capacidades
- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, hasta 768x768.
- Muestreo rapido en 8 pasos con CFG 1.0, adecuado para inferencia interactiva en hardware limitado.
- Ejecucion dividida en pipeline: denoiser y VAE en local, acondicionamiento textual devuelto por un peer de MeshStack o un host ThoxKey.
- Uso con `--diffusion-fa` (atencion flash para difusion) en stable-diffusion.cpp.
- Posibilidad de entrada de vision o edicion si se anaden los ficheros mmproj del encoder, que no estan incluidos en este repositorio y permanecen en el repositorio upstream del encoder.
- Perfil de ejecucion legible por maquina (`thox-profile.json`) con endpoints y parametros del tier de dispositivo.
- No se Documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso
- Generacion de ilustraciones y borradores creativos en dispositivo: con 3,23 GB locales y un cap de 768x768, el modelo puede producir bocetos y graficos de producto en un ThoxMini sin depender de un servidor de difusion completo.
- Imagenes para interfaces y productos del ecosistema THOX: assets graficos de baja y media resolucion generados bajo demanda en el propio dispositivo o en un peer cercano.
- Evaluacion interna de perfiles de servicio de difusion en dispositivos pequenos: comparar cuantizacion AD-Q2_K, pesos transmitidos por streaming y enrutado de peticiones completas sobre MeshStack.
- Prototipado de pipelines de texto a imagen en I+D no comercial: validar la composicion GGUF + stable-diffusion.cpp como alternativa sin runtime de Diffusers ni LoRA.
- Despliegue en red local con encoder remoto: usar el repo como nodo generador y un ThoxImage-Key o ThoxImage-Clip como proveedor de acondicionamiento textual para ahorrar memoria en el cliente.
- Integracion en herramientas CLI de automatizacion grafica: generar varia imagenes por lotes con `sd-cli` y una lista fija de sigmas, reproducible gracias a los sha256 documentados.
- Pruebas de cuantizacion extrema en difusion: estudiar la degradacion de calidad de un denoiser de 7B en AD-Q2_K frente a builds BF16/Q8 del mismo checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona una prueba del encoder modificado por AtomicChat con una sonda de 45 prompts en la que "zero prompts changed outcome" frente al encoder original en imagenes, pero no se aportan tablas de calidad (FID, CLIP score, etc.) ni resultados de este paquete concreto.

## Requisitos de hardware
- VRAM estimada para el footprint local: unos 3,23 GB para denoiser AD-Q2_K (2.553.333.472 bytes) mas VAE bf16 (675.509.688 bytes), con margen adicional para buffers de atencion y latentes.
- El perfil completo (denoiser + VAE + encoder) no cabe en 4 GB: el encoder mas pequeno pesa por si solo 3,34 GB y el set completo minimo suma 6,57 GB.
- GPU objetivo segun el autor: tier ThoxMini (P4, 4 GB). No se detallan modelos comerciales concretos (A100, H100, RTX 4090) ni si cabe en GPUs de consumo especificas.
- Despliegue: stable-diffusion.cpp (`sd-cli`), build del 2026-10-06 o posterior; commit c150a6b o posterior si se usa lista de sigmas personalizada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia se limita a 8 pasos a 768x768 con CFG 1.0 y atencion flash de difusion.
- Topologia requerida: peer de MeshStack o host ThoxKey para el encoder de texto; el paquete no funciona como pipeline completamente local en el tier objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxImage-Mini | Paquete GGUF de difusion (denoiser DiT + VAE) | 7,11 B totales en metadatos del Hub | Generacion de imagenes hasta 768x768, 8 pasos | qwen-research (no comercial) | Publico en HF, 67 descargas |
| Qwen/Qwen-Image-2.1-Turbo | Pipeline original de difusion | no disponible | No especificado en la ficha | Qwen Research License | Publico en HF (base del paquete) |
| Qwen/Qwen3-VL-8B-Instruct | Modelo multimodal de vision-lenguaje | 8 B (segun nombre) | No especificado en la ficha | no disponible en la informacion | Publico en HF |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF | Conversiones GGUF del denoiser | no disponible | No especificado en la ficha | No especificado en la informacion | Publico en HF |

No se dispone de datos para comparar calidad de generacion con alternativas como Stable Diffusion XL o Flux, al no haberse publicado benchmarks.

## Limitaciones y advertencias
- Estado experimental: el autor indica que el perfil de dispositivo no ha sido verificado extremo a extremo en hardware de clase dispositivo y que el repositorio no debe tratarse como una build cualificada.
- Requiere mesh: la generacion no puede ejecutarse integramente en local en el tier de 4 GB; necesita un peer de MeshStack o un host ThoxKey para el encoder de texto.
- Licencia no comercial: el denoiser y el VAE estan bajo Qwen Research License Agreement (2026-09-20), restringidos a fines no comerciales. El envio comercial en dispositivos THOX requiere una licencia comercial separada de Qwen. Solo el encoder de texto es Apache-2.0.
- Ruido documental: la propia model card indica que el texto que describia el repositorio como privado o no publicado corresponde al momento de su redaccion y ya no es valido.
- Propiedad de los pesos: los pesos no son de Thox-ai; son conversiones de AtomicChat de un checkpoint de Qwen y una edicion de abliteration del encoder. Cualquier incidencia de calidad o de comportamiento debe atribuirse a esas fuentes.
- El encoder con abliteration ha proyectado fuera la direccion de rechazo. Aunque AtomicChat midio cero cambios de resultado en una sonda de 45 prompts, no hay evaluacion independiente de contenido sensible ni de sesgos del pipeline completo.
- Riesgo de alucinacion visual y de sesgos del generador subyacente: no se aportan evaluaciones de sesgo ni de cobertura de prompts; la cuantizacion AD-Q2_K puede degradar la fidelidad frente a builds de mayor precision.
- Idiomas soportados no documentados; el acondicionamiento textual depende del encoder Qwen3-VL-8B, sin datos de cobertura linguistica en esta ficha.
- Los ficheros mmproj para edicion o entrada de vision no estan incluidos; si se necesitan, hay que obtenerlos del repositorio upstream del encoder.
- Dependencia estricta de version de stable-diffusion.cpp (2026-10-06 o posterior, y c150a6b o posterior para sigmas personalizadas); builds antiguas fallaran con la lista de sigmas del perfil.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Mini
- Licencia de Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base del denoiser: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Encoder de texto base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Conversiones GGUF del denoiser (AtomicChat/Qwen-Image-2.1-Turbo-GGUF): https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- VAE de origen (Comfy-Org/Qwen-Image-2.1): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Motor de inferencia: repositorio de stable-diffusion.cpp (no se proporciona URL en la informacion disponible)
