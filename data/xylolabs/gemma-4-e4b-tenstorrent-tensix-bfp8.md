# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` es una exportacion cuantizada de `google/gemma-4-E4B` preparada por Xylolabs para ejecutarse sobre las unidades Tensix de las NPU de Tenstorrent (Blackhole y Wormhole). El paquete incluye dos variantes empaquetadas en tiles de Tensix: `bfp4-packed/`, con atencion y MLP en `bfloat4_b` y el resto en `bf16` (11,775 GB), y `bfp8-packed/`, con atencion y MLP en `bfloat8_b` y el resto en `bf16` (13,720 GB). El repo ocupa 16,0 GB.

No es un modelo nuevo, sino una distribucion de pesos con formato block floating point (`bfloat8_b` / `bfloat4_b`) que sustituye los pesos del modelo base por tiles nativos de Tensix, de modo que se puede ejecutar sin reempaquetado en inferencia sobre hardware Tenstorrent mediante `tensix-runner` v0.2.0 o superior. La ficha resulta relevante por ser de las pocas exportaciones publicas de un modelo multimodal "any-to-any" en formato Tensix, con metricas de divergencia frente a BF16 y medidas de rendimiento y consumo energetico sobre Blackhole p300c.

El modelo conserva la licencia Apache 2.0 del modelo base y esta publicado en la libreria `transformers`, aunque su ejecucion realista pasa por el tooling propio de Xylolabs (`tensix-runner`, `tensix-bfp-gptq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers multimodal (modelo base `google/gemma-4-E4B`; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse de los 16,0 GB) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat8_b` y `bfloat4_b` para atencion y MLP, `bf16` en el resto; dos carpetas (`bfp4-packed/`, `bfp8-packed/`) |
| Idiomas soportados | no disponible (la evaluacion de KL menciona texto en ingles y coreano, sin lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles de Tensix (`*-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-E4B`, realizada con el pipeline `tensix-bfp-gptq` de Xylolabs. Atencion y MLP se almacenan en formatos block floating point propios de Tensix (`bfloat4_b` o `bfloat8_b`), mientras que las capas restantes permanecen en `bf16`; ambos se serializan como tiles compatibles con `ttnn` y `tt-metal`. El modelo base es multimodal any-to-any: las carpetas incluidas soportan inferencia de imagen y audio mediante las banderas `--image` y `--audio` de `tensix-runner` v0.2.0 o posterior, siempre sobre Blackhole.

No se documentan en la informacion disponible ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni detalles como atencion lineal o decodificacion especulativa. Lo que si se publica es la calidad de la cuantizacion medida como divergencia KL media frente a BF16 en 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano):

| Carpeta | Formato atencion y MLP | Tamano (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b`, resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | `bfloat8_b`, resto `bf16` | 13,720 | 0,00186 |

## Capacidades

- Generacion de texto autoregresiva, en modo decodificacion simple (batch 1) segun las pruebas publicadas.
- Naturaleza multimodal "any-to-any" heredada de `google/gemma-4-E4B`: el pipeline declarado en Hugging Face es `any-to-any` y el runner acepta entradas de imagen (`--image`) y audio (`--audio`).
- Paridad comprobada con `transformers`: todas las filas de benchmark coinciden en 32 de 32 tokens greedy con la implementacion de referencia.
- Multilingue al menos en ingles y coreano, segun la evaluacion de KL; no hay lista oficial de idiomas.
- Ejecucion trazada (`--kernels`) y paralelismo tensorial en 1, 2 y 4 chips (TP2/TP4) sobre `ttnn 0.83.0`.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Tenstorrent Blackhole: desplegar un modelo multimodal de ~12-14 GB sobre TT-QuietBox 2 con `tensix-runner` v0.2.0+, sin GPU ni CUDA, usando `bfp4-packed/` por su menor huella y `bfp8-packed/` cuando la fidelidad frente a BF16 es prioritaria (KL 0,00186 frente a 0,05101).
- Servicio de generacion de texto en un chip con presupuesto energetico ajustado: la configuracion `bfp4-packed/` en 1 chip rinde 63,24 tok/s en tg128 d4096 con 67,0 W y 0,870 J/tok, util para entornos con limites de consumo.
- Escalado horizontal por paralelismo tensorial: en `bfp8-packed/`, TP4 alcanza 72,93 tok/s en tg128 d0 y 71,22 tok/s en d4096 con 202,8 W, y TP2 da 64,45 tok/s en d4096 con 116,2 W; sirve para decidir el numero de chips por despliegue.
- Procesamiento de entradas de imagen y audio en el borde (edge): el runner soporta `--image` y `--audio` en Blackhole, lo que permite pipelines de descripcion de imagenes o transcripcion multimodal sin salir del nodo.
- Investigacion sobre cuantizacion block floating point: comparar `bfloat4_b` y `bfloat8_b` con la metrica KL publicada y con las tablas de `BENCHMARKS.md` para validar esquemas de cuantizacion sobre silicio Tensix.
- Evaluacion de portabilidad de modelos Transformers a `ttnn`/`tt-metal`: usar `tt-forge` y `tensix-bfp-gptq` para reproducir el empaquetado en tiles y estudiar diferencias entre kernels "stock" y kernels propios (por ejemplo, 26,8 frente a 58,83 tok/s en tg128 d0 con `bfp4-packed/` en un chip).
- Prototipos de comparacion con la ruta `transformers`: descomprimir las carpetas a `bf16` con `tensix_bfp.packed unpack` y verificar la coincidencia en tokens greedy contra el modelo base como prueba de regresion.

## Benchmarks y rendimiento

Medidas sobre Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion simple, trazado, `ttnn 0.83.0`; coincidencia con `transformers` en 32/32 tokens greedy):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado (`--kernels`, fuente 2026-12-15) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, fuente 2026-12-16) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, fuente 2026-12-16) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c trazado (`--kernels`, fuente 2026-12-15) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 (`--kernels`, fuente 2026-12-18) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 (`--kernels`, fuente 2026-12-18) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| `bfp4-packed/` | 1c trazado (kernel stock, fuente 2026-12-12) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c trazado (kernel stock, fuente 2026-12-12) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K u otras). Las tablas completas de evaluacion estan en el archivo `BENCHMARKS.md` del repositorio, no incluido en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con unidades Tensix; los benchmarks cubren chips Blackhole p300c en TT-QuietBox 2. Se citan tambien Wormhole y Blackhole como marcas de Tenstorrent en el aviso de marcas.
- No requiere GPU NVIDIA ni CUDA: los pesos estan empaquetados en tiles de Tensix y se ejecutan con `ttnn`/`tt-metal` a traves de `tensix-runner` v0.2.0 o superior.
- Tamano de los artefactos: 11,775 GB (`bfp4-packed/`) y 13,720 GB (`bfp8-packed/`); el repo completo ocupa 16,0 GB.
- Escalado: configuraciones de 1, 2 y 4 chips (1c, TP2, TP4) publicadas.
- Rendimiento esperado en un chip: 54,84 a 58,83 tok/s en decodificacion (tg128 d0 y d4096) con kernels propios, y 26,0 a 26,8 tok/s con los kernels stock; prefill de 2.028 a 4.865 tok/s en pp512 segun configuracion.
- Consumo: 64,4 a 67,0 W en 1 chip; 106,6 a 116,2 W en TP2; 193,8 a 202,8 W en TP4. Eficiencia energetica de 0,870 J/tok en `bfp4-packed/` 1c con kernels propios, frente a 2,09-2,13 J/tok con kernels stock.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner run <carpeta> "<prompt>"`, con banderas `--kernels`, `--image` y `--audio`) y descomprimir a `bf16` con `python -m tensix_bfp.packed unpack` para usar en `transformers`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- VRAM en GPU: no disponible. El artefacto esta pensado para Tensix, no para CUDA.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-E4B` | Modelo base sin cuantizar | no disponible | no disponible | no disponible | Hugging Face, en `transformers` |
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` | Exportacion Tensix sin el sufijo BFP8 | no disponible | no disponible | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` (este) | Exportacion Tensix con `bfloat8_b` y `bfloat4_b` en tiles | no disponible | no disponible | Apache 2.0 | Hugging Face, 34 descargas, 1 like |

No se dispone de modelos comparables de terceros con datos verificables en la informacion proporcionada (parametros, contexto y benchmarks de alternativas no disponibles).

## Limitaciones y advertencias

- Dependencia fuerte de hardware: solo se ejecuta en NPU Tenstorrent (Tensix) con `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` o la version indicada; su uso en GPU o CPU no esta documentado.
- Divergencia por cuantizacion: `bfp4-packed/` presenta una KL media de 0,05101 frente a BF16, unas 27 veces mayor que la de `bfp8-packed/` (0,00186); para tareas sensibles a la precision conviene `bfp8-packed/`.
- Compatibilidad funcional limitada al modo documentado: los benchmarks son batch 1 y decodificacion simple; no hay datos de rendimiento ni calidad con lotes grandes o longitudes de contexto por encima de 4.096 tokens.
- Idiomas: no hay lista oficial de idiomas; las metricas de KL solo cubren texto en ingles y coreano, por lo que el comportamiento en otros idiomas no esta verificado.
- Sin datos de sesgos, alucinacion, tool calling, agentes ni capacidad de razonamiento en la informacion disponible; no deben asumirse en produccion sin evaluacion propia.
- Manual de ejecucion con ruta obsoleta: los comandos sugeridos descargan de `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` (sin el sufijo BFP8), distinto del nombre de este repositorio; hay que verificar dicha ruta antes de desplegar.
- Licencia Apache 2.0 sobre el artefacto, pero el modelo base tiene condiciones propias que no se detallan en la informacion disponible; conviene revisar la licencia de `google/gemma-4-E4B` antes de un uso comercial.
- Aviso de marcas: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Los cambios respecto al modelo base se documentan en el archivo `NOTICE`, no incluido en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Exportacion sin sufijo BFP8 referenciada en la model card: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio (no disponible en la informacion proporcionada)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio (no disponibles en la informacion proporcionada)
