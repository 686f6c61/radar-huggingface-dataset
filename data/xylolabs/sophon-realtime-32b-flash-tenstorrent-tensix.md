# Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-32B-Flash-Tenstorrent-Tensix es una cuantizacion especializada del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una conversion de pesos a formato de bloque de coma flotante (block-floating-point) empaquetado en tiles Tensix, con el objetivo de reducir el peso del repositorio a 28,159 GB y habilitar inferencia nativa en NPUs de Tenstorrent mediante el stack tt-metal y TT-NN.

La relevancia practica esta en que permite desplegar un modelo de 32B parametros en hardware no-GPU con un consumo medido de 88,9 W (una placa Blackhole p300c) y 165,9 W (dos placas), con un throughput de decodificacion de 17,31 tok/s con un chip y 28,94 tok/s con dos chips en TP2. El esquema de cuantizacion es mixto: las capas MLP gate/up intermedias usan `bfloat4_b`, las capas down, de borde y de atencion usan `bfloat8_b`, y el resto se mantiene en `bf16`.

Al tratarse de un artefacto de cuantizacion, sus capacidades funcionales heredan las del modelo base; la model card proporcionada no documenta idiomas, contexto ni datos de entrenamiento del original, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; no se detalla en la model card) |
| Parametros totales | 32B (segun nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point mixto: `bfloat4_b` (MLP gate/up de capas intermedias), `bfloat8_b` (down, capas de borde y atencion), `bf16` (resto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4d-packed/` (safetensors); desempaquetable a BF16 |
| Tamano del repositorio | 28,2 GB |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su nombre y tamano (32B). Lo que si documenta es el proceso de cuantizacion aplicado por Xylolabs: un esquema de block-floating-point de precision mixta donde las matrices de mayor impacto (MLP gate/up en capas intermedias) se cuantizan a `bfloat4_b` y las capas restantes a `bfloat8_b`, dejando el resto en `bf16`. Los pesos resultantes se empaquetan en tiles Tensix optimizados para el formato de datos de tt-metal/TT-NN.

La fidelidad de la cuantizacion se reporta con dos metricas frente al BF16 original: una divergencia KL media de 0,02240 y un Top-1 de 94,82 %. Ademas, la verificacion greedy-32 coincide con transformers en 32 de 32 tokens, con una PCC por capa >= 0,999978. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Inferencia en hardware Tenstorrent Tensix mediante `tensix-runner` y kernels `tensix-kernels`.
- Ejecucion en paralelo de tensor (TP2) sobre dos chips Blackhole.
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Desempaquetado a BF16 para inspeccion o reutilizacion mediante `tensix-bfp-gptq`.
- Capacidades especificas del modelo base (razonamiento, codigo, tool calling, multilingue, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en placas Wormhole o Blackhole usando `tensix-runner`, aprovechando el formato de tiles empaquetados para evitar conversion en tiempo de ejecucion.
- Servicio de baja potencia: ejecucion en una unica placa Blackhole p300c con limite de 180 W, con 88,9 W medidos y 17,31 tok/s de decodificacion, adecuado para entornos con restricciones termicas o electricas.
- Escalado horizontal con TP2: uso de dos placas Blackhole en paralelo de tensor para alcanzar 28,94 tok/s de decodificacion y 1.636,42 tok/s de prefill (pp512), util en servicios con mayor demanda de concurrencia.
- Evaluacion de cuantizacion: comparacion de la fidelidad BFP4d frente a BF16 usando las metricas KL y Top-1 publicadas, como referencia para decidir el nivel de compresion aceptable en produccion.
- Investigacion en formatos block-floating-point: analisis de como afecta `bfloat4_b` en capas MLP gate/up frente a `bfloat8_b` en atencion, con el codigo de `tensix-bfp-gptq` como referencia reproducible.
- Prototipado en hardware no-GPU: validacion de pipelines de generacion de texto sobre TT-NN 0.83.0 antes de portar cargas a GPU o a otros aceleradores.
- Reempaquetado y ajuste: desempaquetado a BF16 para aplicar tecnicas adicionales de cuantizacion o para servir el modelo en infraestructura estandar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4d-packed/` | 1 | 950,66 | 17,31 | 16,28 | 17,47 | 88,9 | 5,086 |
| `bfp4d-packed/` | 2 | 1.636,42 | 28,94 | 26,67 | 29,94 | 165,9 | 5,542 |

Fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,02240 |
| Top-1 (%) | 94,82 |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999978 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- Memoria: el repositorio empaquetado ocupa 28,2 GB; el modelo base es de 32B parametros, por lo que el requisito de memoria depende de la placa y del numero de chips.
- Configuracion medida: una placa Blackhole p300c (limite 180 W) con 88,9 W de consumo, y dos placas en TP2 con 165,9 W.
- No cabe en GPU de consumo: el formato de pesos es especifico de Tensix y requiere el stack tt-metal/TT-NN; para GPU habria que desempaquetar a BF16 y usar el modelo base.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download --include "bfp4d-packed/*"`.
- Latencia y throughput: 17,31 tok/s (1 chip) y 28,94 tok/s (2 chips) en decode tg128; 950,66 y 1.636,42 tok/s en prefill pp512 respectivamente.
- Eficiencia energetica: 5,086 J/tok con un chip y 5,542 J/tok con dos chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | 32B | No disponible | Tiles Tensix BFP4d/BFP8 | Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| Sophon-Realtime-32B-Flash-BF16 (base) | 32B | No disponible | BF16 | GPU/NPU generico | Apache 2.0 |
| Otras cuantizaciones de 32B (GGUF, AWQ, GPTQ) | 32B | No disponible | GGUF/AWQ/GPTQ | GPU de consumo y servidor | Segun modelo base |

La comparativa con modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base BF16, del que este artefacto es una conversion.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,02240 y Top-1 de 94,82 % frente a BF16; no es equivalente bit a bit al modelo original.
- El formato de pesos es propietario del stack Tenstorrent; no es directamente cargable en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar a BF16.
- Requiere TT-NN 0.83.0 y versiones concretas de `tensix-runner` y `tensix-kernels` (commits documentados), lo que puede complicar la reproducibilidad.
- Las mediciones publicadas son con batch 1 y MTP desactivado; el rendimiento con lotes mayores o con MTP activado no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
