# Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Repositorio de pesos cuantizados de `google/gemma-4-31B-it-qat-q4_0-unquantized` empaquetados en formato de bloque de coma flotante (block floating point) para las NPUs Tenstorrent Tensix. Lo publica Xylolabs, un proyecto independiente no afiliado a Tenstorrent Inc., con dos variantes: `bfp4-gateup-packed` (gate/up del MLP en `bfloat4_b`, atencion y MLP down en `bfloat8_b`) y `bfp8-packed` (atencion y MLP en `bfloat8_b`). El objetivo es ejecutar el modelo de 31B sobre Wormhole y Blackhole con Tile-Packed layouts nativos de `tt-metal`, `ttnn` y `tt-forge`.

La relevancia esta en la eficiencia energetica y en la fidelidad de la cuantizacion: sobre 8.048 posiciones de chat en ingles y coreano, la variante BFP4-gateup obtiene una KL media de 0,02360 con un 94,97 % de acuerdo top-1, y BFP8 baja a 0,00174 de KL y 98,67 % de acuerdo top-1. Con 4 chips Blackhole P300C en TP4, BFP4-gateup alcanza 40,03 tok/s sostenidos en `tg512` con 274,3 W y 6,853 J/token, manteniendo paridad greedy 32/32 frente a la referencia float32 en CPU.

El modelo es multimodal (pipeline `image-text-to-text`), sin datos publicados de arquitectura, numero de parametros ni contexto en la informacion disponible; solo se deduce del nombre del base model un tamano de 31B y un esquema de cuantizacion QAT q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de `google/gemma-4-31B-it-qat-q4_0-unquantized`; pipeline multimodal `image-text-to-text`) |
| Parametros totales | 31B segun el nombre del modelo base; no disponible en detalle |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (las pruebas usan `max_seq=4224`) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP gate/up) y `bfloat8_b` (atencion, MLP down), con head, embedding, norms y vision en `bf16` |
| Idiomas soportados | No disponible (la evaluacion de fidelidad incluye ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles para Tensix (`bfp4-gateup-packed/`, `bfp8-packed/`); conversibles a BF16 para Transformers |

## Arquitectura y entrenamiento

No se publican detalles propios de arquitectura ni del proceso de entrenamiento en este repositorio. El modelo es una reempaquetado de pesos cuantizados del base `google/gemma-4-31B-it-qat-q4_0-unquantized`, que ya incorpora cuantizacion consciente del entrenamiento (QAT) a 4 bits. Sobre ese base, Xylolabs aplica un esquema de bloques de coma flotante con dos precisiones: `bfloat4_b` para las proyecciones gate y up del MLP y `bfloat8_b` para atencion y la proyeccion down, dejando en `bf16` la cabeza, el embedding, las normalizaciones y la torre de vision.

La innovacion tecnica es el empaquetado en tiles optimizado para las NPUs Tensix (Wormhole y Blackhole), ejecutable con `tensix-runner` y compatible con la pila `tt-metal`/`ttnn`/`tt-forge`. La fidelidad medida frente a float32 es alta: KL media de 0,02360 y 94,97 % top-1 para BFP4-gateup; KL de 0,00174 y 98,67 % top-1 para BFP8. En decodificacion greedy, las cuatro configuraciones (TP2 y TP4 con ambos paquetes) coinciden 32/32 tokens con la referencia CPU float32.

## Capacidades

- Generacion de texto conversacional y multimodal (`image-text-to-text`), heredada del modelo base.
- Razonamiento y codigo: no se documentan prestaciones especificas en este repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no detalladas; las pruebas de fidelidad cubren ingles y coreano.
- Despliegue en hardware Tenstorrent Wormhole y Blackhole con kernels trazados (`--kernels`) y paralelismo tensor TP2/TP4.
- Capacidad de desempaquetado de tiles a BF16 (`python -m tensix_bfp.packed unpack`) para ejecutar con la libreria Transformers en GPU/CPU convencionales.

## Casos de uso

- Inferencia en servidor Blackhole (TT-QuietBox 2): ejecutar el modelo en 2 o 4 chips P300C con `tensix-runner --chips 4`, obteniendo hasta 40,03 tok/s sostenidos en `tg512` con 274,3 W y 6,853 J/token, adecuado para despliegues con restricciones energeticas o refrigeracion limitada.
- Evaluacion de cuantizacion y paridad numerica: comparar la fidelidad KL y acuerdo top-1 de BFP4-gateup frente a BFP8 sobre corpus ingles y coreano antes de adoptar una configuracion en produccion.
- Benchmark de prefilling a gran lote: con 1.216,98 tok/s en `pp512` (TP2) y 977,50 tok/s (TP4), es util para tareas de resumen masivo o procesado por lotes de documentos y pares imagen-texto.
- Escenarios de baja latencia por token a contexto cero y largo: 26,92 / 25,46 tok/s (TP2) y 34,10 / 35,08 tok/s (TP4) permiten calibrar latencias interactivas con contexto hasta 4.224 posiciones.
- Integracion en stack Transformers tras reempaquetado: al descomprimir tiles a BF16, el modelo puede cargarse en entornos `transformers` estandar para pruebas funcionales o comparativas contra el original QAT q4_0.
- Investigacion sobre formatos BFP en NPU: usar los dos paquetes como referencia reproducible de cuantizacion block floating point en arquitecturas Tensix, con scripts y comandos de descarga y ejecucion conocidos.
- Validacion de portabilidad a nuevos modelos Forge/tt-metal: servir como muestra de layout tile-packed para desarrolladores que adapten modelos multimodales al ecosistema Tenstorrent.

## Benchmarks y rendimiento

Resultados de generacion en Blackhole P300C (TP2 y TP4, `FABRIC_1D_RING`, 180 W por chip, batch 1, decodificacion simple sobre la ruta de texto, `max_seq=4224`):

| Paquete | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-gateup-packed/` | 2 (TP2) | 1.216,98 | 26,92 | 25,46 | 27,73 | 157,9 | 5,693 | 32/32 |
| `bfp8-packed/` | 2 (TP2) | 1.107,19 | 22,92 | 21,92 | 23,52 | 153,2 | 6,513 | 32/32 |
| `bfp4-gateup-packed/` | 4 (TP4) | 977,50 | 34,10 | 35,08 | 40,03 | 274,3 | 6,853 | 32/32 |
| `bfp8-packed/` | 4 (TP4) | 598,22 | 28,90 | 28,18 | 34,59 | 273,9 | 7,920 | 32/32 |

Metricas de fidelidad (8.048 posiciones de chat en ingles y coreano, WikiText-2 test y Wikipedia en coreano):

| Paquete | Tamano empaquetado (GB) | KL media | Acuerdo top-1 (%) |
|---|---:|---:|---:|
| BFP4-gateup | 31,005 | 0,02360 | 94,97 |
| BFP8 | 37,941 | 0,00174 | 98,67 |

## Requisitos de hardware

- Tamano empaquetado en disco: 31,005 GB para `bfp4-gateup-packed/` y 37,941 GB para `bfp8-packed/`; el repositorio completo ocupa 62,1 GB.
- Hardware de ejecucion soportado: NPUs Tenstorrent Wormhole y Blackhole, con chips P300C en configuraciones TP2 (2 chips) y TP4 (4 chips), 180 W por chip.
- VRAM/VRAM equivalente: el repositorio no indica requisitos de memoria para GPU convencional; en Tensix opera con los paquetes empaquetados de 31-38 GB.
- GPU de consumo: no se documentan resultados en RTX 4090 u otras GPU de consumo; tras descomprimir a BF16 puede cargarse en Transformers, pero no hay cifras publicadas de memoria o latencia.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) para Wormhole/Blackhole; `tensix_bfp.packed unpack` + libreria `transformers` para el resto de plataformas.
- Latencia y throughput: 27,73 tok/s sostenidos en TP2 BFP4 y 40,03 tok/s en TP4 BFP4; prefill 1.216,98 tok/s en TP2 BFP4; energia entre 5,693 y 7,920 J/token en las cuatro configuraciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs BFP4-gateup (este repo) | 31B (segun nombre) | No disponible | KL 0,02360; 94,97 % top-1; 40,03 tok/s en TP4 | Apache 2.0 | Hugging Face, 0 descargas |
| Xylolabs BFP8 (este repo) | 31B (segun nombre) | No disponible | KL 0,00174; 98,67 % top-1; 34,59 tok/s en TP4 | Apache 2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` (base) | 31B | No disponible | No disponible en esta ficha | No especificada aqui (modelo base Google) | Hugging Face |
| Otros modelos Tensix comunitarios | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Este repositorio solo contiene pesos empaquetados para NPUs Tenstorrent Tensix; no sirve directamente para `transformers` sin ejecutar `tensix_bfp.packed unpack` para recuperar BF16.
- La variante BFP4-gateup pierde precision frente a BFP8 (KL 0,02360 frente a 0,00174; 94,97 % frente a 98,67 % de acuerdo top-1) y puede degradar tareas largas o sensibles.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones multilingues en este repositorio; dichos riesgos deben evaluarse en la model card del base model.
- La evaluacion de fidelidad y de rendimiento cubre solo posiciones en ingles y coreano, y decodificacion greedy; no cubre la ruta de vision ni tareas de razonamiento.
- No hay informacion sobre soporte de herramientas, agentes o capacidades especificas de la variante cuantizada.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta; no existe validacion externa publicada.
- La licencia del repositorio es Apache 2.0, pero las condiciones de uso derivadas del modelo base Google deben verificarse antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
