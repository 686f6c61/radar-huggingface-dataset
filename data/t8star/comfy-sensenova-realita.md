# t8star/Comfy-SenseNova-Realita

## Resumen

Comfy-SenseNova-Realita es un empaquetado de pesos para ComfyUI y Realita Studio del modelo SenseNova-Realita V1.0, un sistema de generacion de video con audio (image-to-video y audio-to-video) desarrollado por SenseNova/LightX2V y redistribuido por el usuario t8star. No es un modelo de lenguaje, sino un pipeline de difusion video-audio con un transformador (DiT) de 33.122.992.896 parametros, un text encoder, un VAE de video y un audio VAE.

Su relevancia radica en que facilita el despliegue en equipos de consumo: el paquete incluye una base GGUF Q4_0 (unos 41,12 GB), variantes FP8, y pesos "TensorCore" convertidos a NVFP4 e INT8 pensados para GPUs RTX 50 (Blackwell). Ademas ofrece nodos nativos para ComfyUI y una aplicacion (Realita Studio), con soporte de generacion de video con audio a partir de texto, conduccion por grabacion de audio y clonado/condicionamiento por timbre de referencia.

El modelo soporta chino (zh) e ingles (en) y se distribuye bajo la licencia comunitaria minimax-h3-community-license-agreement, no abierta en sentido OSI, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion DiT (transformer) con text encoder, VAE de video y audio VAE; generacion conjunta de video y audio |
| Parametros totales | 33.122.992.896 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_0, Q6_K, Q8_0), FP8, BF16, NVFP4, INT8 (ConvRot) para VAE/DiT |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | minimax-h3-community-license-agreement (`other`) |
| Formato de pesos | safetensors (sharded y single file), GGUF |

## Arquitectura y entrenamiento

El paquete se base en SenseNova-Realita V1.0 (sensenova/SenseNova-Realita-V1.0), con cuantizaciones publicadas por LightX2V (FP8 y GGUF) y conversiones adicionales de t8star. La arquitectura corresponde a un modelo de difusion con un transformador de imagen/video (DiT), denotado en el repositorio como `transformer_realita`, acompañado de un text encoder (14 shards en el caso del text encoder safetensors), un VAE de video y un `audio_vae` dedicado a la sintesis de audio. Esto permite generar video con pista de audio de forma conjunta, o bien usar una grabacion de audio como entrada (audio-to-video).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Si esta documentado que las variantes "TensorCore" se obtienen mediante conversion de precision (NVFP4, INT8 ConvRot) para aprovechar kernels acelerados en GPUs Blackwell (RTX 50) y que hay una ruta de cuantizacion con `comfy-kitchen` (version probada 0.2.43) para cargar NVFP4/INT8.

## Capacidades

- Generacion de video con audio (text-to-video con sonido) y video a partir de una imagen (image-to-video).
- Audio-to-video: conduccion del video por una grabacion de audio, con soporte de referencia de timbre.
- Integracion nativa con ComfyUI mediante nodos y con la aplicacion Realita Studio, compartiendo los mismos pesos.
- Carga de cuantizaciones GGUF (Q4_0, Q6_K, Q8_0) y de pesos TensorCore NVFP4/INT8 con seleccion explicita del parametro `precision`.
- Idiomas de prompting: chino e ingles.
- No es un modelo de texto, por lo que no ofrece tool calling, agentes, razonamiento multi-paso ni matematicas en el sentido de un LLM.

## Casos de uso

- Creacion de clips cortos con audio en local: usar la base GGUF Q4_0 (unos 41,12 GB) para generar videos desde texto o imagen con pista de audio, sin depender de servicios en la nube.
- Postproduccion en ComfyUI: integrar los nodos de Realita en flujos existentes para añadir movimiento y sonido a imagenes clave o storyboards.
- Doblaje/generacion guiada por voz: emplear la ruta audio-to-video con una grabacion de referencia para producir videos que respondan al ritmo y al timbre del audio.
- Prototipado en tiempo real con RTX 50: usar `NVFP4+INT8_VAE` (13,26 GB sobre base Q4_0) para reducir huella de memoria y acelerar la iteracion en Blackwell.
- Educacion y demostraciones: ejecutar la demo offline de un solo archivo (que incluye cargador y tres pesos) para presentar la generacion video-audio sin instalacion compleja.
- Conduccion por audio en publicidad: generar variantes de un mismo video con distintos tonos/ritmo usando pistas de audio de referencia.
- Estudio de investigacion sobre difusion conjunta de video y audio: comparar cuantizaciones (Q4_0, FP8, INT8) y precisions en un mismo flujo para evaluar calidad frente a coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): no disponible como cifra oficial; la base GGUF Q4_0 ocupa unos 41,12 GB en disco y los pesos TensorCore single file ocupan 10,84 GB (DiT NVFP4), 19,28 GB (DiT INT8) y 2,42 GB (VAE INT8). No se indica cuantos GiB de VRAM requiere el proceso en ejecucion.
- GPUs recomendadas: NVFP4 requiere arquitectura Blackwell o superior (RTX 50). INT8 y GGUF pueden ejecutarse en otras CUDA; no se especifican modelos minimos.
- Cabida en GPU de consumo: solo consta la recomendacion explicita para RTX 50 con NVFP4+INT8_VAE; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: ComfyUI (nodos nativos), Realita Studio, cargador GGUF (compatible con llama.cpp-style) y rutas safetensors/FP8; no se menciona vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-SenseNova-Realita (este repositorio) | 33,1 B (DiT) | no disponible | no publicado | minimax-h3-community-license-agreement | Hugging Face + ComfyUI/Studio |
| SenseNova-Realita V1.0 (`sensenova/SenseNova-Realita-V1.0`) | 33,1 B (base) | no disponible | no publicado | licencia comunitaria (heredada) | Hugging Face |
| `lightx2v/SenseNova-Realita-V1.0-FP8` | 33,1 B (base) | no disponible | no publicado | licencia comunitaria (heredada) | Hugging Face |
| `lightx2v/SenseNova-Realita-V1.0-GGUF` | 33,1 B (base) | no disponible | no publicado | licencia comunitaria (heredada) | Hugging Face |

Las tres alternativas son variantes de cuantizacion del mismo modelo base; no se informan resultados comparativos de calidad o rendimiento entre ellas.

## Limitaciones y advertencias

- El modelo es de generacion video-audio: no es un LLM y no soporta razonamiento textual, tool calling ni agentes.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset; el riesgo de alucinacion conceptual y defectos visuales o de audio no esta cuantificado.
- Idiomas limitados a chino e ingles; no se garantiza calidad en castellano.
- La licencia minimax-h3-community-license-agreement impone restricciones; revisar el texto de la licencia antes de uso comercial o redistribucion.
- El empaquetado requiere seguir rutas de directorios estrictas (`model_directory` debe contener `transformer_realita/config.json`) y versiones concretas (por ejemplo, comfy-kitchen 0.2.43), por lo que errores de colocacion de ficheros impiden la carga.
- NVFP4 solo funciona en Blackwell o superior; en otras GPUs hay que elegir INT8 o GGUF.
- El repositorio es muy grande (431,7 GB); la descarga y gestion de espacio en disco son un punto critico.
- Los pesos de "single file" requieren una base Q4_0 completa; no son sustitutos autonomos sin el parche correspondiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Comfy-SenseNova-Realita
- GitHub del proyecto (T8): https://github.com/T8mars/Comfyui-SenseNova-Realita-T8
- Guia en chino: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.md
- Guia en ingles: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.en.md
- Modelo base SenseNova: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Repositorio GGUF: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Repositorio FP8: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Licencia Minimax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
