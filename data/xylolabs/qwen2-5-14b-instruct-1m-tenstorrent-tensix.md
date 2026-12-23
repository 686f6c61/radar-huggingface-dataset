# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix es una cuantizacion y empaquetado especifico para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) del modelo Qwen2.5-14B-Instruct-1M, publicado por Xylolabs. El modelo base es un transformer denso de 14.000 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto extendida de 1 millon de tokens y entrenado para seguir instrucciones en tareas de generacion de texto.

El valor de esta publicacion no reside en el modelo en si, sino en el formato: pesos empaquetados en tiles con cuantizacion block-floating-point (bfloat8_b y bfloat4_b) listos para ejecutarse sobre NPUs de Tenstorrent mediante el runtime tensix-runner (v0.2.0 o superior, con Dual-Chunk Attention). Se ofrecen dos variantes: BFP4 (13,764 GB empaquetados, KL medio de 0,07850 frente a BF16) y BFP8 (17,161 GB, KL medio de 0,00197).

Es relevante porque demuestra la viabilidad de ejecutar un modelo de 14B con contexto de 1M en hardware alternativo a GPU, con metricas de rendimiento y de degradacion de calidad publicadas de forma explicita. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (1M, segun el modelo base) |
| Tipos de cuantizacion | Block-floating-point: bfloat8_b y bfloat4_b (variantes BFP8 y BFP4); resto en bf16 |
| Idiomas soportados | Ingles (etiqueta de la model card); el modelo base Qwen2.5 soporta multilingue, pero esta publicacion declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles para Tenstorrent Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

Datos adicionales de las variantes:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4 (`bfp4-packed/`) | MLP gate/up en bfloat4_b; atencion y MLP down en bfloat8_b; resto bf16 | 13,764 | 0,07850 |
| BFP8 (`bfp8-packed/`) | Atencion y MLP en bfloat8_b; resto bf16 | 17,161 | 0,00197 |

El KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14B parametros con atencion de contexto largo que permite ventanas de hasta 1M de tokens, ajustado con instrucciones (post-entrenamiento con datos supervisados y preferencias, segun la practica habitual de la familia Qwen2.5). La model card de esta publicacion no aporta detalles adicionales sobre el entrenamiento del modelo base.

La contribucion tecnica de esta ficha es el pipeline de cuantizacion y empaquetado para Tensix. Los pesos se organizan en tiles compatibles con el formato de datos de los nucleos Tensix, usando cuantizacion block-floating-point con formatos bfloat8_b y bfloat4_b. La variante BFP4 aplica 4 bits a las proyecciones gate y up del MLP (las de mayor coste computacional) y 8 bits a la atencion y a la proyeccion down del MLP, manteniendo el resto en bf16. La variante BFP8 usa 8 bits en atencion y MLP. El runtime tensix-runner v0.2.0 introduce Dual-Chunk Attention para gestionar el contexto largo en el acelerador.

## Capacidades

- Generacion de texto e instrucciones en ingles (etiqueta de idioma de la publicacion).
- Razonamiento de contexto largo: el modelo base soporta hasta 1M de tokens, lo que habilita tareas sobre documentos extensos.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen2.5-14B-Instruct.
- Tool calling y function calling: soportados por el modelo base Qwen2.5-Instruct (no documentado de forma especifica en esta publicacion).
- Razonamiento multi-paso y uso como agente: heredado del modelo base.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Modo de traza (`--trace`) en el runtime, con coincidencia exacta greedy 32/32 entre ejecucion eager y trazada.
- No incluye vision, audio ni modo thinking explicito en esta publicacion.

## Casos de uso

- Analisis de documentos extensos en ingles: con 1M de tokens de contexto, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado, algo util en entornos con NPUs Tenstorrent donde se quiera evitar el coste de GPU.
- Despliegue en hardware Tenstorrent para inferencia de bajo consumo: la variante BFP4 consume 78,1 W por chip en decodificacion, con 2,749 J/token, lo que la hace adecuada para servidores con restricciones energeticas o para inferencia en el borde con QuietBox 2.
- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite mantener historiales de conversacion muy largos y contexto de cuenta del cliente sin resumenes intermedios.
- Generacion de codigo asistida en pipelines internos: el modelo base Qwen2.5-14B-Instruct rinde bien en generacion de codigo y puede integrarse en flujos de revision o autocompletado sobre infraestructura Tenstorrent.
- Evaluacion de cuantizacion en produccion: las dos variantes (BFP4 y BFP8) permiten comparar en el mismo hardware el compromiso entre tamano (13,764 GB frente a 17,161 GB) y fidelidad (KL 0,07850 frente a 0,00197), util para decidir el nivel de cuantizacion por caso de uso.
- Investigacion sobre block-floating-point en aceleradores: el repositorio y el runtime tensix-runner sirven como banco de pruebas para estudiar el impacto de bfloat4_b y bfloat8_b en modelos de 14B.
- Razonamiento sobre corpus tecnicos en ingles: preguntas y respuestas sobre documentacion extensa, con la ventaja de ejecutarse en un chip Blackhole p300c con 2.164,56 tok/s de prefill (pp512) en BFP4.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels del 21-12-2026, decodificacion trazada de un solo usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| `bfp4-packed/` | 2 | 1.722,49 | 36,61 | 33,21 | - | - | - |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.184 posiciones de ingles y coreano):

| Variante | KL medio a BF16 |
|---|---:|
| BFP4 | 0,07850 |
| BFP8 | 0,00197 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, QuietBox 2).
- Tamano en disco de los pesos empaquetados: 13,764 GB (BFP4) y 17,161 GB (BFP8); el repositorio completo ocupa 27,8 GB.
- No se especifica VRAM porque el modelo no esta pensado para GPU; se ejecuta sobre memoria de los chips Tensix.
- No hay datos publicados sobre ejecucion en GPU consumer (RTX 4090, etc.) con este formato de pesos; el runtime tensix-runner es especifico de Tenstorrent.
- Despliegue: tensix-runner v0.2.0 o superior (con Dual-Chunk Attention), descarga con `hf download` y ejecucion con `tensix-runner run <carpeta> "<prompt>" --trace`.
- Throughput medido (BFP4, un chip): 2.164,56 tok/s de prefill (pp512), 27,75 tok/s de decodificacion a distancia 0, 25,73 tok/s a distancia 4096 y 28,39 tok/s en tg512. Con dos chips: 1.722,49 tok/s de prefill y 36,61 tok/s de decodificacion a distancia 0.
- Consumo: 78,1 W de placa y 2,749 J/token en BFP4 con un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix (este) | 14B | 1M | Safetensors empaquetados BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | Safetensors BF16 para GPU | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF/AWQ del mismo base | 14B | 1M | GGUF, AWQ, GPTQ para GPU/CPU | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa con alternativas de otros fabricantes de aceleradores (por ejemplo, formatos para TPU o NPU de terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma; aunque el modelo base es multilingue, el empaquetado y las pruebas de KL incluyen coreano pero no se garantiza el rendimiento en otros idiomas.
- La variante BFP4 introduce una degradacion medible: KL medio de 0,07850 frente a 0,00197 en BFP8. Para tareas sensibles a la fidelidad conviene usar BFP8.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; no hay evaluaciones de alucinacion especificas para esta cuantizacion.
- Dependencia fuerte del runtime: requiere tensix-runner v0.2.0 o superior y kernels tensix-kernels concretos (fechas del 21-12-2026 en las mediciones); versiones distintas pueden cambiar el rendimiento o la compatibilidad.
- No es un proyecto oficial de Tenstorrent: la model card indica que es un proyecto comunitario independiente, sin afiliacion ni patrocinio de Tenstorrent Inc.
- El rendimiento publicado corresponde a un solo usuario y a decodificacion trazada; no hay datos de concurrencia, batching ni latencia bajo carga.
- El contexto de 1M tokens no esta validado en esta publicacion con mediciones de rendimiento a distancias cercanas al millon; las pruebas llegan a d4096.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base y las marcas registradas de Tenstorrent.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
