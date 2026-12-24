# Xylolabs/Qwen3-Reranker-0.6B-DEEPX

## Resumen

Qwen3-Reranker-0.6B-DEEPX es una cuantizacion a 8 bits del modelo de reranking Qwen/Qwen3-Reranker-0.6B, empaquetada como grafos DXNN v9 para la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd., y se distribuye mediante la libreria dxrt junto con el runtime dx-open-runtime.

El modelo resuelve la segunda etapa de los pipelines de recuperacion de informacion: dada una consulta y un conjunto de documentos candidatos, asigna una probabilidad de relevancia a cada par consulta-documento. Al ejecutar el modelo sobre una NPU de bajo consumo en lugar de una GPU, permite desplegar reranking en entornos de borde, estaciones de trabajo o servidores de bajo perfil termico.

Su relevancia actual radica en que el modelo base Qwen3-Reranker-0.6B ofrece 32k tokens de contexto y soporte para mas de 100 idiomas, y esta variante lo lleva a un formato ejecutable en hardware dedicado con 0.56 GiB de huella en DRAM de NPU, carga inferior a medio segundo y sin intercambio de bancos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3, cuantizado a 8 bits y compilado a grafos DXNN v9 |
| Parametros totales | 0.6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (contexto de entrenamiento del modelo base); los benchmarks de esta variante usan `--ctx 512` |
| Tipos de cuantizacion | 8 bits (grafos DXNN v9); KV cache en FP32 o INT8 |
| Idiomas soportados | Mas de 100 idiomas segun el modelo base; la model card de esta variante no detalla lista propia |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 (48 grafos: `l00_qkv`, 28 bloques transformer fusionados y 19 fragmentos de LM-head) mas `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base, Qwen3-Reranker-0.6B, es un transformer denso de 0.6B parametros derivado de la familia Qwen3, especializado en reranking de texto. Produce una puntuacion de relevancia por par consulta-documento mediante la comparacion de probabilidades entre dos tokens de respuesta (`yes`/`no`, IDs 9693 y 2152) aplicando softmax sobre los logits de la ultima posicion. Admite instrucciones definidas por el usuario para adaptar el comportamiento a tareas, idiomas o escenarios concretos.

La variante DEEPX no cambia la arquitectura: cuantiza los pesos a 8 bits y los compila en 48 grafos DXNN v9 que permanecen residentes en 0.56 GiB de DRAM de la NPU. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni de si el modelo base uso RLHF o DPO. La model card cita el paper arXiv:2506.05176 y reproduce parcialmente la documentacion de Qwen, pero no describe el proceso de cuantizacion mas alla de indicar la precision 8 bits.

## Capacidades

- Reranking de pares consulta-documento mediante puntuacion de probabilidad yes/no.
- Instrucciones definidas por el usuario para ajustar el ranking a tareas o dominios.
- Recuperacion multilingue y entre idiomas segun las capacidades del modelo base (100+ idiomas), incluyendo recuperacion de codigo.
- Comprension de textos largos: el modelo base soporta contextos de hasta 32k tokens.
- Ejecucion en NPU DEEPX DX-M1 con carga completa de los grafos en 0.40-0.44 s y sin intercambio de bancos.
- Soporte de KV cache en FP32 o INT8 mediante el runtime dx-open-runtime.
- No dispone de generacion de texto abierta: el pipeline es `text-ranking`, no de chat.

## Casos de uso

- Reranking en pipelines RAG de borde: tras una busqueda vectorial con un modelo de embedding pequeno, el reranker reordena los documentos candidatos en la propia NPU DX-M1, evitando el coste y la latencia de enviar los pares a una GPU o a un servicio en la nube.
- Busqueda documental en entornos con privacidad estricta: al ejecutarse localmente sobre hardware de bajo consumo, los documentos no salen del dispositivo, lo que resulta adecuado para expedientes medicos, legales o financieros.
- Motor de busqueda interna en estaciones de trabajo: hasta 512 tokens de contexto y una latencia de 1.62 s por par (15.3 ms/token) permiten reordenar decenas de candidatos por consulta en un PC con una NPU M.2, sin ocupar la GPU del sistema.
- Recuperacion de codigo en asistentes de desarrollo: el modelo base cubre recuperacion de codigo y mas de 100 idiomas, por lo que puede priorizar fragmentos de codigo o documentacion tecnica antes de pasarlos a un LLM generador.
- Clasificacion y filtrado de candidatos en procesos de seleccion o moderacion: el reranker puntua pares consulta-documento con una probabilidad calibrada (MAE 0.0042 frente a PyTorch FP32 en 16 pares), lo que permite fijar umbrales de relevancia reproducibles.
- Sistemas de recomendacion de contenido textual: combinado con un indice de embeddings, el modelo reordena articulos, noticias o fichas de producto segun la consulta del usuario con instrucciones especificas por dominio.
- Despliegue en hardware embebido con restricciones termicas: la ejecucion completa cabe en 0.56 GiB de DRAM de la NPU y opera por debajo de 70 C, lo que facilita su integracion en dispositivos sin refrigeracion activa.

## Benchmarks y rendimiento

Los datos publicados comparan la variante DEEPX ejecutada en silicio real con PyTorch FP32, no frente a otros modelos. Se midieron 16 pares consulta-documento en ingles y coreano sobre una placa DX-M1 M.2 (PCIe 3.0 x4), CPU Ryzen 5 9600X, firmware 2.8.1 y `dx-open-runtime` v0.5.0.

| Metrica | Valor |
|---|---:|
| Correlacion de Pearson en 16 pares (silicio real) | 0.999851 |
| ROC-AUC en 16 pares | 1.0000 |
| Coincidencia por pares / binaria | 8/8 y 16/16 (MAE 0.0042) |
| KL media de vocabulario / coseno en 16 pares | 0.0254 / 0.9899 |
| Latencia media de reranking (106.1 tokens/pares de media) | 1.62 s por par (15.3 ms por token) |
| Huella en NPU | 0.56 GiB (48 grafos, carga de 0.40-0.44 s) |
| Decodificacion 128-in/128-out con KV en FP32 | 46.69 tokens/s |
| Decodificacion 128-in/128-out con `--async-reap` y KV en INT8 | 45.70 y 49.73 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, MTEB o similares) para esta variante en la informacion disponible. La model card reproduce el texto de Qwen sobre MTEB, pero el detalle disponible no incluye tabla de resultados.

## Requisitos de hardware

- VRAM o memoria NPU: 0.56 GiB de DRAM de NPU para los 48 grafos; el repositorio ocupa 0.9 GB en disco.
- GPU o acelerador recomendado: NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4. No es un modelo pensado para GPU convencional.
- GPU de consumo: no aplica; el modelo se distribuye en grafos DXNN, no en safetensors ni GGUF, por lo que no puede cargarse en una RTX 4090 u otra GPU sin reconvertir.
- Runtime y despliegue: `dx-open-runtime` v0.5.0 (binario `dx_open_llm`, compilado con Cargo en Linux), driver `dxm1-open` y libreria `dxrt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 1.62 s por par de 106.1 tokens de media (15.3 ms por token) para reranking; 46.69 tokens/s en decodificacion 128-in/128-out con KV en FP32 y hasta 49.73 tokens/s con KV en INT8 y `--async-reap`.
- Temperatura de operacion: los benchmarks se ejecutaron a 70 C o menos.
- Contexto de ejecucion: los benchmarks emplean `--ctx 512` con las opciones `--fast --spin-us 2000`, aunque el modelo base soporta ventanas de 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado |
|---|---:|---:|---|---|---|
| Qwen3-Reranker-0.6B-DEEPX | 0.6B (8 bits, grafos DXNN) | 32k en base; 512 en benchmarks | NPU DEEPX DX-M1 | Apache 2.0 | Disponible en Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 0.6B | 32k | GPU o CPU con PyTorch | Apache 2.0 | Disponible en Hugging Face |
| Qwen3-Reranker-4B | 4B | 32k | GPU | Apache 2.0 | Disponible en Hugging Face |
| Qwen3-Reranker-8B | 8B | 32k | GPU | Apache 2.0 | Disponible en Hugging Face |

La variante DEEPX mantiene las mismas capacidades que el modelo base de 0.6B y sacrifica precision numerica (8 bits) a cambio de ejecucion en NPU con huella de 0.56 GiB. Frente a las variantes de 4B y 8B de la misma familia, la de 0.6B reduce el coste de inferencia pero no dispone de resultados de benchmarks estandar en esta model card para comparar calidad de ranking. No se dispone de datos de modelos comparables fuera de la familia Qwen3 Reranker en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una desviacion frente a FP32: KL media de vocabulario de 0.0254 y coseno de 0.9899 en 16 pares, aunque la correlacion de Pearson es de 0.999851.
- Las pruebas publicadas cubren solo 16 pares en ingles y coreano; el comportamiento en otras lenguas no esta medido por el autor.
- Los benchmarks de latencia usan `--ctx 512`; el rendimiento con contextos cercanos a 32k no esta documentado.
- El modelo solo funciona con hardware DEEPX DX-M1 y el runtime `dx-open-runtime`; no hay conversiones a GGUF, safetensors ni integraciones con vLLM, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no cuenta con respaldo de DEEPX Co., Ltd.; no hay garantias de soporte.
- El modelo es un reranker: no genera texto y requiere formatear los pares con la plantilla de chat del tokenizador incluido (`pack/tokenizer.json`) y aplicar la logica yes/no sobre los logits.
- Como cualquier modelo de ranking entrenado con datos web, puede heredar sesgos del modelo base Qwen3; la model card no documenta analisis de sesgos.
- La pareja `pack/tokenizer.json` y los grafos deben usarse con la version exacta del runtime documentada (`v0.5.0`); cambios de version no estan validados.
- El repositorio se publico en diciembre de 2026 y no registra descargas ni valoraciones en el momento de la consulta, por lo que no existe evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Paper citado: https://arxiv.org/abs/2506.05176
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio auxiliar tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-DEEPX/blob/main/BENCHMARKS.md
