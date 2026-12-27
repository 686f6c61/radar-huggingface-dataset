# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma-4-E4B-Tenstorrent-Tensix-BFP8 es una exportacion cuantizada en formato block floating point (BFP) del modelo google/gemma-4-E4B, preparada por Xylolabs para aceleradores Tenstorrent Tensix (tarjetas Blackhole y Wormhole). A diferencia de una cuantizacion generica (GPTQ, AWQ o GGUF), el repositorio empaqueta los pesos en "tiles" propios del formato nativo de los NPU de Tenstorrent: `bfloat4_b` y `bfloat8_b`, dejando el resto de tensores en `bf16`. El modelo base es de tipo any-to-any, es decir, multimodal texto, imagen y audio, segun la model card.

La relevancia de esta ficha radica en que demuestra que un modelo de la familia Gemma 4 puede ejecutarse de forma competitiva fuera del ecosistema NVIDIA: con `tensix-runner` sobre un TT-QuietBox 2 (Blackhole p300c) se miden hasta 3.961 tok/s de prefill y 76,81 tok/s de generacion en modo TP4, con 67-203 W de consumo segun configuracion. La cuantizacion BFP8 mantiene una divergencia muy baja respecto a BF16 (KL media de 0,00186), mientras que BFP4 la eleva a 0,05101 aunque ahorra unos 2 GB de disco.

El repo ocupa 16,0 GB en total y contiene dos carpetas (`bfp4-packed` de 11,775 GB y `bfp8-packed` de 13,720 GB). La licencia declarada es Apache 2.0 y la fecha de actualizacion mas reciente es el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, imagen, audio), base google/gemma-4-E4B; exportacion en tiles Tensix |
| Parametros totales | No disponible (el recuento sin verificar no permite inferir tamano; el repo pesa 16,0 GB en total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card no la declara; los benchmarks incluyen decode a 4.096 tokens de contexto) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en atencion y MLP; `bf16` en el resto (todos empaquetados en tiles Tensix) |
| Idiomas soportados | No disponible (los benchmarks de KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/` y `bfp8-packed/`); desembalables a `bf16` mediante `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B, un modelo multimodal any-to-any de Google cuya arquitectura interna no se detalla en la informacion proporcionada; por el pipeline tag y los benchmarks (imagen y audio con `--image` y `--audio`) puede afirmarse que acepta y produce texto, imagen y audio. Sobre esa base, Xylolabs realiza una cuantizacion de punto flotante por bloques (block floating point, BFP) especifica para la unidad Tensix: las matrices de atencion y MLP se almacenan como `bfloat4_b` o `bfloat8_b` en tiles, mientras que el resto de tensores permanece en `bf16`. No se indica el algoritmo de calibracion ni si se uso GPTQ-like (el nombre del repo de referencia `tensix-bfp-gptq` sugiere calibracion tipo GPTQ, pero la model card no lo confirma).

El proceso de cuantizacion se evalua por divergencia de Kullback-Leibler frente a BF16 sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano): 0,05101 para `bfp4-packed` y 0,00186 para `bfp8-packed`. No se aportan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) porque no forman parte de la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en modo decode con trazado (traced) y sin trazado.
- Entrada multimodal texto, imagen y audio (`--image`, `--audio`) a partir de `tensix-runner` v0.2.0 o posterior en Blackhole.
- Inferencia en paralelo de tensores (TP2 y TP4) para multi-chip, con hasta 4 chips comprobados en los benchmarks.
- Coincidencia con `transformers` en 32 de 32 tokens greedy en las filas medidas sobre Blackhole p300c.
- Soporte de prefill (pp512) y decode a diferentes ventanas de contexto (tg128 d0 y d4096).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo think, ni cobertura multilingue mas alla del ingles y el coreano en las pruebas de KL.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 con `tensix-runner` permite servir hasta 76,81 tok/s de generacion con TP4 en Blackhole p300c, evitando dependencias de CUDA y obteniendo un consumo de 193,8 W por configuracion.
- Sustitucion de cuantizacion en entornos con restriccion de memoria: `bfp8-packed` (13,72 GB) ofrece una divergencia KL de 0,00186 frente a BF16, por lo que es la opcion por defecto cuando el margen de disco/VRAM es suficiente.
- Evaluacion de cuantizacion BFP4 en pipelines de investigacion: `bfp4-packed` (11,775 GB) sirve para estudiar el impacto de `bfloat4_b` en tareas de texto y audio antes de decidir si el ahorro de 2 GB compensa la KL de 0,05101.
- Despliegue de modelos any-to-any en periferia industrial o de bajo consumo: con 55,4-67,0 W en configuracion 1 chip, la variante BFP4 es adecuada para entornos donde la energia por token importa (0,870 J/tok en la configuracion 1c traced).
- Integracion con `tensix-runner` como backend de agentes de codigo: la model card propone literalmente pedir a un agente que ejecute el modelo, de modo que puede anadirse como nodo de inferencia a un pipeline automatizado de pruebas.
- Investigacion de decodificacion de alto rendimiento en NPU: los benchmarks con pp512 a 3.961 tok/s y tg128 a 76,81 tok/s permiten comparar el rendimiento del modelo en Tensix frente a despliegues clasicos en GPU y documentar hallazgos con datos reproducibles.
- Reproduccion de evaluaciones en ingles y coreano: el conjunto de 8.176 posiciones de WikiText-2 y Wikipedia coreana permite validar la divergencia de KL al migrar entre versiones de `tensix-runner` (v0.2.0 en adelante).

## Benchmarks y rendimiento

La model card incluye mediciones sobre Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, trazado, `ttnn 0.83.0`; todas las filas coincide con `transformers` en 32/32 tokens greedy):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| bfp4-packed | 1c traced (kernels, 2026-12-15) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| bfp4-packed | 2c TP2 (kernels, 2026-12-16) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| bfp4-packed | 4c TP4 (kernels, 2026-12-16) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| bfp8-packed | 1c traced (kernels, 2026-12-15) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| bfp8-packed | 2c TP2 (kernels, 2026-12-18) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| bfp8-packed | 4c TP4 (kernels, 2026-12-18) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| bfp4-packed | 1c traced (stock, 2026-12-12) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| bfp8-packed | 1c traced (stock, 2026-12-12) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Tabla de divergencia KL frente a BF16 (8.176 posiciones de texto en ingles y coreano):

| Carpeta | Formatos | Tamano (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed | Atencion y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| bfp8-packed | Atencion y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU Tenstorrent Tensix (Blackhole p300c y Wormhole segun las marcas declaradas); se requiere `tensix-runner` v0.2.0 o posterior y `ttnn 0.83.0`.
- Almacenamiento: 11,775 GB (`bfp4-packed`) o 13,720 GB (`bfp8-packed`); el repositorio completo ocupa 16,0 GB.
- Configuraciones validadas: 1 chip (1c), 2 chips en paralelo de tensores (TP2) y 4 chips (TP4, en TT-QuietBox 2).
- No hay datos de VRAM porque el destino no es GPU; el modelo no se distribuye en GGUF ni en safetensors estandar, por lo que no es directamente ejecutable en RTX 4090, A100 o H100 sin desempacar a `bf16`.
- Opciones de despliegue: `tensix-runner` (cli `tensix-runner run <carpeta> "<prompt>"`), con soporte de `--kernels` y `--image`/`--audio`; conversion a `bf16` mediante `python -m tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`.
- Latencia y throughput esperados (Blackhole p300c, trazado): 54,8-76,8 tok/s de generacion a d0 segun configuracion y 2.028-4.865 tok/s de prefill; el modo "stock" sin kernels alcanza mayor prefill pero cae a unos 26 tok/s de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| gemma-4-E4B-Tenstorrent-Tensix-BFP8 | No disponible | No disponible | Tiles Tensix, bfloat4_b/bfloat8_b | Apache 2.0 |
| google/gemma-4-E4B (base) | No disponible | No disponible | Safetensors BF16, GPU/CPU | Apache 2.0 |
| Otras cuantizaciones GPTQ/AWQ de gemma-4-E4B | No disponible | No disponible | Safetensors cuantizado para CUDA | Apache 2.0 |

No se dispone de comparativas de rendimiento frente a versiones GGUF o GGUF-Q4 del mismo modelo en la informacion proporcionada. En cambio, la comparativa interna BFP4 frente a BFP8 si esta cuantificada: el ahorro de 1,945 GB en BFP4 penaliza la KL hasta 27 veces (0,05101 frente a 0,00186), pero mantiene 58-77 tok/s de decode en Blackhole.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,05101 frente a BF16 sobre texto en ingles y coreano; puede degradar tareas de precision numerica o de razonamiento largo. BFP8 es la opcion recomendada si la calidad es prioritaria.
- El repo no es directamente compatible con `transformers`, `vLLM` ni `llama.cpp`: necesita `tensix-runner` v0.2.0 o superior y hardware Tenstorrent. Sin eso, el unico uso es desempacar a `bf16`.
- No se declaran idiomas soportados en la ficha; las unicas comprobaciones de fidelidad son ingles y coreano, por lo que el comportamiento en castellano no esta medido.
- Riesgo de alucinacion: no se ha publicado una evaluacion de fidelidad de hechos; el modelo base canaliza el riesgo habitual de un lenguaje generativo.
- Sesgos: no disponibles; no se documenta analisis de sesgo ni de seguridad del modelo base en este repo.
- Licencia Apache 2.0 del export, con un aviso de marca: "Independently community project; not affiliated with, endorsed by, or sponsored by Tenstorrent Inc."; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks corresponden a una configuracion muy concreta (TT-QuietBox 2, batch 1, decode trazado, versiones especificas de `tensix-runner` fechadas el 12, 15, 16 y 18 de diciembre de 2026); cambios de firmware o de kernels pueden alterar los valores.
- Algunos resultados (modo "stock") muestran un throughput de decode mucho menor (26 tok/s) y mayor consumo energetico por token (2,09-2,13 J/tok), lo que subraya que el rendimiento depende de los kernels seleccionados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guia del Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runner de Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Repositorio de desempacado y cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: ./BENCHMARKS.md (en el repositorio de Hugging Face)
- Referencia general sobre Gemma 4 en comparativas de herramientas: https://sagnikbhattacharya.com/blog/best-ai-tools-for-excel-2026
