# sand-ai/MAGI-2

## Resumen

MAGI-2 es un modelo de generacion conjunta de video y audio desarrollado por sand-ai. Se distribuye como un transformer de difusion con arquitectura de mezcla de expertos (MoE) de 482.000 millones de parametros totales, de los cuales unos 27.000 millones estan activos por token. Genera video con su banda sonora en una sola pasada a partir de un prompt de texto (T2V), de un prompt mas una imagen de primer fotograma (I2V) o de un prompt acompanado de imagenes, videos y audio de referencia (R2V).

El modelo produce salidas de 540p o 720p a 25 o 12,5 fps con audio estereo a 44,1 kHz, directamente a esa resolucion y sin guia libre de clasificador (CFG), con 16 pasos de desruido. Su relevancia radica en que unifica la generacion de video y audio en una unica secuencia de tokens compartida sobre un eje temporal comun, lo que evita pipelines separados de sincronizacion audiovisual.

El repositorio contiene unicamente los pesos del transformer (unos 965 GB en bf16); la inferencia requiere componentes adicionales (decoder de video, encoder de texto Qwen3.5-27B, VAE de video Wan2.2 y VAE de audio εar-VAE) y un minimo de 8 GPU con unos 240 GB de memoria cada una, lo que lo situa fuera del alcance de hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con mezcla de expertos (MoE); 40 capas, hidden size 6144 |
| Parametros totales | 482.259.460.480 (482B) |
| Parametros activos | Aproximadamente 27B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia propia, no comercial gratuita) |
| Formato de pesos | safetensors (41 shards, `model.safetensors.index.json`), bf16, ~965 GB |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusion de 40 capas con hidden size de 6144. Las capas 2 a 37 son capas MoE con 256 expertos por cabeza, de los que 8 estan activos por token; las dos primeras y las dos ultimas capas son densas. Los tokens de video, audio y texto comparten una unica secuencia colocada sobre un eje temporal comun, lo que permite generar imagen y sonido de forma conjunta y sincronizada en el mismo proceso de difusion.

La generacion se realiza en 16 pasos de desruido sin guia libre de clasificador y directamente a la resolucion final (540p o 720p, 25 o 12,5 fps, audio estereo a 44,1 kHz). El modelo se apoya en componentes externos: un encoder de texto Qwen3.5-27B, un VAE de video (Wan2.2-TI2V-5B) para codificar el primer fotograma y las referencias, un VAE de audio (εar-VAE, `ear_vae_44k.pyt`) y un decoder de video propio (MAGI-2-TurboVAED). No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de video con audio sincronizado en una sola pasada.
- Text-to-video (T2V) a partir de un prompt textual.
- Image-to-video (I2V) a partir de un prompt y una imagen de primer fotograma.
- Referencia-a-video (R2V) a partir de un prompt mas imagenes, videos y audio de referencia.
- Generacion de audio estereo a 44,1 kHz integrada en la misma secuencia de tokens que el video.
- Salida directa a 540p o 720p a 25 o 12,5 fps sin postprocesado de reescalado.
- Muestreo en 16 pasos sin classifier-free guidance.
- No se han documentado en la informacion disponible capacidades de tool calling, uso de agentes, modo de razonamiento ni soporte multilingue explicito.

## Casos de uso

- Produccion audiovisual para animaticos y prevision de escenas: el modelo genera video y audio sincronizados en una sola inferencia, lo que permite obtener borradores con sonido sin encadenar generadores de imagen y audio independientes.
- Creacion de contenido a partir de una imagen estatica (I2V): util para animar fotografias, ilustraciones o fotogramas clave manteniendo el aspecto de la imagen de partida mediante el VAE de video Wan2.2.
- Edicion y continuacion con referencias (R2V): el modelo acepta imagenes, videos y audio de referencia junto al prompt, lo que sirve para mantener coherencia de estilo, personaje o banda sonora en clips derivados.
- Prototipado creativo en proyectos de codigo abierto sin animo de lucro: la licencia permite uso gratuito para aprendizaje personal, trabajo creativo, docencia sin animo de lucro, investigacion academica y proyectos de codigo abierto no comerciales.
- Investigacion academica en generacion audiovisual conjunta: la arquitectura MoE con tokens de video, audio y texto en una secuencia temporal comun es un objeto de estudio para tecnicas de difusion multimodal.
- Generacion de clips promocionales o de prueba en fase de evaluacion interna solo si se dispone de licencia comercial escrita: cualquier uso por parte de organizaciones con animo de lucro, incluida la evaluacion interna, requiere autorizacion de sand-ai.
- Demostraciones de servicio alojado (hosting de MAGI-2 para terceros): tecnicamente viable con el despliegue de 8 GPU, pero sujeto a licencia comercial especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferencia con 8 GPU, cada una con aproximadamente 240 GB de memoria. Cada GPU aloja unos 146 GB del transformer en bf16 y el pico se situa en torno a 195 GB por GPU.
- GPUs de 80 GB o 141 GB no pueden alojar los pesos.
- No cabe en GPU de consumo (RTX 4090, 5090, etc.) ni en configuraciones de una o dos GPU de datacenter.
- Opciones de despliegue: `torchrun` con 8 procesos (`--nproc_per_node=8 inference/pipeline/entry.py`), imagen Docker oficial y script de setup en el repositorio de codigo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Componentes adicionales a descargar: decoder de video TurboVAED (0,4 GB), encoder de texto Qwen3.5-27B (56 GB), VAE de video Wan2.2 (2,8 GB) y VAE de audio (0,6 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos suficientes sobre modelos comparables en la informacion disponible para elaborar una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MAGI-2 | 482B totales, ~27B activos | No disponible | MAGI Model Community License v1.0 | T2V, I2V, R2V, audio integrado |
| Alternativas | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no comercial: cualquier uso comercial, incluida la evaluacion interna por parte de una organizacion con animo de lucro y el hosting de MAGI-2 para terceros, requiere licencia escrita separada de sand-ai.
- Prohibicion de entrenamiento de terceros: los pesos y las salidas no pueden usarse para entrenar, afinar o destilar otros modelos sin permiso escrito. Los fine-tunes, LoRA y cuantizaciones de MAGI-2 estan permitidos solo para fines no comerciales.
- Redistribucion: obligatorio conservar LICENSE y NOTICE, marcar los archivos modificados, nombrar los derivados como basados en MAGI y propagar las mismas restricciones.
- Politica de uso aceptable: todo uso queda sujeto al anexo 1 de la licencia.
- Componentes externos con licencias propias: Qwen3.5-27B, Wan2.2 VAE y εar-VAE no estan incluidos en el repositorio y se rigen por las licencias de sus autores.
- Requisitos de hardware extremos: 8 GPU de ~240 GB; inviable en hardware de consumo o en GPU de 80/141 GB.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son aplicables como en cualquier modelo generativo de difusion.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Precision: los pesos publicados estan en bf16; no se ofrecen versiones cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sand-ai/MAGI-2
- Codigo de inferencia: https://github.com/SandAI-org/MAGI-2
- Decoder de video TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Encoder de texto: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio: https://huggingface.co/earlab/EAR_VAE
- Contacto de licencias: opensource@sand.ai
