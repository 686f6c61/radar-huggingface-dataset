# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una redistribucion cuantizada en formato block floating point (BFP) del modelo Qwen/Qwen3.5-9B, empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante las pilas tt-metal, ttnn y tt-forge. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y el pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal.

El repositorio ofrece dos variantes empaquetadas en "tensix tiles": BFP4 (`bfloat4_b` en atencion, DeltaNet y MLP, con el resto en BF16/FP32; 9,374 GB empaquetados y una KL media de 0,03473) y BFP8 (`bfloat8_b` en las mismas secciones; 12,833 GB y KL media de 0,00074). Ambas se evaluaron sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat.

La relevancia es practica: permite ejecutar un modelo de 9B en hardware Tenstorrent con un consumo medido de 74,3 W por chip en la variante BFP4 y decodificacion trazada, con resultados de paridad codiciosa correctos en 32 de 32 casos. El repo ocupa 16,7 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (modelo base Qwen3.5-9B); no se detalla mas en la informacion disponible |
| Parametros totales | 9B segun el nombre del modelo base; recuento de parametros no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion incluye un punto d4096) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) empaquetados en Tensix tiles; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponibles (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en Tensix tiles (`bfp4-packed/`, `bfp8-packed/`); se pueden desempaquetar a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3.5-9B de Qwen, no un entrenamiento nuevo. Segun la model card, la cuantizacion se aplica a los bloques de atencion, DeltaNet y MLP mediante block floating point, dejando el resto de componentes en BF16/FP32 para preservar precision. El formato de almacenamiento son Tensix tiles, pensados para la arquitectura Tensix de Tenstorrent, y el proceso de conversion lo realiza la herramienta tensix-bfp-gptq (derivada de GPTQ).

La fidelidad frente al modelo en BF16 se documenta con una divergencia KL media: 0,03473 para BFP4 y 0,00074 para BFP8, medida sobre 16.312 posiciones de texto en ingles y coreano, en modo texto plano y con plantilla de chat. No se publica informacion sobre el dataset, el numero de tokens de entrenamiento ni si hubo fases de alineamiento (RLHF/DPO), porque esa informacion corresponde al modelo base y no esta incluida en esta ficha. La compilacion inicial de kernels con tensix-runner es mas lenta que las ejecuciones posteriores.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text declarado), heredada del modelo base.
- Razonamiento y conversacion en formato de chat, segun la evaluacion con plantilla de chat.
- Soporte multilingue limitado en la evaluacion a ingles y coreano; el conjunto completo de idiomas es no disponible.
- Ejecucion en hardware Tenstorrent Tensix con kernels de tt-metal/ttnn, mediante tensix-runner v0.4.0 o superior.
- Modo de decodificacion trazado (`--trace`) para mejora de rendimiento en inferencia.
- Compatibilidad opcional con oTensix, donde el identificador corto es `qwen3.5:9b`.
- Soporte de MTP desactivado en las mediciones publicadas.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un modelo de 9B sobre una o varias placas Blackhole (TT-QuietBox 2) usando `bfp4-packed/` o `bfp8-packed/`, con 3.038 tokens/s en prefill (pp512) y 60,48 tokens/s en decodificacion por chip en BFP4.
- Demostraciones locales con bajo consumo: la variante BFP4 medida consume 74,3 W por chip y 1,214 J/token, apta para entornos donde la energia es un criterio de seleccion.
- Procesamiento multimodal inicial: al declarar pipeline image-text-to-text, el modelo base permite tareas de descripcion de imagenes y preguntas sobre imagen, aunque las pruebas publicadas aqui cubren solo texto.
- Evaluacion de cuantizacion: uso de las dos variantes con metricas KL conocidas para comparar fidelidad frente a BF16 en tareas propias antes de pasar a produccion.
- Integracion en flujos con agentes de codigo: el repositorio propone un prompt de arranque rapido para que un agente de programacion instale y ejecute el modelo con tensix-runner, util para entornos de desarrollo automatizados.
- Pruebas de paridad y regresion: la decodificacion codiciosa con 32/32 casos correctos frente a la referencia permite usarlo como caso de prueba de kernels tt-metal/ttnn.
- Desempaquetado a BF16: el peso empaquetado puede convertirse a BF16 con `tensix_bfp.packed unpack` para reutilizar el modelo en otras pilas compatibles con Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de inferencia en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, ttnn 0.83.0, con `--kernels`; fuente tensix-runner de 2026-12-15; paridad codiciosa 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica como VRAM, porque el objetivo son aceleradores Tenstorrent. En el repo, la variante yene BFP4 ocupa 9,374 GB empaquetados y la BFP8 12,833 GB; el repositorio completo 16,7 GB.
- Hardware recomendado: Tenstorrent Blackhole `p300c`, en configuraciones de 1, 2 (TP2) y 4 (TP4) chips, segun las mediciones publicadas. La model card menciona tambien Wormhole entre las marcas, aunque las cifras son de Blackhole.
- Capacidad de ejecucion en GPU de consumo: no disponible; no se reportan pruebas en GPU.
- Opciones de despliegue: tensix-runner v0.4.0 o superior, con kernels de tensix-kernels (v0.4.0), soporte en oTensix (`qwen3.5:9b`) y uso indirecto de tt-metal, ttnn y tt-forge. Para reutilizar en pila Transformers se requeriria desempaquetar a BF16 con tensix_bfp.packed unpack.
- Consumo y eficiencia: 74,3 W y 1,214 J/tok en BFP4 a 1 chip; 202,3 W y 1,707 J/tok en BFP4 a 4 chips; 74,7 W y 1,625 J/tok en BFP8 a 1 chip.
- Latencia y throughput: pp512 y tg128 detallados en la tabla de benchmarks; tg128 maximo de 124,11 en BFP4 TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9B (recuento sin verificar) | no disponible | 60,48 tg (1 chip BFP4); KL media 0,03473 | Apache 2.0 | Hugging Face, 13 descargas, 1 like |
| Xylolabs BFP8 (misma ficha) | 9B (recuento sin verificar) | no disponible | 41,37 tg (1 chip BFP8); KL media 0,00074 | Apache 2.0 | Misma ficha |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No hay comparativas con otros modelos de 9B cuantizados para Tenstorrent en la informacion disponible.

## Limitaciones y advertencias

- El modelo no incluye corpus propio de entrenamiento; depende de la calidad y sesgos del Qwen3.5-9B base, que no se detallan en la ficha.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad; el dato de KL mide fidelidad frente a BF16, no correccion factual.
- La cuantizacion BFP4 introduce mayor divergencia que BFP8 (KL 0,03473 frente a 0,00074), por lo que en tareas sensibles a precision conviene usar BFP8 o desempaquetar a BF16.
- El formato de pesos es propio del hardware Tensix (tensix tiles); no es compatible con vLLM, llama.cpp, TGI u Ollama sin descompresion previa a BF16.
- Requiere tensix-runner v0.4.0 o superior y los kernels de tensix-kernels v0.4.0; la version de tengix-runner usada en las mediciones es de 2026-12-15, los resultados pueden variar con otras versiones de ttnn.
- Primera ejecucion lenta por compilacion de kernels.
- Las pruebas publicadas no cubren GPUs y desconocemos el rendimiento fuera de Tenstorrent.
- Licencia Apache 2.0 con aviso NOTICE del autor: requiere citar Qwen/Qwen3.5-9B y conservar la informacion de cambios.
- No afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio es comunitario, con 13 descargas y 1 like en la fecha de consulta: la evidencia de uso en produccion es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto oTensix: https://github.com/XylolabsInc/oTensix
- Archivo de benchmarks de la ficha: BENCHMARKS.md (en el repositorio de Hugging Face)
