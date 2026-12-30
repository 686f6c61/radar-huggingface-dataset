# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una version cuantizada del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 publicada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Se distribuye como tiles Tensix empaquetados en el directorio `bfp4-packed/` y utiliza formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), no safetensors convencionales ni GGUF.

Sobre el modelo original de NVIDIA, la model card unicamente indica que es un transformer de 30B de parametros totales con 3B activos (sufijo A3B, compatible con arquitectura MoE) y que emplea capas Mamba-2, segun se deduce de la tabla de formatos de cuantizacion. El paquete completo ocupa 19.554 GB empaquetado, reduce el repo a 19.6 GB y mantiene una divergencia media de KL de 0.0377 frente al BF16 de referencia sobre 8.188 posiciones evaluadas.

Es relevante porque demuestra la viabilidad de servir un modelo de 30B con expertos enrutados y capas Mamba-2 sobre aceleradores no-GPU de Tenstorrent, con throughput medido de hasta 144 tok/s en 4 chips (TT-QuietBox 2). El proyecto es comunitario, no oficial de Tenstorrent ni de NVIDIA, tiene muy poca adopcion (15 descargas, 0 likes) y la licencia OpenMDW-1.1 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y capas Mamba-2; cuantizacion en bloque BFP (bfloat4_b / bfloat8_b -> bf16/fp32) |
| Parametros totales | 30B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no detallado en la card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b en expertos enrutados; bfloat8_b en atencion, Mamba-2 y experto compartido; bf16/fp32 en el resto. Tambien version BF16 desempaquetada con tensix-bfp-gptq |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | Talas Tensix empaquetadas (`bfp4-packed/`, 19.554 GB); no safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento del modelo base, solo informa de la cuantizacion realizada por Xylolabs sobre NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. La estructura deduce a partir de los formatos aplicados: los expertos enrutados se almacenan en `bfloat4_b` (4 bits en bloque), mientras que la atencion, las capas Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto en bf16/fp32. Esta combinacion apunta a una arquitectura hibrida MoE con atencion y Mamba-2, coherente con la familia Nemotron.

La innovacion clave es la cuantizacion de bloque en coma flotante específica para la unidad de computo Tensix y su empaquetado en tiles nativos. El proyecto incluye `tensix-bfp-gptq` (repositorio y modulos) para empaquetar y desempaquetar, `tensix-kernels` (kernels de ejecucion en TT-NN 0.83.0) y `tensix-runner` (runtime). La evaluacion reporta KL media de 0.0377 sobre 8.188 posiciones (corrigiendo un error previo en el time step de Mamba) y coincidencia de decodificacion greedy-32 con transformers (`31+1/32` a 1 chip, `30+2/32` en TP2 y TP4, PCC minimo por capa >= 0.999979). El descompilado de los 23 ficheros de pesos se relecio el 2026-12-30 para rellenar 8.260 columnas de expertos almacenadas como ceros.

## Capacidades

- Generacion de texto en seis idiomas (en, es, fr, de, it, ja).
- Modelo con arquitectura MoE, lo que permite activar solo 3B de los 30B parametros por token.
- Memoria Mamba-2 y atencion, orientadas a secuencias largas (longitud de contexto no especificada).
- Decodificacion greede verificada contra transformers (greedy-32 coincidente en 1, 2 y 4 chips).
- Ejecucion en NPU Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`.
- Integracion en oTensix bajo el nombre corto `nemotron3.5-lightning:30b`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 30B con expertos enrutados sobre hardware no-GPU: el paquete `bfp4-packed` esta disenado para cargarse directamente en tensix-runner y ejecutarse en NPU Wormhole o Blackhole, sirviendo como alternativa a GPU para despliegues con restricciones de suministro.
- Servicio de chat multilingue en seis idiomas: util para aplicaciones que atienden publicos de en, es, fr, de, it y ja desde un unico modelo, reduciendo la necesidad de modelos por idioma.
- Procesamiento local en TT-QuietBox 2 con 4 chips: el throughput medido de 144 tok/s en 4 Blackhole permite servir interacciones de un solo usuario en produccion interna, con 67,4 W a 199,9 W y entre 0,690 y 1,388 J/token segun numero de chips.
- Generacion de texto en entornos con restricciones energeticas: el consumo medido (67,4 W a 1 chip p300c de 180 W TDP) hace viable ejecutar el modelo en sistemas embebidos o de borde con NPU de bajo consumo.
- Integracion en oTensix como `nemotron3.5-lightning:30b`: aplicaciones que usen el framework oTensix pueden invocar este modelo directamente sin reempaquetado adicional.
- Experimentacion de cuantizacion BFP4 sobre MoE: el proyecto expone punlico los scripts `tensix-bfp-gptq` y los benchmarks KL, lo que permite investigar trade-offs de cuantizacion por capa en modelos MoE de 30B.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole (p300c, 180 W TDP, batch 1, decodificacion trazada sin MTP) con tensix-runner y tensix-kernels sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Calidad de cuantizacion: KL media 0,0377 sobre 8.188 posiciones (valor pre-fix, corregido al medir con el time step correcto de Mamba). Fidelidad greedy-32 frente a transformers: `31+1/32` a 1 chip y `30+2/32` en TP2 y TP4, PCC minimo por capa >= 0,999979.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); no es un modelo ejecutable en GPU convencional en su formato distribuido.
- Peso empaquetado: 19,554 GB en `bfp4-packed/`, independiente del numero de chips.
- Configuracion minima verificada: 1 chip Blackhole p300c (180 W TDP), con 91,09 tok/s en tg128 y 67,4 W.
- Configuracion de referencia: TT-QuietBox 2 con 2 chips Blackhole (110,59 tok/s, 113,5 W) o 4 chips (130,11 tok/s, 199,9 W, 144,01 tok/s en regimen estable).
- Software necesario: tensix-runner v0.4.0 o superior, tensix-kernels con fecha 2026-12-14 a 2026-12-17, TT-NN 0.83.0. La primera ejecucion compila kernels y es mas lenta.
- Despliegue alternativo: conversión a BF16 con `python -m tensix_bfp.packed unpack` para inspeccion o ejecucion fuera de la NPU; no se documenta un runtime GPU estandar de NVIDIA para estos pesos.
- Integracion con oTensix bajo el nombre corto `nemotron3.5-lightning:30b`.
- Latencia y throughput estimados: ver tabla de benchmarks. No se informa latencia por token individual ni de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix (este) | 30B (3B activos) | Tiles Tensix BFP4 empacados | Tenstorrent Wormhole/Blackhole | OpenMDW-1.1 | 144,01 tok/s en 4 chips Blackhole; KL 0,0377 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (3B activos) | BF16 (safetensors) | GPU NVIDIA | OpenMDW-1.1 (heredada) | No disponible en esta ficha |
| Alternativas GGUF / llama.cpp de tamano similar | No disponible | GGUF | CPU/GPU | Variada | No disponible |
| Otros paquetes de Xylolabs para Tensix | No disponible | BFP4 empacado | Tenstorrent | OpenMDW-1.1 | No disponible |

No hay datos suficientes en la informacion disponible para comparar el rendimiento del modelo base BF16 con este paquete cuantizado, ni con modelos de la misma categoria de otros fabricantes.

## Limitaciones y advertencias

- Proyecto comunitario de Xylolabs; no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. (marcas y registro) segun la propia model card.
- La audiencia y soporte son minimos: 15 descargas y 0 likes en el repositorio; las fechas de publicacion y de las dependencias son de diciembre de 2026, lo que implica software joven.
- La cuantizacion BFP4 en expertos enrutados introduce divergencia medible frente al BF16 (KL media 0,0377, greedy-32 con 1-2 discrepantes de 32); advertencia para tareas sensibles a exactitud.
- Se corrigio un bug de evaluacion previo (time step de Mamba) y se relleno un fallo de pesos (8.260 columnas de experto a cero) el 2026-12-30: si se han usado versiones anteriores de los pesos, los resultados pueden ser distintos.
- Requiere cadena software especifica (`tt-metal`, `ttnn`, `tt-forge`, TT-NN 0.83.0) y compilacion inicial de kernels; no es compatible con el stack convencional de Transformers a traves de safetensors.
- No se documenta longitud de contexto maxima, herramientas de tool calling ni soporte de agentes: no asumirlos sin verificacion.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.
- Licencia OpenMDW-1.1 heredada del modelo base: revisar los terminos de uso comercial de NVIDIA antes de desplegar en produccion.
- Los scripts auxiliares (tensix-bfp-gptq) estan bajo Apache 2.0, distinto a la licencia de los pesos.
- Sesgos conocidos, riesgos de alucinacion y restricciones de idioma adicionales: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: fichero `BENCHMARKS.md` dentro del repositorio HF
- Licencia y avisos: ficheros `LICENSE`, `NOTICE` y `CODE_LICENSE` dentro del repositorio HF
