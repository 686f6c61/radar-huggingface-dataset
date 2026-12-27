# Xylolabs/Qwen3-Reranker-0.6B-DEEPX

## Resumen

Xylolabs/Qwen3-Reranker-0.6B-DEEPX es una version cuantizada a 8 bits del modelo de reranking Qwen/Qwen3-Reranker-0.6B, empaquetada como grafos DXNN v9 completos para la NPU de borde DEEPX DX-M1. Lo distribuye Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd., y su proposito es ejecutar un cross-encoder de ranking de texto enteramente sobre silicio NPU de bajo consumo en lugar de sobre GPU o CPU.

El modelo base es un transformer denso de 0,6B parametros de la familia Qwen3, especializado en reranking de pares consulta-documento con una ventana de contexto de 32k y soporte de mas de 100 idiomas. Esta variante concreta no es un modelo nuevo: conserva los pesos del original y los traduce a 48 grafos DXNN (`l00_qkv`, 28 bloques transformer fusionados y 19 shards de LM-head) que permanecen residentes en 0,56 GiB de DRAM de la NPU, con carga inferior al segundo y sin intercambio de bancos de memoria.

Es relevante ahora porque demuestra que un reranker moderno de 0,6B puede desplegarse en un modulo M.2 de bajo consumo con latencias de 1,62 s por par (15,3 ms por token) y sin perdida apreciable de fidelidad frente a PyTorch FP32: correlacion de Pearson de 0,999851 y ROC-AUC de 1,0000 en 16 pares EN/KO. Para equipos que construyen pipelines RAG o motores de busqueda en el borde, abre una via de inferencia local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-Reranker-0.6B, cuantizado a 8 bits y compilado a grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | No aplica: modelo denso, no es MoE |
| Longitud de contexto | 32k tokens (segun el modelo base) |
| Tipos de cuantizacion | 8 bits (grafos DXNN v9 completos); KV cache disponible en FP32 e INT8 en runtime |
| Idiomas soportados | Mas de 100 idiomas (modelo base); no se detalla lista especifica |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-Reranker-0.6B) |
| Formato de pesos | Grafos DXNN v9 empaquetados en `pack` y `graphs` para dx-open-runtime (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-0.6B es un transformer denso de la serie Qwen3 Embedding, disenado especificamente para tareas de ranking de texto: recibe un par consulta-documento y produce una probabilidad de relevancia mediante la comparacion de las probabilidades de los tokens `yes`/`no` (IDs 9693 y 2152). Soporta instrucciones definidas por el usuario para ajustar el comportamiento en dominios, idiomas o escenarios concretos.

Esta variante de Xylolabs no reentrena el modelo: aplica una cuantizacion a 8 bits y compila los pesos del checkpoint `e61197ed4502` de Qwen3-Reranker-0.6B a 48 grafos DXNN v9 ejecutables por dx-open-runtime sobre la NPU DX-M1. La innovacion tecnica principal es el empaquetado completo en memoria de NPU (0,56 GiB) con carga de 0,40-0,44 s, ademas del soporte de decodificacion con KV cache en FP32 o INT8 y el flag `--async-reap` del runtime. No se ha publicado informacion sobre el proceso de entrenamiento, datos, RLHF/DPO ni composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Reranking de texto: puntua pares consulta-documento y devuelve probabilidades de relevancia (2-way `yes`/`no`).
- Recuperacion de informacion: reordenacion de resultados de un retriever para pipelines RAG.
- Busqueda multilingue y cross-lingual: mas de 100 idiomas segun el modelo base, con demostracion en pares EN/KO.
- Recuperacion de codigo: el modelo base cubre recuperacion de codigo y bitext mining.
- Clasificacion de texto y clustering (capacidades heredadas del base).
- Longitud de contexto de 32k tokens, apta para documentos largos.
- Instrucciones definidas por el usuario para adaptar el ranking a tareas concretas.
- Ejecucion autonomica en NPU DX-M1 sin GPU.
- Soporta KV cache FP32 e INT8 en el runtime dx-open-runtime.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Reordenacion de resultados en un motor de busqueda local: el modelo evalua el par consulta-documento y devuelve la probabilidad de relevancia; con 32k de contexto puede puntuar pasajes largos y funciona en un modulo M.2 sin servidor GPU.
- Pipeline RAG en dispositivos de borde: tras la recuperacion vectorial, el reranker refina el top-k antes de pasar los documentos al LLM generador, reduciendo ruido contextual en entornos con recursos limitados.
- Asistente de documentacion tecnica on-premise: desplegado sobre una NPU DX-M1 dentro de una maquina industrial o embebida, reordena fragmentos de manuales multilingues sin enviar datos a la nube.
- Clasificacion de tickets de soporte: se pueden definir instrucciones de usuario que conviertan el reranker en un clasificador de relevancia por categoria o idioma, con inferencia completamente local.
- Busqueda de codigo en repositorios internos: el modelo base soporta recuperacion de codigo; la variante cuantizada permite reordenar resultados de un indice de codigo en una estacion de desarrollo con NPU.
- Filtrado de contenido en el borde: dado un par consulta-texto, se descartan documentos no relevantes en tiempo de ejecucion antes de procesarlos, con carga de grafo sub-segundo y latencia de ~1,62 s por par.
- Evaluacion offline de conjuntos de pares: el runtime expone logits FP32 y permite comparar probabilidades frente a PyTorch FP32, util para validar la fidelidad de la cuantizacion en un pipeline de pruebas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.8.1 salvo indicacion), Ryzen 5 9600X, dxm1-open 3.2.2 y dx-open-runtime v0.5.0, con `--fast --spin-us 2000`, `--ctx 512` y temperatura <= 70 C. La comparacion de reranking se realiza sobre 16 pares EN/KO frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Correlacion de Pearson / ROC-AUC (16 pares, silicio real) | 0,999851 / 1,0000 |
| Coincidencia pairwise / binaria | 8/8 / 16/16 (MAE 0,0042) |
| KL medio sobre vocabulario / coseno (16 pares) | 0,0254 / 0,9899 |
| Latencia media de reranking (106,1 tok/pair de media) | 1,62 s/pair (15,3 ms/tok) |
| Huella en NPU | 0,56 GiB (48 grafos, carga de 0,40-0,44 s) |
| Decode 128-in/128-out, KV FP32 (media de 4 ejecuciones, firmware 2.8.1) | 46,69 tok/s |
| Decode 128-in/128-out, `--async-reap` / KV INT8 (firmware 2.7.6, 63 C) | 45,70 / 49,73 tok/s |

No se proporcionan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) para esta variante en la informacion disponible; la tarjeta menciona que el modelo base de 8B ocupa el puesto 1 en MTEB multilingue con 70,58 (a 5 de junio de 2025), pero ese dato corresponde al modelo base de embedding, no a esta variante.

## Requisitos de hardware

- VRAM/NPU DRAM: 0,56 GiB de memoria de la NPU DX-M1 para los 48 grafos, con carga de 0,40-0,44 s y sin intercambio de bancos.
- Acelerador recomendado: DEEPX DX-M1 en modulo M.2 (PCIe 3.0 x4). No se documenta ejecucion en GPU A100, H100 o RTX 4090 para este artefacto, que depende de dx-open-runtime.
- Cabe en GPU consumer: no aplica a este formato; los grafos DXNN solo se ejecutan en la NPU DX-M1.
- Plataforma de host: Ubuntu 26.04 x86-64 con AVX2/FMA, driver dxm1-open y `curl` (segun la guia de inicio).
- Despliegue: dx-open-runtime v0.7.2 (`dx_open_llm --pack ... --graphs ...`), disponible en instalacion precompilada via script; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,62 s por par de reranking (15,3 ms/token, media 106,1 tok/pair) y 46,69 tok/s en decode 128-in/128-out con KV FP32; hasta 49,73 tok/s con KV INT8 y `--async-reap`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-Reranker-0.6B-DEEPX | 0,6B (8 bits) | 32k | NPU DX-M1 (dx-open-runtime) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en fecha de consulta |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | 32k | GPU/CPU (PyTorch, safetensors) | Apache 2.0 | Modelo base oficial, referenciado en la card |
| Qwen3-Reranker-4B / 8B | 4B / 8B | no disponible en la informacion | GPU/CPU | Apache 2.0 | Familia Qwen3 Embedding; el 8B es No.1 en MTEB multilingue (70,58, junio 2025) |

No se dispone de datos de rendimiento de esta variante frente a alternativas cuantizadas en GPU (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto especifico de hardware: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU ni CPU sin volver al modelo base.
- Ventana de contexto del modelo base de 32k, pero los benchmarks se realizaron con `--ctx 512`; no hay mediciones publicadas a contexto completo.
- Riesgo de alucinacion: como reranker, produce una probabilidad de relevancia condicionada al par; no valida factualmente el contenido del documento.
- Idiomas: la card del base declara mas de 100 idiomas, pero la variante solo se ha evaluado en 16 pares EN/KO; el rendimiento en espanol u otros idiomas no esta medido.
- Sesgos del modelo base Qwen3 no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se anaden condiciones en NOTICE; conviene revisar atribucion al proyecto base Qwen y a DEEPX.
- Proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.; no hay garantia de soporte del fabricante.
- Estado de adopcion nulo en el momento de la consulta (0 descargas, 0 likes) y runtime en desarrollo (la fila de benchmarks usa desarrollo de v0.1.2, la guia cita v0.7.2): versionado a verificar antes de produccion.
- Sin datos de entrenamiento, dataset ni proceso de RLHF del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags: arxiv:2506.05176 (https://arxiv.org/abs/2506.05176)
- Tabla completa de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
