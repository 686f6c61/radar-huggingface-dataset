# Xylolabs/Llama-3.2-1B-Instruct-DX-M1

## Resumen

Llama-3.2-1B-Instruct-DX-M1 es un empaquetado cuantizado del modelo meta-llama/Llama-3.2-1B-Instruct realizado por Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime y el formato DXNN v9. El paquete se publica en dos variantes, W8 (8 bits) y W6 (6 bits), y no contiene pesos en formato estándar de PyTorch o GGUF, sino grafos y packs específicos para el acelerador DX-M1. El modelo base es un transformer de 1.230 millones de parámetros con ventana de contexto de 128.000 tokens.

Su relevancia reside en que demuestra la cuantización post-entrenamiento con el método tensix-bfp-gptq sobre un modelo de lenguaje instructivo pequeño y su despliegue en hardware NPU de bajo consumo. Permite ejecutar un chatbot local con contexto de hasta 512 tokens en una NPU M.2 con 0,89-1,18 GiB de memoria reservada, con tasas de decodificación de 28-34 tokens por segundo según la variante de cuantización.

El repositorio ocupa 7,2 GB, tiene 0 descargas y 0 "likes" en el momento de la ficha, y se publicó el 14 de diciembre de 2026 con una actualización el 23 de diciembre de 2026. La licencia de los pesos sigue siendo la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.230 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 512 tokens en el ejemplo de ejecución del pack |
| Tipos de cuantizacion | 8-bit (W8) y 6-bit (W6), cuantizacion GPTQ (tensix-bfp-gptq) |
| Idiomas soportados | no disponible explicitamente; el modelo base Llama 3.2 soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy |
| Formato de pesos | DXNN v9 (packs `pack/`, `graphs/`, `prefill_s16/` y variante `w6/`); sin safetensors ni GGUF |
| Libreria de ejecucion | dxrt (dx-open-runtime v0.5.0) |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2) |
| Repo | 7,2 GB |
| Base model commit | 9213176726f5 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct de Meta, un transformer decoder-only denso de 1.230 millones de parámetros con atención causal, tokenizador BPE y 128.000 tokens de ventana de contexto. Fue entrenado por Meta y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO) dentro del pipeline de Llama 3.2; la model card de Xylolabs no detalla la composicion del dataset de entrenamiento ni el numero exacto de tokens.

La innovacion del paquete DX-M1 es la cuantizacion post-entrenamiento usando GPTQ sobre un formato BFP (block floating point) propio de Xylolabs, denominado tensix-bfp-gptq, y la compilacion a grafos DXNN v9 para la NPU DX-M1. El pack incorpora grafos separados para prefill (`prefill_s16`) y decode, y una variante W6 adicional. Los pesos se almacenan solo en el formato del runtime dx-open-runtime, no como pesos genericos.

## Capacidades

- Generacion de texto e instrucciones en modo chat con plantilla de chat de Llama 3.2.
- Razonamiento basico y comprension lectora de contexto medio (hasta 512 tokens en el ejemplo del pack; el modelo base admite 128.000).
- Generacion de codigo y matematicas simples, heredadas de Llama-3.2-1B-Instruct.
- Capacidad multilingue limitada al modelo base (oficialmente 8 idiomas en Llama 3.2).
- Ejecucion local en NPU de borde sin GPU, orientada a despliegues de bajo consumo.
- No dispone de vision, audio ni modo thinking.
- Tool calling y razonamiento multi-paso: no disponibles explicitamente en la informacion del pack.
- Inferencia en NPU con `--fast` y `--fast-math` habilitados en el ejemplo de uso, y opcion de prefill por grafos.

## Casos de uso

- Asistente de voz local en dispositivos domesticos: el modelo corre en una NPU M.2 con <1,2 GiB de memoria reservada y 28-34 tok/s de decodificacion, lo que permite respuestas cortas interactivas sin GPU ni nube.
- Chatbot embebido en terminales industriales o de punto de venta: el paquete es autocontenido y se ejecuta con `dx_open_llm` en cualquier host que tenga un modulo DX-M1, con contexto de 512 tokens suficiente para turnos cortos de atencion al cliente.
- Clasificacion y extraccion de informacion en edge: tareas de resumen o etiquetado de textos cortos en una NPU con 0,89 GiB de memoria (W6), util en dispositivos donde no cabe un transformer clasico.
- Demostraciones y validacion de cuantizacion: investigadores pueden comparar KL y top-1 de W8, W6 e INT8 previo usando `BENCHMARKS.md` y `MANIFEST.json`, para medir el coste de cuantizacion a 6 bits sobre un modelo de 1B.
- Integracion en pipelines de runtime propio: al estar empaquetado como DXNN v9, se puede invocar desde Cargo/Rust con dx-open-runtime v0.5.0 como motor de generacion en aplicaciones Rust.
- Prototipos de autocompletado o generacion de codigo corto en entornos de desarrollo con hardware DX-M1, aprovechando el perfil de 0,48-0,52 s al primer token.

## Benchmarks y rendimiento

Resultados publicados en la model card (DX-M1 M.2, firmware 2.8.1, `dxm1-open 3.2.2`, `dx_open_llm` v0.5.0, entrada 128 tokens, salida 128 tokens greedy, mediana de 6 ejecuciones iniciadas a 60-70 °C):

| Metrica | W8 | W6 (`w6/`) | Release previo (INT8) |
| --- | ---: | ---: | ---: |
| Decode | 28,2 tok/s (35,47 ms) | 34,1 tok/s (29,37 ms) | 26,5 tok/s (37,69 ms) |
| Primer token (prompt 128 tokens) | 0,52 s | 0,48 s | 0,39 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0021 / 96,9% | 0,0081 / 94,7% | 0,0160 / 93,2% |
| Chat KL / top-1 (484 filas) | 0,0149 / 94,0% | 0,0424 / 93,4% | 0,1257 / 81,8% |
| Respuestas (FP32: 22/33) | 23/33, ninguna perdida | 21/33, una perdida | 23/33, una perdida |
| Memoria NPU con grafos de prompt | 1,18 GiB | 0,89 GiB | 1,16 GiB |

Notas del autor: frente al release previo el decode es mas rapido y el KL es menor, pero el primer token tarda un 23% (W6) y un 32% (W8) mas. W8 esta mas cerca de FP32. El runtime propio de DEEPX decodifica mas rapido que W8 (32,4 ms/token segun sus cifras). "Perdida" significa que FP32 responde correctamente y el pack no. No se han publicado resultados MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Memoria NPU: 1,18 GiB para W8 y 0,89 GiB para W6 con grafos de prompt incluidos.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2; no se ejecuta en GPU NVIDIA, AMD ni en CPU sin el runtime dx-open-runtime.
- No cabe en GPU de consumo porque el formato DXNN v9 no es compatible con llama.cpp, vLLM ni Ollama; solo corre en el hardware DX-M1.
- Despliegue: clonar dx-open-runtime v0.5.0, compilar `dx_open_llm` con Cargo (`cargo build --release --locked`) y ejecutar el binario con `--pack`, `--graphs`, `--prefill`, `--ids`, `--ctx 512`, `--max-new 128`, `--fast`, `--fast-math` y `--threads 6`.
- Tokenizacion: usar `tokenizers<1` de Python para generar `prompt.ids`; para chat, aplicar la plantilla de chat antes de codificar.
- Latencia y throughput medidos: primer token 0,48-0,52 s; decode 28,2 tok/s (W8) y 34,1 tok/s (W6) con prompt de 128 tokens y salida de 128 tokens.
- Repositorio: descarga de 7,2 GB con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-DX-M1 (este) | 1,23B (cuantizado W8/W6) | 128.000 en el base; 512 en ejemplo | DXNN v9 | NPU DEEPX DX-M1 | Llama 3.2 Community | 28,2-34,1 tok/s; KL WikiText-2 0,0021 (W8) |
| meta-llama/Llama-3.2-1B-Instruct (FP32/BF16) | 1,23B | 128.000 | safetensors | GPU o CPU | Llama 3.2 Community | Referencia FP32; 22/33 respuestas correctas |
| Release previo INT8 DX-M1 | 1,23B (INT8) | no disponible | DXNN v8 (inferido) | NPU DX-M1 | Llama 3.2 Community | 26,5 tok/s; KL WikiText-2 0,0160 |
| Llama 3.2 1B en GGUF (llama.cpp) | 1,23B (Q4-Q8) | 128.000 | GGUF | CPU/GPU | Llama 3.2 Community | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se ejecuta en hardware DEEPX DX-M1 con dxrt y dx-open-runtime; no es portable a GPU ni CPU generica.
- El primer token es entre un 23% y un 32% mas lento que el release previo INT8, lo que penaliza prompts largos en aplicaciones interactivas.
- El ejemplo del pack usa 512 tokens de contexto, muy por debajo de los 128.000 del modelo base, por lo que en la practica el contexto util esta limitado por la configuracion del runtime.
- La cuantizacion a 6 bits degrada la calidad: 0,0424 de KL en Chat y una respuesta perdida frente a FP32; W6 es mas rapido pero menos fiel.
- Al heredar de Llama 3.2, el modelo presenta sesgos conocidos de su dataset y riesgo de alucinacion en tareas factuales; a 1B de parametros el margen es limitado.
- Licencia Llama 3.2 Community: exige cumplir la Acceptable Use Policy, puede tener restricciones para empresas con >700 millones de usuarios mensuales y requiere atribuir "Built with Llama".
- Proyecto comunitario independiente; no esta afiliado ni respaldado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas de DEEPX.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria externa en el momento de la ficha.
- El procedimiento de build requiere compilar Rust desde cero con `--locked` y instalar `tokenizers<1` en Python, lo que anade friccion operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-deepx/
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y politica de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Documentos del repositorio: `BENCHMARKS.md`, `MANIFEST.json`, `LICENSE`, `USE_POLICY.md`, `NOTICE`
