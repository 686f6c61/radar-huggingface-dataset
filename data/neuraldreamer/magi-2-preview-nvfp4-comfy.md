# NeuralDreamer/MAGI-2-Preview-NVFP4-Comfy

## Resumen

MAGI-2-Preview-NVFP4-Comfy es un repositorio de empaquetado para ComfyUI de los pesos del modelo de generacion de video MAGI-2 Preview, desarrollado originalmente por SandAI. No se trata de un modelo nuevo ni de un reentrenamiento: es un repack que reune en un unico repositorio el denoiser en cuantizacion NVFP4, el refiner de 1080p, el text encoder Qwen3.5-27B cuantizado en NVFP4 y dos VAE (video y audio), todos con la estructura de carpetas que espera ComfyUI.

El modelo base, sand-ai/MAGI-2-preview, es un sistema de difusion para generacion de video a partir de texto (text-to-video) y de imagen (image-to-video), con capacidad adicional de generacion de audio mediante un VAE dedicado. Esta version concreta esta pensada para ejecutarse en tarjetas NVIDIA de consumo mediante el nodo comfyui-nd-magi2-offload, que descarga capas una a una desde RAM del sistema, permitiendo inferencia en GPUs de 16 GB.

Su relevancia practica radica en que reduce la barrera de entrada para probar un modelo de video de gran tamano en hardware asequible, aunque con las limitaciones propias de una version preview y de una cuantizacion agresiva a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (denoiser + refiner) con text encoder Qwen3.5-27B y VAE de video y audio; arquitectura interna no detallada |
| Parametros totales | No disponible (el denoiser NVFP4 ocupa 71,8 GB; el refiner bf16, 13,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (denoiser y text encoder), bf16 (refiner) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 para preview, refiner, VAE de video y text encoder; Stability AI Community License para el VAE de audio |
| Formato de pesos | safetensors (layout ComfyUI) |
| Tamano del repositorio | 107,8 GB |
| Modelo base | sand-ai/MAGI-2-preview |
| Pipeline | text-to-video (tambien image-to-video segun tags) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Por la estructura de ficheros se deduce un pipeline de difusion compuesto por: un denoiser principal cuantizado en NVFP4 (71,8 GB), un refiner en bf16 para salida 1080p (13,5 GB), un text encoder Qwen3.5-27B cuantizado en NVFP4 con NVIDIA ModelOpt, un VAE de video de la familia Wan 2.2 y un VAE de audio derivado de stable-audio-open-1.0.

No se ha realizado ningun entrenamiento ni ajuste en este repositorio: todos los pesos proceden de terceros (colinb83, berkerdooo, Comfy-Org y SandAI). La unica modificacion propia es el empaquetado de los shards del text encoder en un unico safetensors y el renombrado del VAE de audio. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante el pipeline de difusion.
- Generacion de video a partir de imagen (image-to-video), segun los tags del repositorio.
- Generacion de audio asociada al video mediante el VAE de audio de Stable Audio Open.
- Refinado a resolucion 1080p mediante el modulo refiner.
- Ejecucion por streaming de capas (offload) con el nodo comfyui-nd-magi2-offload, que permite inferencia en GPUs de 16 GB con suficiente RAM de sistema.
- Integracion nativa en ComfyUI mediante nodos dedicados (ND MAGI-2 Text Encode, ND MAGI-2 Audio Decode).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Creacion de clips de video cortos a partir de prompts textuales en flujos de trabajo ComfyUI: el denoiser NVFP4 y el refiner permiten generar y escalar a 1080p dentro del mismo grafo de nodos, sin salir del entorno ComfyUI.
- Prototipado rapido de ideas visuales para produccion audiovisual: la version preview y la cuantizacion NVFP4 reducen los requisitos de VRAM, lo que facilita iterar sobre prompts y estilos antes de comprometerse con una generacion a mayor calidad.
- Animacion de imagenes fijas (image-to-video): util para convertir ilustraciones, fotos de producto o storyboards en clips animados breves.
- Generacion de video con audio sincronizado: el VAE de audio de Stable Audio Open permite producir una pista sonora junto al video en el mismo pipeline, adecuado para demos y contenido social.
- Evaluacion e investigacion de modelos de difusion de video: el repositorio ofrece todos los componentes necesarios para reproducir el pipeline en un entorno local, lo que sirve para estudiar el comportamiento de la cuantizacion NVFP4 en modelos de video.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias al offload por capas, un equipo con 16 GB de VRAM y RAM de sistema abundante puede ejecutar el modelo, lo que habilita pruebas en entornos sin GPUs de datacenter.
- Integracion en pipelines de generacion de contenido automatizada dentro de ComfyUI, encadenando el text encoder Qwen3.5 con los nodos de decodificacion de video y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El denoiser NVFP4 pesa 71,8 GB y el refiner bf16 13,5 GB, pero el offload por capas permite ejecutar el preview en una GPU NVIDIA de 16 GB si el equipo dispone de RAM de sistema suficiente.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que funciona en tarjetas NVIDIA de 16 GB; para ejecucion sin offload serian necesarias GPUs con mucha mas VRAM (no cuantificada).
- Cabe en GPU de consumo: si, en GPUs NVIDIA de 16 GB o superiores, siempre que se use el nodo de offload y haya RAM de sistema abundante.
- Opciones de despliegue: ComfyUI con el nodo comfyui-nd-magi2-offload; los pesos estan en layout ComfyUI y se cargan con los nodos Load Diffusion Model, ND MAGI-2 Text Encode y ND MAGI-2 Audio Decode. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio menciona el modelo base sand-ai/MAGI-2-preview (version original en bf16, cientos de gigabytes) y el repositorio colinb83/MAGI-2-preview-NVFP4 del que proceden el denoiser y el refiner; no se ofrecen metricas comparativas entre ellos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Preview-NVFP4-Comfy | No disponible | No disponible | No disponible | Mixta (Apache-2.0 + Stability AI Community License) | Hugging Face, 107,8 GB |
| sand-ai/MAGI-2-preview | No disponible | No disponible | No disponible | No disponible | Hugging Face, bf16, cientos de GB |
| colinb83/MAGI-2-preview-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es una version preview, no el modelo insignia MAGI-2 posterior; la calidad y las capacidades pueden ser inferiores a las de la version final.
- La cuantizacion NVFP4 del denoiser y del text encoder puede introducir perdida de calidad frente a los pesos bf16 originales; no se documenta el impacto medido.
- La licencia es mixta y no uniforme: el VAE de audio queda bajo la Stability AI Community License, con restricciones propias que deben revisarse antes de uso comercial.
- El repositorio no incluye los ficheros del tokenizer; depende del paquete de nodos comfyui-nd-magi2-offload para el tokenizer de Qwen3.5.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- El tamano del repositorio (107,8 GB) y la necesidad de RAM de sistema abundante para el offload suponen un requisito logistico importante.
- El autor declara explicitamente que no es el autor de la cuantizacion NVFP4 ni del modelo original; este repositorio solo empaqueta pesos de terceros.
- No esta afiliado a SandAI, Stability AI, Alibaba Cloud/Qwen, Wan, NVIDIA, colinb83 ni berkerdooo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralDreamer/MAGI-2-Preview-NVFP4-Comfy
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Codigo original: https://github.com/SandAI-org/MAGI-2-preview
- Repositorio de la cuantizacion NVFP4: https://huggingface.co/colinb83/MAGI-2-preview-NVFP4
- Text encoder Qwen3.5-27B NVFP4: https://huggingface.co/berkerdooo/Qwen3.5-27B-NVFP4
- Modelo Qwen3.5-27B original: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video Wan 2.2: https://huggingface.co/Comfy-Org/Wan-2.2
- VAE de audio Stable Audio Open 1.0: https://huggingface.co/stabilityai/stable-audio-open-1.0
- Licencia del VAE de audio: https://huggingface.co/stabilityai/stable-audio-open-1.0/blob/main/LICENSE.md
- Nodos de ComfyUI: https://github.com/neural-dreamer/comfyui-nd-magi2-offload
