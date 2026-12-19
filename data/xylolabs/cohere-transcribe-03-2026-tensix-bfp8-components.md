# Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components

## Resumen

Cohere-Transcribe-03-2026-Tensix-BFP8-Components es un paquete de pesos operativos derivado de CohereLabs/cohere-transcribe-03-2026, un modelo de reconocimiento automatico del habla (ASR) de Cohere Labs, preparado por Xylolabs para su ejecucion en NPUs Tenstorrent Tensix. No es un modelo entrenado desde cero, sino una conversion de los pesos del modelo base a formatos optimizados para el hardware Tensix: operandos BFP8 (valores BFP8 exactos almacenados en BF16), operandos nativos BF16 y operandos estaticos en FP32.

El repositorio contiene exclusivamente los componentes de pesos del reconocedor: el frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida, distribuidos en 494 operandos BFP8, 1.258 operandos BF16 nativos y 135 operandos estaticos FP32, con un total de 4,23 GB. El modelo base soporta reconocimiento de voz en coreano e ingles y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite desplegar un modelo ASR de Cohere Labs en aceleradores Tenstorrent (Blackhole y Wormhole) mediante un formato de pesos adaptado a la arquitectura Tensix, algo poco comun en el ecosistema, donde la mayoria de releases de ASR se orientan a GPU NVIDIA o CPU. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer para ASR (48 capas de encoder, 8 capas de decoder, frontend y head) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, almacenados en BF16), BF16 nativo (1.258 operandos), FP32 estatico (135 operandos) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes por capa, con loader en PyTorch) |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de reconocimiento automatico del habla con arquitectura encoder-decoder de tipo Transformer. Segun la estructura de componentes del repositorio, el encoder consta de 48 capas y el decoder de 8 capas, precedidos por un frontend de procesamiento de audio y seguidos por una cabeza de salida. El paquete incluye operandos con escalado de query plegado (folded query scaling) y normalizacion por lotes (batch normalization), lo que indica que la conversion a Tensix preserva transformaciones especificas de la implementacion original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La contribucion tecnica de este release concreto es la preparacion de los pesos en formatos BFP8, BF16 y FP32 para su ejecucion en NPUs Tensix, junto con un script `load_components.py` que permite iterar sobre los componentes de cada capa. Un adaptador de integracion debe preservar el layout y la preparacion de cada operando, incluyendo el escalado de query plegado y la normalizacion por lotes.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano e ingles.
- Procesamiento de audio mediante un frontend dedicado incluido en el paquete de componentes.
- Generacion de transcripciones mediante un decoder de 8 capas.
- Ejecucion en NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante operandos BFP8 y BF16.
- Carga por componentes individuales (streaming de una sola capa de encoder) para gestionar memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles y coreano: el modelo puede convertir audio en texto en entornos donde se dispone de hardware Tenstorrent, aprovechando el formato BFP8 para reducir el uso de memoria del encoder de 48 capas.
- Subtitulado automatico en tiempo casi real: el decoder de 8 capas es ligero en comparacion con el encoder, lo que facilita la generacion incremental de texto a partir de las representaciones del encoder.
- Procesamiento por lotes de archivos de audio en servidores con NPUs Tensix: la carga por componentes permite transmitir capas individuales y ajustar el uso de memoria segun el hardware disponible.
- Integracion en pipelines de transcripcion para contenido en coreano, un idioma con menos cobertura en modelos ASR open source que el ingles.
- Evaluacion y benchmarking de ASR sobre hardware Tenstorrent: el paquete sirve como referencia para medir latencia y throughput de un encoder-decoder de 48+8 capas en Tensix con operandos BFP8.
- Desarrollo de adaptadores de inferencia personalizados: el script `load_components.py` y la separacion por capas facilitan la construccion de runtimes propios que preserven el layout de los operandos.
- Investigacion sobre cuantizacion BFP8 en ASR: los 494 operandos BFP8 almacenados en BF16 permiten estudiar el impacto de la precision reducida en la calidad de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,23 GB en disco; el uso en memoria depende del runtime y de si se cargan todos los componentes o se transmiten por capas.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole), segun las etiquetas y la documentacion del repositorio.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con GPU de datacenter (A100, H100); el formato BFP8 es especifico de Tensix.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el script `load_components.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Cohere-Transcribe-03-2026-Tensix-BFP8-Components | no disponible (48 capas encoder, 8 decoder) | no disponible | ko, en | Apache 2.0 | Tenstorrent Tensix |
| CohereLabs/cohere-transcribe-03-2026 (modelo base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | no disponible |
| Whisper (OpenAI) | no disponible en esta ficha | no disponible | multilingue | MIT | GPU/CPU |
| Otros modelos ASR open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a referencias genericas, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de alternativas.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no hay soporte documentado para otros idiomas.
- No es un modelo autonomo: requiere un adaptador de integracion que preserve el layout y la preparacion de cada operando (escalado de query plegado, normalizacion por lotes).
- El formato BFP8 es especifico de Tenstorrent Tensix; no es directamente utilizable en GPU o CPU sin conversion.
- No se han publicado benchmarks, por lo que no hay evidencia publica de la calidad de transcripcion tras la conversion a BFP8.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion en transcripciones no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- El repositorio fue renombrado el 2026-11-27 (antes Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components) y los archivos se movieron a `components-bfp8/`; las rutas de carga deben actualizarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio del loader (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
