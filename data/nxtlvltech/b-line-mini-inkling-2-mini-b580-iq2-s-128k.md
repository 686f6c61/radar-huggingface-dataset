# nxtlvltech/B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-128K

## Resumen

B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-128K es un pack cuantizado de `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje de arquitectura transformer con bucle (looped transformer) y mezcla de expertos (MoE) de 26,4 mil millones de parametros totales y aproximadamente 3 mil millones activos. Lo publica el usuario `nxtlvltech` (Mark Abass) y esta disenado especificamente para ejecutarse en una unica GPU Intel Arc B580 de 12 GB de VRAM, con un objetivo de coste de 249 dolares.

El pack comprime las 24 capas MoE enrutadas a cuantizacion `IQ2_S` (82 bytes por cada 256 pesos), manteniendo un tronco (`trunk`) sin perdidas en `Q8_0` de 1,602 GiB y los controladores de bucle en BF16/F32 exactos. Con ello consigue un tamano de texto de 9,194 GiB y un uso de VRAM de 11,223 GiB con contexto de 128K en `--kv int4` y decodificacion especulativa `DFlare` en int4.

Su relevancia radica en que demuestra que un modelo MoE de 26,4B con ventana de 128K puede caber en una GPU de consumo de gama media de 12 GB, con una perdida de calidad medida (Top-5 KL de 0,157 frente al modelo de referencia) y velocidades de 47-56 tokens por segundo en una Arc Pro B70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas fisicas, 48 visitas en bucle) |
| Parametros totales | 26,4B |
| Parametros activos | ~3B |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ2_S (expertos MoE), Q8_0 (tronco), BF16/F32 (controladores de bucle), KV int4/int8, drafter int4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards por capa: `trunk.safetensors`, `experts-iq2s-L00..L23.safetensors`, `mtp/dflare.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un transformer con bucle en el que 24 capas fisicas se visitan 48 veces, combinado con una capa MoE enrutada. El pack de cuantizacion separa el tronco (capas densas, routers, normas y controladores de bucle) del conjunto de expertos: el tronco se conserva en `Q8_0` sin perdidas (1,602 GiB) y los controladores de bucle y routers permanecen en BF16/F32 exactos, mientras que las 24 capas de expertos MoE se cuantizan a `IQ2_S` con ruido de dithering de signo cero (±1e-7) y verificacion bit-exacta frente a `libggml-base` (0.000e+00 de diferencia).

Incluye un drafter especulativo `DFlare` en BF16 (0,59 GiB) que se cuantiza a int4 al cargarse con `--drafter-int4 1`. El motor de ejecucion es B-Line v1.5.0, construido sobre Xenithium de Niluthon (Apache-2.0), con kernels nativos SYCL/ESIMD para Xe2 y disposicion SOA-16 BF16-XOR. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; no se detallan en la informacion disponible).
- Contexto largo de hasta 128K tokens, con cuantizacion KV int4 o int8.
- Decodificacion especulativa mediante el drafter `DFlare` incluido en el pack.
- Soporte de concurrencia: hasta 8 slots simultaneos (`--slots 8`) con contexto de 16K por slot.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 128K de contexto y 11,22 GiB de VRAM, el modelo puede mantener conversaciones multi-turno extensas en una unica Arc B580, sin necesidad de servidores en la nube.
- Procesamiento de documentos largos en ingles: la ventana de 128K permite resumir o extraer informacion de contratos, articulos o informes de decenas de miles de palabras en una sola pasada.
- Inferencia en el borde (edge) con presupuesto reducido: el objetivo de 249 dolares por GPU lo hace adecuado para despliegues en estaciones de trabajo o entornos con restricciones de coste y privacidad de datos.
- Servicio multiusuario de baja concurrencia: con `--slots 8 --context 16384`, puede atender hasta 8 sesiones concurrentes con 128,6 tokens por segundo agregados en una Arc Pro B70.
- Generacion de codigo asistida en IDE local: el modelo base esta orientado a generacion de texto y codigo; el pack permite ejecutarlo sin conexion en hardware Intel Arc.
- Prototipado e investigacion de modelos MoE con bucle: el pack conserva controladores exactos en BF16/F32, lo que facilita estudiar el comportamiento del bucle y los routers sin la distorsion de la cuantizacion en esas componentes.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y PPL frente a otros tiers, lo que permite usar este pack como referencia en estudios de compresion de MoE.

## Benchmarks y rendimiento

Datos publicados por el autor del pack (corpus de 2.065 tokens en 5 dominios, comparado con el Tier-1 del mismo autor):

| Metrica | Valor |
|---|---|
| Top-5 KL (KV int8 nativo) | 0,12817 |
| PPL (KV int8 nativo) | 4,2872 |
| Top-1 (KV int8 nativo) | 91,33% |
| Top-5 KL (128K, KV int4) | 0,15695 |
| PPL (128K, KV int4) | 4,3782 |
| Top-1 (128K, KV int4) | 90,65% |
| Rubrica determinista (greedy) | 5/5 |
| Plain vs DFlare | 3/3 bit-exact |

Velocidad medida en una Intel Arc Pro B70 (608 GB/s), B-Line v1.5.0, Copy Lookup OFF:

| Escenario | Valor |
|---|---|
| Plain, T=1.0 | 47,09 tok/s |
| Plain, T=0.0 (greedy) | 47,23 tok/s |
| DFlare-i4, T=1.0 | 51,24 tok/s |
| DFlare-i4, T=0.0 (greedy) | 56,50 tok/s |
| Prefill 4K | 1.200,2 tok/s |
| Concurrencia C=8 | 128,61 tok/s agregados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,779 GiB en modo Plain y 11,223 GiB con `DFlare-i4` a 128K con KV int4; 10,417 GiB con C=8 y contexto de 16K.
- GPU objetivo: 1x Intel Arc B580 (12 GB). El pack tambien esta disenado para Arc B70, B60 y B50 segun las etiquetas, aunque las mediciones de VRAM publicadas son para B580 y B50.
- No cabe en GPUs consumer NVIDIA de 8 GB; en tarjetas de 12 GB solo es viable en Intel Arc B580 con el motor B-Line.
- Opciones de despliegue: B-Line v1.5.0 (`bline-server`), con soporte SYCL/ESIMD nativo para Xe2. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47-56 tok/s en Arc Pro B70; el rendimiento en B580 y B50 escala con el ancho de banda de memoria de cada tarjeta (no se publican cifras concretas para B580).
- Verificacion de integridad: el pack incluye `SHA256SUMS` para comprobar todos los shards antes de servir.

## Comparativa con modelos similares

Comparativa entre los cuatro tiers publicados por el mismo autor para el modelo base `Inkling-2-Mini`:

| Pack | Tamano texto | Receta expertos | KL (int8/int4) | GPU objetivo | VRAM pico | Velocidad (B70) |
|---|---|---|---|---|---|---|
| NVFP4-MXFP8-Q8 | 16,20 GiB | L0..19 NVFP4 + L20..23 MXFP8 | 0,0003 / 0,0025 | B70 32 GB / B60 24 GB | 18,03 GiB (32K int8) | 77,5-81,0 tok/s |
| B50-IQ3S | 11,78 GiB | 24L IQ3_S | 0,078 / 0,103 | Arc Pro B50 16 GB | 14,87 GiB (256K int4) | 50,1 tok/s |
| B580-IQ2S-Mix | 9,84 GiB | 6L IQ3_S + 18L IQ2_S | 0,115 / 0,135 | Arc B580 12 GB | 11,18-11,34 GiB | 63,85 tok/s (32K) |
| B580-IQ2S (este) | 9,19 GiB | 24L IQ2_S | 0,128 / 0,157 | Arc B580 12 GB | 11,22 GiB (128K int4) | 51,2 tok/s |

Frente a alternativas de otros autores no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay informacion sobre capacidades multilingues.
- La cuantizacion IQ2_S introduce una perdida medible de calidad (Top-5 KL de 0,157 frente a 0,0003 del tier sin cuantizar); puede ser insuficiente para tareas que exijan alta fidelidad.
- El pack esta optimizado exclusivamente para GPUs Intel Arc con el motor B-Line; no es portable a otros backends sin reconversion.
- El drafter DFlare anade 0,59 GiB en BF16 o su equivalente cuantizado a int4; sin el, el rendimiento baja a 47 tok/s.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el motor Xenithium tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- El contexto maximo de 128K solo es alcanzable con KV int4 y un unico slot; con concurrencia el contexto por slot baja a 16K.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-B580-IQ2-S-128K
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Pack B580-IQ2S-Mix: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S-Mix
- Pack B50-IQ3S: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B50-IQ3S
- Pack NVFP4-MXFP8-Q8: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-NVFP4-MXFP8-Q8
