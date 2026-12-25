# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion del modelo base meta-llama/Llama-3.1-8B publicada por Xylolabs, orientada especificamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Los pesos se almacenan como tiles Tensix empaquetados, con una precision distinta por carpeta: la variante BFP4 usa `bfloat4_b` en atencion y en las proyecciones gate/up del MLP, `bfloat8_b` en la proyeccion down del MLP y `bf16` en el resto; la variante BFP8 usa `bfloat8_b` en atencion y MLP y `bf16` en el resto.

El objetivo es reducir el espacio ocupado y el coste energetico por token en hardware NPU de Tenstorrent, manteniendo una divergencia baja respecto al modelo original (KL media de 0,03860 para BFP4 y 0,00095 para BFP8, medida sobre 8.184 posiciones). Es relevante porque permite ejecutar un modelo de 8.000 millones de parametros con formato block floating point nativo en chips Wormhole/Blackhole mediante el runner `tensix-runner`, con tasas de generacion de hasta 118,14 tokens/s con 4 chips en BFP4.

El modelo conserva la arquitectura, el tokenizador y la licencia Llama 3.1 del original. La cuantizacion no esta pensada para inferencia generica en GPU o CPU con transformers, sino para el stack tt-metal/ttnn/tt-forge de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, pero no se confirma en la ficha) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b`, `bfloat8_b` y `bf16` segun carpeta y capa; carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (etiqueta principal del repo: en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (tiles Tensix empaquetados; repo de 14,4 GB) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo meta-llama/Llama-3.1-8B. No se ha entrenado un modelo nuevo: se han transformado los pesos originales a formatos block floating point compatibles con los nucleos Tensix de Tenstorrent. La variante `bfp4-packed/` aplica `bfloat4_b` a las matrices de atencion y a las proyecciones gate y up del MLP, `bfloat8_b` a la proyeccion down del MLP y mantiene `bf16` en las capas restantes (normalizaciones, embeddings, lm_head, etc.). La variante `bfp8-packed/` usa `bfloat8_b` en atencion y MLP completos y `bf16` en el resto.

El proceso de cuantizacion se apoya en la herramienta `tensix-bfp-gptq`, que permite desempaquetar los pesos a BF16 y previsiblemente aplicar tecnicas de cuantizacion tipo GPTQ (inducido por el nombre del repositorio). El calculo de la divergencia se realiza con KL sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, lo que da una medida objetiva de la perdida de fidelidad respecto al modelo original: 0,03860 en BFP4 y 0,00095 en BFP8. No se documentan detalles sobre datos de RLHF/DPO adicionales ni sobre reentrenamiento; el comportamiento esperado es el del modelo base Llama 3.1 8B.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (en, de, fr, it, pt, hi, es, th).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo original.
- Soporte de tool calling y function calling en el formato de chat de Llama 3.1 (no documentado explicitamente en la ficha).
- Compatibilidad con flujos multi-turno y agentes en la medida en que lo permita el contexto del modelo base.
- Ejecucion especifica en aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: despliegue de Llama 3.1 8B en TT-QuietBox 2 (Blackhole) con cuantizacion BFP4, donde se miden 57,48 tokens/s con un chip a 79,8 W y 118,14 tokens/s con cuatro chips a 236,7 W.
- Servidores de inferencia energeticamente eficientes: la metrica de 1,101 J/token en BFP4 con un chip permite estimar el coste por consulta en entornos con presupuesto termico o electrico ajustado.
- Prototipado y evaluacion de cuantizacion block floating point: util para investigadores que quieran comparar BFP4 frente a BFP8 con un KL medido (0,03860 frente a 0,00095) y validar tecnicas GPTQ en Tenstorrent.
- Despliegue en edge o sistemas embebidos con NPU dedicada: la reduccion de tamano empaquetado (6,985 GB en BFP4 frente a 9,535 GB en BFP8) permite encajar el modelo en configuraciones con memoria limitada de chip.
- Generacion asistida en pipelines internos con agentes: usar `tensix-runner` como motor de generacion para tareas de redaccion, resumen o respuesta a preguntas con el modelo Llama 3.1 8B como backend.
- Investigacion en hardware alternativo: medir throughput (pp512, tg128, d4096) y escalado con 1, 2 y 4 chips Blackhole para estudiar el rendimiento de la topologia Tensix.
- Reempaquetado y validacion: usar `tensix-bfp-gptq unpack` para volver a BF16 y comparar salidas greedy frente a la implementacion de transformers (se reporta coincidencia 32/32 y PCC minimo por capa >= 0,999978).

## Benchmarks y rendimiento

Los datos disponibles corresponden a rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decodificacion trazada simple sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| bfp8-packed/ | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| bfp4-packed/ | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| bfp8-packed/ | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| bfp4-packed/ | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| bfp8-packed/ | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Divergencia medida:

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| bfp4-packed/ | 6,985 | 0,03860 |
| bfp8-packed/ | 9,535 | 0,00095 |

La KL cubre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano (texto plano). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible. La coincidencia greedy-32 con transformers se reporta como 32/32 con PCC minimo por capa >= 0,999978 para 1 chip, 2 chips y BFP4 con 4 chips.

## Requisitos de hardware

- VRAM/RAM: el modelo esta pensado para ejecutarse en NPU Tenstorrent; el tamano empaquetado es de 6,985 GB (BFP4) y 9,535 GB (BFP8), mas el overhead del runtime tt-metal/ttnn.
- GPU recomendadas: no aplica de forma nativa; el formato de pesos esta empaquetado como tiles Tensix. No se documenta ejecucion en A100, H100 ni RTX 4090.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las cifras publicadas corresponden a TT-QuietBox 2 con Blackhole p300c (1, 2 y 4 chips).
- Cabe en GPU de consumo: no disponible; el formato no es directamente compatible con CUDA.
- Opciones de despliegue: `tensix-runner` (https://github.com/XylolabsInc/tensix-runner) y stack tt-metal/ttnn/tt-forge; tambien es posible desempaquetar a BF16 con `tensix-bfp-gptq` para cargarlo con transformers, aunque se pierde la ventaja de cuantizacion.
- Latencia y throughput: segun la tabla de benchmarks; con 1 chip BFP4 se obtienen 57,48 tokens/s en tg128 con 79,8 W, y con 4 chips 118,14 tokens/s con 236,7 W. En BFP8 con 1 chip son 54,05 tokens/s y con 4 chips 105,97 tokens/s.
- Limitaciones de ejecucion: el modelo base tiene 8.000 millones de parametros; desempaquetado a BF16 ocuparia el equivalente a un modelo 8B en BF16 (no se da cifra exacta en la ficha, pero se deriva de la naturaleza del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8 (esta ficha) | no disponible (base 8B) | no disponible | BFP4/bf16 y BFP8/bf16 | Llama 3.1 Community | Tenstorrent Wormhole/Blackhole |
| meta-llama/Llama-3.1-8B | 8B | 128K (segun ficha original) | BF16 | Llama 3.1 Community | GPU/CPU |
| Variante BFP8 del mismo repo (`bfp8-packed/`) | no disponible (base 8B) | no disponible | BFP8/bf16 | Llama 3.1 Community | Tenstorrent Wormhole/Blackhole |

No se dispone de comparativas con otras cuantizaciones (GPTQ INT4, AWQ, GGUF Q4_K_M) en la informacion proporcionada, ni de datos de rendimiento en GPU para contrastar. La comparativa principal es interna: frente a BFP8, BFP4 reduce el tamano empaquetado un 26,7% (6,985 GB frente a 9,535 GB) y mejora el throughput en 4 chips (118,14 frente a 105,97 tokens/s en tg128), a costa de aumentar la KL de 0,00095 a 0,03860.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,03860) notablemente superior a BFP8 (0,00095); para tareas sensibles a la precision puede ser preferible BFP8.
- La ejecucion nativa depende del stack Tenstorrent (tt-metal, ttnn, tt-forge) y de `tensix-runner`; no es un modelo portable a CUDA o CPU sin desempaquetar a BF16.
- El formato de pesos (tiles Tensix empaquetados) no es directamente cargable con transformers ni con llama.cpp/Ollama; requiere la herramienta `tensix-bfp-gptq` para convertir a BF16.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo.
- La licencia Llama 3.1 Community License impone condiciones al uso comercial y a la redistribucion; es obligatorio revisar la Acceptable Use Policy.
- Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks publicados son en batch 1 y decodificacion simple sin MTP; el rendimiento en produccion con batching puede diferir.
- No se han validado tareas especificas de codigo o matematicas en esta cuantizacion; el comportamiento es el del modelo base con la perdida introducida por la cuantizacion.
- No se documentan sesgos adicionales a los del modelo Llama 3.1 8B original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de runtime: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Detalles de benchmarks en el repo: BENCHMARKS.md (referenciado en la model card, no se proporciona URL directa)
