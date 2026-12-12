# Thox-ai/ThoxImage-Clip

## Resumen

ThoxImage-Clip es un paquete de inferencia para generación de imágenes texto-a-imagen publicado por Thox-ai, orientado a un perfil de dispositivo concreto de la familia ThoxClip (tier P6, 6 GB de memoria). No se trata de un modelo entrenado por Thox-ai, sino de una selección y empaquetado de pesos GGUF procedentes de Qwen-Image-2.1-Turbo (denoiser DiT destilado por pasos, 7B) y de un codificador de texto Qwen3-VL-8B-Instruct modificado por AtomicChat mediante abliteration, junto con el VAE original en bf16. El conjunto se ejecuta con stable-diffusion.cpp (`sd-cli`) siguiendo el schedule Turbo de 8 pasos, CFG 1.0, sampler Euler y una lista de sigmas fija.

El repositorio incluye los tres componentes en cuantización AD-Q2_K (la más baja disponible aguas arriba) y un perfil de ejecución legible por máquina (`thox-profile.json`) que fija resolución máxima de 768x768, 8 pasos y carga secuencial de componentes mapeados en memoria. El footprint en disco es de 6.565.132.376 bytes (6,57 GB), superior a los 6 GB de RAM del dispositivo objetivo, por lo que el perfil depende de pesos transmitidos por streaming y el propio autor lo marca como experimental y no verificado de extremo a extremo en hardware de esa clase.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de empaquetado de difusión de 7B para dispositivos de borde con cuantización agresiva; por otro, arrastra una restricción de licencia crítica, ya que el denoiser y el VAE están bajo Qwen Research License Agreement (solo uso no comercial), mientras que el codificador de texto es Apache-2.0. El repositorio no está autorizado para envío comercial en dispositivos THOX hasta que exista una licencia comercial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen: denoiser DiT destilado por pasos (Turbo, 8 pasos) + codificador de texto Qwen3-VL-8B-Instruct (abliterado) + VAE |
| Parametros totales | 7.115.124.736 (según safetensors del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el pipeline es texto-a-imagen; no se documenta ventana de contexto del codificador) |
| Tipos de cuantizacion | AD-Q2_K en denoiser y codificador; VAE en bf16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (Qwen Research License Agreement, 2026-09-20): solo uso no comercial; el codificador de texto es Apache-2.0 |
| Formato de pesos | GGUF (denoiser y codificador), safetensors bf16 (VAE) |

## Arquitectura y entrenamiento

El pipeline sigue la composición verificada aguas arriba de Qwen-Image-2.1-Turbo: un denoiser DiT de 7B destilado por pasos que genera en 8 pasos con CFG 1.0, un codificador de texto basado en Qwen3-VL-8B-Instruct y un VAE en bf16. Thox-ai no ha entrenado, ajustado, editado ni recuantizado los pesos: los GGUFs del denoiser son conversiones de AtomicChat a partir del checkpoint en formato Diffusers de Qwen, y los del codificador son una edición por abliteration de Qwen3-VL-8B-Instruct, también cuantizada por AtomicChat. Los pesos son byte-idénticos a los de origen, con hashes sha256 verificados contra los repositorios upstream en el momento del empaquetado.

La innovación técnica del paquete no está en los pesos sino en el perfilado por dispositivo: selección de la rung de cuantización más baja para el suelo de memoria del tier P6, topes de resolución y pasos, carga secuencial de los tres componentes desde flash con mapeo en memoria (un stage residente a la vez) y un perfil de ejecución en JSON. La edición de abliteration del codificador proyecta fuera la dirección de rechazo; según la medición de AtomicChat sobre 45 prompts de imagen, ningún prompt cambió de resultado frente al codificador original, por lo que el efecto medible se limita al uso del codificador como modelo de chat (rechazos ante prompts dañinos de 88,9 % a 1,2 %, MMLU sin cambios). No hay LoRA en la cadena ni se requiere runtime Diffusers.

## Capacidades

- Generación de imágenes texto-a-imagen con el schedule Turbo: 8 pasos, CFG 1.0, sampler Euler y lista de sigmas fija del checkpoint.
- Resolución limitada a 768x768 en este perfil de dispositivo.
- Codificador de texto Qwen3-VL-8B-Instruct con la dirección de rechazo ablacionada (sin efecto medido sobre imágenes según el autor).
- Componentes empaquetados para stable-diffusion.cpp (`sd-cli`), con soporte de atención flash de difusión (`--diffusion-fa`).
- Los proyectores mmproj para edición de imagen y entrada visual no están incluidos en el repositorio; siguen disponibles aguas arriba en el repositorio del codificador.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ilustración y borradores creativos en dispositivo: generación de imágenes a 768x768 con 8 pasos en hardware de 6 GB, útil para previsualizaciones rápidas dentro del ecosistema THOX sin depender de servidores externos.
- Gráficos de producto y material de marketing interno: el perfil Turbo de 8 pasos permite iterar prompts con latencia baja en el dispositivo, siempre que el uso sea de I+D interno y no comercial.
- Imágenes de interfaz de usuario: generación de mockups y assets de UI en resolución 768x768 para prototipado, con la advertencia de que el texto renderizado se degrada primero por la cuantización AD-Q2_K.
- Evaluación interna de serving de difusión en dispositivos pequeños: el repositorio sirve como banco de pruebas de cuantización, streaming de pesos y enrutado de peticiones completas sobre MeshStack.
- Investigación sobre abliteration en codificadores de texto: permite reproducir la medición de AtomicChat sobre el efecto de la edición en un pipeline de imagen frente al codificador original.
- Despliegue en malla (mesh) para tiers asistidos: el perfil JSON incluye endpoints de mesh y host que permiten repartir la carga cuando el dispositivo local no puede mantener los tres componentes residentes.
- Pruebas de regresión de calidad visual: comparación de renders frente a BF16 usando las métricas upstream (LPIPS 0,359 para el denoiser AD-Q2_K; desplazamiento de imagen 0,241 para el codificador AD-Q2_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generación (FID, CLIP score, etc.) en la información disponible. Los únicos datos numéricos aportados por el autor son métricas de degradación por cuantización medidas aguas arriba:

| Metrica | Valor | Referencia |
|---|---|---|
| LPIPS del denoiser AD-Q2_K | 0,359 | Frente a BF16 |
| Desplazamiento de imagen del codificador AD-Q2_K | 0,241 | Medido aguas arriba |
| Rechazos ante prompts dañinos (codificador como chat) | 88,9 % → 1,2 % | Tras abliteration; MMLU sin cambios |
| Prompts de imagen con cambio de resultado | 0 de 45 | Sonda de AtomicChat |

## Requisitos de hardware

- VRAM/RAM estimada: el perfil objetivo es de 6 GB (ThoxClip P6), con footprint en disco de 6,57 GB; al exceder la RAM del dispositivo, requiere pesos transmitidos por streaming y mapeo en memoria con un solo stage residente.
- GPU recomendadas: no disponible. El perfil está definido para hardware de clase dispositivo de borde de 6 GB, no para GPU de centro de datos.
- ¿Cabe en GPU de consumo? No confirmado; el propio autor marca el perfil como experimental y no verificado de extremo a extremo en hardware de esa clase.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`) con build del 2026-10-06 o posterior; las listas de sigmas personalizadas requieren el commit c150a6b o posterior (validado aguas arriba en 36f1b1a). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este pipeline.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxImage-Clip | 7.115.124.736 | No disponible | GGUF + safetensors bf16 | qwen-research (no comercial) | Perfil para dispositivo de 6 GB, 768x768, 8 pasos, experimental |
| Qwen-Image-2.1-Turbo (upstream) | 7B (denoiser) | No disponible | Diffusers | Qwen Research License | Referencia BF16 del pipeline; sin restricción de dispositivo |
| Qwen3-VL-8B-Instruct | 8B | No disponible | safetensors | Apache-2.0 | Codificador de texto original, sin abliteration |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia: el denoiser y el VAE están bajo Qwen Research License Agreement (2026-09-20), solo para fines no comerciales; el uso comercial exige una licencia separada de Qwen. El repositorio no está autorizado para envío comercial en dispositivos THOX.
- Estado experimental: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de la clase objetivo; no debe tratarse como una build cualificada para dispositivo.
- Footprint superior a la memoria del dispositivo: 6,57 GB en disco frente a 6 GB de RAM, lo que obliga a streaming de pesos y añade riesgo de latencia y fallos.
- Calidad degradada por cuantización: AD-Q2_K es la rung más baja disponible; se espera deriva visible frente al render de referencia y el texto renderizado se degrada primero (LPIPS 0,359 en el denoiser).
- La propiedad "uncensored" no amplía las categorías generables: el pipeline original de Qwen-Image no incluye filtro de contenido y la abliteration no cambió el resultado en 0 de 45 prompts de imagen según la medición upstream.
- Resolución limitada a 768x768 y 8 pasos fijos en este perfil; no se documentan capacidades multilingües ni de contexto largo.
- Riesgo de alucinación visual y sesgos: no documentados en la información disponible; aplican los del modelo base Qwen-Image-2.1-Turbo.
- Los proyectores mmproj para edición y entrada visual no están incluidos en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Clip
- Modelo base (denoiser): https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base (codificador): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Conversiones GGUF del denoiser: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Conversiones GGUF del codificador abliterado: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- VAE original: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
