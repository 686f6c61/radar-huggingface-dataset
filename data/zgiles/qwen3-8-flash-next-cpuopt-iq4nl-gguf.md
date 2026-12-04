# zgiles/Qwen3.8-Flash-Next-cpuopt-iq4nl-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta no es el modelo original, sino una cuantizacion GGUF de 4 bits realizada por el usuario zgiles a partir de la conversion Q8_0 de Unsloth, optimizada especificamente para inferencia en CPU y en configuraciones hibridas CPU/GPU. El modelo completo tiene 176.943.899.520 parametros totales (unos 177.000 millones) y una arquitectura MoE con 512 expertos y enrutamiento top-10, segun se deduce de la receta de cuantizacion descrita en la model card.

La relevancia de esta build reside en su estrategia de cuantizacion: en lugar de aplicar tipos K-quant a todos los tensores de expertos, sustituye el tensor `ffn_down_exps` por `iq4_nl` (4,5 bits por peso), lo que reduce el tamano del repositorio a 95,2 GiB frente a los 103,7 GiB de la build UD-Q4_K_XL de Unsloth, manteniendo una perplejidad practicamente identica en wikitext-2 (3,9418 frente a 3,9430). Ademas, al disponer `iq4_nl` de kernel de repack para x86, mejora el rendimiento en prefill y decodificacion cuando los expertos residen en RAM del sistema y las capas densas en GPU.

El modelo esta pensado para despliegues con recursos limitados de VRAM, donde no es posible mantener los 177.000 millones de parametros en memoria de GPU. Su licencia es la Qwen Community License 1.0, que permite redistribucion, modificacion y uso comercial con obligacion de conservar el aviso de copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 512 expertos y enrutamiento top-10; incluye capas de atencion hibrida y convolucion hibrida (`hybrid-conv`), expertos compartidos (`shared-expert`) y embeddings por capa (`per_layer_token_embd`, PLE) |
| Parametros totales | 176.943.899.520 (unos 177.000 millones) |
| Parametros activos | no disponible (top-10 de 512 expertos segun la receta, sin cifra oficial de parametros activos) |
| Longitud de contexto | no disponible (la model card usa `-c 4096` en las pruebas de perplejidad, pero no declara el contexto maximo) |
| Tipos de cuantizacion | GGUF con base Q8_0 en tensores densos; expertos enrutados: `ffn_gate_exps` y `ffn_up_exps` en `q4_K`, `ffn_down_exps` en `iq4_nl`; `per_layer_token_embd` en `iq4_nl`; un tensor (`blk.1.ple_conv1d.weight`) en f16 por restriccion de tiling |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | GGUF (llama.cpp), repositorio de 102,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 512 expertos y enrutamiento top-10, segun se desprende de la receta de cuantizacion (tensores `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps` con 144 tensores de expertos). Incorpora ademas componentes hibridos: capas de convolucion hibrida (`hybrid-conv`), expertos compartidos (`shared-expert`) y una tabla de embeddings por capa (`per_layer_token_embd`, PLE). El tensor `ffn_down_exps` tiene forma `[640, 2560, 512]`, lo que implica que la dimension `ne[0] = 640` no es divisible por 256 y, por tanto, los tipos K-quant (`q4_K`, `q5_K`, `q6_K`) son estructuralmente imposibles en ese tensor.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card de esta build se centra exclusivamente en el proceso de cuantizacion, no en el entrenamiento del modelo original.

La innovacion tecnica destacable de esta build es la sustitucion de `q5_1` por `iq4_nl` en `ffn_down_exps`. `iq4_nl` es un tipo de bloque de 32 elementos (18 bytes por 32 pesos, igual que `q4_0`) con un codebook no lineal ajustado a la distribucion de pesos, lo que lo hace estrictamente mejor que `q4_0` a igual tamano y, segun las mediciones del autor, equivalente a `q5_1` con 1,5 bits por peso menos. Ademas, `iq4_nl` cuenta con kernel de repack para x86 (junto con `q4_0`, `q4_K`, `q2_K` y `mxfp4`), lo que permite usar GEMM repackado en el camino de expertos en hosts con AVX2/AVX-512. El autor decidio no usar importance matrix de forma deliberada: una variante con imatrix midio PPL 3,9471 frente a 3,9418 de esta build, atribuido a que en un MoE de 512 expertos top-10 cada experto ve solo unos 8000 tokens de calibracion y la cobertura parcial (89,3-99,8%) genera ruido.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno, segun la naturaleza del modelo base Qwen3.8-Flash-Next.
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible, aunque plausibles por la familia Qwen; se indica como no confirmado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta declarado en el repositorio.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Inferencia optimizada para CPU y configuraciones hibridas CPU/GPU, con kernel de repack x86 para el camino de expertos.

## Casos de uso

- Despliegue en servidores sin GPU dedicada: al ser una build GGUF optimizada para CPU, permite ejecutar un MoE de 177.000 millones de parametros en un servidor con suficiente RAM del sistema (el repositorio ocupa 95,2 GiB en disco), usando llama.cpp con 16 hilos. Es adecuado cuando no hay presupuesto para GPU y se acepta un throughput moderado (5,30 tokens/s en decodificacion CPU-only segun llama-bench).
- Inferencia hibrida CPU/GPU con expertos en RAM: el escenario principal de esta build. Las capas densas y de atencion se colocan en GPU y los expertos en memoria del sistema, logrando 48,46 tokens/s de prefill y 4,30 tokens/s de decodificacion, un 26% y un 16,5% mas rapido respectivamente que la build UD-Q4_K_XL en esa misma configuracion.
- Estaciones de trabajo con una sola GPU de consumo: con una RTX 4090 (24 GB) se puede alojar la parte densa y descargar los expertos a RAM, aprovechando el kernel de repack x86 de `iq4_nl` para acelerar el camino de expertos.
- Servicios de generacion de texto con latencia no critica: chat, resumen o redaccion en entornos internos donde el throughput de 4-5 tokens/s por instancia es aceptable y se prefiere evitar coste de GPU en la nube.
- Prototipado e investigacion sobre cuantizacion: la model card documenta con detalle la receta (`llama-quantize` con asignaciones por tensor), las mediciones de perplejidad y la decision de no usar imatrix, lo que la convierte en una referencia util para estudiar el efecto de `iq4_nl` en tensores de expertos con dimensiones no divisibles por 256.
- Evaluacion comparativa de builds GGUF: sirve como punto de comparacion frente a UD-Q4_K_XL y Q8_0 en terminos de tamano (95,2 frente a 103,7 y 175,3 GiB) y perplejidad (3,9418 frente a 3,9430 y 3,9330), util para decidir que build desplegar segun el hardware disponible.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 (`llama-perplexity -c 4096 -b 2048 -ub 2048 --chunks 300`, mismo corpus y ajustes para las tres builds):

| Build | Cuantizacion de expertos | Tamano | PPL wikitext-2 |
|---|---|---|---|
| Q8_0 (referencia casi sin perdida) | q8_0 | 175,3 GiB | 3,9330 ± 0,02207 |
| Esta build (cpuopt) | q4_K gate/up + iq4_nl down | 95,2 GiB | 3,9418 ± 0,02206 |
| Unsloth UD-Q4_K_XL | q4_K gate/up + q5_1 down | 103,7 GiB | 3,9430 ± 0,02211 |

Rendimiento en llama-bench (warm, `-r 3`, fijado a un socket):

| Build | CPU-only 16 hilos (pp / tg, t/s) | Hibrido GPU, expertos en CPU (pp / tg, t/s) |
|---|---|---|
| UD-Q4_K_XL | 31,58 / 5,46 | 38,44 / 3,69 |
| Q8_0 | 31,43 / 5,10 | 19,26 / 2,66 |
| Esta build | 36,18 / 5,30 | 48,46 / 4,30 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra unica; depende del reparto entre GPU y RAM. La build completa ocupa 95,2 GiB, por lo que no cabe integra en GPU de consumo. En configuracion hibrida, la parte densa y de atencion debe caber en VRAM; el resto (expertos) reside en RAM del sistema.
- RAM del sistema: se necesita al menos el tamano de los expertos no alojados en GPU; para ejecucion CPU-only, entorno a 95 GiB de RAM mas overhead de llama.cpp.
- GPU recomendadas: en hibrido, GPU con VRAM suficiente para capas densas (A100 40/80 GB, H100, RTX 4090 24 GB para reparto parcial). En CPU-only no se requiere GPU.
- Cabe en GPU de consumo: no de forma integra; si en configuracion hibrida con una RTX 4090 u otra GPU de 24 GB alojando la parte densa y los expertos en RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de repack x86 para `iq4_nl`), Ollama (si acepta el GGUF), y servidores compatibles con endpoints (`endpoints_compatible` en los tags). vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: medidos con llama-bench en CPU-only 16 hilos, 36,18 t/s de prefill y 5,30 t/s de decodificacion; en hibrido GPU con expertos en CPU, 48,46 t/s de prefill y 4,30 t/s de decodificacion. En CPU-only la decodificacion es aproximadamente un 3% mas lenta que UD-Q4_K_XL porque el camino denso (identico `q8_0` en ambas builds) domina y la mejora en expertos se diluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | PPL wikitext-2 | Licencia |
|---|---|---|---|---|---|---|
| Esta build (zgiles, cpuopt iq4_nl) | 177.000 M (MoE 512 expertos, top-10) | no disponible | Q8_0 base + q4_K/iq4_nl expertos | 95,2 GiB | 3,9418 | Qwen Community 1.0 |
| Unsloth UD-Q4_K_XL (mismo modelo base) | 177.000 M (MoE) | no disponible | Q8_0 base + q4_K/q5_1 expertos | 103,7 GiB | 3,9430 | Qwen Community 1.0 |
| Q8_0 (mismo modelo base) | 177.000 M (MoE) | no disponible | q8_0 | 175,3 GiB | 3,9330 | Qwen Community 1.0 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ventaja de esta build se limita a prefill en CPU-only; en decodificacion CPU-only es aproximadamente un 3% mas lenta que UD-Q4_K_XL, por lo que si se ejecuta sin GPU la mejora es marginal.
- La diferencia de perplejidad frente a UD-Q4_K_XL (0,0012) esta dentro del ruido estadistico; el autor no reclama mejor calidad, solo mismo rendimiento con menor tamano y mayor velocidad en hibrido.
- No se uso importance matrix de forma deliberada; el autor advierte que un corpus de calibracion mas amplio y diverso podria cambiar los resultados.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base; se desconoce el comportamiento multilingue.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible, por lo que no se puede validar su rendimiento cualitativo frente a otras builds.
- La licencia Qwen Community License 1.0 permite uso comercial y redistribucion de obras derivadas, pero exige conservar el aviso de copyright y permisos en todas las copias o porciones sustanciales del software; el repositorio incluye el fichero LICENSE upstream.
- Un tensor (`blk.1.ple_conv1d.weight`, 40K elementos) queda en f16 por restriccion de tiling (ncols=4 no divisible por 32), lo que introduce una pequena heterogeneidad en la cuantizacion.
- El repositorio tiene solo 26 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria muy limitada; conviene verificar el comportamiento en produccion antes de adoptarlo.
- El contexto maximo no esta declarado; las pruebas se hicieron con `-c 4096`, por lo que no se garantiza soporte de ventanas mayores en esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zgiles/Qwen3.8-Flash-Next-cpuopt-iq4nl-GGUF
- Modelo base (GGUF Q8_0 de Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Perfil de Unsloth en Hugging Face: https://huggingface.co/unsloth
- Licencia Qwen Community 1.0: incluida en el repositorio como fichero `LICENSE`
