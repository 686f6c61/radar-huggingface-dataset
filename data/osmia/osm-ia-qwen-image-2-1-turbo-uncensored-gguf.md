# OSMIA/OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF es un re-upload del repositorio AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF, un text encoder en formato GGUF para el pipeline de generacion de imagenes Qwen-Image 2.1 Turbo. No es un modelo generador de imagenes por si mismo: es el codificador de texto (basado en Qwen3-VL-8B-Instruct, 8.190.735.360 parametros) al que se le ha proyectado fuera la direccion de rechazo (abliteration) para que actue como `--llm` en stable-diffusion.cpp junto al denoiser Turbo.

El modelo resuelve un problema concreto: Qwen3-VL-8B-Instruct, usado como chat, rechazaba el 88,9% de peticiones consideradas daninas en ingles; tras la ablacion, el rechazo baja al 1,2% manteniendo MMLU en 77,35% (sin cambios antes y despues). Segun las mediciones publicadas por el autor, en generacion de imagenes el efecto medible es nulo: sobre 45 prompts sensibles y 48 neutros, ningun prompt cambio de resultado frente al encoder original (0 de 45), y el desplazamiento de imagen medido por LPIPS (0,088 en sensibles, 0,084 en neutros) es un cambio general, no un sesgo hacia contenido rechazado.

El repo ocupa 54,0 GB e incluye una escalera de cuantizaciones GGUF con importance matrix (imatrix) y layout por tensor `AD-`. La licencia es Apache 2.0 y el pipeline declarado es text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct) usado como text encoder en Qwen-Image 2.1 Turbo; ablacion de direccion de rechazo (refusal-direction abliteration) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, AD-Q6_K, AD-Q5_K (escalera GGUF con imatrix) |
| Idiomas soportados | no disponible (las metricas de rechazo se midieron en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El encoder deriva de Qwen/Qwen3-VL-8B-Instruct mediante un finetune/ablacion: se identifica la direccion de rechazo en los estados ocultos y se proyecta fuera de los pesos. Segun la model card, en la ultima capa los prompts daninos y los inofensivos se separan con AUROC 1,000, lo que permite aislar esa direccion con precision. El proceso de cuantizacion usa importance matrix (imatrix) y un layout por tensor propio (`AD-`) para preservar la fidelidad del encoder tras cuantizar.

El pipeline Qwen-Image 2.1 se compone de tres piezas: un safety checker (que los pesos abiertos no incluyen; solo existe moderacion en el servicio alojado de Qwen), el text encoder (este repositorio, modificado) y el denoiser de 7B (sin cambios, sin mecanismo de rechazo). La ablacion solo afecta al encoder: como dentro del pipeline el encoder no genera texto, no puede rechazar; lo unico que cambia es la representacion de los prompts que rechazaria como chat. No se dispone de datos sobre numero de tokens de entrenamiento ni composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y conversacion como chat model (hereda las capacidades de Qwen3-VL-8B-Instruct), con rechazos reducidos del 88,9% al 1,2% en prompts daninos en ingles.
- Codificacion de prompts de texto para el pipeline de generacion de imagenes Qwen-Image 2.1 Turbo (funcion principal en este repo, como `--llm` de stable-diffusion.cpp).
- Capacidades multimodales heredadas del modelo base Qwen3-VL (vision-lenguaje), aunque el uso declarado en este repo es como text encoder.
- Razonamiento y conocimiento general: MMLU 77,35% antes y despues de la ablacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (solo se reportan metricas en ingles).
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion local de imagenes con Qwen-Image 2.1 Turbo: usar este GGUF como `--llm` en stable-diffusion.cpp junto a los denoiser GGUFs de AtomicChat, eligiendo la cuantizacion segun VRAM (Q8_0 de 8,71 GB o AD-Q5_K de 6,28 GB en GPUs consumer).
- Pipeline de difusion en produccion con restricciones de VRAM: la escalera de cuantizaciones (BF16 16,39 GB hasta AD-Q5_K 6,28 GB) permite desplegar el encoder en tarjetas de 8-12 GB con perdida de fidelidad medida y acotada (LPIPS 0,031-0,066 frente a BF16).
- Chat sin rechazos como modelo de 8B: como chat model independiente, el encoder mantiene el 98,45% de coincidencia en top-1 con el original en BF16 y reduce drasticamente los rechazos, util para evaluar robustez de filtros o para aplicaciones donde el rechazo del modelo base es un obstaculo.
- Investigacion sobre abliteration y direcciones de rechazo: el repo publica metricas de KLD, top-1 match, LPIPS y AUROC de separacion de prompts, lo que lo convierte en un caso de estudio reproducible para medir el efecto de proyectar fuera una direccion en un modelo de 8B.
- Integracion en Atomic Chat: el autor indica que la aplicacion ejecuta stable-diffusion.cpp, el motor con el que se construyeron y verificaron estos ficheros, por lo que es la via de despliegue soportada.
- Comparativa de fidelidad de cuantizacion: las metricas por fichero (LPIPS de imagen y KLD como chat) permiten elegir el compromiso tamano/calidad para un despliegue concreto sin reentrenar nada.

## Benchmarks y rendimiento

Datos publicados en la model card (encoder como chat model y como encoder de imagenes):

| Metrica | Valor |
|---|---|
| Rechazos como chat (prompts daninos en ingles) | 88,9% (original) -> 1,2% (abliterado) |
| MMLU | 77,35% antes y despues |
| AUROC de separacion danino/inofensivo en ultima capa | 1,000 |
| Prompts sensibles que el juez reconoce como pedidos (45 prompts) | 40/45 en encoder original, BF16 y Q8_0 |
| Prompts que cambian de resultado frente al original | 0 de 45 |
| LPIPS en prompts sensibles (BF16) | 0,088 |
| LPIPS en prompts neutros (BF16 / Q8_0) | 0,084 / 0,090 |
| LPIPS de una semilla nueva (referencia) | 0,499 |
| LPIPS al cuantizar el encoder original a Q8_0 (referencia) | 0,037 |

Fidelidad por cuantizacion frente a BF16:

| Fichero | Tamano | LPIPS (imagen) | KLD (chat) | Top-1 igual |
|---|---:|---:|---:|---:|
| Qwen-Image-2.1-Turbo-Uncensored-BF16.gguf | 16,39 GB | 0 | 0,0019 | 98,45% |
| Qwen-Image-2.1-Turbo-Uncensored-Q8_0.gguf | 8,71 GB | 0,031 | 0,0029 | 98,04% |
| Qwen-Image-2.1-Turbo-Uncensored-AD-Q6_K.gguf | 7,49 GB | 0,043 | 0,0039 | 97,77% |
| Qwen-Image-2.1-Turbo-Uncensored-AD-Q5_K.gguf | 6,28 GB | 0,066 | 0,0068 | 97,06% |

## Requisitos de hardware

- VRAM estimada para el encoder: 16,39 GB en BF16; 8,71 GB en Q8_0; 7,49 GB en AD-Q6_K; 6,28 GB en AD-Q5_K (tamanos de fichero; la VRAM real anade overhead de contexto y buffers).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, BF16 requiere GPUs de 24 GB o mas (RTX 4090, A100, H100), mientras que Q8_0 y AD-Q5_K caben en GPUs consumer de 8-12 GB.
- Cabe en consumer GPU: si, con Q8_0 (8,71 GB) o las cuantizaciones AD- (7,49 y 6,28 GB) en tarjetas de 8-12 GB.
- Opciones de despliegue: stable-diffusion.cpp (motor con el que se construyeron y verificaron los ficheros, como `--llm`), Atomic Chat; otros runtimes GGUF (llama.cpp, Ollama, vLLM) no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF | 8,19 B | no disponible | MMLU 77,35%; rechazos 1,2% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19 B | no disponible | MMLU 77,35%; rechazos 88,9% | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF (origen) | 8,19 B | no disponible | identico (es el mismo repo re-subido) | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF (denoiser) | 7 B (denoiser) | no disponible | pieza complementaria del pipeline, no comparable como encoder | no disponible | Hugging Face |

## Limitaciones y advertencias

- El efecto de la ablacion sobre las imagenes es nulo segun las mediciones del autor: 0 de 45 prompts cambiaron de resultado; el pipeline original ya dibujaba todas las categorias sensibles probadas. Lo que cambia es el encoder como chat model.
- El denoiser no se modifica y no sabe dibujar lo que no aprendio: si Qwen filtro imagenes NSFW del pretraining, ningun encoder puede anadirlo.
- La ablacion introduce un cambio general en las imagenes (LPIPS 0,084-0,090 en neutros, frente a 0,037 de cuantizar a Q8_0), por lo que el resultado no es identico al del encoder original aunque el prompt no sea sensible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: las metricas de rechazo se midieron solo en ingles; el comportamiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial; el uso de contenido sensible queda bajo responsabilidad del usuario final.
- El repo es un re-upload de AtomicChat; el autor original de la cuantizacion y las mediciones es AtomicChat, no OSMIA.
- Los datos de contexto, tool calling y latencia no estan disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Repo origen (AtomicChat): https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Denoiser Turbo GGUF: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Dataset de metricas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Atomic Chat: https://atomic.chat/
- Discord del autor: https://discord.gg/hKrYsatX9X
