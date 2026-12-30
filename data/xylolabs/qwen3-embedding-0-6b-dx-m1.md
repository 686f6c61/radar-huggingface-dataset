# Xylolabs/Qwen3-Embedding-0.6B-DX-M1

## Resumen

Xylolabs/Qwen3-Embedding-0.6B-DX-M1 es un paquete de pesos INT8 en formato DXNN v9 derivado de Qwen/Qwen3-Embedding-0.6B (revision 97b0c614be4d), publicado por Xylolabs para ejecutar el modelo de embeddings de Qwen sobre aceleradores NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El paquete incluye 112 grafos de proyeccion con lote S = 16 distribuidos en las 28 capas del modelo, todos ejecutados en la NPU, mientras que el calculo de embeddings, la atencion y el pooling del ultimo token permanecen en el host.

El objetivo es habilitar inferencia de embeddings de texto en hardware de borde con consumo reducido: el pack ocupa 0.415 GiB de memoria residente en la tarjeta DX-M1 y alcanza 427,44 ms de latencia extremo a extremo para secuencias de 128 tokens (100,84 ms en firmware NPU), con una similitud coseno media de 0,996603 frente a la referencia FP32. La relevancia actual radica en que permite desplegar un modelo de embeddings de 0.6B parametros en un modulo M.2 PCIe Gen3 x4 sin GPU, con paridad numerica cercana a FP32 y recuperacion top-1 del 100 % en su conjunto de prueba EN/KO/codigo.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye como proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd. El repositorio ocupa 0,8 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de Qwen3 (modelo base Qwen/Qwen3-Embedding-0.6B), cuantizado a INT8 y compilado a grafos DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 0,6B (segun el identificador del modelo base; no se detalla el desglose en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 (DXNN v9); el modelo base se distribuye en FP32/BF16 |
| Idiomas soportados | no disponibles oficialmente; el conjunto de evaluacion del autor cubre ingles, coreano y codigo |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-Embedding-0.6B) |
| Formato de pesos | DXNN v9 (pack de grafos para dx-open-runtime); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion INT8 post-entrenamiento del modelo de embeddings Qwen3-Embedding-0.6B, compilada a grafos DXNN v9 para la NPU DEEPX DX-M1. La segmentacion del grafo es hibrida: las 28 capas del transformer contienen 112 grafos de proyeccion con lote S = 16 que se ejecutan integramente en la NPU, mientras que las operaciones de atencion, la generacion de embeddings y el pooling del ultimo token se ejecutan en la CPU del host a traves de dx-open-runtime.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones de entrenamiento del modelo base en la informacion disponible. La unica informacion tecnica del proceso de cuantizacion es el resultado de paridad: coseno medio de 0,996603 y minimo de 0,995427 frente a la referencia FP32 sobre 16 elementos de prueba en ingles, coreano y codigo. El pack requiere un runtime C++ (dxm1_new_rt) compilado contra dx-open-runtime 3.2.2 y el driver abierto dxm1-open 3.0.0, con firmware 2.7.6 en la tarjeta DX-M1.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion (top-1 retrieval del 100 % en el conjunto de prueba EN/KO/codigo del autor).
- Procesamiento por lotes: los 112 grafos estan compilados con lote fijo S = 16, lo que permite procesar hasta 16 secuencias simultaneas por pasada en la NPU.
- Soporte multilingue parcial verificado en ingles y coreano; el resto de idiomas no esta documentado.
- Manejo de codigo como dominio de embedding (incluido en la evaluacion del autor).
- Ejecucion en hardware de borde sin GPU: inferencia sobre tarjeta DEEPX DX-M1 M.2 con PCIe Gen3 x4.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento, ya que el modelo base es un modelo de embeddings y no un modelo generativo de proposito general.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo genera embeddings en la NPU DX-M1 con 427,44 ms para 128 tokens, adecuado para indices vectoriales locales en equipos sin GPU dedicada.
- Recuperacion aumentada (RAG) en entornos industriales o embebidos: al ejecutarse sobre un modulo M.2 de bajo consumo, permite indexar y consultar documentacion local sin depender de la nube.
- Clasificacion y deduplicacion de documentos: los embeddings de 0.6B permiten agrupar textos similares en pipelines de ingesta, con paridad numerica cercana a FP32 (coseno 0,996603) que evita derivas respecto a la version de referencia.
- Busqueda de codigo en repositorios locales: el conjunto de evaluacion del autor incluye codigo con top-1 retrieval correcto, por lo que es util para asistentes de busqueda en IDE o revision de codigo duplicado.
- Sistemas multilingues EN/KO en kioscos o terminales: el rendimiento verificado en ingles y coreano lo hace apto para atencion al cliente en dispositivos con NPU DEEPX.
- Filtrado de contenido y moderacion en tiempo real: la latencia de 100,84 ms en firmware NPU para 128 tokens permite clasificar flujos de texto en edge con throughput de 299,5 tokens por segundo.
- Prototipado de pipelines de embeddings en hardware DEEPX: el pack sirve como referencia de cuantizacion INT8 y segmentacion hibrida NPU/CPU para equipos que desarrollen sobre dx-open-runtime.

## Benchmarks y rendimiento

Mediciones del autor sobre una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1_new_rt y el driver dxm1-open 3.0.0, sobre 16 elementos EN/KO/codigo y 10 ejecuciones cronometradas de 128 tokens:

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 0,415 GiB (112 grafos S = 16) |
| Latencia para 128 tokens | 427,44 ms wall (100,84 ms NPU FW) |
| Throughput (128 tokens) | 299,5 tokens por segundo (2,34 embeddings/s) |
| Coseno medio frente a FP32 (16 items) | 0,996603 |
| Coseno minimo frente a FP32 | 0,995427 |
| Top-1 retrieval EN/KO/codigo | 8/8 (100,0 %, error maximo de similitud 0,0195) |

No se han publicado resultados de benchmarks estandar (MTEB, MMLU, HumanEval, GSM8K) en la informacion disponible. El desglose por item y latencias figura en BENCHMARKS.md del repositorio del autor, y existe un repositorio cruzado de datos entre NPUs (npu-benchmarks).

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 M.2 con interfaz PCIe Gen3 x4; memoria residente de 0,415 GiB para los 112 grafos S = 16.
- Firmware y driver: firmware 2.7.6 en la tarjeta y driver abierto dxm1-open 3.0.0.
- Host: CPU con soporte de OpenMP y compilador C++20 (el autor valida con Ryzen 5 9600X); la atencion, el pooling y la generacion de embeddings se ejecutan en CPU.
- GPU: no se requiere ni se soporta GPU; el pack DXNN v9 no se ejecuta en CUDA.
- Despliegue: dx-open-runtime (rama/etiqueta cpp-runtime-3.2.2) compilando src/dxm1_new_rt.cpp; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 427,44 ms wall para 128 tokens (100,84 ms en firmware NPU), 299,5 tokens/s y 2,34 embeddings/s en la configuracion medida.
- Cuantizacion: solo INT8 DXNN v9; no se distribuyen variantes GGUF, AWQ, GPTQ ni safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Embedding-0.6B-DX-M1 | 0,6B (INT8) | no disponible | Coseno 0,996603 vs FP32; 427,44 ms/128 tokens en DX-M1 | Apache 2.0 | Hugging Face (repo 0,8 GB) |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | Referencia FP32 del pack; benchmarks MTEB no incluidos en la informacion | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-Embedding-0.6B-DEEPX (ID alternativo en la model card) | 0,6B (INT8) | no disponible | Mismas cifras publicadas que DX-M1 | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card cita tambien datos cruzados entre NPUs en el repositorio npu-benchmarks, pero no se incluyen cifras de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo es ejecutable en NPU DEEPX DX-M1 con dx-open-runtime y driver dxm1-open; no funciona en GPU ni en CPU convencional sin recompilar o reconvertir el modelo.
- Los grafos estan compilados con lote fijo S = 16, lo que impone una restriccion de batching y puede penalizar el uso con una sola consulta.
- El codigo de ejemplo descarga herramientas de terceros (uv) mediante curl y compila codigo nativo; conviene revisar el flujo en entornos de produccion.
- La model card no documenta datos de sesgo, cobertura linguistica fuera de ingles y coreano, ni riesgos de alucinacion; al ser un modelo de embeddings, no genera texto, pero la calidad de recuperacion depende del dominio.
- El pack no incluye el desglose de entrenamiento ni resultados en benchmarks estandar (MTEB), por lo que la evaluacion fuera del conjunto del autor queda pendiente.
- La cuantizacion INT8 introduce una perdida acotada (coseno minimo 0,995427), que puede ser relevante en tareas sensibles a la precision numerica.
- El proyecto es comunitario y no esta afiliado ni respaldado por DEEPX Co., Ltd.; el soporte y la continuidad dependen de Xylolabs.
- Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-embedding-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Assets y repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Desglose de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y NOTICE en el repositorio del modelo
