# Xylolabs/dots.scribe-NVFP4

## Resumen

dots.scribe-NVFP4 es una version cuantizada a 4 bits (NVFP4, W4A16) del modelo dots.scribe, desarrollado por dots studio y redistribuido por Xylolabs. dots.scribe resuelve un problema concreto y dificil de la transcripcion automatica: el reconocimiento de voz con multiples hablantes que se solapan (el llamado "efecto cocktail party"), combinando ASR y diarizacion de hablantes en un unico modelo. Sobre el checkpoint original, Xylolabs aplica cuantizacion NVFP4 mediante NVIDIA ModelOpt, reduciendo el repositorio de 63,4 GB a 20,47 GB.

El modelo se apoya en la arquitectura `qwen3_omni_moe` (un transformer Mixture-of-Experts multimodal), por lo que hereda una ventana de contexto amplia y un diseno pensado para entrada de audio y generacion de texto. La cuantizacion mantiene en BF16 el encoder de audio, los embeddings y la capa de salida, mientras que el resto de los pesos se redondea a 4 bits con activaciones en 16 bits (W4A16).

Es relevante ahora porque demuestra que un modelo ASR multi-hablante de gran contexto puede ejecutarse en un unico acelerador de gama alta con una degradacion de calidad medida y acotada (KL medio de 0,0252 frente a BF16 y 93,15 % de coincidencia top-1 sobre 160 bloques de texto de 512 tokens). El modelo base declara 91,9 % de recall sostenido en solapamiento y 5,4 % de DER en el conjunto ciego CHiME-8 NOTSOFAR-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_omni_moe` (transformer Mixture-of-Experts multimodal) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nominal; la model card menciona una cache de 40.960 tokens para una peticion |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) con esquema W4A16; encoder de audio, embeddings y capa de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 ficheros de pesos; repo de 20,5 GB) |

Otros datos tecnicos: modelo base `dots-studio/dots.scribe` (revision `bb1f044bdc`), cuantizado con NVIDIA ModelOpt; pipeline `automatic-speech-recognition`; libreria `transformers`; formatos de salida JSON, RTTM, SRT y VTT; tamano en disco reducido de 63,4 GB a 20,47 GB (20,7 GB en GPU).

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_omni_moe`, es decir, un transformer con capas Mixture-of-Experts y soporte multimodal (audio y texto). El modelo recibe audio y produce transcripciones con marcas de hablante, ademas de salidas estructuradas (JSON, RTTM, SRT, VTT). En la version de Xylolabs se cuantizan a 4 bits los pesos de los bloques transformer, manteniendo el encoder de audio, los embeddings y la capa de salida en BF16 para no degradar la parte de procesamiento acustico. La configuracion `config.json` selecciona W4A16 (pesos en 4 bits, activaciones en 16 bits); existe tambien una variante experimental W4A4 en los datos de precision.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion se ha evaluado frente al modelo BF16 en PyTorch sobre un NVIDIA H200, midiendo divergencia KL y coincidencia top-1 sobre 160 bloques de 512 tokens de tres textos (WikiText-2, Chat y un conjunto held-out): el esquema W4A16 obtiene un KL medio de 0,0252 y un top-1 del 93,15 %, frente a 0,0544 y 89,64 % del esquema W4A4. La model card menciona que el checkpoint fue sustituido el 29 de diciembre de 2026 para corregir un problema de carga con vLLM 0.32.0, compartiendo una unica escala entre las capas que vLLM fusiona.

## Capacidades

- Transcripcion automatica de voz (ASR) de alta precision, orientada a escenarios con varios hablantes.
- Diarizacion de hablantes integrada en el propio modelo, con deteccion de voz solapada de alto recall (91,9 % de recall sostenido en solapamiento segun el modelo base).
- Generacion de transcripciones en multiples formatos estructurados: JSON, RTTM (para diarizacion), SRT y VTT (subtitulos).
- Capacidad multimodal audio-texto derivada de la arquitectura `qwen3_omni_moe`, con encoder de audio en BF16.
- Manejo de clips largos: la cache de una peticion de 40.960 tokens ocupa 4,0 GB en GPU.
- Integracion con servidores compatibles con OpenAI/vLLM (`dots.scribe-serve`), pensado para despliegue en produccion.
- No hay informacion disponible sobre tool calling, comportamiento agentico, capacidades de vision, modo thinking ni soporte multilingue explicito.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo detecta hablantes y solapamientos, y exporta la salida en JSON o RTTM, lo que permite asignar frases a cada participante sin post-procesar con un diarizador externo.
- Generacion de subtitulos para video: la salida directa en SRT y VTT, con la ventana de contexto de 40.960 tokens, permite procesar episodios o sesiones completas en una sola peticion y mantener coherencia de hablantes a lo largo del contenido.
- Atencion al cliente y grabaciones de contact center: soporta conversaciones de varios interlocutores con turnos solapados, un caso habitual en que los sistemas ASR convencionales degradan la precision.
- Documentacion clinica o legal: transcripcion de consultas y vistas con identificacion de hablante, util para generar registros con atribucion de intervenciones.
- Generacion de conjuntos de datos para investigacion: la exportacion en RTTM y JSON facilita construir corpus anotados de hablante y tiempo a partir de audio propio.
- Despliegue en servidor propio de bajo coste: al reducir el peso a 20,47 GB, un unico acelerador de 40-80 GB puede servir el modelo sin cluster, con un rendimiento medido de 329 s de audio transcritos en 29 s sobre H200.
- Sincronizacion de contenido audiovisual multilingue (a nivel de formato): la salida SRT/VTT se integra en pipelines de publicacion, aunque no hay datos sobre idiomas soportados.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a BF16 (160 bloques de 512 tokens, tres textos, PyTorch, un NVIDIA H200):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| **Xylolabs NVFP4 (W4A16)** | 20,47 GB | 0,0314 | 0,0247 | 0,0196 | 0,0252 | 93,15 % |
| Mismos pesos, activaciones 4 bits (W4A4) | 20,47 GB | 0,0672 | 0,0491 | 0,0470 | 0,0544 | 89,64 % |

Resultados del modelo base declarados en la model card:

| Metrica | Valor |
|---|---|
| Recall sostenido en solapamiento | 91,9 % |
| DER en CHiME-8 NOTSOFAR-1 (ciego) | 5,4 % |

Rendimiento de inferencia: un NVIDIA H200 transcribio 329 segundos de audio en 29 segundos procesando un clip tras otro. No se han publicado en la informacion disponible tablas con MMLU, HumanEval o GSM8K, que no corresponden a la tarea principal del modelo.

## Requisitos de hardware

- Peso en GPU: 20,7 GB. Cache de una peticion de 40.960 tokens: 4,0 GB. La model card indica que, con los buffers de vLLM, una GPU de 24 GB es insuficiente.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia), serie H100/H200 y aceleradores con 40 GB o mas de VRAM. No cabe en RTX 4090 (24 GB) segun las cifras publicadas.
- No hay datos sobre cuantizaciones adicionales (GGUF, GPTQ) que permitan ejecutar en GPU de consumo.
- Despliegue: servidor propio `dots.scribe-serve` sobre vLLM 0.32.0, Python 3.12, Linux, con CUDA 12.9 y PyTorch 2.13. El cliente `dots.scribe` envia audio y pide salida en SRT, JSON o RTTM.
- Formatos alternativos publicados por el mismo autor: MLX 8 bits (Apple silicon) y Tenstorrent Tensix (Blackhole/Wormhole).
- Latencia/throughput medidos: 329 s de audio en 29 s en una H200 (aproximadamente 11x tiempo real), procesando clip a clip.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Metrica ASR/diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-NVFP4 (este) | 20,47 GB en disco | cache de 40.960 tokens por peticion | KL medio 0,0252 frente a BF16; 93,15 % top-1 | Apache 2.0 | Hugging Face, servidor dots.scribe + vLLM |
| dots-studio/dots.scribe (BF16) | 63,4 GB | no disponible | 91,9 % recall en solapamiento; 5,4 % DER en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face, demo interactiva |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/dots.scribe-MLX-8bit | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con sistemas ASR/diarizacion de otros proveedores.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: 0,0252 de KL medio y 93,15 % de top-1 frente a BF16; no es lossless.
- Los pesos estan modificados respecto al original (redondeados a 4 bits). Los ficheros se sustituyeron el 29 de diciembre de 2026 porque vLLM 0.32.0 no cargaba la version anterior.
- Requiere GPU de 24 GB o mas: no ejecutable en tarjetas de consumo tipo RTX 4090 con los datos publicados.
- Riesgo de alucinacion en ASR: no hay tasas de word error rate publicadas en la informacion disponible para el modelo cuantizado, por lo que conviene validar en el dominio antes de produccion.
- No hay informacion sobre idiomas soportados; no se puede asumir multilingue.
- No hay datos sobre sesgos, robustez a ruido o calidad en acentos concretos.
- Licencia Apache 2.0 con NOTICE de modificaciones; el proyecto de Xylolabs es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc. (Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas).
- El despliegue recomendado atado a una version concreta de vLLM (0.32.0), CUDA 12.9 y PyTorch 2.13; cambios de version pueden romper la carga.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/dots.scribe-NVFP4
- Modelo base BF16: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8 del modelo base: https://huggingface.co/dots-studio/dots.scribe-fp8
- Coleccion dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Version MLX 8 bits: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Repositorio y servidor del modelo: https://github.com/studio-dots-ai/dots.scribe
- Repositorio de referencia vLLM: https://github.com/vllm-project/vllm
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/dots.scribe-nvfp4/
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Sitio de dots studio: https://studio.dots.ai/
