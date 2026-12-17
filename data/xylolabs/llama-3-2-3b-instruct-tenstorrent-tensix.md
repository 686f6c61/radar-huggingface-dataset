# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (chips Blackhole y Wormhole). El modelo mantiene la arquitectura original de Llama 3.2 3B Instruct, pero los pesos de atencion y MLP se almacenan en formato de bloque de coma flotante (block-floating-point, BFP) con dos variantes: `bfloat4_b` y `bfloat8_b`, empaquetadas como tiles Tensix para su carga directa en hardware.

El objetivo es ofrecer una via de despliegue de un LLM de 3B parametros en hardware de inferencia no-GPU de Tenstorrent, con cuantizacion especifica para la unidad Tensix y mediciones reales de rendimiento y consumo energetico en Blackhole `p300c` (180 W TDP). El repositorio ocupa 5,4 GB e incluye dos carpetas (`bfp4-packed/` y `bfp8-packed/`) con distintos compromisos entre tamano, fidelidad numerica (KL respecto a BF16) y velocidad.

Es relevante para desarrolladores que trabajan con aceleradores Tenstorrent mediante `tt-metal`/`ttnn` y buscan un modelo instructivo pequeno, multilingue (ingles y coreano) y con licencia Llama 3.2, con cifras publicadas de latencia, throughput y energia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, cuantizado a tiles Tensix BFP) |
| Parametros totales | ~3.210 millones (modelo base Llama 3.2 3B); parametros efectivos del repo no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no se indica en la model card) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card; el modelo base soporta mas idiomas oficialmente |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (safetensors en el repo), con carpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint oficial `meta-llama/Llama-3.2-3B-Instruct`. No se ha reentrenado: los pesos de atencion y de las capas MLP se convierten a formatos de bloque de coma flotante propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), mientras que el resto de tensores (embeddings, normas, cabezas, etc.) permanecen en BF16. Los pesos se empaquetan en tiles Tensix para su carga directa por `ttnn`/`tt-metal`.

La cuantizacion se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs (disponible en GitHub). La model card reporta la fidelidad numerica como divergencia KL media respecto a BF16: 0,0442 para `bfp4-packed` y 0,0008 para `bfp8-packed`. En Blackhole `p300c`, las capas 0, 14 y 27 alcanzan PCC >= 0,999962, y la decodificacion greedy coincide con Transformers en 31/32 casos mas un empate para `bfp4-packed` en 1 y 2 chips, y en 32/32 para `bfp4-packed` en 4 chips y `bfp8-packed`.

El despliegue se hace con `tensix-runner` (repositorio de Xylolabs), con decodificacion trazada (traced decode) y MTP desactivado en las mediciones publicadas. Las herramientas de conversion e inspeccion (`tensix_bfp.packed unpack`) permiten desempaquetar los tiles a BF16.

## Capacidades

- Generacion de texto instructiva en ingles y coreano (idiomas declarados en la model card).
- Razonamiento conversacional multi-turno y seguimiento de instrucciones, heredado de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base; no se detallan en la model card).
- Soporte de tool calling / function calling: no disponible en la model card; depende de la plantilla de chat del modelo base.
- Razonamiento multi-paso y uso como agente: no documentado especificamente para esta version cuantizada.
- Capacidades multilingues: limitadas a los idiomas declarados (en, ko) en la model card; el modelo base soporta oficialmente mas idiomas.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) mediante `ttnn`/`tt-metal` y `tensix-runner`.
- Dos perfiles de cuantizacion intercambiables (BFP4 y BFP8) para ajustar fidelidad frente a tamano y velocidad.
- Decodificacion greedy determinista verificada frente a Transformers (32/32 coincidencias en configuraciones indicadas).

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un LLM instructivo de 3B en Blackhole `p300c` (TT-QuietBox 2) usando `tensix-runner`, aprovechando el bajo consumo (77,5 W con `bfp4-packed` en 1 chip) y el throughput de decodificacion sostenida (157,14 tok/s).
- Servicio de chat de baja latencia en ingles o coreano: el modelo responde instrucciones conversacionales con una ventana de contexto amplia heredada de Llama 3.2 (hasta 128k tokens en el modelo base), adecuado para asistentes con historial largo.
- Evaluacion de cuantizacion BFP en produccion: comparar `bfp4-packed` (2,383 GB empaquetados, KL 0,0442) frente a `bfp8-packed` (3,792 GB, KL 0,0008) para elegir el compromiso fidelidad/velocidad en funcion del caso.
- Prototipado de pipelines en `ttnn`/`tt-metal`: usar el modelo como referencia para validar kernels, trazado de decodificacion y rendimiento en chips Tensix antes de portar modelos mayores.
- Despliegue en entornos con restricciones energeticas: el consumo medido (77,5 W en 1 chip para `bfp4-packed`, 0,493 J/token) lo hace apto para nodos edge o racks con presupuesto termico limitado.
- Generacion de texto y resumenes en ingles/coreano en aplicaciones internas: tareas de redaccion, extraccion y clasificacion con un modelo de 3B ejecutado en hardware Tenstorrent.
- Investigacion en cuantizacion de bloque de coma flotante: el repo incluye `BENCHMARKS.md` y utilidades de desempaquetado para reproducir y extender los resultados.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |

Fidelidad numerica reportada:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 2,383 | 0,0442 |
| `bfp8-packed/` | 3,792 | 0,0008 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la model card. Las cifras de fidelidad se limitan a la divergencia KL frente a BF16 y a la coincidencia de decodificacion greedy con Transformers.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2). La model card cita tambien los tags `tenstorrent`, `tensix`, `tt-metal` y `ttnn`; no se documentan requisitos para Wormhole.
- VRAM/espacio: no es GPU; el almacenamiento empaquetado es de 2,383 GB (`bfp4-packed`) y 3,792 GB (`bfp8-packed`), y el repo completo ocupa 5,4 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole `p300c`. El mejor throughput sostenido se obtiene con 2 chips en `bfp4-packed` (221,31 tok/s, 128,6 W).
- Consumo: entre 76,2 W y 197,6 W segun configuracion; energia por token entre 0,493 y 0,976 J/tok.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) y `ttnn 0.83.0`; conversion/desempaquetado con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI: los pesos estan en formato de tiles Tensix, no GGUF ni safetensors estandar de Transformers.
- No cabe en GPU de consumo en su formato actual; para ejecutarlo en GPU habria que desempaquetar a BF16 y usar el checkpoint original de Llama 3.2 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix | ~3,2B | 128k (heredado) | Tiles Tensix BFP4/BFP8, Blackhole | Llama 3.2 Community | Hugging Face, 127 descargas |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2B | 128k | safetensors BF16, GPU/CPU | Llama 3.2 Community | Hugging Face, oficial |
| Llama-3.2-3B-Instruct cuantizado en GGUF (comunidad) | ~3,2B | 128k | GGUF (Q4/Q8), llama.cpp | Llama 3.2 Community | Multiples repos comunitarios |
| Llama-3.2-1B-Instruct | ~1,2B | 128k | safetensors BF16 | Llama 3.2 Community | Hugging Face, oficial |

La diferencia clave frente al checkpoint oficial es el formato de pesos y el hardware: esta version solo es directamente ejecutable en Tensix mediante `tensix-runner`, a cambio de un consumo energetico medido y throughput de decodificacion documentado. Frente a cuantizaciones GGUF comunitarias, no son intercambiables: los tiles Tensix no cargan en llama.cpp.

## Limitaciones y advertencias

- Solo es ejecutable en hardware Tenstorrent Tensix con `ttnn`/`tt-metal` y `tensix-runner`; no es un checkpoint estandar de Transformers ni GGUF.
- La cuantizacion BFP4 introduce divergencia numerica (KL 0,0442 frente a BF16) y puede degradar tareas sensibles a precision; BFP8 reduce la KL a 0,0008 a costa de mayor tamano y menor velocidad.
- El modelo base Llama 3.2 3B puede alucinar y tiene sesgos conocidos de los datos de entrenamiento de Meta; no se documentan evaluaciones de seguridad especificas para esta version cuantizada.
- Idiomas declarados: ingles y coreano. El rendimiento en otros idiomas no esta garantizado por la model card.
- Licencia Llama 3.2 Community con Acceptable Use Policy: hay restricciones de uso comercial y requisitos de atribucion ("Built with Llama"); revisar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones publicadas usan configuraciones concretas (batch 1, decodificacion trazada, MTP desactivado, versiones especificas de `ttnn` y `tensix-runner`); el rendimiento puede variar con otras configuraciones.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta version cuantizada.
- El soporte de tool calling y de agentes no esta documentado en la model card; depende de la plantilla de chat del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: `BENCHMARKS.md` dentro del repositorio del modelo
- Licencia Llama 3.2: `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
- Pagina de Tenstorrent (fabricante del hardware): https://tenstorrent.com
