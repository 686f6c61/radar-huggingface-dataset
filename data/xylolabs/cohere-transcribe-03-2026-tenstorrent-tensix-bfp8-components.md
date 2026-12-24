# Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components

## Resumen

Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components es una redistribucion de los pesos del reconocedor de voz CohereLabs/cohere-transcribe-03-2026, preparada por Xylolabs para su ejecucion en unidades de procesamiento neuronal (NPU) Tenstorrent Tensix. El contenido no es un modelo autonomo completo, sino un conjunto de componentes de operadores (frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida) empaquetados en safetensors con formatos BFP8, BF16 y FP32, destinados a un runner especifico de la compania.

La relevancia de esta ficha radica en que documenta una pieza de infraestructura mas que un modelo nuevo: permite ejecutar un modelo de speech recognition de Cohere Labs en hardware alternativo a GPU (Blackhole y Wormhole de Tenstorrent). El repositorio ocupa 4,2 GB y esta etiquetado como cuantizado respecto al modelo base, con licencia Apache 2.0 tanto para los pesos como para el codigo del loader.

La informacion publicada no detalla la arquitectura interna ni el numero de parametros del modelo original, y la busqueda web no ha devuelto documentacion tecnica adicional; toda la ficha se basa en los metadatos y la model card disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica 48 capas de encoder y 8 capas de decoder en el modelo base, sin especificar el tipo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`), BF16, FP32 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Datos adicionales de la model card: el directorio `components-bfp8/` contiene 494 operandos en BFP8 (valores exactos almacenados en BF16), 1.258 operandos nativos en BF16 y 135 operandos estaticos en FP32. Tamano total del repo: 4,2 GB. ID: Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components; 26 descargas y 1 like en el momento de redactar esta ficha.

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: se limita a indicar que el conjunto de componentes incluye un frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida, lo que permite inferir una estructura encoder-decoder (habitual en speech recognition, pero el autor no lo explicita). Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO.

El trabajo tecnico especifico de esta version es la preparacion para Tenstorrent Tensix: los operandos se almacenan en BFP8, formato de coma flotante con bloque de exponente compartido propio del hardware Tensix, y se clasifican en tres grupos (BFP8, BF16 y FP32). La model card advierte que cualquier adaptador de integracion debe preservar el layout y la preparacion de cada operando, incluidos el escalado de query plegado y la batch normalization. El repositorio incluye un script `load_components.py` para iterar sobre los tensores de cada componente con PyTorch y safetensors.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano e ingles.
- Ejecucion de los componentes en NPU Tenstorrent (arquitecturas Blackhole y Wormhole), no en GPU convencional.
- Empaquetado por componentes (encoder, decoder, frontend, head), lo que permite cargar y transmitir tensores de forma incremental.
- Compatibilidad de lectura con la libreria PyTorch y safetensors, usando el loader proporcionado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional ni modo thinking.

## Casos de uso

- Transcripcion de audio en coreano e ingles en despliegues sobre hardware Tenstorrent: el modelo se usaria cargando los componentes `components-bfp8/` con el loader de Xylolabs y el runner `tensix-runner`, apropiado para entornos donde no se quiere depender de GPU.
- Prototipado en un NPU Tensix con laboratorio o devkit Blackhole/Wormhole: util para evaluar ASR en hardware de borde con bajo consumo frente a GPUs.
- Integracion en pipelines de speech-to-text de terceros que ya usen el modelo base `CohereLabs/cohere-transcribe-03-2026`: al conservar la semantica de los operandos, estos componentes se pueden integrar como backend cuantizado en BFP8.
- Benchmarking de cuantizacion: comparar la calidad de transcripcion entre BFP8, BF16 y FP32 sobre el mismo modelo base usando los tres formatos incluidos.
- Investigacion sobre compilacion y ejecucion de transformers en NPUs: el repositorio sirve como referencia para el tratamiento de operadores especificos (query scaling plegado, batch normalization).
- Despliegue comunitario en hardware Tenstorrent con licencia Apache 2.0: uso comercial permitido tanto en pesos como en loader mientras se cumplan las obligaciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta orientado a memoria de NPU Tenstorrent Tensix y no se documentan cifras de VRAM.
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole y Wormhole).
- GPU recomendadas: no disponibles; el paquete no esta pensado para inferencia directa en CUDA.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: `XylolabsInc/tensix-runner` y la guia del Model Zoo de Xylolabs; el script `load_components.py` permite inspeccionar los tensores con PyTorch/safetensors.
- Latencia y throughput: no disponibles.
- Requisito de almacenamiento: 4,2 GB para el directorio `components-bfp8/`.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components | Componentes ASR cuantizados BFP8 para NPU Tensix | No disponible | No disponible | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-03-2026 | Modelo ASR original (base) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de ASR comparables | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado por el autor, ya que la busqueda web no ha proporcionado datos de modelos ASR alternativos ni metricas comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: son pesos de componentes que requieren un adaptador o runner especifico (`tensix-runner`) para ejecutarse.
- El adaptador debe respetar exactamente el layout y la preparacion de cada operando (incluido el escalado de query plegado y la batch normalization); saltarse estas convenciones produce resultados incorrectos.
- Idiomas limitados a coreano e ingles; no se documenta soporte para castellano.
- La licencia Apache 2.0 es compatible con uso comercial, pero la model card aclara que Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. y que el proyecto no esta afiliado ni patrocinado por la empresa.
- Los resultados de calidad de transcripcion en BFP8 no se han publicado; el rendimiento frente a BF16/FP32 debe verificarse empiricamente.
- La model card no documenta sesgos, tasas de alucinacion ni datos de entrenamiento, por lo que no pueden evaluarse riesgos especificos.
- Los datos de la ficha se basan en la documentacion disponible en el repositorio; la busqueda web no arrojo informacion tecnica adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-03-2026-tenstorrent-tensix/
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de referencia BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
