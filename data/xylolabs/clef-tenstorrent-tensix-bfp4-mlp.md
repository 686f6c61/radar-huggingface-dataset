# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen
`Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP` es una cuantizacion de los pesos de `Cloudflare/clef` empaquetados en tiles de Tensix para NPUs de Tenstorrent (Wormhole y Blackhole). Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su proposito es ejecutar el modelo base (etiquetado en el pipeline como `text-classification`) sobre hardware Tensix con precision reducida en bloque (BFP4/BFP8) sin degradar de forma apreciable la distribucion de salida original en BF16.

La relevancia ahora es que no se trata de una cuantizacion generica para GPU, sino de un formato nativo de Tensix (`bfp4-packed/`, 23.371 GB empaquetados) que el autor mide con KL media frente a BF16 de 0.00939 sobre 44 registros (55 preguntas, de 152 a 16,384 tokens). El repo ocupa 23.4 GB y declara una transferencia de salida greedy-32 identica a transformers (32/32).

El modelo base `Cloudflare/clef` se describe en esta ficha como el modelo de referencia; la model card solo detalla la cuantizacion, el empaquetado y las metricas sobre hardware Blackhole, por lo que los datos de arquitectura y parametros del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet; MLP en `bfloat4_b`, atencion y DeltaNet en `bfloat8_b`, resto en `bf16` (arquitectura detallada del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el informe de benchmarks cubre hasta 16,384 tokens) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion y DeltaNet), `bf16` (resto); paquete `bfp4-packed/` con tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas paquete de tiles Tensix empaquetado (`bfp4-packed/`) |

## Arquitectura y entrenamiento
El artefacto distribuye pesos cuantizados empaquetados para las NPUs Tensix de Tenstorrent, con kernels `tt-metal`/`ttnn` proporcionados por los repos `tensix-runner` y `tensix-kernels`. No es un modelo entrenado de nuevo: es una transformacion de pesos del base `Cloudflare/clef` mediante GPTQ con formato de coma flotante en bloque (`tensix-bfp-gptq`). La asignacion de precision es selectiva: las matrices MLP van en `bfloat4_b`, mientras que atencion y capas DeltaNet se mantienen en `bfloat8_b` para limitar el error acumulado en la propagacion de contexto.

El autor reporta una KL media de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, longitudes de 152 a 16,384 tokens) comparando distribuciones sobre opciones permitidas, y coincidencia greedy-32 contra transformers (32/32) con PCC por capa >= 0,999992 en configuraciones de 1, 2 y 4 chips. Tambien se ofrece la posibilidad de desempaquetar a BF16 (`python -m tensix_bfp.packed unpack`). En la informacion disponible no hay datos sobre composicion del dataset de entrenamiento, fases de RLHF/DPO ni proceso de entrenamiento del modelo base.

## Capacidades
- Clasificacion de texto y seleccion entre opciones (el modelo base se publica bajo el pipeline `text-classification`).
- Clasificacion de registros con contexto largo: el autor evalua longitudes de hasta 16,384 tokens.
- Generacion de texto autoregresiva: se verifica decodificacion greedy-32 contra transformers.
- Soporte de dos idiomas: ingles y coreano.
- Despliegue nativo sobre NPUs Tensix (Blackhole y Wormhole) via `tensix-runner` con kernels `tensix-kernels`.
- Conversion bidireccional: empaquetado a tiles Tensix y desempaquetado de vuelta a BF16 con `tensix-bfp-gptq`.
- Soporte de decodificacion multi-chip: metricas publicadas para 1, 2 y 4 chips con agregacion de throughput.
- Tool calling, capacidades de vision, audio, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Clasificacion de textos en produccion sobre hardware Tenstorrent: el modelo consume entradas en `bfp4-packed/` directamente con `tensix-runner` y devuelve la etiqueta o distribucion sobre opciones, evitando la conversion de pesos a GPU.
- Evaluacion de larga longitud: clasificacion de registros de hasta 16,384 tokens con una KL de 0,00939 frente a BF16, util para tareas donde el contexto completo debe entrar en una sola pasada.
- Despliegue multichip en TT-QuietBox 2: con 4 chips Blackhole p300c se obtienen 2.094,75 tok/s en prefill pp512 y 45,60 tok/s en decodificacion tg128, lo que permite atender lotes de clasificacion en paralelo.
- Inferencia con presupuesto energetico ajustado: a 1 chip el consumo medido es de 77,6 W (4,116 J/tok) y a 4 chips de 271,3 W (5,602 J/tok), util en entornos con limite de potencia de placa (p300c, 180 W por placa).
- Investigacion en cuantizacion de bajo bit: el pack permite comparar BFP4 frente a BF8 y a BF16 dentro de un mismo modelo, con metrica de KL y mediante el desempaquetado a BF16 para analisis offline.
- Servicio bilingue ingles-coreano: el par de idiomas declarado cubre clasificacion de contenidos o registros en esos dos mercados sin modelos adicionales.
- Pipeline de CI de conversion de modelos: los scripts proporcionados permiten empaquetar y desempaquetar pesos, apto para validar soluciones de cuantizacion antes de mover el modelo al dispositivo Tensix.

## Benchmarks y rendimiento
Rendimiento declarado por el autor en Blackhole p300c (limite 180 W por placa), batch 1, decodificacion trazada sin MTP, repartido mediante `tensix-runner` (fuentes de 2026-12-15 y 2026-12-17) y `tensix-kernels` (2026-12-14) sobre TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| `bfp4-packed/` | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| `bfp4-packed/` | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Metricas de calidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 23,371 | 0,00939 |

KL media calculada sobre las distribuciones de opciones permitidas en 44 registros (55 preguntas, de 152 a 16,384 tokens). Fidelidad greedy: 32/32 coincidencias con transformers y PCC por capa >= 0,999992 en 1, 2 y 4 chips. No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM: no aplica en el sentido de GPU; el despliegue objetivo son NPUs Tensix (Blackhole, Wormhole) y el paquete ocupa 23,371 GB empaquetado.
- Memoria para variante BF16 desempaquetada: no disponible; el repo completo ocupa 23,4 GB.
- GPUs recomendadas: no se indica compatibilidad con GPU en la model card; el ejecutor publicado es `tensix-runner` sobre `tt-metal`/`ttnn` 0.83.0.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c, con rendimiento escalando de 18,39 a 45,60 tok/s en decodificacion tg128.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels`; extraccion con `hf download ... --include "bfp4-packed/*"`. No hay indicacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill pp512 de 972,41 tok/s con 1 chip y 2.094,75 tok/s con 4 chips; decodificacion de 18,03 a 45,60 tok/s segun configuracion.
- Consumo: 77,6 W (1 chip), 143,6 W (2 chips) y 271,3 W (4 chips); 4,116, 4,819 y 5,602 J/tok respectivamente.

## Comparativa con modelos similares

| Modelo | Vinculo con este artefacto | Formato | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| `Cloudflare/clef` | Modelo base BF16 no cuantizado | safetensors | no disponible | no disponible | Apache 2.0 |
| `Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP` (este) | Cuantizacion BFP4/BFP8 para Tensix | safetensors y `bfp4-packed/` | no disponible | no disponible | Apache 2.0 |
| Variante empaquetada por el propio repo (`clef-Tenstorrent-Tensix`, carpeta `bfp4-packed/`) | Mismo formato empaquetado, referenciada en el flujo `hf download` | tiles Tensix | no disponible | no disponible | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas cuantitativas con modelos alternativos de la misma categoria; la unica referencia publicada es la KL frente a BF16 del modelo base.

## Limitaciones y advertencias
- El artefacto esta especializado en hardware Tensix: no hay evidencia en la model card de ejecucion en GPU, CPU u otros aceleradores.
- La cuantizacion introduce error frente a BF16: KL media de 0,00939 sobre el conjunto evaluado de 44 registros, por lo que el comportamiento en distribuciones muy distintas a la evaluada no esta garantizado.
- Solo se declaran los idiomas ingles y coreano; el rendimiento fuera de ellos no esta documentado.
- El pipeline es `text-classification`, por lo que el uso como generador abierto de proposito general no esta validado por el autor.
- El recuento de parametros no esta verificado y no se deben inferir tamano de pesos ni requisitos de memoria a partir de el.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE` y scripts auxiliares bajo `CODE_LICENSE`: hay que revisar esas condiciones antes de redistribuir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los kernels y el ejecutor estan fijados a versiones concretas (TT-NN 0.83.0, fuentes de diciembre de 2026); el comportamiento puede variar con otras versiones.
- Las metricas de rendimiento se tomaron con batch 1 y decodificacion trazada sin MTP; el rendimiento con batching mayor o decodificacion especulativa no esta disponible.
- El repo ocupa 23,4 GB, lo que exige planificar el almacenamiento y la descarga por carpetas selectivas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Ejecutor `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks (BENCHMARKS.md, dentro del repositorio de `tensix-bfp-gptq`): https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md
- Recursos graficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
