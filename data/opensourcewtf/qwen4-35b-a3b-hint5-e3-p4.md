# OpensourceWTF/Qwen4-35B-A3B-HINT5-E3-P4

## Resumen

Qwen4-35B-A3B-HINT5-E3-P4 es una cuantizacion table-free de tipo HINT del modelo Qwen4-35B-A3B, publicada por el usuario OpensourceWTF. El objetivo es reducir el peso en disco y el ancho de banda de memoria manteniendo una decodificacion determinista hacia `int8`, que es el sustrato de computo nativo de los tensor cores `int8` de Metal 4 (NAX) en Apple Silicon. El paquete ocupa 17,76 GiB (19,07 GB) en 23 ficheros safetensors, con un formato de nombres `HINT<trunk>-E<expertos>-P<ple>` que codifica el ancho del tronco (5 bits), el de los expertos enrutados (3 bits) y el de la tabla de n-gramas PLE (4 bits).

La propuesta tecnica es relevante porque no descomprime a `fp16`/`bf16` antes de la multiplicacion de matrices, sino que decodifica pesos de menos de 8 bits en linea hacia `int8` y aplica una rotacion Hadamard de 256 puntos por bloque para repartir valores atipicos. Los niveles gaussianos se sintetizan con aritmetica IEEE-754 `half` en lugar de tablas en memoria compartida, lo que evita conflictos de bancos y libera ocupacion en el threadgroup. Los expertos enrutados se almacenan con el eje de experto en la dimension 0 para streaming directo desde SSD.

El autor advierte que el pack tiene una tasa efectiva de 3,73 bpw y es menos preciso que `oQ4e`: un 29,3 % mas de KLD en `sel-rp`, un 38,7 % en `sel-code` y un 30,4 % en wikitext-2, con una concordancia top-1 del 90,38 %, 93,78 % y 89,72 % respectivamente. Para menor KLD recomienda `HINT6-E4-P4` o `HINT8-E4-P4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (base `Qwen/Qwen4-35B-A3B`); atencion completa, DSA indexer, GDN, expertos compartidos, MTP, PLE n-gram y hyper-connection |
| Parametros totales | no disponible en la informacion proporcionada; el nombre del base indica 35B y A3B, pero el recuento de parametros no esta verificado y no se debe inferir tamaizo de pesos a partir de el |
| Parametros activos | no disponible (el base se denomina A3B, pero no hay cifra verificada) |
| Longitud de contexto | no disponible; la evaluacion de WikiText-2 se hizo a 8.192 tokens y GPQA con limite de salida de 65.536 tokens, pero no se declara la ventana oficial |
| Tipos de cuantizacion | HINT variable: tronco HINT5 (5,625 bpw), expertos enrutados HINT3 (3,625 bpw), MTP HINT8, PLE HINT4 en tabla externa; 3,73 bpw efectivos; pesos residuales en BF16/F32 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (23 ficheros, 17,76 GiB / 19,07 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso de tipo MoE con mecanismos auxiliares: atencion completa en las proyecciones `q/k/v/o`, un indexador DSA (`index_qk_proj`), capas GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`), expertos compartidos, cabezas MTP, PLE y pesos de hyper-connection. Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se distribuyen en el README de la cuantizacion.

La innovacion de esta version es el esquema HINT. En lugar de descomprimir a 16 bits, se decodifica en linea hacia `int8` tras una rotacion Hadamard de 256 puntos por bloque, que distribuye los canales con valores atipicos de forma casi gaussiana y permite una unica escala `f32` por bloque de 256 pesos. Los niveles `int8` se sintetizan con aritmetica `half` (fma + rint) en vez de LUT en memoria compartida, y el tronco usa empaquetado `b256-plane` 4+1 con `mscales` en formato row-major `[N, K/16]`; los expertos usan 2+1 y `mscales` `[E, N, K/16]`, con GPTQ + LDLQ + CD. La decodificacion es determinista (paridad bit a bit entre FMA en `f64` y `f32`) y permite auditar la calidad con los kernels de referencia `HINT8`. Los expertos enrutados se guardan con `E` en la dimension 0 y slices alineados a pagina (384/64/16 KiB para `down_proj`, 768/128/32 KiB para `gate_up_proj`) para streaming desde SSD sin transposiciones en tiempo de carga. La tabla PLE de n-gramas (HINT4, 76 B por fila, 11,33 GiB en disco) se descarga aparte del repositorio `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4`.

## Capacidades

- Generacion de texto autoregresiva mediante la cadena MoE del modelo base Qwen4-35B-A3B.
- Razonamiento de un solo paso y de varios pasos, evaluado en GPQA Diamond (198 preguntas de ciencias) en la comparativa de calidad del autor.
- Codigo y evaluacion de KLD sobre el dominio `sel-code`, aunque el autor indica una precision menor que `oQ4e`.
- Procesamiento de contexto largo: la evaluacion de WikiText-2 sugiere 8.192 tokens por ventana; no se declara el maximo oficial.
- Multilingue: no disponible en la informacion proporcionada; no se declara el conjunto de idiomas.
- No se documentan tool calling, function calling, comportamiento de agentes, vision ni audio en la informacion disponible.
- Modo `thinking` y vision (`model.visual.*` aparece en la lista de tensores mantenidos en BF16): solo se confirma que existe la rama de vision en el modelo base, sin detalle de capacidades.

## Casos de uso

- Despliegue local en Apple Silicon: el pack esta disenado para Metal 4 (NAX) y Quicksilver (`qpk` / `qsrv` / `qwen4`), con soporte nativo de MMA `int8` y slices alineados a pagina para streaming desde SSD; encaja en Macs con memoria unificada moderada.
- Inferencia en equipos de escritorio con memoria unificada limitada: 17,76 GiB de pesos, mas 11,33 GiB de la tabla PLE descargable, permiten cargar un MoE nominalmente de 35B en estaciones de trabajo en lugar de servidores con GPUs de centro de datos.
- Audicion de cuantizaciones: la decodificacion determinista hacia `int8` con paridad FMA `f64`/`f32` permite comparar logits bit a bit frente a los kernels `HINT8`, util para pipelines de evaluacion de calidad en produccion.
- Evaluacion de modelos de razonamiento cientifico: con la configuracion de muestreo declarada (`temperature = 1.0`, `top_p = 0.95`, `top_k = 20`, limite de salida de 65.536 tokens) se puede reproducir la medicion de GPQA Diamond en 198 preguntas.
- Prototipado de inferencia con expertos enrutados por streaming desde SSD: los slices de 16/64/384 KiB (down_proj) y 32/128/768 KiB (gate_up_proj) permiten construir cargadores que paginen expertos bajo demanda.
- Investigacion sobre cuantizacion de bajo bit: la combinacion HINT5/HINT3/HINT4 con Hadamard de 256 puntos y niveles sintetizados sin LUT sirve como caso de estudio de compromiso calidad-ancho de banda (3,73 bpw efectivos frente a `oQ4e`).

## Benchmarks y rendimiento

Los datos publicados se centran en fidelidad de logits (KLD) y GPQA Diamond, medidos en Apple M5 Ultra, no en benchmarks clasicos como MMLU o HumanEval.

| Metrica | Valor | Notas |
|---|---|---|
| KLD en `sel-rp` | +29,3 % frente a `oQ4e` | el autor indica que es peor que `oQ4e` |
| KLD en `sel-code` | +38,7 % frente a `oQ4e` | mismo |
| KLD en `wikitext-2` | +30,4 % frente a `oQ4e` | mismo |
| Concordancia top-1 (`sel-rp`) | 90,38 % | frente a `oQ4e` |
| Concordancia top-1 (`sel-code`) | 93,78 % | frente a `oQ4e` |
| Concordancia top-1 (`wikitext-2`) | 89,72 % | frente a `oQ4e` |
| Perplejidad base BF16 (`wikitext-2`) | 6,7305 | modelo servido en `oMLX 0.8.5` |
| Conjunto de evaluacion WikiText-2 | 36 ventanas x 8.191 tokens predichos = 294.876 posiciones a 8.192 de contexto, sin BOS | error estandar reportado entre ventanas |
| GPQA Diamond | 198 preguntas, `n_repeats = 1`, sin system prompt, salida limitada a 65.536 tokens | intervalo de confianza del 95 % (`p ± 1.96·sqrt(p(1-p)/(n-1))`) |
| MMLU, HumanEval, GSM8K | no disponible | no publicados en la informacion proporcionada |
| Tasa de bits efectiva | 3,73 bpw | frente a `oQ4e` |

## Requisitos de hardware

- Memoria: 17,76 GiB (19,07 GB) de pesos mas 11,33 GiB (12,16 GB) de la tabla PLE `NGRAM-HINT4`, para 29,09 GiB combinados en disco; se recomienda memoria unificada o VRAM con margen para KV cache y tensores BF16 no cuantizados (`embed_tokens`, router, gates, normas, `model.visual.*`).
- Plataforma objetivo: Apple Silicon con Metal 4 (NAX) y runtime Quicksilver (`qpk` / `qsrv` / `qwen4`); los kernels de referencia son los de `HINT8`, medidos en Apple M5 Ultra.
- GPU con soporte de MMA `int8` (tensor cores `int8` de Metal 4); el README no documenta compatibilidad con CUDA, RTX 4090, A100 ni H100.
- Encaje en GPU de consumo: no se documenta; el empaquetado esta enfocado a memoria unificada de Apple Silicon y streaming SSD.
- Despliegue: el README menciona Quicksilver y la referencia `oMLX 0.8.5` para el modelo BF16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor argumenta que el `int8` nativo reduce a la mitad los bytes de staging frente a 16 bits y que el formato sin LUT evita conflictos de memoria compartida, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato | Bits efectivos | Tamano en disco | KLD frente a `oQ4e` | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT5-E3-P4 | HINT (5/3/4) | 3,73 bpw | 17,76 GiB + 11,33 GiB PLE | +29,3 % (`sel-rp`), +38,7 % (`sel-code`), +30,4 % (`wikitext-2`) | apache-2.0 |
| Qwen4-35B-A3B-HINT6-E4-P4 | HINT (6/4/4) | no disponible | no disponible | menor que `oQ4e` segun el autor | apache-2.0 (previsible en la familia, no confirmado) |
| Qwen4-35B-A3B-HINT8-E4-P4 | HINT (8/4/4) | no disponible | no disponible | menor que `oQ4e` segun el autor | no disponible |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 4 bits | no disponible | no disponible | linea base | no disponible |

No hay datos de parametros, contexto ni benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- Precision inferior a `oQ4e`: el autor declara de forma explicita que este pack es menos preciso que `oQ4e` en las tres metricas de KLD, con concordancia top-1 entre 89,72 % y 93,78 %; no es recomendable si la prioridad es fidelidad maxima.
- Cuantizacion agresiva penaliza tareas sensibles: el dominio de codigo (`sel-code`) presenta la peor KLD relativa (+38,7 %), por lo que no conviene para generacion de codigo con requisitos estrictos.
- Riesgo de alucinacion: no hay mediciones de veracidad ni de tasas de alucinacion en la informacion disponible; la evaluacion se limita a KLD y GPQA Diamond.
- Idiomas no declarados: no se especifica el conjunto de idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- Contexto no declarado: se evalua a 8.192 tokens, pero no se documenta una ventana maxima oficial.
- Dependencia de plataforma: el formato esta orientado a Metal 4 (NAX) y Quicksilver; no hay soporte documentado para CUDA ni para runtimes estandar de Hugging Face.
- Tabla PLE externa: la tabla de n-gramas `NGRAM-HINT4` se descarga aparte (11,33 GiB adicionales); sin ella el modelo queda incompleto.
- Recuento de parametros sin verificar: el nombre indica 35B/A3B, pero no hay cifra verificada; no debe usarse para dimensionar VRAM.
- Metricas parciales: GPQA se evaluo con `n_repeats = 1` y sin system prompt, lo que limita la precision estadistica y la comparabilidad con configuraciones estandar.
- Licencia apache-2.0 sobre una cuantizacion: conviene verificar que los terminos del modelo base `Qwen/Qwen4-35B-A3B` no presenten restricciones adicionales de uso comercial.
- Repositorio con baja adopcion: 59 descargas y 1 like en el momento de la consulta; sin proceso de revision comunitaria documentado.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT5-E3-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE de n-gramas HINT4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Referencia de comparacion `oQ4e-mtp`: mlx-community/Qwen4-35B-A3B-oQ4e-mtp (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Graficas de KLD de la familia HINT: ./charts/hint_kld_bars_x16x9.png y ./charts/hint_kld_pareto_x16x9.png (rutas relativas en el repositorio)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
