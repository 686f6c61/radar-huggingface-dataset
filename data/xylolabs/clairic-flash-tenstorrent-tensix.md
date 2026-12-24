# Xylolabs/clairic-flash-Tenstorrent-Tensix

## Resumen

clairic-flash-Tenstorrent-Tensix es una cuantizacion en formato block-floating-point de pesos del modelo Cloudflare/clairic-flash, preparada por Xylolabs para su ejecucion directa en aceleradores Tenstorrent Tensix (en concreto, Blackhole). El repositorio no contiene un modelo entrenado desde cero, sino los pesos empaquetados en formato `ttnn.bfloat4_b` y `ttnn.bfloat8_b` listos para cargarse en dispositivo mediante la pila tt-metal/ttnn y el runner tensix-runner.

La relevancia de este repositorio reside en que demuestra una ruta de despliegue de inferencia en hardware no GPU (Tenstorrent Blackhole, con placas como TT-QuietBox 2) manteniendo una fidelidad numerica alta respecto a BF16: la variante BFP8 presenta una KL media de 0,001155 y un top-1 del 98,64 %, mientras que la BFP4 reduce el tamano empaquetado a 9,029 GB con KL media de 0,032305 y top-1 del 91,99 %.

Se distribuyen dos carpetas: `bfp4-packed/` (capas MLP en bfloat4_b, atencion en bfloat8_b, normas y embeddings en bf16) y `bfp8-packed/` (capas lineales del decoder en bfloat8_b, normas y embeddings en bf16). La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (segun modelo base Cloudflare/clairic-flash; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_seq usado en las pruebas de tensix-runner); el modelo base podria soportar mas, no disponible |
| Tipos de cuantizacion | block-floating-point: `ttnn.bfloat4_b` (MLP) + `ttnn.bfloat8_b` (atencion) + bf16 (normas/embeddings) en BFP4; `ttnn.bfloat8_b` en lineales del decoder + bf16 en BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con tiles empaquetados para tt-metal/ttnn (bfloat4_b y bfloat8_b); no hay GGUF ni versiones GPU convencionales en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Cloudflare/clairic-flash, un modelo de generacion de texto de arquitectura transformer decoder-only. Este repositorio no incluye informacion sobre el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta inventario de capas, dimensiones internas ni numero de cabezas de atencion.

La innovacion tecnica de este repositorio es la cuantizacion en formato block-floating-point especifica para Tensix: en lugar de cuantizar todos los tensores al mismo tipo, se aplica una estrategia mixta. La variante BFP4 cuantiza las capas MLP a bfloat4_b y las capas de atencion a bfloat8_b, manteniendo normas y embeddings en bf16; la variante BFP8 cuantiza todas las lineales del decoder a bfloat8_b y mantiene normas y embeddings en bf16. Los pesos se empaquetan en tiles nativos de ttnn, lo que permite carga directa en dispositivo sin conversion en tiempo de ejecucion. El pipeline de cuantizacion se apoya en el repositorio XylolabsInc/tensix-bfp-gptq.

## Capacidades

- Generacion de texto autoregresiva en modo decode (single-stream, batch 1 en las pruebas publicadas).
- Inferencia sobre hardware Tenstorrent Blackhole con kernels optimizados suministrados por tensix-runner y tensix-kernels.
- Carga directa de pesos empaquetados en formato ttnn.bfloat4_b y ttnn.bfloat8_b.
- Soporte de prompt processing (pp512) y decodificacion (tg128, tg512) con ventanas de contexto de hasta 4.224 tokens.
- Paridad funcional verificada con la referencia de CPU: 32/32 aciertos greedy en ambas variantes, con PCC minimo de capa de 0,999994 (BFP4) y 0,999993 (BFP8).
- Se ejecuta con MTP desactivado y traza con `--kernels`.
- No se documentan tool calling, function calling, capacidades de agentes, vision, audio, modo de razonamiento extendido ni multilingueismo.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: carga directa de `bfp4-packed/` o `bfp8-packed/` en Blackhole con tensix-runner, sin pasar por GPU, util para entornos con placas TT-QuietBox 2.
- Servicio de generacion de texto en batch 1 con presupuesto de potencia acotado: la variante BFP4 sostenida en una sola placa alcanza 56,56 tok/s en tg512 con 76,9 W y 1,359 J/tok, adecuada para cargas interactivas de baja concurrencia.
- Evaluacion de cuantizacion block-floating-point: los datos de KL media (0,001155 en BFP8, 0,032305 en BFP4) y top-1 (98,64 % y 91,99 %) permiten comparar el impacto de la precision en la fidelidad numerica frente a BF16.
- Despliegue en dos o cuatro chips Blackhole: con `FABRIC_1D_RING` y los pesos BFP8 se alcanzan 101,97 tok/s en tg128 (4 chips, 247,9 W), util para escalado horizontal en nodos tenstorrent.
- Prompt processing intensivo: pp512 de hasta 5.178,31 tok/s (BFP8, 4 chips) permite absorber prefijos largos de hasta 4.224 tokens en tareas de continuacion de codigo o resumen.
- Integracion en pipelines de investigacion de hardware abierto: el codigo del runner y los kernels es publico, lo que permite reproducir las cifras y modificar estrategias de cuantizacion o trazado.

## Benchmarks y rendimiento

Datos publicados en la model card (Tenstorrent Blackhole p300c, 180 W TDP, batch 1, MTP off, max_seq 4224):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4-packed | 1 | 2.929,27 | 55,49 | 54,59 | 56,56 | 76,9 | 1,359 | 32/32 greedy (PCC min 0,999994) |
| bfp4-packed | 2 | 4.267,75 | 81,02 | 79,52 | 86,69 | 136,5 | 1,575 | 32/32 greedy (PCC min 0,999994) |
| bfp4-packed | 4 | 1.789,47 | 93,21 | 93,78 | 115,77 | 237,6 | 2,052 | 32/32 greedy (PCC min 0,999994) |
| bfp8-packed | 1 | 2.786,32 | 45,31 | 44,41 | 45,61 | 74,6 | 1,637 | 32/32 greedy (PCC min 0,999993) |
| bfp8-packed | 2 | 3.985,19 | 68,81 | 66,67 | 72,74 | 138,8 | 1,907 | 32/32 greedy (PCC min 0,999993) |
| bfp8-packed | 4 | 5.178,31 | 101,97 | 100,40 | 109,04 | 247,9 | 2,273 | 32/32 greedy (PCC min 0,999993) |

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---:|---:|---:|
| bfp4-packed | 9,029 | 0,032305 | 91,99 % |
| bfp8-packed | 11,445 | 0,001155 | 98,64 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento de inferencia y fidelidad numerica relativa a BF16, no capacidades de razonamiento o generacion.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta disenado para memoria de dispositivo Tenstorrent Tensix. Tamano empaquetado en disco: 9,029 GB (BFP4) y 11,445 GB (BFP8); el repo completo ocupa 20,4 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c, hasta 4 chips, con enlace de fabrica configurado en `FABRIC_1D_RING` para 2 y 4 chips.
- GPU convencional: no disponible; este repositorio no incluye pesos para CUDA. Para ejecutar clairic-flash en GPU habria que usar el modelo base Cloudflare/clairic-flash.
- Opciones de despliegue: tensix-runner + tensix-kernels (proyecto XylolabsInc). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: 56,56 tok/s sostenidos en BFP4 con 1 chip (76,9 W, 1,359 J/tok) y 109,04 tok/s en BFP8 con 4 chips (247,9 W, 2,273 J/tok); pp512 de 2.786,32 a 5.178,31 tok/s segun variante y numero de chips.
- Contexto efectivo en las pruebas: 4.224 tokens.
- Configuracion de ejecucion: batch 1, MTP desactivado, traza con `--kernels`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/clairic-flash-Tenstorrent-Tensix | no disponible | 4.224 (en pruebas) | bfloat4_b / bfloat8_b (block-floating-point) | Apache-2.0 | Tenstorrent Blackhole | 56,56 - 109,04 tok/s sostenido segun chips y variante |
| Cloudflare/clairic-flash (modelo base) | no disponible | no disponible | BF16 (original) | Apache-2.0 (segun repositorio derivado) | GPU/generico | no disponible en la informacion |
| Otros modelos cuantizados para Tensix | no disponible | no disponible | bfloat4_b / bfloat8_b | variable | Tenstorrent | no disponible en la informacion |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria en hardware Tensix ni de cifras de benchmarks estandar para comparar con otros modelos transformer de tamano equivalente.

## Limitaciones y advertencias

- El repositorio solo contiene pesos cuantizados y empaquetados para Tensix; no es utilizable con llama.cpp, vLLM, Transformers sobre CUDA ni Ollama.
- La variante BFP4 degrada la fidelidad numerica respecto a BF16 (KL media 0,032305 frente a 0,001155 en BFP8), lo que puede afectar a tareas sensibles a la precision.
- Las pruebas publicadas usan batch 1 y MTP desactivado; no hay datos sobre escalado a batches mayores ni sobre latencias con concurrencia.
- El contexto maximo probado es de 4.224 tokens; no se garantiza comportamiento correcto con ventanas mas largas.
- Riesgo de alucinacion: no documentado en la model card; exige validacion en produccion con el modelo base.
- Sesgos conocidos, idiomas soportados y comportamiento multilingue: no disponibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse.
- Licencia Apache-2.0 declarada por Xylolabs; conviene verificar la cadena de licencias del modelo base Cloudflare/clairic-flash antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en la informacion proporcionada, por lo que la comunidad de usuarios que lo ha probado es pequena.
- Las cifras de rendimiento proceden de compilaciones fechadas de tensix-runner y kernels concretos (2026-12-15 a 2026-12-18); los resultados pueden variar entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Activos de marca de Xylolabs (README): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
