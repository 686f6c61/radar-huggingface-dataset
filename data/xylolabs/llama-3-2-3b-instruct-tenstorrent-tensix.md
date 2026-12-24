# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es un paquete de pesos cuantizados de meta-llama/Llama-3.2-3B-Instruct publicado por Xylolabs (XylolabsInc) y preparado para ejecutarse sobre hardware Tenstorrent (arquitectura Tensix, con los chips Blackhole y Wormhole como destinos habituales). No es un modelo nuevo: es una redistribucion del modelo instruct de 3.000 millones de parametros de Meta con los pesos de atencion y MLP transformados a formato block floating point (BFP) nativo de Tenstorrent, concretamente `bfloat4_b` y `bfloat8_b`, mientras el resto de pesos se mantiene en BF16.

El interes tecnico esta en que evita depender de CUDA: permite servir un modelo de 3B generativo sobre aceleradores Tenstorrent con `tt-metal`/`ttnn`, reduciendo el peso empaquetado a 2,383 GB en la variante de 4 bits y 3,792 GB en la de 8 bits, con una perdida de fidelidad respecto al original medida como KL medio de 0,0442 y 0,0008 respectivamente. La variante de 4 bits ejecutada en un unico chip Blackhole p300c alcanza 155,03 tokens/s en generacion con 77,5 W de consumo y 0,493 J/token, cifras relevantes para inferencia de borde o entornos con restricciones energeticas.

El repositorio incluye dos carpetas (`bfp4-packed/` y `bfp8-packed/`) y documentacion de benchmarks, pero no hay publicados resultados de tareas estandar (MMLU, GSM8K, HumanEval) sobre esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo (familia Llama 3.2), con pesos cuantizados en block floating point para Tensix |
| Parametros totales | 3.200 millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base model soporta 128k en la familia Llama 3.2) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point) en atencion y MLP; resto de capas en BF16 |
| Idiomas soportados | ingles (en) y coreano (ko) declarados; el modelo base es multilingue pero el repo solo declara en y ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy de Meta) |
| Formato de pesos | safetensors en layout packed para Tenstorrent; conversion a BF16 con `tensix_bfp.packed unpack` |

Tamanos y fidelidad de las carpetas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`; resto BF16 | 2,383 | 0,0442 |
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`; resto BF16 | 3,792 | 0,0008 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct original: transformer causal con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y capas MLP con activacion SiLU/SwiGLU. Xylolabs no reentrena desde cero: aplica un proceso de cuantizacion inventariado en su repositorio `tensix-bfp-gptq` (el propio nombre del tag indica GPTQ) que lleva los pesos de atencion y MLP a block floating point en las variantes `bfloat4_b` y `bfloat8_b`, compatibles con los kernels Tensix de `tt-metal`/`ttnn`.

El paquete no describe la composicion de datos de entrenamiento ni la existencia de RLHF/DPO adicionales, que corresponderian al modelo base de Meta y no estan detalladas en esta ficha. Como control de calidad se reporta que las capas 0, 14 y 27 alcanzan PCC >= 0,999962, y que la decodificacion greedy coincide con Transformers en 31/32 con un empate en `bfp4-packed` a 1 y 2 chips, y 32/32 en `bfp4-packed` a 4 chips y en `bfp8-packed` a 1, 2 y 4 chips.

## Capacidades

- Generacion de texto autoregresiva e instrucciones conversacionales (hereda el comportamiento instruct del modelo base).
- Razonamiento de un solo paso orientado a peticiones de usuario; el modelo base soporta razonamiento moderado y matematicas basicas.
- Generacion de codigo y edicion guiada por instrucciones, en la medida en que lo permite un modelo de 3B.
- Soporte de function calling/calling de herramientas heredado del base model, aunque el repo no documenta plantilla de chat ni modo de razonamiento especifico.
- Capacidades multilingues limitadas a las declaradas en el repo (ingles y coreano); el uso en otros idiomas no esta garantizado.
- Ejecucion en aceleradores Tenstorrent (Blackhole y Wormhole) mediante `tensix-runner` y `ttnn`, incluyendo trazado de decodificacion.
- No incluye vision ni audio (es un modelo texto).
- No se menciona modo de pensamiento ni etiquetas think en la informacion del repo.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: desplegar un asistente conversacional en una TT-QuietBox 2 o una placa Blackhole p300c sin depender de CUDA, consiguiendo ~155 tokens/s por chip con 77,5 W.
- Atencion al cliente en entornos de borde: el modelo puede atender peticiones de primer nivel con contexto moderado usando la variante `bfp4-packed`, que cabe en 2,383 GB empaquetados y reduce el consumo a menos de 1 J/token.
- Clasificacion y extraccion de informacion en lotes: usar `bfp8-packed` (KL medio 0,0008) cuando interesa mayor fidelidad frente al modelo original en tareas de parsing de texto.
- Prototipado de agentes: aprovechar el soporte de instrucciones para construir flujos de razonamiento encadenado con tool calling en bucle, ejecutados sobre una o varias tarjetas Tenstorrent.
- Generacion asistida de codigo en entornos aislados: correr el modelo localmente para autocompletado o generacion de snippets pequenos sin enviar datos a servicios externos.
- Investigacion sobre cuantizacion block floating point: reproducir y comparar perdida de calidad (KL medio 0,0442 frente a 0,0008) y coste energetico (0,493 frente a 0,665 J/token en un chip) entre `bfloat4_b` y `bfloat8_b`.
- Despliegue en entornos con restricciones de consumo electrico: el dato de 77,5 W y 0,493 J/token con un chip Blackhole lo hace util en escenarios de borde con presupuesto energetico estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas estandar (MMLU, HumanEval, GSM8K, etc.).

Sí se publican medidas de sistema para Tenstorrent Blackhole `p300c` (180 W TDP, reloj de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` 2026-12-15 a 2026-12-18):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| `bfp8-packed/` | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| `bfp8-packed/` | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

## Requisitos de hardware

- Hardware destinatario: aceleradores Tenstorrent con arquitectura Tensix (Blackhole p300c y Wormhole). Los datos publicados son de Blackhole p300c con 180 W de TDP.
- No requiere VRAM de GPU convencional: no esta pensado para NVIDIA, AMD ni CPU. La ejecucion se hace con `tensix-runner` sobre `ttnn`/`tt-metal`.
- Espacio en disco: 2,383 GB empaquetados para `bfp4-packed/` y 3,792 GB para `bfp8-packed/`; el repo completo ocupa 5,4 GB.
- Se puede ejecutar en configuraciones de 1, 2 o 4 chips. Con un solo chip, `bfp4-packed/` obtiene el mejor equilibrio throughput/consumo (155,03 tok/s con 77,5 W).
- Software: `tensix-runner` v0.2.0 o posterior, `ttnn 0.83.0`, y `tensix_bfp.packed unpack` (del repositorio `XylolabsInc/tensix-bfp-gptq`) para convertir a BF16.
- Escalado observado: con 2 chips el throughput de generacion sube hasta 221,31 tokens/s en `bfp4-packed/`, mientras que 4 chips reduce el rendimiento (202,56 tokens/s) y multiplica el consumo (197,6 W), lo que sugiere que para este modelo de 3B lo optimo es 1 o 2 chips.
- No hay datos de latencia por peticion ni de throughput en GPU convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/consumo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (`bfp4-packed`) | 3,2 B | no disponible | 155,03 tok/s, 77,5 W, 0,493 J/tok (1 chip Blackhole) | Llama 3.2 Community | Hugging Face Xylolabs |
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (`bfp8-packed`) | 3,2 B | no disponible | 103,03 tok/s, 76,2 W, 0,665 J/tok (1 chip Blackhole) | Llama 3.2 Community | Hugging Face Xylolabs |
| meta-llama/Llama-3.2-3B-Instruct (original BF16) | 3,2 B | 128k (familia Llama 3.2) | no disponible | Llama 3.2 Community | Hugging Face Meta |
| Modelos 3B en GPU con cuantizacion GGUF | no disponible | no disponible | no disponible | dependiente del modelo base | no disponible (no se aportan datos comparables) |

La comparativa estricta de rendimiento con otros formatos (GGUF, AWQ) no esta disponible en la informacion proporcionada, y no se han publicado resultados de tareas de referencia para esta cuantizacion.

## Limitaciones y advertencias

- El modelo no es una contribucion oficial de Tenstorrent: la propia model card aclara que es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- La ventana de contexto no esta documentada en esta ficha; las medidas d4096 muestran el comportamiento con 4096 tokens, pero no se asegura un contexto util de 128k como en el base model.
- La decodificacion greedy con `bfp4-packed` a 1 y 2 chips presenta un empate en 31/32 frente a Transformers, lo que implica divergencias puntuales respecto al modelo de referencia.
- Mayor perdida de fidelidad en `bfloat4_b` (KL medio 0,0442) frente a `bfloat8_b` (0,0008); no se recomienda `bfp4-packed` para tareas que dependan de precision exacta.
- Herencia de sesgos, conocimientos e idiomas del Llama-3.2-3B-Instruct original; riesgo de alucinacion propio de un modelo de 3B. Solo se declaran en y ko como idiomas del repo.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy de Meta, que imponen condiciones al uso comercial y a la redistribucion; cualquier despliegue en produccion debe revisar estos terminos.
- Dependencia de un stack de software muy especifico (`tensix-runner` >= v0.2.0, `ttnn 0.83.0`, herramientas `tensix-bfp-gptq`); no hay ruta documentada para ejecutarlo fuera de hardware Tenstorrent.
- El rendimiento no escala de forma mononea con chips (degradacion al pasar de 2 a 4 chips), por lo que conviene medir antes de elegir topologia.
- Numero de descargas (23) y likes (0) muy bajos; el repo es reciente (creado en noviembre de 2026) y no existen datos de robustez en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: ./BENCHMARKS.md
- Licencia y politica de uso: ./LICENSE y ./USE_POLICY.md
- Avisos y cambios: ./NOTICE
