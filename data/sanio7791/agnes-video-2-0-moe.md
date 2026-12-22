# Sanio7791/Agnes-Video-2.0-MoE

## Resumen

Agnes-Video-2.0-MoE es un modelo de generación conjunta de audio y vídeo desarrollado por el usuario Sanio7791, construido a partir del modelo base DaVinci-MagiHuman. Acepta entradas de texto, vídeo y audio, y produce vídeo y audio sincronizados, lo que lo sitúa en la categoría de generadores multimodales de vídeo con audio nativo. Su relevancia radica en la incorporación de bloques SparseMoE (mezcla de expertos dispersa) sobre una arquitectura DiT multimodal de flujo único, junto con un esquema de poda de neuronas consciente de la modalidad (EENP) que permite anchos de inferencia elásticos.

El checkpoint publicado corresponde al estado EENP p60, con dos anchos de inferencia anidados: Quality (65 % de neuronas intermedias) y Fast (40 %, subconjunto de Quality). El modelo sin podar almacena 28.721B parámetros con 15.299B activos. La model card reporta una latencia de 13,641 s para un clip de 5 segundos a 480×272 con 32 pasos de denoising en una NVIDIA B200 usando kernels TIRx, frente a 17,791 s en la ruta PyTorch.

El repositorio ocupa 43,4 GB y se distribuye bajo licencia Apache 2.0. No se incluyen los pesos del codificador de texto ni del VAE, que deben obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT multimodal de flujo único, 40 capas, con bloques SparseMoE en capas 4-35 |
| Parametros totales | 28.721B (sin podar, almacenados) |
| Parametros activos | 15.299B (sin podar, Top-1 routing) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en FP32 segun la evaluacion de latencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt) dividido en `checkpoint_parts/` (ensamblado con `cat`) |

## Arquitectura y entrenamiento

El modelo emplea un transformer de difusion (DiT) multimodal de flujo único con 40 capas. Las redes feed-forward compartidas de las capas 4 a 35 se convierten en bloques SparseMoE con tres expertos y enrutamiento Top-1. El checkpoint publicado es el resultado de un proceso de poda de neuronas consciente de la modalidad (EENP) al 60 %, aplicado sobre vídeo, audio y texto, con anchos elásticos Quality y Fast.

La inferencia elástica usa dos anchos anidados: Quality retiene el 65 % de las neuronas intermedias y Fast el 40 % como subconjunto de alta puntuacion de Quality. Una ejecucion de 32 pasos emplea 8 pasos en Quality y 24 en Fast. Los porcentajes describen el ancho de las neuronas FFN enrutadas, no la fraccion de parametros totales eliminados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto, video y audio como entradas.
- Generacion de audio sincronizado junto con el video.
- Generacion condicionada por texto (los demos publicados son todos text-conditioned).
- Generacion condicionada por video y audio (segun las modalidades de entrada declaradas).
- Inferencia elastica con anchos Quality y Fast para ajustar calidad frente a velocidad.
- Aceleracion mediante kernels TIRx en Blackwell (sm_100).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce clips de 5 segundos a 480×272 con audio en unos 13,6 s en B200, adecuado para iteracion rapida de storyboards con audio integrado.
- Prototipado de escenas para previsualizacion cinematografica: a partir de prompts descriptivos de camara y accion (los demos muestran movimientos de camara y acciones de animales), se generan tomas de referencia antes de la produccion.
- Creacion de contenido para redes sociales: clips cortos con audio sincronizado generados por lotes mediante el ancho Fast para reducir coste por pieza.
- Video a video con audio condicionado: al aceptar video y audio como entrada, permite reestilizar o continuar clips existentes manteniendo la pista sonora.
- Generacion de audio para video: la salida de audio sincronizado evita pipelines separados de video y sonido en aplicaciones de animacion sencilla.
- Investigacion en generacion multimodal eficiente: el checkpoint EENP p60 y los anchos elásticos sirven para estudiar el compromiso calidad-velocidad en MoE dispersos (VBench 2.0 de 0,519 a 0,479 frente al modelo sin podar).

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| VBench 2.0 (sin podar) | 0.519 | 448×256, 4 s, 32 pasos, guidance 2 |
| VBench 2.0 (EENP p60) | 0.479 | 448×256, 4 s, 32 pasos, guidance 2 |
| FVD (sin podar) | 64.267 | 32 clips fijos, 448×256, 5 s, 32 pasos, guidance 2, seed 42 |
| FVD (EENP p60) | 121.012 | mismo conjunto |
| CLIP-Sim (sin podar) | 0.9186 | mismo conjunto |
| CLIP-Sim (EENP p60) | 0.8227 | mismo conjunto |
| Latencia DiT (sin podar) | 26.83 s | H100, FP32, batch 1, media de 128 generaciones de 5 s, sin decodificacion VAE |
| Latencia DiT (EENP p60) | 20.92 s | mismo setup (22,0 % menor, 1,28× speedup) |
| Latencia denoising (EENP p60, TIRx) | 13.641 s | B200, clip 5 s 480×272, 32 pasos, solo denoising |
| Latencia denoising (EENP p60, PyTorch) | 17.791 s | B200, mismo setup (23,33 % de reduccion con TIRx) |

La model card menciona una comparativa con generadores abiertos de video y audio sobre 32 clips Koala, presentada como imagen, pero los valores numericos no estan disponibles en el texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 28.721B parametros almacenados en FP32, el checkpoint completo ronda los 115 GB, por lo que la inferencia en FP32 requiere GPU de centro de datos con memoria muy alta o sharding.
- GPU recomendadas segun la model card: NVIDIA B200 (13,641 s con kernels TIRx en sm_100) y NVIDIA H100 (latencia DiT de 20,92 s en FP32).
- GPU de consumo: no hay datos que indiquen que quepa en GPU consumer; el tamano del checkpoint lo hace inviable en RTX 4090 sin cuantizacion no documentada.
- Opciones de despliegue: script propio `inference_code/infer.sh` con configuracion JSON, variable `TIRX_ELASTIC=1` para los pesos EENP p60 y kernels `tirx_kernels` en Blackwell. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,641 s por clip de 5 s a 480×272 (32 pasos, solo denoising) en B200; 20,92 s de latencia DiT en H100 FP32, batch 1.
- Dependencias externas: codigo OmniVAE (`OMNIVAE_CODE_ROOT`, `OMNIVAE_RELEASE_ROOT`), codificador de texto T5Gemma y pesos VAE obtenidos por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-Video-2.0-MoE (EENP p60) | 28.721B almacenados / 15.299B activos (sin podar) | no disponible | VBench 2.0 0.479 (p60); 0.519 (sin podar) | Apache 2.0 | Hugging Face |
| DaVinci-MagiHuman (base) | no disponible | no disponible | no disponible | no disponible | referenciado como base |
| Generadores abiertos de video y audio (32 clips Koala) | no disponible | no disponible | comparativa en imagen sin valores en texto | no disponible | no disponible |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado es el EENP p60 podado: frente al modelo sin podar, el FVD empeora de 64,267 a 121,012 y CLIP-Sim baja de 0,9186 a 0,8227, con VBench 2.0 de 0,519 a 0,479.
- Los pesos del codificador de texto (T5Gemma) y del VAE no estan incluidos en el repositorio y deben obtenerse por separado.
- Los kernels TIRx requieren GPU Blackwell (sm_100); en otras arquitecturas se usa la ruta PyTorch, mas lenta.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni limites de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias externas (T5Gemma, OmniVAE) pueden tener condiciones propias no detalladas.
- Los demos publicados son clips cortos (5 s) a resolucion baja (480×272 en el benchmark de latencia, 448×256 en evaluacion); no hay datos de resoluciones o duraciones mayores.

## Enlaces

- Hugging Face: https://huggingface.co/Sanio7791/Agnes-Video-2.0-MoE
- Modelo base referenciado: DaVinci-MagiHuman (sin enlace disponible)
- Codificador de texto referenciado: T5Gemma (sin enlace disponible)
- OmniVAE (dependencia de inferencia, sin enlace disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
