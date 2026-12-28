# Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components

## Resumen
Cohere-Transcribe-03-2026-Tensix-BFP8-Components es una redistribucion de los pesos del reconocedor automatico de voz CohereLabs/cohere-transcribe-03-2026 preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (familias Blackhole y Wormhole). No es un modelo nuevo ni un checkpoint listo para usar con AutoModel: es un paquete de componentes de operadores que reproduce las capas del modelo original en un formato especifico para la pila de Xylolabs.

El paquete contiene el frontend acustico, 48 capas de encoder y 8 capas de decoder junto con la cabeza de salida, distribuidas en 494 operandos BFP8 (valores exactos BFP8 almacenados en BF16), 1.258 operandos BF16 nativos y 135 operandos estaticos en FP32. El repositorio ocupa 4,2 GB.

Su relevancia es de nicho: interesa a quien quiera desplegar transcripcion de voz en hardware Tenstorrent sin pasar por una GPU convencional, y a quien estudie esquemas de cuantizacion en bloque (block floating point, formato bfloat8_b). La licencia Apache 2.0 se hereda del modelo original de Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transcripcion de voz encoder-decoder (cadena de componentes de operadores; 48 capas de encoder y 8 de decoder segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores BFP8 exactos guardados en BF16), BF16 nativo (1.258 operandos), FP32 estatico (135 operandos) |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, repartidos en componentes bajo `components-bfp8/`; carga mediante un loader propio (`load_components.py`) sobre PyTorch |

Datos adicionales: repositorio de 4,2 GB (4,23 GB en `components-bfp8/`), tags `bfloat8_b`, `bfloat16`, `float32`, `model-components`, `tenstorrent`, `tensix`, `speech-recognition`. 56 descargas y 1 like en el momento de la consulta. Creado el 2026-11-14 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento
El modelo base es CohereLabs/cohere-transcribe-03-2026, un sistema de reconocimiento automatico del habla con pipeline `automatic-speech-recognition` y soporte declarado para coreano e ingles. De este repositorio solo se redistribuyen los pesos de operadores; el frontend (extraccion de caracteristicas de audio), las 48 capas de encoder, las 8 capas de decoder y la cabeza de prediccion se exponen como tensores independientes para el formato de bloque floating point BFP8 de Tensix.

La innovacion del paquete es la representacion: los operandos cuantizados en BFP8 se almacenan con valores exactos en BF16, de modo que la implementacion de referencia pueda reproducir el resultado BFP8 sin perder la mantisa al cargar. La model card advierte de que cualquier adaptador de integracion debe preservar el layout y la preparacion de cada operando, incluidos el escalado de query plegado (folded query scaling) y la normalizacion por lotes. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO sobre el modelo base.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) en coreano e ingles, en la medida en que las conserve el modelo base.
- Inferencia en formato de componentes: permite ejecutar capa a capa o operando a operando mediante `iter_component(folder, "encoder_00")`.
- Reproducibilidad numerica: los operandos BFP8 se guardan con precision completa en BF16 para emular el comportamiento del hardware Tensix.
- Operacion en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante `XylolabsInc/tensix-runner`.
- Descarga por subconjuntos de ficheros con `hf download --include "components-bfp8/*"`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio generativo ni modo de razonamiento.

## Casos de uso
- Despliegue de transcripcion en hardware Tenstorrent: integrar los componentes en `tensix-runner` para ejecutar el reconocedor sobre NPU Tensix en lugar de GPU, usando el layout exacto de cada operando.
- Validacion de cuantizacion BFP8: comparar la salida de una implementacion BFP8 real frente a la emulada con operandos BFP8 almacenados en BF16 y medir la degradacion de la tasa de palabras erronea.
- Prototipado de adaptadores de inferencia: el loader `load_components.py` permite recorrer capa a capa el encoder y el decoder sin cargar todo el modelo en memoria, util para desarrolladores que construyan un backend propio.
- Servicios de transcripcion para contenido coreano o mixto coreano-ingles: subtitulado de video o transcripcion de reuniones donde el modelo base esta entrenado en ambos idiomas.
- Investigacion en esquemas de bloques apartir de un checkpoint industrial: el paquete expone de forma separada operandos cuantizados, BF16 nativos y FP32 estaticos, lo que facilita analizar que capas toleran cuantizacion agresiva.
- Reproduccion de resultados de Cohere Transcribe en entornos aislados: al estar bajo Apache 2.0 con NOTICE de snapshot de origen, permite auditar la procedencia de los pesos para uso interno o comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER, CER ni comparativas de ningun otro tipo; solo describe la composicion del paquete y las instrucciones de carga.

## Requisitos de hardware
- VRAM: no aplica directamente; el destino son NPU Tenstorrent Tensix. El paquete en disco ocupa 4,2 GB, pero la memora residente depende del numero de operandos cargados simultaneamente.
- Aceleradores recomendados: Tenstorrent Blackhole y Wormhole, indicados en la model card por medio de las marcas registradas del fabricante.
- GPU de consumo: no es el objetivo del paquete. Podria cargarse en una GPU consumer de 8-12 GB para experimentar con el loader, pero no se documenta soporte ni rendimiento en CUDA.
- Opciones de despliegue: `XylolabsInc/tensix-runner` y la guia del Model Zoo de Xylolabs; no figura integracion con vLLM, llama.cpp, Ollama ni TGI (no hay GGUF publicado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components | Paquete de componentes cuantizados para Tensix | ko, en | no disponible | Apache 2.0 | Hugging Face, carga con loader propio |
| CohereLabs/cohere-transcribe-03-2026 | Checkpoint completo de Cohere Labs | ko, en | no disponible | Apache 2.0 | Hugging Face, pipeline `automatic-speech-recognition` |
| Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix | Paquete equivalente citado en la propia model card | ko, en | no disponible | no disponible en esta informacion | Hugging Face (enlace en la card) |
| Whispers u otros ASR de proposito general | modelos ASR de terceros, fuera del ambito de la informacion disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible datos numericos de parametros ni de calidad que permitan comparar el rendimiento frente a alternativas ASR; la unica comparacion inequivoca es frente al checkpoint original y a la distribucion Tenstorrent homologa del mismo proyecto.

## Limitaciones y advertencias
- No es un checkpoint estandar: no puede cargarse con `AutoModel` ni con la mayoria de pipelines; requiere un adaptador que preserve el layout de cada operando, el escalado de query plegado y la normalizacion por lotes.
- Al heredar del modelo base, la cobertura linguistica se limita a coreano e ingles declarados; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion BFP8 introduce un riesgo no cuantificado de degradacion de la tasa de error de transcripcion; no hay evaluacion publicada en esta informacion.
- Riesgo de alucinacion en pasajes de audio ruidoso o con musica, habitual en modelos ASR; no se aporta analisis especifico.
- La model card menciona expresamente que el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de esa empresa.
- El prompt de arranque para agentes incluido en la card apunta a `Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix`, una ruta distinta de la del repositorio consultado; conviene verificar el identificador correcto antes de automatizar descargas.
- Uso comercial: permitido por Apache 2.0, pero revisar el `NOTICE` para las atribuciones de procedencia y la licencia `CODE_LICENSE` del loader.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio de codigo del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-03-2026-tenstorrent-tensix/
