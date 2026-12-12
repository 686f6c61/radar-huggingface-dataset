# theoyinbooke/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión a ONNX en INT8 dinámico del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y Cohere Labs. La conversión la firma el usuario theoyinbooke y está pensada específicamente para Orttaai Desktop, una aplicación de escritorio para Windows (x64 y ARM64) y Linux. El modelo original cuenta con 455,9 millones de parámetros y licencia Apache 2.0, lo que lo sitúa en la gama ligera de ASR, apta para ejecución local en CPU.

El problema que resuelve es el de la transcripción de voz multilingüe con marcas de tiempo a nivel de palabra en entornos sin GPU y sin conexión. Para ello, el bundle incluye un encoder FastConformer INT8 con cabecera CTC integrada en la capa 8 que produce timestamps de 80 ms sobre un vocabulario de alineamiento de 14.965 clases, y un decoder GQA con caché KV unificado que soporta tanto el prefill de un prompt de 6 tokens como pasos autorregresivos de un solo token con argmax greedy en el propio grafo.

Es relevante ahora porque demuestra el patrón de despliegue de modelos ASR de Cohere en formato ONNX cuantizado para aplicaciones de escritorio, con un tamaño total de bundle de aproximadamente 527 MB y soporte para 14 idiomas, lo que reduce la barrera de entrada para integrar transcripción local en herramientas de productividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder GQA con cache KV (arquitectura original Cohere Transcribe 2.0 Nano) |
| Parametros totales | 455,9 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (encoder y decoder) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx) + vocab.json, alignment_vocab.json, mel_filters_128x257_f32.bin, cohere_manifest.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Cohere Transcribe 2.0 Nano: un encoder FastConformer de longitud dinamica con cross-attention de 4 capas precomputada (K con QK-norm y V) y una cabecera CTC de marcas de tiempo a nivel de palabra integrada en la capa 8, con resolucion de 80 ms y 14.965 clases en el vocabulario de alineamiento. El decoder es un modulo GQA con cache KV unificado que admite dos modos: prefill de un prompt de 6 tokens (1-shot) y pasos autorregresivos de un solo token, con argmax greedy calculado dentro del grafo ONNX.

La conversion a ONNX preserva el tokenizador exacto, el vocabulario de alineamiento, el banco de filtros mel Slaney (128x257 en float32) y los IDs de prompt del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta conversion no los detalla. La innovacion tecnica destacable de esta version es la cuantizacion INT8 dinamica con formas dinamicas, que permite ejecutar el modelo en CPU manteniendo las capacidades de timestamps y de prompt 1-shot.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugués, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra mediante la cabecera CTC de la capa 8, con resolucion de 80 ms, orientada a Word Boost y Sound Anchors.
- Soporte de prompt 1-shot de 6 tokens para condicionar la transcripcion.
- Decodificacion autorregresiva con cache KV y argmax greedy integrado en el grafo.
- Ejecucion en CPU mediante ONNX Runtime con formas dinamicas.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: integracion en Orttaai Desktop (Windows x64/ARM64 y Linux) para dictado y notas de voz sin conexion, aprovechando el bundle de 527 MB y la ejecucion en CPU via ONNX Runtime.
- Subtitulado con sincronizacion por palabra: la cabecera CTC de 80 ms permite generar subtitulos alineados temporalmente para video, util en herramientas de edicion que necesitan marcas precisas por palabra.
- Actas de reuniones multilingues: transcripcion de conversaciones en espanol, ingles, frances o aleman con marcas de tiempo que facilitan la navegacion y la busqueda dentro del audio.
- Indexacion y busqueda de archivos de audio: los timestamps por palabra permiten construir indices de texto con referencias temporales para buscadores internos de podcasts o archivos de llamadas.
- Voice Boost y correccion de vocabulario: el vocabulario de alineamiento de 14.965 clases y el soporte de Word Boost permiten reforzar terminos especificos (nombres propios, jerga tecnica) en dominios concretos.
- Atencion al cliente con transcripcion de llamadas: procesamiento local de grabaciones para generar transcripciones con marcas de tiempo que alimenten sistemas de analisis de calidad, sin enviar audio a la nube.
- Accesibilidad: generacion de subtitulos en tiempo casi real en aplicaciones de videollamada o reproduccion de medios en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo esta disenado para CPU. En GPU, el bundle INT8 de 527 MB requiere aproximadamente 1 GB de memoria, aunque no se documenta soporte GPU especifico.
- GPU recomendadas: no disponible. La model card no menciona GPU; el destino declarado es CPU en Windows x64/ARM64 y Linux.
- Cabe en GPU de consumo: si, por tamano (527 MB en INT8), aunque el soporte no esta documentado.
- Opciones de despliegue: ONNX Runtime (principal), integracion en Orttaai Desktop; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (esta ficha) | 455,9 M | no disponible | 14 | Apache 2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 455,9 M | no disponible | 14 | Apache 2.0 | safetensors (presumiblemente) |
| Whisper large-v3 | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| Whisper small | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la conversion.
- Riesgo de alucinacion en audio con ruido, musica o habla solapada: no se aportan metricas de robustez.
- La longitud de contexto de audio no esta especificada; no se conoce el limite maximo de duracion por inferencia.
- El soporte de 14 idiomas no implica calidad uniforme; no se publican resultados por idioma.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Cohere y Cohere Labs como autores del modelo original.
- La conversion es de un tercero (theoyinbooke), no oficial de Cohere; no hay garantias de equivalencia numerica exacta con el modelo original.
- El modelo esta orientado a Orttaai Desktop; su integracion en otros entornos requiere validar el manifest y los artefactos auxiliares (vocabulario, filtros mel, IDs de prompt).
- No se documentan limitaciones especificas de la cuantizacion INT8 dinamica sobre la precision de transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theoyinbooke/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de Orttaai Desktop: https://github.com/theoyinbooke/orttaai-desktop
