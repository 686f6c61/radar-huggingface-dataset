# Xylolabs/Qwen3-Embedding-0.6B-DX-M1

## Resumen

Qwen3-Embedding-0.6B-DX-M1 es un paquete de inferencia cuantizado en INT8 (formato DXNN v9) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicado por Xylolabs y orientado específicamente a aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo entrenado desde cero, sino una conversión optimizada del checkpoint base de Qwen (commit 97b0c614be4d) para ejecutar los grafos de proyección en hardware de borde.

El paquete incluye los 112 grafos de proyección por lotes con `S = 16` distribuidos en 28 capas, todos ejecutados en la NPU; las operaciones de embeddings, atención y pooling del último token permanecen en el host. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia radica en demostrar que un modelo de embeddings de 0,6B parámetros puede ejecutarse en una tarjeta NPU de bajo consumo con una fidelidad numérica muy alta respecto a FP32 (coseno medio de 0,996603) y una latencia de 427,44 ms por lote de 128 tokens, lo que abre la puerta a búsqueda semántica y RAG en dispositivos de borde sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-Embedding-0.6B base), grafos de proyección cuantizados en INT8 DXNN v9; embeddings, atención y pooling en host |
| Parametros totales | 0,6B (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible (los benchmarks cubren EN/KO/code) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 + grafos compilados (librería dxrt); no safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-Embedding-0.6B (commit 97b0c614be4d) |
| Tamano del repositorio | 0,8 GB |
| Hardware objetivo | DEEPX DX-M1 NPU (tarjeta M.2, PCIe Gen3 x4) |
| Memoria residente en NPU | 0,415 GiB (112 grafos S=16) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-0.6B, un transformer de 0,6B parámetros especializado en generación de embeddings de texto. El paquete de Xylolabs no reentrena el modelo: aplica una cuantización INT8 a los grafos de proyección (112 grafos con tamaño de lote `S = 16` repartidos en 28 capas) y los compila en formato DXNN v9 para ejecutarse en la NPU DX-M1. Las operaciones de embedding de tokens, atención y pooling del último token se mantienen en el host (CPU), de modo que la NPU solo acelera las proyecciones lineales densas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de este paquete no los documenta. La innovación técnica destacable es la propia conversión: un pipeline de cuantización INT8 con paridad numérica verificada frente a FP32 (coseno medio de 0,996603 y mínimo de 0,995427 sobre 16 ítems EN/KO/code) y ejecución completa de las proyecciones en una NPU de borde con 0,415 GiB de memoria residente.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Retrieval multilingüe: los benchmarks reportan 8/8 aciertos top-1 en inglés, coreano y código, con un error máximo de similitud de 0,0195.
- Procesamiento por lotes con `S = 16` en los grafos de proyección, lo que permite cierta paralelización en la NPU.
- Ejecución en hardware de borde (DEEPX DX-M1) mediante el runtime dx-open-runtime.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo puede indexar y consultar documentos localmente en una NPU DX-M1 con 0,415 GiB de memoria residente, sin necesidad de GPU ni conexión a la nube, gracias a su latencia de 427 ms por lote de 128 tokens.
- RAG (retrieval-augmented generation) en entornos embebidos: se usaría como recuperador de pasajes en un pipeline RAG que corra íntegramente en hardware de bajo consumo, aprovechando la paridad numérica con FP32 (coseno 0,9966) para no degradar la calidad de recuperación.
- Clasificación y clustering de textos por similitud: los embeddings generados permiten agrupar documentos o tickets por temática en aplicaciones de atención al cliente o análisis de feedback, ejecutándose en el propio dispositivo.
- Búsqueda de código en repositorios locales: los benchmarks validan el rendimiento en código (8/8 top-1), por lo que es adecuado para indexar y recuperar fragmentos de código en herramientas de desarrollo que corran en equipos sin GPU dedicada.
- Sistemas multilingües de recuperación documental: la evaluación cubre inglés y coreano con 100% de acierto top-1, lo que lo hace apto para búsqueda cross-lingüe en catálogos o bases de conocimiento.
- Deduplicación y detección de contenido duplicado: comparando embeddings con umbrales de similitud coseno se pueden identificar documentos casi idénticos en pipelines de ingesta de datos, ejecutándose en la NPU para liberar CPU.
- Filtrado previo en pipelines de moderación o recomendación: como etapa de recuperación de candidatos por similitud semántica antes de un modelo generativo más grande.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre el driver abierto `dxm1-open 3.0.0`, con 16 ítems EN/KO/code y 10 ejecuciones cronometradas de 128 tokens:

| Metrica | Valor |
|---|---|
| Memoria residente DX-M1 | 0,415 GiB (112 grafos S=16) |
| Latencia 128 tokens | 427,44 ms wall (100,84 ms en firmware NPU) |
| Throughput (128 tokens) | 299,5 tokens/s (2,34 embeddings/s) |
| Coseno medio vs FP32 (16 ítems) | 0,996603 |
| Coseno mínimo vs FP32 | 0,995427 |
| Retrieval top-1 EN/KO/code | 8/8 (100,0%, error máx. similitud 0,0195) |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato tarjeta M.2, con 0,415 GiB de memoria residente para los 112 grafos S=16.
- Host: se ha probado con un Ryzen 5 9600X; el host ejecuta embeddings, atención y pooling del último token, por lo que necesita CPU con soporte OpenMP y C++20.
- No requiere GPU: el diseño está pensado para ejecutarse sin GPU dedicada.
- Interfaz: PCIe Gen3 x4 entre host y tarjeta DX-M1.
- Despliegue: compilación de `src/dxm1_new_rt.cpp` contra dx-open-runtime (checkout 47ddb0f) y ejecución con el binario `dxm1_new_rt` sobre el pack y los grafos descargados.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato DXNN v9 y la librería dxrt son específicos del ecosistema DEEPX/Xylolabs.
- Latencia y throughput: 427,44 ms wall por lote de 128 tokens (100,84 ms en firmware NPU), 299,5 tokens/s, 2,34 embeddings/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Embedding-0.6B-DX-M1 | 0,6B | no disponible | INT8 DXNN v9 para NPU DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | Pesos originales (safetensors) para GPU/CPU | Apache 2.0 | Hugging Face, modelo base oficial |
| Otros modelos de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría (embeddings de ~0,6B en NPU de borde) no está disponible en la información proporcionada. Frente al modelo base de Qwen, la diferencia principal es el formato de ejecución: DX-M1 solo corre en hardware DEEPX, mientras que el original es portable a GPU/CPU.

## Limitaciones y advertencias

- El paquete solo es ejecutable en NPU DEEPX DX-M1 con dx-open-runtime; no funciona en GPU, CPU genérica ni otros aceleradores.
- La cuantización INT8 introduce una pequeña degradación numérica frente a FP32 (coseno mínimo de 0,995427), aceptable para retrieval pero a tener en cuenta en aplicaciones sensibles a la precisión.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización en la información disponible.
- No se documenta la longitud de contexto soportada, lo que impide planificar el tamaño máximo de documento indexable.
- Los idiomas evaluados son inglés, coreano y código; no hay datos de rendimiento en castellano.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí el riesgo de recuperaciones erróneas si la similitud coseno se degrada en dominios fuera de la distribución evaluada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de dicha empresa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La fecha de creación del repositorio (2026-12-14) es posterior a la fecha actual habitual de consulta; conviene verificar la vigencia y el estado del proyecto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-embedding-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
