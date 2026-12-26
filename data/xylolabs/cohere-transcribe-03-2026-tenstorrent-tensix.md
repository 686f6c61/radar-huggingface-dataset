# Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix

## Resumen

Cohere Transcribe for Tenstorrent Tensix es una publicacion de Xylolabs que redistribuye los pesos del reconocedor de voz CohereLabs/cohere-transcribe-03-2026 en un formato preparado para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversion de los operandos originales a bloques de cuantizacion BFP8 almacenados en BF16, junto con tensores nativos en BF16 y operandos estaticos en FP32, distribuidos como componentes desacoplados del grafo.

La relevancia practica de esta ficha es el despliegue de ASR en hardware alternativo a GPU: TGRAERO/ASIC de Tenstorrent. El repositorio ocupa 4,2 GB y descompone el modelo en frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida, con un total de 494 operandos BFP8, 1.258 operandos BF16 nativos y 135 operandos estaticos FP32.

La licencia declarada es Apache 2.0, heredada del modelo original de Cohere Labs, y los idiomas cubiertos son coreano e ingles. El modelo no viene con un runner arnes incluido en la propia tarjeta: requiere un adaptador de integracion que respete el layout de cada operando, el escalado de query plegado y la normalizacion por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automatico del habla (frontend, 48 capas de encoder, 8 capas de decoder y head); arquitectura del transformer base no disponible en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores BFP8 exactos almacenados en BF16), BF16 nativo (1.258 operandos) y FP32 estatico (135 operandos) |
| Idiomas soportados | ko (coreano), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors organizados por componentes (carpeta `components-bfp8/`) |

Datos adicionales del repositorio: tamano de 4,2 GB (4,23 GB en `components-bfp8/`), 49 descargas, 1 like, creado el 14 de noviembre de 2026 y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El artefacto corresponde a la conversion para Tenstorrent Tensix del modelo CohereLabs/cohere-transcribe-03-2026. Segun la model card, se distribuyen los pesos de los operadores del reconocedor en una jerarquia de componentes: frontend de audio, 48 capas de encoder, 8 capas de decoder y la cabeza de salida. El desglose de operandos es de 494 operandos BFP8 (con valores BFP8 exactos representados en BF16), 1.258 operandos BF16 nativos y 135 operandos estaticos en FP32.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni tecnicas de decodificacion especulativa. La tarjeta advierte de que un adaptador de integracion debe preservar el layout y la preparacion de cada operando, incluido el escalado de query plegado (folded query scaling) y la normalizacion por lotes, lo que indica que el modelo no es un simple volcado de pesos sino una representacion de grafo destinada a un runtime especifico.

El cargador de referencia es el proyecto XylolabsInc/tensix-runner, y la tarjeta incluye un ejemplo de carga por streaming de un componente (`encoder_00`) mediante `load_components.py` y `components.iter_component`.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`).
- Transcripcion en coreano e ingles como idiomas declarados en los metadatos.
- Ejecucion sobre NPU Tenstorrent Tensix mediante el runtime de Xylolabs.
- Carga por componentes individuales con streaming de tensores, util para pruebas de consumidores de operandos.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.
- No se documenta soporte multilingue fuera de ko y en.

## Casos de uso

- Transcripcion de audio en produccion sobre hardware Tenstorrent: el modelo puede desplegarse en un Wormhole o Blackhole para tareas de ASR sin depender de GPUs NVIDIA, siempre que se use el runner de Xylolabs y un adaptador que respete el layout de operandos.
- Transcripcion de voz para asistentes en coreano e ingles: el modelo cubre los dos idiomas declarados, lo que permite un unico checkpoint para interfaces bilingues en atencion al cliente o comandos de voz.
- Pipeline de posprocesado de reuniones y llamadas: feeding audio al componente frontend y recorriendo las 48 capas de encoder seguido del decoder de 8 capas para obtener transcripciones, integrable en un servicio batch.
- Validacion y depuracion de compilaciones de modelos: la carga componente a componente permite inspeccionar formas y dtypes de cada operando (por ejemplo, `encoder_00`) para verificar conversiones BFP8 frente a BF16.
- Benchmarking de aceleradores Tenstorrent: sirve como modelo de referencia de ASR para medir throughput y latencia de cargas encoder-decoder en Tensix.
- Despliegue en entornos con restricciones de proveedor: al estar bajo Apache 2.0, el checkpoint puede redistribuirse y modificarse en instalaciones privadas, siempre con atribucion al modelo original de Cohere Labs.
- Evaluacion de cuantizacion BFP8: permite comparar la fidelidad de los operandos BFP8 exactos almacenados en BF16 frente a pesos BF16 nativos en una tarea de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole), segun las etiquetas y la advertencia de marca de la tarjeta.
- No se indica VRAM ni cantidad de memoria de dispositivo necesaria; el repositorio completo ocupa 4,2 GB en disco y la carga puede hacerse por componentes en streaming.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni cuantizaciones GGUF para llama.cpp.
- Opciones de despliegue: XylolabsInc/tensix-runner y la guia de ejecucion en modelzoo.xylolabs.com; no se listan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix | ASR encoder-decoder en formato Tensix (4,2 GB, BFP8/BF16/FP32) | ko, en | no disponible | Apache 2.0 | Hugging Face + tensix-runner |
| CohereLabs/cohere-transcribe-03-2026 | ASR encoder-decoder original (modelo base) | segun el modelo base, no detallado aqui | no disponible | Apache 2.0 (segun la tarjeta de la conversion) | Hugging Face |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es con el modelo base CohereLabs/cohere-transcribe-03-2026, del que existen las relaciones `base_model:CohereLabs/cohere-transcribe-03-2026` y `base_model:quantized:CohereLabs/cohere-transcribe-03-2026`. No se proporcionan datos de rendimiento ni de parametros que permitan comparar con otros sistemas ASR.

## Limitaciones y advertencias

- Solo cubre coreano e ingles; el uso en otros idiomas puede producir transcripciones degradadas o incorrectas.
- Es una conversion cuantizada a BFP8, por lo que la precision puede diferir del original en BF16/FP32; no hay benchmarks publicados que cuantifiquen la degradacion.
- Requiere un adaptador de integracion que preserve el layout de operandos, el escalado de query plegado y la normalizacion por lotes; una carga generica con `transformers` no funciona directamente.
- No es un modelo de uso general: no genera texto ni soporta tool calling o agentes; solo realiza ASR.
- Riesgo de alucinacion del modelo base en audio con ruido, superposicion de voces o acentos no contemplados; no se han publicado metricas de WER en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la MARCA de Tenstorrent es ajena al proyecto y la tarjeta aclara que no esta afiliado ni respaldado por Tenstorrent Inc.
- La implementacion "preparada para Tensix" puede no ser portable a otros backends; la carpeta `components-bfp8/` esta pensada para el runtime de Xylolabs.
- Changos futuros del runtime tensix-runner o de los formatos de componentes pueden romper la compatibilidad de carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-03-2026-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de utilidades tensix-bfp-gptq (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
