# Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Tenstorrent-Tensix es una preparacion de pesos del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, adaptada por Xylolabs para su ejecucion en NPUs Tenstorrent Tensix. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los operandos del modelo base a formatos adecuados para el hardware Tensix, manteniendo la semantica original del modelo de transcripcion.

El modelo base es un sistema de speech recognition de CohereLabs con arquitectura encoder-decoder de 48 capas en el encoder y 8 en el decoder, con soporte para 14 idiomas que incluyen coreano, ingles, japones, chino, aleman, espanol, frances, italiano, portugues, arabe, neerlandes, polaco, vietnamita y griego. Esta version empaqueta los operandos en BFP8 (valores exactos almacenados en BF16), BF16 nativo y operandos estaticos en FP32.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de ASR en aceleradores alternativos a GPU, con un cargador de componentes en streaming que permite cargar capas individuales sin residentar todo el modelo en memoria. El repositorio ocupa 4,3 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (48 capas encoder, 8 capas decoder), con subsampling, head y alignment |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (valores exactos en BF16), BF16 nativo, FP32 estatico |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes por capa) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-2.0: un transformer encoder-decoder orientado a reconocimiento automatico del habla, con 48 capas en el encoder y 8 en el decoder, mas componentes de frontend, subsampling, head, alignment y 9 buckets de frames. La model card de esta conversion menciona detalles de preparacion que condicionan la integracion: BatchNorm plegado, escalado residual Macaron de 0,5 plegado, permutacion pairwise de query/key para RoPE y subsampling nativo en BF16. Estos detalles indican que el modelo base emplea RoPE y bloques tipo Macaron en el encoder.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion no los documenta y remite al release del modelo base. La innovacion tecnica de esta version es el empaquetado de operandos para Tensix: 546 operandos en BFP8 (con valores exactos conservados en BF16), 942 operandos nativos en BF16 y 44 operandos estaticos en FP32, junto con un cargador en streaming (`load_components.py`) que permite iterar componentes individuales con PyTorch y safetensors.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 14 idiomas: coreano, ingles, japones, chino, aleman, espanol, frances, italiano, portugues, arabe, neerlandes, polaco, vietnamita y griego.
- Procesamiento de audio con frontend y subsampling integrados en los componentes empaquetados.
- Alineacion temporal mediante el componente de alignment incluido.
- Procesamiento por buckets de frames (9 buckets), lo que sugiere gestion de distintas duraciones de audio.
- Ejecucion en NPUs Tenstorrent Tensix mediante operandos preparados para dicho hardware.
- Carga selectiva de componentes en streaming, lo que permite trabajar con capas individuales sin cargar el modelo completo.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones multilingues: el soporte de 14 idiomas permite procesar audio de equipos distribuidos y generar actas en el idioma original o traducidas aguas abajo, con el modelo ejecutandose en NPUs Tensix para reducir dependencia de GPU.
- Subtitulado automatizado de video: los 9 buckets de frames y el componente de alignment facilitan la generacion de subtitulos con marcas temporales, adecuado para pipelines de postproduccion.
- Atencion al cliente con analisis de llamadas: transcripcion de grabaciones de call center para extraer texto indexable y alimentar sistemas de analitica, aprovechando el soporte de espanol, ingles, portugues, frances e italiano.
- Documentacion clinica por dictado: transcripcion de notas de voz en entornos donde se prefiere hardware dedicado (Tensix) frente a GPU, con la ventaja de que el modelo es Apache 2.0 y puede desplegarse on-premise.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva, usando el cargador en streaming para ajustar el consumo de memoria segun el hardware disponible.
- Investigacion en ASR multilingue: el empaquetado por componentes y el cargador en streaming permiten inspeccionar capas individuales del encoder y decoder para experimentos de interpretabilidad o fine-tuning parcial.
- Procesamiento por lotes en entornos sin GPU: al estar preparado para Tensix, encaja en servidores con aceleradores Tenstorrent donde no se dispone de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta preparado para NPUs Tenstorrent Tensix, no para GPU convencional.
- GPU recomendadas: no aplica para esta conversion; el modelo base podria ejecutarse en GPU, pero esta version esta empaquetada para Tensix.
- Cabe en consumer GPU: no aplica directamente; el repositorio ocupa 4,3 GB, pero los operandos estan preparados para Tensix.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el cargador `load_components.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Tenstorrent-Tensix | no disponible | no disponible | 14 | Apache 2.0 | Tenstorrent Tensix |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 | Apache 2.0 | GPU/CPU generico |
| Whisper large-v3 (referencia de categoria) | no disponible en esta ficha | no disponible | multilingue | MIT | GPU/CPU |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a aspectos de licencia, idiomas y hardware objetivo.

## Limitaciones y advertencias

- Esta version esta empaquetada especificamente para NPUs Tenstorrent Tensix; no es directamente ejecutable en GPU o CPU sin un adaptador de integracion.
- Cualquier integracion debe preservar el layout y la preparacion de cada operando: BatchNorm plegado, escalado residual Macaron de 0,5 plegado, permutacion pairwise de query/key para RoPE y subsampling nativo en BF16. Omitir estos detalles produce resultados incorrectos.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con la procedencia y preparacion.
- Al ser una conversion de pesos, su calidad depende del modelo base; no se aportan evaluaciones propias en esta model card.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cargador de componentes: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix/blob/main/components-bfp8/load_components.py
- Licencia: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix/blob/main/LICENSE
