# smdesai/LFM3-Omni-2B-CoreAI

## Resumen

LFM3-Omni-2B-CoreAI es una conversión del modelo multimodal LiquidAI/LFM3-Omni-2B de Liquid AI al formato Core AI de Apple, publicada por el usuario smdesai. El repositorio no contiene pesos en safetensors ni GGUF, sino un conjunto de grafos AOT (ahead-of-time) compilados para GPU h19p de iOS 27 o posterior, junto con los bundles portables `.aimodel` equivalentes. El modelo original es any-to-any: acepta texto, imágenes, vídeo y audio de 16 kHz, y produce texto y voz de 24 kHz.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de despliegue on-device de un modelo multimodal de 2B parámetros en el ecosistema Apple, con decodificador en fp16 (o int8 para modo rápido), cabecera LM separada, decodificador de profundidad de voz en fp32 y códec de voz en streaming. Por otro, sirve como referencia de las particularidades de Core AI: ventana de contexto de 16.384 posiciones, prefill del decodificador en chunks de 16 y una arquitectura de grafos segmentada (encoder de audio por buckets, torre de visión troceada, convoluciones y atención de visión por pasos de 1.024).

El modelo base pertenece a la familia LFM3 de Liquid AI, con licencia LFM Open License v1.0. Esta conversión no es un lanzamiento oficial ni de Liquid AI ni de Apple, y su uso está limitado a la plataforma y arquitectura para las que se compiló, salvo que se recompile a partir de los bundles portables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any (texto, imagen, vídeo, audio) basada en LFM3-Omni; grafos Core AI AOT con decodificador, cabecera LM, decodificador de profundidad de voz, códec de voz y encoders de audio/visión |
| Parametros totales | 2B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 posiciones |
| Tipos de cuantizacion | fp16 (modo normal) e int8 en proyecciones MLP/convolución del decodificador con atención fp16 (modo rápido); decodificador de profundidad de voz en fp32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); ver LICENSE y NOTICE del repositorio |
| Formato de pesos | Grafos Core AI `.aimodel` portables y `.aimodelc` compilados para h19p; assets en bf16/f32 (embed_tokens.bf16, codebook.bf16, codec_window.f32); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo multimodal any-to-any de Liquid AI. Esta conversión reorganiza el modelo en un grafo de decodificador (fp16 con atención fp16 y cabecera LM separada, con caché de longitud variable por niveles), un decodificador de profundidad de voz en fp32, un códec de voz en streaming fp16 que procesa cuatro frames por llamada, un encoder de audio fp16 disponible en buckets de 32, 64, 128 y 256 tokens más una variante de streaming de 128 tokens por llamada, y una torre de visión troceada en 15 segmentos (`vseg_0` a `vseg_14`) con buckets de convolución y atención de 1.024 a 8.192 en pasos de 1.024.

El checkpoint original convertido es `5797d07c125503bd4f4c0e7f915ae2d3d703e8de` de LiquidAI/LFM3-Omni-2B. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable de esta conversión es la compilación AOT para Core AI con grafos estáticos, caché de longitud variable y dos modos de precisión que comparten assets de host, cabecera, decodificador de profundidad, códec y encoders de medios. El decodificador devuelve el estado oculto de todas las filas alimentadas (`all_rows`), requisito de la app desde esta versión.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen, vídeo y audio.
- Salida de voz a 24 kHz mediante códec de voz en streaming.
- Entrada de audio a 16 kHz con encoder por buckets y modo streaming.
- Procesamiento de imagen y vídeo mediante torre de visión troceada.
- Conversación multimodal any-to-any en el dispositivo (on-device) en iOS.
- Modo rápido con decodificador int8 para menor huella de cómputo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz on-device en iOS: el modelo acepta audio de 16 kHz y genera voz de 24 kHz con códec en streaming, lo que permite conversaciones habladas sin enviar audio a la nube, aprovechando el decodificador de profundidad en fp32 para la síntesis.
- Descripción y accesibilidad de imágenes y vídeo: la torre de visión troceada procesa imágenes y vídeo en buckets de 1.024 a 8.192, adecuada para apps de lectura de pantalla o descripción automática de contenido visual en el dispositivo.
- Transcripción y resumen de reuniones: el encoder de audio en streaming (128 tokens por llamada) permite procesar audio continuo y generar texto resumido con la ventana de contexto de 16.384 posiciones.
- Traducción y subtitulado multimodal: combinando entrada de audio o vídeo con salida de texto y voz, útil para apps de subtitulado en tiempo real en el dispositivo.
- Asistencia conversacional en apps de productividad: conversaciones multi-turno con contexto de 16.384 posiciones, sin coste de servidor y con privacidad de datos local.
- Prototipado de aplicaciones Core AI: los bundles portables `.aimodel` permiten recompilar para otras arquitecturas soportadas por el toolchain de Core AI, sirviendo como base para portar el modelo a macOS u otros targets.
- Evaluación de modelos multimodales en el borde: útil para investigadores que quieran medir latencia, memoria y calidad de un modelo any-to-any de 2B en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: iOS 27 o posterior con Core AI; los binarios incluidos están compilados para GPU h19p.
- La app requiere el entitlement de límite de memoria incrementado y memoria suficiente para los grafos, el estado y el procesamiento de medios.
- VRAM estimada: no disponible; el repositorio ocupa 20,9 GB e incluye tanto los grafos compilados como los portables, por lo que la huella en ejecución es menor que el tamaño del repo pero no se detalla.
- GPU recomendadas: GPU h19p (iOS); para otros targets es necesario recompilar con `xcrun coreai-build compile` usando `--platform iOS` o `--platform macOS` y la arquitectura correspondiente.
- ¿Cabe en GPU consumer? No aplica en el sentido habitual: el destino es hardware Apple móvil; para Mac sería necesario recompilar y validar.
- Opciones de despliegue: Core AI en iOS 27+; los bundles portables permiten AOT para otras arquitecturas con el toolchain de Xcode con Core AI y Metal instalados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-CoreAI (esta ficha) | 2B | 16.384 | texto, imagen, vídeo, audio (entrada); texto y voz (salida) | LFM Open License v1.0 | Core AI / iOS h19p; portables para recompilar |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | texto, imagen, vídeo, audio; texto y voz | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Alternativas on-device de 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta conversión no es un lanzamiento oficial de Liquid AI ni de Apple; el autor es smdesai y el repositorio contiene archivos modificados y convertidos.
- Los binarios `h19p` solo están validados para GPU h19p en iOS 27+; su disponibilidad y comportamiento en otras arquitecturas no están garantizados y requieren recompilación y validación.
- La app solo descarga `h19p/graphs`, `h19p/graphs_int8`, `assets` y `h19p/manifest.json`; no descarga los modelos portables.
- Requiere el entitlement de límite de memoria incrementado; sin él, la app puede fallar por falta de memoria.
- La licencia LFM Open License v1.0 es de tipo "other"; es imprescindible revisar LICENSE, NOTICE y provenance.json antes de cualquier uso comercial.
- No se detallan idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- El contexto está limitado a 16.384 posiciones y el prefill del decodificador se hace en chunks de 16, lo que puede afectar a la latencia en prompts largos.
- El modelo base de 2B puede tener menor calidad que modelos mayores en razonamiento complejo y código; no hay benchmarks publicados para esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/LFM3-Omni-2B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Checkpoint convertido: `5797d07c125503bd4f4c0e7f915ae2d3d703e8de` (LiquidAI/LFM3-Omni-2B)
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio
- Aviso de atribución: archivo `NOTICE` en el repositorio
- Procedencia: archivo `provenance.json` en el repositorio
