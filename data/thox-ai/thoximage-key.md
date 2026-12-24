# Thox-ai/ThoxImage-Key

## Resumen

ThoxImage-Key es un paquete de variante optimizada por dispositivo del pipeline de generacion de imagenes texto-a-imagen Qwen-Image-2.1-Turbo, distribuido por Thox-ai dentro de su categoria THOX Media (Graphics & Images) y orientado al tier de dispositivo ThoxKey (ThoxBeam host pack). Integra los tres componentes del pipeline original en formato GGUF y safetensors: un denoiser DiT destilado por pasos de aproximadamente 7B de parametros, un codificador de texto basado en Qwen3-VL-8B-Instruct (con edicion de abliteracion realizada por AtomicChat) y un VAE en bf16. El total del repositorio ocupa 17,0 GB y el conjunto de pesos declarado en metadatos del Hub suma 7.115.124.736 parametros para el denoiser.

El modelo resuelve la generacion de imagenes local en el host sin asistencia de malla, ejecutandose con el motor stable-diffusion.cpp (SD-CLI) sobre un calendario Turbo de 8 pasos, CFG 1.0, muestreador Euler y una lista fija de sigmas del checkpoint. THOX no entrena ni re-cuantiza pesos: su aportacion consiste en la seleccion de cuantizacion por componente (Q8_0 para denoiser y encoder, bf16 para el VAE), el empaquetado con un perfil de ejecucion legible por maquina (thox-profile.json), los limites de resolucion y pasos, y la documentacion.

Su relevancia actual reside en que permite desplegar un pipeline completo de difusion de 7B con resolucion hasta 2048x2048 en entornos con aproximadamente 17 GB de huella local, y en que expone con transparencia las restricciones de licencia: denoiser y VAE estan bajo Qwen Research License (solo uso no comercial) y el encoder bajo Apache-2.0, por lo que no esta autorizado su envio comercial en dispositivos THOX sin una licencia comercial independiente de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline difusion texto-a-imagen: denoiser DiT destilado por pasos (Turbo, 8 pasos) + codificador de texto Qwen3-VL-8B-Instruct + VAE |
| Parametros totales | 7.115.124.736 (pesos completos del denoiser segun metadatos del Hub); el pipeline incluye ademas el encoder Qwen3-VL-8B y el VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (denoiser y encoder GGUF); VAE en bf16 (safetensors) |
| Idiomas soportados | no disponible (pipeline texto-a-imagen; el encoder esta basado en Qwen3-VL-8B-Instruct, sin lista de idiomas publicada en la model card) |
| Licencia | qwen-research (denoiser y VAE: Qwen Research License Agreement, 2026-09-20, solo no comercial); encoder: Apache-2.0 |
| Formato de pesos | GGUF (denoiser y encoder) y safetensors bf16 (VAE) |

Datos adicionales de composicion:

| Componente | Archivo | Tamano (bytes) | Licencia |
|---|---|---|---|
| Denoiser Turbo (DiT destilado, 8 pasos) | v1/Qwen-Image-2.1-Turbo-Q8_0.gguf | 7.591.577.312 | Qwen Research License |
| Encoder de texto (Qwen3-VL-8B con direccion de rechazo ablacionada) | v1/Qwen-Image-2.1-Turbo-Uncensored-Q8_0.gguf | 8.709.520.096 | Apache-2.0 |
| VAE | v1/qwen_image_2.1_vae_bf16.safetensors | 675.509.688 | Qwen Research License |

## Arquitectura y entrenamiento

El artefacto es un pipeline de difusion compuesto: un denoiser DiT destilado por pasos (Turbo, 8 pasos) procedente de Qwen-Image-2.1-Turbo, un codificador de texto Qwen3-VL-8B-Instruct y un VAE bf16. Los pesos del denoiser son conversions GGUF Q8_0 de AtomicChat a partir del checkpoint Diffusers de Qwen; los del encoder son una edicion de abliteracion de Qwen3-VL-8B-Instruct realizada por AtomicChat y cuantizada por AtomicChat. THOX no ha entrenado, afinado, editado ni re-cuantizado los pesos: su trabajo es la seleccion de tier de cuantizacion por componente, el empaquetado, el perfil de ejecucion y la documentacion. Los hashes sha256 de los tres archivos fueron verificados contra los repositorios upstream en el momento del empaquetado.

La generacion se ejecuta con el motor stable-diffusion.cpp sobre el calendario Turbo: 8 pasos, CFG 1.0, muestreador Euler, lista de sigmas fija del checkpoint y atencion FlashAttention para difusion (--diffusion-fa). La version minima recomendada del motor es el build del 2026-10-06 o posterior (las listas personalizadas de sigmas requieren el commit c150a6b o posterior; upstream fue validado en 36f1b1a). La edicion del encoder se aplica por proyeccion de la direccion de rechazo (abliteration) directamente en los pesos, sin LoRA y sin necesidad de runtime de Diffusers. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen con resolucion por defecto de 1024x1024 y hasta 2048x2048.
- Sintesis en 8 pasos con CFG 1.0 (calendario Turbo), lo que reduce el coste de inferencia frente a modelos de difusion no destilados.
- Ejecucion completamente local en el host, sin asistencia de malla, para el tier ThoxKey.
- Codificador de texto basado en Qwen3-VL-8B-Instruct con direccion de rechazo ablacionada por AtomicChat; segun la model card, el efecto medible de la edicion aparece cuando el encoder se usa como modelo de chat (rechazos ante prompts dañinos del 88,9% al 1,2%, MMLU sin cambios), pero en la sonda de imagenes de AtomicChat con 45 prompts, cero prompts cambiaron de resultado.
- Soporte documentado de archivos mmproj para edicion y entrada de vision: no incluidos en este repositorio, disponibles upstream en el repo del encoder.
- Compatibilidad con stable-diffusion.cpp (sd-cli) mediante perfil de ejecucion legible por maquina (thox-profile.json).
- Edicion de imagen y entrada de vision: disponibles solo si se incorporan los mmproj upstream; no en este paquete.
- Tool calling / function calling: no disponible (el modelo no es un LLM de chat en esta configuracion).
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles como dato explicitado para el pipeline.

## Casos de uso

- Ilustraciones internas para producto y documentacion: generacion de imagenes descriptivas a 1024x1024 en 8 pasos, ejecutada localmente con Q8_0 y sin dependencia de servidores externos, adecuada para necesidades de prototipado dentro del ecosistema THOX.
- Graficos de producto y visuales de interfaz: sintesis de imagenes a 2048x2048 para mockups de UI y material promocional interno, aprovechando el limite de resolucion configurado en el perfil de dispositivo.
- Borradores creativos en R&D: iteracion rapida sobre ideas visuales con el calendario Turbo de 8 pasos, reduciendo el coste por imagen frente a checkpoint no destilados.
- Evaluacion interna de profiling de difusion en dispositivo pequeno: el paquete sirve como banco de pruebas para medir cuantizacion Q8_0, carga transmitida de pesos y enrutado de peticiones sobre MeshStack en tiers asistidos.
- Demostraciones de inferencia completamente local: uso de SD-CLI con los tres componentes incluidos en el repositorio para validar funcionamiento offline en el host sin endpoints de malla.
- Generacion de imagenes en pipelines con cuantizacion fija: integracion en herramientas internas que requieren un artefacto reproducible con hashes sha256 verificados y perfil de ejecucion estandarizado.
- Exploracion de efectos de abliteracion del encoder: el encoder editado por AtomicChat puede reutilizarse como modelo de chat para comparar tasas de rechazo sin reentrenar, aunque la model card advierte de que en imagenes no se mido efecto de "desbloqueo".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID o similares) en la informacion disponible.

Datos de calidad declarados en la model card procedentes del upstream:

| Metrica | Valor | Nota |
|---|---|---|
| Denoiser Q8_0 frente a referencia BF16 (LPIPS) | 0,037 | Medido por upstream |
| Encoder Q8_0 frente a encoder BF16 (desplazamiento de imagen) | 0,031 | Medido por upstream |
| Encoder editado como chat: rechazos ante prompts dañinos | 88,9% -> 1,2% | Medido por AtomicChat |
| Encoder editado como chat: MMLU | sin cambios | Medido por AtomicChat |
| Sonda de imagenes de AtomicChat (45 prompts) | 0 prompts cambiaron de resultado | Medido por AtomicChat |
| Huella local total del repositorio | 16.976.607.096 B (16,98 GB) | THOX |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El paquete declara una huella local total de 16,98 GB para los tres componentes Q8_0/bf16, lo que orienta una cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no disponibles de forma especifica en la model card. El objetivo declarado es el tier ThoxKey (ThoxBeam host pack), con ejecucion local en el host y sin asistencia de malla.
- Encaje en GPU de consumo: no confirmado por el autor con cifras de VRAM. En funcion de la huella de 16,98 GB, cualquier GPU con al menos ese espacio disponible seria candidata, pero no se publica lista de GPUs validadas.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli), version del 2026-10-06 o posterior; las listas de sigmas personalizadas requieren el commit c150a6b o posterior (validacion upstream en 36f1b1a). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La card no publica tiempos por imagen ni rendimiento en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxImage-Key (este paquete) | 7.115.124.736 en denoiser (mas encoder Qwen3-VL-8B y VAE) | no disponible | LPIPS 0,037 frente a BF16 del denoiser; sin benchmarks publicos | qwen-research (denoiser/VAE) + Apache-2.0 (encoder) | Publico en Hugging Face |
| Qwen/Qwen-Image-2.1-Turbo (upstream) | aproximadamente 7B (denoiser Turbo) | no disponible | Referencia BF16; sin tabla de benchmarks en la informacion disponible | Qwen Research License | Publico en Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF (upstream de denoiser) | aproximadamente 7B | no disponible | Conversiones GGUF Q8_0; misma referencia LPIPS 0,037 | Qwen Research License | Publico en Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF (upstream de encoder) | Qwen3-VL-8B | no disponible | Sonda de 45 prompts sin cambios de salida en imagenes | Apache-2.0 | Publico en Hugging Face |

Los tres modelos comparables son las fuentes upstream a partir de las cuales THOX empaqueta este paquete; no se dispone de comparativa con modelos texto-a-imagen de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el denoiser y el VAE estan bajo Qwen Research License Agreement (2026-09-20), que restringe el uso a fines no comerciales. El uso comercial exige una licencia comercial independiente de Qwen. El encoder es Apache-2.0.
- Uso comercial en dispositivos THOX: los autores declaran que estas variantes son artefactos internos de I+D y no estan autorizadas para envio comercial en dispositivos THOX hasta que exista la licencia comercial correspondiente.
- Propiedad de los pesos: THOX no reclama propiedad sobre los pesos; son conversiones y ediciones de terceros (AtomicChat, Qwen, Comfy-Org).
- Propiedad "uncensored": la card precisa que el pipeline stock de Qwen-Image no incluye filtro de contenido y que la edicion de abliteracion no modifica categorias de imagen; en la sonda de 45 prompts de AtomicChat, cero prompts cambiaron de resultado. No debe interpretarse como una capacidad de generacion ampliada en imagenes.
- Riesgo de alucinacion visual y artefactos: no se publican evaluaciones de fidelidad al prompt ni tasas de fallo en imagenes; la unica metrica de degradacion por cuantizacion es LPIPS 0,037 (Q8_0 frente a BF16) y desplazamiento de imagen 0,031.
- Contexto e idiomas: no hay datos de longitud de contexto ni de idiomas soportados para el pipeline o el encoder editado.
- Dependencia de version del motor: el uso de listas de sigmas personalizadas exige stable-diffusion.cpp en el commit c150a6b o posterior (build del 2026-10-06 o posterior); versiones anteriores no ejecutaran el calendario Turbo correctamente.
- Funciones ausentes en el paquete: los archivos mmproj para edicion y entrada de vision no estan incluidos; deben obtenerse upstream si se necesitan.
- Cambio de visibilidad: la model card indica que el repositorio es publico desde el 2026-12-23, aunque el texto original lo describia como privado o interno; las condiciones de uso y licencia siguen siendo las indicadas.
- Rendimiento en produccion: no se publican latencias, throughput ni pruebas de carga; cualquier despliegue en produccion requerira medicion propia.
- No es un modelo de chat en esta configuracion: aunque el encoder sea Qwen3-VL-8B-Instruct, el artefacto esta configurado para texto-a-imagen mediante SD-CLI; no hay garantia de soporte de tool calling ni de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Key
- Licencia Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base (denoiser): https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base (encoder): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Upstream denoiser GGUF: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Upstream encoder editado GGUF: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Upstream VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Motor stable-diffusion.cpp: no se proporciona URL en la informacion disponible (requiere build del 2026-10-06 o posterior, commit c150a6b o posterior; validacion upstream en 36f1b1a)
