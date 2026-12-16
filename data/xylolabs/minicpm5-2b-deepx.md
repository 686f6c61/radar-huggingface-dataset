# Xylolabs/MiniCPM5-2B-DEEPX

## Resumen

MiniCPM5-2B-DEEPX es una cuantizacion a 6 bits de openbmb/MiniCPM5-2B empaquetada como grafos DXNN para la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX, y se ejecuta mediante el runtime abierto dx-open-runtime sobre Linux. El paquete convierte el modelo base de 2.000 millones de parametros en un artefacto de inferencia para aceleradores de borde, con un repositorio de 7,5 GB que incluye grafos de decodificacion, grafos de prefill en INT8 y el tokenizador.

El objetivo es ejecutar un LLM de 2B en una NPU de bajo consumo (tarjeta M.2 DX-M1 sobre PCIe Gen3 x4) en lugar de en una GPU. El reparto de trabajo es hibrido: la NPU ejecuta todas las proyecciones y la LM head, con el bloque feed-forward de 41 de las 42 capas como un unico grafo, mientras que el host calcula embeddings, normalizaciones, RoPE, atencion sobre la cache KV y muestreo. El prompt se procesa en grafos INT8 de 16 tokens.

Es relevante porque demuestra una via practica de despliegue de LLMs en NPUs de borde con cuantizacion W6 y grafos compilados, y publica metricas de fidelidad frente a FP32 (KL y top-1) ademas de velocidad real en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); inferencia hibrida NPU/host con grafos DXNN |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones en la tabla RoPE; en las pruebas se uso --ctx 1024 y --ctx 3072 con thinking activado |
| Tipos de cuantizacion | W6 en grafos DXNN; grafos de prefill en INT8; pesos auxiliares en BF16/F32 (pack/balanced_prefill.f32, pack/down_wt.bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (library_name: dxrt) mas pack/ con tokenizer.json y ficheros de escalas/columnas |
| Tamano del repo | 7,5 GB |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |
| Runtime | dx-open-runtime (Rust, binario dx_open_llm), driver dxm1-open 3.2.2 |
| Modelo base | openbmb/MiniCPM5-2B (revision 42433e90dad95123ab87729fd7011e7110629556) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del MiniCPM5-2B de OpenBMB, no un entrenamiento nuevo. El paquete DEEPX reorganiza el grafo de inferencia: la NPU ejecuta todas las proyecciones y la LM head, agrupando el bloque feed-forward de 41 de las 42 capas en un solo grafo DXNN; la capa 7 se ejecuta con dos proyecciones INT8 y columnas en host desde pack/down_wt.bf16. El host se encarga de embeddings, normas, RoPE, atencion sobre la cache KV y muestreo.

El prompt se procesa mediante grafos INT8 en prefill_s16/ que leen sus escalas de pack/balanced_prefill.f32 y avanzan 16 tokens por paso; sin la opcion --prefill, el prompt se procesa token a token con los grafos de decodificacion. Los grafos ocupan 3,44 GiB en la tarjeta (143 grafos de decodificacion y 168 de prompt). La tabla RoPE cubre 8.192 posiciones. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy en las pruebas publicadas.
- Razonamiento con modo thinking: las pruebas de "thinking on" se ejecutaron con contexto de 3.072 tokens y obtuvieron 6/7 aciertos, igual que BF16.
- Procesamiento de prompts por lotes de 16 tokens mediante grafos INT8 de prefill.
- Ejecucion en NPU de borde con reparto hibrido NPU/host y runtime abierto en Rust.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el paquete es solo de texto.

## Casos de uso

- Inferencia de LLM en dispositivos de borde sin GPU: el paquete permite ejecutar un modelo de 2B en una NPU DX-M1 de bajo consumo, con 18 tokens/s de decodificacion, adecuado para asistentes locales en equipos industriales o embebidos.
- Asistentes de texto en tiempo real con latencia acotada: con 867 ms de tiempo hasta el primer token y 55,44 ms por token, es viable para chat interactivo local en un host modesto (Ryzen 5 9600X en las pruebas).
- Procesamiento por lotes de documentos cortos: el prefill en bloques de 16 tokens y un contexto de hasta 8.192 posiciones permiten resumir o clasificar textos de varias paginas en local.
- Razonamiento con modo thinking en tareas acotadas: con contexto de 3.072 tokens y 6/7 aciertos en las pruebas, sirve para resolver problemas de logica o matematicas simples en entornos sin conexion.
- Sustitucion de llama.cpp Q4_K_M en despliegues con NPU: el autor publica comparativas frente a llama.cpp Q4_K_M y frente a la build INT8, lo que permite evaluar el cambio de backend en pipelines existentes.
- Prototipado de aplicaciones de IA en hardware DEEPX: el runtime abierto dx-open-runtime y el binario dx_open_llm facilitan integrar el modelo en demos y validaciones de producto antes de pasar a produccion.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y top-1 frente a FP32 (0,0146/93,6% en WikiText-2 y 0,0098/96,8% en chat) permiten usar el paquete como referencia para validar esquemas W6 en NPU.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver dxm1-open 3.2.2: prompt de 128 tokens de WikiText-2 por los grafos de prompt, seguido de 128 tokens greedy, media de 5 ejecuciones iniciadas a 70 °C o menos. KL evaluada en los tokens posteriores al prompt.

| Metrica | Valor |
|---|---:|
| Decodificacion | 18,0 tokens/s (55,44 ms por token) |
| Tiempo hasta el primer token | 867 ms |
| Grafos en la tarjeta | 3,44 GiB (143 de decodificacion, 168 de prompt) |
| WikiText-2 KL / top-1 vs FP32 (tras el prompt) | 0,0146 / 93,6% |
| Chat KL / top-1 vs FP32 (tras el prompt) | 0,0098 / 96,8% |
| Answer check | 25/33 (BF16: 25/33); thinking on 6/7 (BF16: 6/7) |

El autor remite a BENCHMARKS.md para comparativas con llama.cpp Q4_K_M, la build INT8 y cifras publicadas de DEEPX, y para el desglose de tiempo en host. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 en formato M.2 con PCIe Gen3 x4; los grafos ocupan 3,44 GiB en la tarjeta.
- Host: Linux con el driver dxm1-open cargado; en las pruebas, Ryzen 5 9600X con 6 hilos (--threads 6).
- VRAM de GPU: no aplica; el modelo no esta pensado para GPU en este formato. No cabe en consumer GPU en su forma DXNN, ya que requiere la NPU DX-M1.
- Opciones de despliegue: dx-open-runtime (binario dx_open_llm, Rust) con las opciones --pack, --graphs, --prefill, --prefill-dir, --ctx, --max-new, --threads, --fast y --spin-us. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 867 ms hasta el primer token y 18,0 tokens/s de decodificacion en la configuracion de prueba.
- Compilacion: cargo build --release sobre runtime/Cargo.toml; se requiere el checkout 84364fd o posterior de dx-open-runtime por el tratamiento de la capa 7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| MiniCPM5-2B-DEEPX | 2B | 8.192 posiciones RoPE | Grafos DXNN W6 + prefill INT8 | Apache 2.0 | NPU DEEPX DX-M1 |
| openbmb/MiniCPM5-2B | 2B | no disponible | Safetensors (BF16/FP16) | Apache 2.0 | GPU o CPU |
| llama.cpp Q4_K_M del mismo base | 2B | no disponible | GGUF Q4_K_M | Apache 2.0 | CPU/GPU |
| Build INT8 del mismo base | 2B | no disponible | no disponible | Apache 2.0 | no disponible |

El autor incluye comparativas con llama.cpp Q4_K_M, la build INT8 y cifras publicadas de DEEPX en BENCHMARKS.md, pero los valores concretos no estan en la informacion proporcionada. No se dispone de datos de otros modelos de 2B comparables en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de hardware: requiere una NPU DEEPX DX-M1 y el driver dxm1-open; no es ejecutable en GPU o CPU convencionales en este formato.
- Dependencia de version del runtime: la capa 7 necesita dx-open-runtime 84364fd o posterior; versiones anteriores no ejecutan correctamente esa capa.
- Reparto hibrido: la atencion sobre la cache KV, las normas, RoPE y el muestreo se ejecutan en el host, por lo que el rendimiento depende tambien de la CPU.
- Fidelidad de cuantizacion: la KL frente a FP32 es 0,0146 en WikiText-2 y 0,0098 en chat, con top-1 de 93,6% y 96,8%; hay degradacion medible respecto a FP32.
- Contexto: la tabla RoPE cubre 8.192 posiciones, pero las pruebas se hicieron con --ctx 1024 y --ctx 3072; no hay datos de rendimiento a contexto completo.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue.
- Alucinacion y sesgos: no hay informacion publicada sobre sesgos ni tasas de alucinacion del modelo base en esta ficha.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y la atribucion a openbmb/MiniCPM5-2B.
- Marcas: DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.; el proyecto es comunitario e independiente, sin afiliacion ni respaldo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline en Hugging Face; conviene validar el despliegue antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso: NOTICE (en el repositorio de Hugging Face)
