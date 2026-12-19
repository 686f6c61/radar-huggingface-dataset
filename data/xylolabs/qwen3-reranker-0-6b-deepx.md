# Xylolabs/Qwen3-Reranker-0.6B-DEEPX

## Resumen

Qwen3-Reranker-0.6B-DEEPX es una conversión del modelo de reranking Qwen/Qwen3-Reranker-0.6B al formato DXNN v9 de 8 bits para la NPU DEEPX DX-M1, publicada por Xylolabs. El modelo original, desarrollado por Alibaba Qwen, resuelve la tarea de reranking de texto: dada una consulta y un conjunto de documentos candidatos, asigna una puntuación de relevancia a cada par consulta-documento. La versión DEEPX mantiene los 48 grafos (QKV, 28 bloques transformer fusionados y 19 shards de LM-head) residentes en 0,56 GiB de DRAM de la NPU, con carga inferior a un segundo.

Es relevante porque demuestra que un reranker de 0,6B parámetros puede ejecutarse íntegramente en hardware de borde (edge NPU) con una fidelidad numérica muy alta frente a PyTorch FP32 (Pearson r de 0,999851 y ROC-AUC de 1,0000 en 16 pares EN/KO), lo que habilita pipelines de recuperación aumentada (RAG) y búsqueda semántica en dispositivos sin GPU. El modelo base soporta más de 100 idiomas y una longitud de contexto de 32k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 8 bits en grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (modelo base) |
| Tipos de cuantizacion | 8 bits (DXNN v9); KV cache FP32 o INT8 segun configuracion |
| Idiomas soportados | 100+ idiomas (modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 (48 grafos) + pack con tokenizer; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-0.6B es un transformer denso de 0,6B parámetros derivado de la familia Qwen3, especializado en reranking de texto mediante una cabeza de clasificación binaria yes/no (token IDs 9693/2152) aplicada sobre el par consulta-documento formateado con plantilla de chat. La versión DEEPX es una cuantización a 8 bits compilada a grafos DXNN v9 para la NPU DX-M1: 1 grafo QKV, 28 bloques transformer fusionados y 19 shards de LM-head, todos residentes en 0,56 GiB de DRAM de la NPU sin intercambio de bancos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la compilación completa a grafos DXNN con cuantización de 8 bits y soporte de KV cache INT8, manteniendo una fidelidad de 0,999851 de correlación de Pearson frente a FP32.

## Capacidades

- Reranking de texto: puntuación de relevancia por par consulta-documento mediante probabilidad softmax sobre tokens yes/no.
- Recuperación multilingüe: soporte de más de 100 idiomas, incluidos lenguajes de programación, con capacidades cross-lingual y de recuperación de código.
- Comprensión de texto largo: ventana de 32k tokens del modelo base.
- Instrucciones definidas por el usuario: el modelo base permite personalizar instrucciones para adaptar el reranking a tareas, idiomas o escenarios concretos.
- Ejecución en NPU de borde: inferencia completa en DX-M1 con 0,56 GiB de huella y carga sub-segundo.
- No soporta generación de texto libre, tool calling ni agentes: es un modelo de ranking, no un LLM generativo.

## Casos de uso

- RAG en dispositivos de borde: reordenar los documentos recuperados por un retriever vectorial antes de pasarlos a un LLM, ejecutando el reranker en la NPU DX-M1 sin GPU ni nube.
- Búsqueda semántica multilingüe: puntuar pares consulta-documento en más de 100 idiomas, útil en buscadores corporativos con contenido en varios idiomas.
- Recuperación de código: reranking de fragmentos de código recuperados por similitud vectorial, aprovechando el soporte de lenguajes de programación del modelo base.
- Clasificación y clustering de texto: usar las puntuaciones de relevancia como señal para agrupar o clasificar documentos en pipelines de análisis.
- Filtrado de resultados en motores de búsqueda internos: reducir falsos positivos del retriever inicial con un coste de 1,62 s por par en DX-M1 (15,3 ms/token).
- Minería de bitextos: alinear pares de frases entre idiomas usando el reranking cross-lingual del modelo.
- Evaluación offline de relevancia: generar puntuaciones de referencia en entornos sin GPU para validar pipelines de recuperación.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`--fast --spin-us 2000`, placa a <= 70 C). Las puntuaciones comparan la probabilidad yes/no (tokens 9693/2152) en 16 pares EN/KO frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Pearson r / ROC-AUC (16 pares, silicio real) | 0,999851 / 1,0000 |
| Coincidencia pairwise / binaria | 8/8 / 16/16 (MAE 0,0042) |
| KL medio de vocabulario / coseno | 0,0254 / 0,9899 |
| Latencia media de rerank (106,1 tok/par) | 1,62 s/par (15,3 ms/tok) |
| Huella en NPU | 0,56 GiB (48 grafos, carga 0,40-0,44 s) |
| Throughput 128-in/128-out (KV FP32 / `--async-reap` / KV INT8) | 45,81 / 45,70 / 49,73 tok/s |

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, etc.) para esta versión DEEPX en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4): hardware objetivo; 0,56 GiB de DRAM de la NPU para los 48 grafos.
- No requiere GPU: la inferencia se ejecuta íntegramente en la NPU con el runtime `dx-open-runtime` (Rust, Linux) y el driver `dxm1-open`.
- Carga de grafos: 0,40-0,44 s, sin intercambio de bancos.
- Latencia: 1,62 s por par con 106,1 tokens de media (15,3 ms/token); throughput de 45,81 tok/s en configuración 128-in/128-out con KV FP32.
- Despliegue: binario `dx_open_llm` compilado desde `dx-open-runtime` (commit `d4af7ab3` o posterior); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar grafos DXNN propietarios.
- Host de referencia: Ryzen 5 9600X; no se especifican requisitos mínimos de CPU o RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-DEEPX | 0,6B | 32k | NPU DX-M1 | Apache 2.0 | Grafos DXNN v9 (8 bits) |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | 32k | GPU/CPU | Apache 2.0 | Safetensors (FP/BF16) |
| Qwen3-Reranker-4B | 4B | 32k | GPU | Apache 2.0 | Safetensors |
| Qwen3-Reranker-8B | 8B | 32k | GPU | Apache 2.0 | Safetensors |

La versión DEEPX es la única de la familia compilada para NPU de borde; las versiones 4B y 8B ofrecen mayor capacidad pero requieren GPU y no tienen conversión DXNN disponible en la información proporcionada. No se dispone de datos comparativos de rendimiento frente a otros rerankers (p. ej. BGE-reranker) en la información disponible.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización a 8 bits introduce una desviación numérica pequeña pero medible (KL medio de vocabulario 0,0254, MAE 0,0042 en 16 pares); en dominios muy sensibles conviene validar frente a FP32.
- Los benchmarks publicados cubren solo 16 pares EN/KO; no hay evaluación exhaustiva en otros idiomas ni en dominios especializados.
- Dependencia de hardware propietario: requiere NPU DX-M1, driver `dxm1-open` y runtime `dx-open-runtime` en Linux; no hay soporte para GPU, CPU ni otros aceleradores.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Licencia Apache 2.0 heredada del modelo base; permite uso comercial con las obligaciones habituales de atribución y aviso.
- Riesgo de alucinación no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser incorrectas en pares ambiguos o fuera de distribución.
- No se especifican requisitos mínimos de host (CPU, RAM, versión de kernel) más allá del entorno de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- GitHub de Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Paper referenciado (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
