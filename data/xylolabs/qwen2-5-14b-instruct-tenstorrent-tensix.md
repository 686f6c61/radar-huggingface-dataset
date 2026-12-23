# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen/Qwen2.5-14B-Instruct publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: los pesos y la arquitectura subyacente son los del Qwen2.5-14B-Instruct de Alibaba, pero reordenados en tiles Tensix y cuantizados con formatos de bloque en coma flotante (block floating point) propios del hardware, con una precision por carpeta.

El repositorio ofrece dos variantes: `bfp4-packed/` (13,764 GB empaquetados, con MLP gate/up en `bfloat4_b`, atencion y MLP down en `bfloat8_b` y el resto en `bf16`) y `bfp8-packed/` (17,161 GB, con atencion y MLP en `bfloat8_b` y el resto en `bf16`). La divergencia respecto al BF16 original se mide con KL sobre 16.104 posiciones de texto en ingles y coreano: 0,10044 para BFP4 y 0,00248 para BFP8.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 14B parametros en aceleradores Tenstorrent con un runner propio (`tensix-runner`), con metricas de rendimiento y consumo publicadas para Blackhole p300c en configuraciones de 1, 2 y 4 chips. La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-14B-Instruct), pesos empaquetados en tiles Tensix |
| Parametros totales | 14B (heredados del modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b`, `bfloat8_b` y `bf16` (una precision por carpeta: `bfp4-packed/`, `bfp8-packed/`) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card; la evaluacion KL incluye tambien coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); conversion a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-14B-Instruct original: un transformer decoder-only de 14.000 millones de parametros, entrenado por Alibaba con datos en multiples idiomas y ajustado con instrucciones. Xylolabs no reentrena el modelo; lo que hace es cuantizar los pesos con GPTQ sobre formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) y empaquetarlos en tiles Tensix para que `tt-metal`/`ttnn` los consuma sin conversion en tiempo de ejecucion.

La innovacion tecnica del repositorio es la asignacion de precision por modulo: en `bfp4-packed/` las capas mas sensibles (atencion y MLP down) se mantienen en `bfloat8_b` mientras que gate/up del MLP bajan a `bfloat4_b`, y el resto queda en `bf16`. En `bfp8-packed/` toda la atencion y el MLP usan `bfloat8_b`. El impacto se cuantifica con KL frente a BF16 (0,10044 y 0,00248 respectivamente) y con verificacion de coincidencia greedy-32 frente a transformers (32/32 en 1 y 2 chips, 31+1/32 en 4 chips, PCC minimo por capa >= 0,999957).

## Capacidades

- Generacion de texto en ingles con el comportamiento instruct del Qwen2.5-14B-Instruct (razonamiento, codigo, matematicas y conocimiento general heredados del modelo base).
- Conversacion multi-turno y seguimiento de instrucciones, segun el ajuste instruct del modelo base.
- Ejecucion nativa en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`, con decodificacion trazada (plain traced decode, MTP desactivado).
- Escalado multi-chip: soporte de 1, 2 y 4 chips en Blackhole con metricas de throughput y consumo publicadas.
- Conversion de vuelta a BF16 con `tensix-bfp-gptq` para inspeccion o uso fuera del hardware Tensix.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (depende del modelo base y no se documenta en esta model card).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo instruct de 14B en Blackhole p300c (180 W TDP) con `tensix-runner`, aprovechando las metricas publicadas de 28,08 tok/s en decode tg128 con 1 chip y 44,65 tok/s con 4 chips en `bfp4-packed/`.
- Servicio de generacion de texto de baja latencia energética: en configuracion de 1 chip y `bfp4-packed/`, el consumo medido es de 78,3 W y 2,809 J/token, adecuado para entornos con presupuesto de energia restringido.
- Evaluacion de cuantizacion en produccion: comparar `bfp4-packed/` (KL 0,10044) y `bfp8-packed/` (KL 0,00248) frente a BF16 para decidir el equilibrio entre tamano (13,764 GB frente a 17,161 GB) y fidelidad.
- Investigacion en aceleradores: usar el modelo como carga de trabajo de referencia para medir escalado multi-chip en Blackhole (prefill pp512 de 2.176,35 tok/s con 1 chip frente a 4.440,57 tok/s con 4 chips en BFP4).
- Asistentes conversacionales internos en ingles: el modelo base Qwen2.5-14B-Instruct esta ajustado para instrucciones, y la variante BFP8 preserva la distribucion de salida con KL 0,00248.
- Prototipado de pipelines de texto en entornos Tenstorrent: validar integraciones con `tt-metal`/`ttnn` y `tt-forge` antes de portar modelos propios al formato de tiles Tensix.
- Generacion de codigo y tareas tecnicas en ingles: heredadas del modelo base, siempre que la perdida de cuantizacion sea aceptable (preferible BFP8 para tareas sensibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de fidelidad respecto a BF16 y de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp4-packed/` | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| `bfp4-packed/` | 4 | 4.440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| `bfp8-packed/` | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| `bfp8-packed/` | 4 | 3.709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

Fidelidad frente a BF16: KL media de 0,10044 (BFP4) y 0,00248 (BFP8) sobre 16.104 posiciones en ingles y coreano. Coincidencia greedy-32 con transformers: 32/32 en 1 y 2 chips, 31+1/32 en 4 chips, con PCC minimo por capa >= 0,999957. Entorno de medida: `tensix-runner` (fuente del 15 al 18 de diciembre de 2026), `tensix-kernels` (14 al 17 de diciembre de 2026) y TT-NN 0.83.0.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta disenado para NPU Tensix (Wormhole y Blackhole), no para GPU. El tamano empaquetado es de 13,764 GB (`bfp4-packed/`) y 17,161 GB (`bfp8-packed/`).
- GPU recomendadas: no disponible; el repositorio no documenta ejecucion en GPU. La conversion a BF16 con `tensix-bfp-gptq` permitiria en teoria usar el modelo fuera de Tensix, pero no se detallan requisitos.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` (runner de Xylolabs) sobre `tt-metal`/`ttnn` y `tt-forge`; descarga con `hf download` y ejecucion con `tensix-runner run <carpeta> "<prompt>" --kernels <ruta>`.
- Latencia y throughput: medidos en Blackhole p300c con 1, 2 y 4 chips (ver tabla de benchmarks). En `bfp4-packed/` con 1 chip, 28,08 tok/s en decode tg128 y 2.176,35 tok/s en prefill pp512; con 4 chips, 44,65 tok/s y 4.440,57 tok/s respectivamente. El escalado de prefill no es monotono: 2 chips rinden menos que 1 chip en pp512 (656,57 frente a 2.176,35 tok/s), un caveat a tener en cuenta al dimensionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 14B | no disponible | KL 0,10044 / 0,00248 frente a BF16; 28,08-44,65 tok/s decode en Blackhole | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | no disponible | Referencia BF16 del modelo base | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (GPTQ/AWQ/GGUF) | 14B | no disponible | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas; no se dispone de datos de benchmarks de calidad para situar esta variante frente a alternativas de 14B en tareas estandar.

## Limitaciones y advertencias

- El modelo esta pensado para NPU Tensix (Wormhole, Blackhole); no es un checkpoint portable a GPU sin conversion previa a BF16 con `tensix-bfp-gptq`.
- La model card declara solo ingles (`language: en`), aunque la evaluacion KL incluye coreano; el soporte multilingue real no esta documentado.
- La variante BFP4 introduce una divergencia notable frente a BF16 (KL 0,10044, unas 40 veces mayor que BFP8); para tareas sensibles conviene BFP8.
- En configuracion de 4 chips la coincidencia greedy-32 cae a 31+1/32 frente a transformers, lo que indica pequenas diferencias de generacion respecto a la referencia.
- El escalado multi-chip no es lineal y el prefill con 2 chips es mas lento que con 1 chip en las medidas publicadas.
- Riesgo de alucinacion y sesgos: heredados del Qwen2.5-14B-Instruct base; no se documentan evaluaciones de seguridad ni de sesgo en esta model card.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; se debe citar Qwen2.5 y respetar las marcas registradas de Tenstorrent (proyecto comunitario no afiliado a Tenstorrent Inc.).
- Repositorio con muy poca traccion (42 descargas, 0 likes) y creado en noviembre de 2026; el soporte y la mantenibilidad no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
