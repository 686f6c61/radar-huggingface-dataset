# Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Pack de pesos empaquetados por Xylolabs para ejecutar la familia Gemma 4 12B instruida (variante QAT q4_0, no cuantizada en origen) sobre hardware Tenstorrent Tensix, tanto en aceleradores Wormhole como en Blackhole. No es un modelo nuevo: es una redistribucion del modelo base `google/gemma-4-12B-it-qat-q4_0-unquantized` reformateada en tiles nativos de Tensix con cuantizacion de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), de forma que pueda lanzarse con el runtime `tensix-runner` a traves de `tt-metal`/`ttnn`.

El repositorio ofrece dos carpetas: `bfp8-pack` y `bfp8-packed/`, una exportacion BFP8 de 15,75 GB con KL media de 0,00149 frente a `transformers`, y `bfp4-gateup-packed/`, una variante mas agresiva de 12,92 GB que cuantiza las proyecciones gate/up del MLP a `bfloat4_b` manteniendo el resto en `bfloat8_b`, con KL media de 0,03348 y top-1 del 92,88 % sobre 8.048 posiciones de chat en ingles y coreano. Su relevancia es practica: permite servir un modelo multimodal de 12.000 millones de parametros en un unico chip Blackhole p300c a 38,85 tokens/s de generacion en memoria caliente, con un consumo de 81,6 W.

La publicacion tiene escaso recorrido (0 descargas, 0 likes, creada el 29 de noviembre de 2026) y es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc. La licencia declarada es Apache 2.0, con fichero `NOTICE` de cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo base `google/gemma-4-12B-it-qat-q4_0-unquantized`); exportacion en tiles Tensix con cuantizacion de bloque en coma flotante |
| Parametros totales | 12B (segun el nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (BFP8); variante mixta `bfloat4_b` en gate/up del MLP + `bfloat8_b` en atencion y MLP down; capas head, vision y audio en `bf16` |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-pack` y `bfp4-gateup-pack`); desembalables a `bf16` con `python -m tensix_bfp.packed unpack` |

Otros datos: tamano del repo 24,5 GB; pipeline declarado `any-to-any`; libreria `transformers`; creado el 2026-11-29 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B en version instruida obtenida mediante QAT (quantization-aware training) con formato q4_0; Xylolabs no reentrena los pesos, sino que los reempaqueta en el formato de tiles y cuantizacion de bloque que consumen las unidades Tensix de Tenstorrent. La cuantizacion de bloque en coma flotante (`bfloat8_b`) guarda un exponente compartido por bloque y mantienes bits reducidos, lo que permite que `ttnn`/`tt-metal` ejecuten las operaciones sin desembalado en tiempo de ejecucion. La variante `bfp4-gateup` baja a `bfloat4_b` las dos matrices que dominan el coste computacional del MLP (gate y up) y deja atencion y down-projection en `bfloat8_b`, ademas de mantener en `bf16` la cabeza de salida, la torre de vision y la parte de audio.

No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento del modelo base, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. Solo se documentan las metricas de fidelidad de la cuantizacion (KL media y top-1) medidas sobre 8.048 posiciones de chat en ingles y coreano, con las tablas detalladas en el fichero `BENCHMARKS.md` del repositorio. El peso empaquetado exige `tensix-runner` v0.4.0 o superior y los kernels de `tensix-kernels` en la rama v0.4.0, que se compilan en el primer arranque.

## Capacidades

- Generacion de texto multimodal (pipeline `any-to-any`: texto, imagen y audio, segun las capas `head`, `vision` y `audio` que el propio autor mantiene en `bf16`).
- Instruccion y seguimiento de conversacion en formato chat; el autor reporta coherencia del 32/32 en `bfp8-pack` y 30+2/32 en `bfp4-gateup` respecto a `transformers` en el benchmark de Blackhole p300c.
- Razonamiento y generacion de codigo y matematicas:capacidades heredadas del modelo base, no verificadas de forma independiente en la informacion disponible.
- Multilingue limitado a ingles y coreano.
- Capacidades de agente y tool calling: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Ejecucion con trazado (`--trace`) y compilacion de kernels en hardware Tenstorrent, con soporte tensor-parallel a 2 y 4 chips.

## Casos de uso

- Inferencia local en Blackhole p300c: servir Gemma 4 12B en un unico chip de 180 W TDP con 38,85 tok/s de generacion en caliente y 2.173 tok/s de prefill para 512 tokens; adecuado para prototipos y flujos de chat con presupuesto de potencia reducido.
- Despliegue en 2 o 4 chips con tensor-parallel: el throughput de generacion sube de 38,85 a 57,60 y 69,97 tok/s respectivamente en la variante `bfp4-gateup`, con lo que se puede atender carga concurrente sin depender de GPU.
- Evaluacion de cuantizacion en produccion: la carpeta `bfp8-packed` permite comparar KL (0,00149) y fidelidad frente a `transformers` en tareas reales, mientras `bfp4-gateup` reduce memoria y acelera la decodificacion un 18-20 % con KL de 0,03348; util para elegir el punto de equilibrio precisos vs coste.
- Investigacion en hardware alternativo a GPU: el repositorio sirve como base reproducible para medir prestaciones de `tt-metal`/`ttnn` y para experimentar con cuantizacion de bloque en coma flotante en un modelo multimodal de 12B.
- Asistentes en tiempo real sobre imagen y audio: al mantener en `bf16` las torres de vision y audio, el modelo puede usarse en aplicaciones de descripcion de imagen o transcripcion-respuesta sin exponer esas ramas a la perdida de cuantizacion agresiva.
- Punto de partida para desarrollos sobre `oTensix`: el alias `gemma4-it-qat:12b` permite lanzar el modelo dentro de ese entorno sin escribir codigo de carga de pesos a medida.
- Servicio de chat en ingles y coreano: el benchmark de fidelidad cubre ambas lenguas, por lo que es candidato directo para aplicaciones bilingues en esas dos lenguas, sin cobertura declarada de espanol.

## Benchmarks y rendimiento

No hay resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Se publican las siguientes metricas de fidelidad y de rendimiento on-chiip.

Fidelidad de la cuantizacion (8.048 posiciones de chat en ingles y coreano):

| Carpeta | Formato | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-gateup-packed/` | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; head, vision, audio y resto `bf16` | 12,92 | 0,03348 | 92,88 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; head, vision, audio y resto `bf16` | 15,75 | 0,00149 | no disponible |

Rendimiento en Blackhole p300c (180 W TDP, batch 1, kernels trazados, `ttnn 0.83.0`, frente a `transformers`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-gateup-packed/` | 1 | 2.173 | 38,85 | 36,67 | 81,6 | 2,045 |
| `bfp4-gateup-packed/` | 2 (TP2) | 3.101 | 57,60 | 54,45 | 142,3 | 2,290 |
| `bfp4-gateup-packed/` | 4 (TP4) | 4.541 | 69,97 | 67,28 | 245,7 | 3,128 |
| `bfp8-packed/` | 1 | 2.016 | 32,48 | 30,99 | 82,5 | 2,493 |
| `bfp8-packed/` | 2 (TP2) | 3.243 | 52,05 | 49,76 | 140,7 | 2,534 |
| `bfp8-packed/` | 4 (TP4) | 3.897 | 63,21 | 61,42 | 247,7 | 3,513 |

Coincidencia con la salida de `transformers`: `bfp8-packed` 32/32 en 1c, TP2 y TP4; `bfp4-gateup-packed` 30+2/32 en 1c y 31+1/32 en TP2/TP4.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con unidades Tensix, benchmark realizado en Blackhole p300c de 180 W TDP. No se documenta ejecucion en Wormhole, solo que es hardware compatible de la familia Tensix.
- No se contempla ejecucion en GPU NVIDIA, AMD ni Apple Silicon: los pesos estan empaquetados en formato de tiles Tensix.
- Memoria: el repo ocupa 24,5 GB; cada variante deja el modelo residente en 12,92 GB (`bfp4-gateup-packed`) o 15,75 GB (`bfp8-packed`), dentro de un unico chip Blackhole.
- Escalado: 1, 2 (TP2) y 4 (TP4) chips.
- Software: `tensix-runner` v0.4.0 o superior, `tensix-kernels` rama v0.4.0, `ttnn 0.83.0`, `hf download` para obtener los ficheros; `tensix-bfp-gptq` para desempaquetar a `bf16`.
- Latencia y throughput: prefill 2.016-4.541 tok/s para 512 tokens y generacion 30,99-69,97 tok/s para 128 tokens segun chips y formato; energia entre 2,045 y 3,513 J/token.
- El primer arranque compila los kernels y tarda mas de lo habitual; las cifras publicadas son con kernels trazados (`--trace --kernels`).
- Alternativas de despliegue: `tensix-runner` (CLI), `oTensix` y el flujo Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama y TGI no son compatibles con este empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Gemma 4 12B QAT Tensix (este) | 12B | No disponible | KL 0,00149 (BFP8) / 0,03348 (BFP4-gateup); 30,99-69,97 tok/s en Blackhole | Apache 2.0 | HF, repo de 24,5 GB, requiere `tensix-runner` >= v0.4.0 |
| `google/gemma-4-12B-it-qat-q4_0-unquantized` | 12B | No disponible | Referencia de fidelidad del empaquetado | No especificada en la informacion disponible | HF, modelo base |
| Otras exportaciones de Xylolabs para Tensix | No disponible | No disponible | No disponible | Apache 2.0 (segun la del proyecto) | HF / Model Zoo de Xylolabs |

No se dispone de datos comparativos de calidad (MMLU, HumanEval, GSM8K) ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware Tenstorrent Tensix: no ejecutable en GPU convencional; el repo no publica pesos en formato estandar para inferencia generica.
- Sesgo de cuantizacion: `bfp4-gateup` degrada la KL de 0,00149 a 0,03348 y aun mantiene un 92,88 % de top-1, por lo que no es intercambiable sin evaluacion previa en tareas sensibles.
- Idiomas declarados solo ingles y coreano; no hay cobertura documentada de espanol.
- Contexto maximo no especificado en la informacion disponible; las metricas de decodificacion solo llegan a 4.096 tokens de contexto consultado.
- Riesgo de alucinacion propio de cualquier modelo de 12B en modo instruct, agravado por la cuantizacion de bloque en la variante BFP4; no se publican evaluaciones de veracidad.
- Licencia Apache 2.0 con fichero `NOTICE`; se debe revisar el detalle de cambios y atribuciones antes de uso comercial.
- Proyecto comunitario independiente: el propio autor declara que no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Trazabilidad escasa: 0 descargas y 0 likes, creado hace un mes; el primer arranque compila kernels y las prestaciones dependen de la version de `ttnn` y de `tensix-runner`.
- Tool calling y capacidades de agente no verificadas en la informacion disponible; no asumir su soporte en produccion sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Entorno oTensix: https://github.com/XylolabsInc/oTensix
- Tablas de benchmarks: ./BENCHMARKS.md (en el repositorio)
