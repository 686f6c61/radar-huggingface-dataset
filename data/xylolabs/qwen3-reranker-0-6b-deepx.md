# Xylolabs/Qwen3-Reranker-0.6B-DEEPX

## Resumen

Qwen3-Reranker-0.6B-DEEPX es una distribucion cuantizada a 8 bits de Qwen/Qwen3-Reranker-0.6B preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo entrenado desde cero, sino una compilacion del reranker original en grafos DXNN v9 de 8 bits listos para el acelerador, con los 48 grafos (capa QKV de entrada, 28 bloques transformer fusionados y 19 fragmentos de LM-head) residentes en 0.56 GiB de DRAM de la NPU.

La relevancia de esta ficha es que traslada un reranker de 0,6B y 32k de contexto a hardware de borde dedicado, sin GPU y con requisitos de sistema minimos (Ubuntu 26.04 x86-64 con AVX2/FMA), lo que permite reordenar resultados de busqueda o RAG en equipos con NPU DX-M1 y un presupuesto de memoria muy ajustado. Se publica bajo Apache 2.0 heredada del modelo base, que usa una arquitectura transformer densa con soporte de instrucciones definidas por el usuario para la tarea de ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) cuantizado a 8 bits en grafos DXNN v9; 48 grafos: l00_qkv, 28 bloques fusionados y 19 fragmentos de LM-head |
| Parametros totales | 0.6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (contexto del modelo base); el ejemplo de ejecucion usa --ctx 512 |
| Tipos de cuantizacion | 8 bits (DXNN v9); el runtime admite KV cache en FP32 o INT8 |
| Idiomas soportados | 100+ idiomas segun el modelo base (la model card derivada no detalla lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 en el directorio graphs/ y pack/ de dx-open-runtime (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B, un transformer denso de 0,6B de parametros de la familia Qwen3 Embedding, especializado en reranking de pares consulta-documento mediante una cabecera de clasificacion yes/no y prompts de instruccion definidos por el usuario. Xylolabs no reentrena: convierte el modelo base a grafos DXNN v9 de 8 bits para la NPU DX-M1, fusionando los 28 bloques transformer y dividiendo la LM-head en 19 shards para que todo el modelo permanezca residente en NPU DRAM (0.56 GiB). La model card no detalla el proceso de calibracion ni el dataset de entrenamiento del modelo base mas alla de lo publicado por Qwen.

La inferencia se gestiona con dx_open_llm y la opcion --continuation-only: se tokeniza el prompt con etiquetas especiales, se fija el ID del token "yes" (2152) frente a "no" (9693) y se calcula P(yes) como softmax sobre los dos logits en out/pair.logits.f32. El prompt del modelo base incluye etiquetas think vacias antes de la respuesta, sin razonamiento intermedio en esta tarea.

## Capacidades

- Reranking de pasajes para busqueda y RAG: puntua pares consulta-documento y devuelve P(yes) como score de relevancia.
- Instrucciones personalizadas por tarea (Instruct), idioma o dominio mediante el campo <Instruct>.
- Multilingue: 100+ idiomas y recuperacion cross-lingual segun el modelo base; los benchmarks publicados cubren pares EN/KO.
- Recuperacion de codigo: heredada de la serie Qwen3 Embedding.
- Ejecucion en NPU DEEPX DX-M1 via dx-open-runtime, con API de linea de comandos y soporte de KV cache FP32 o INT8.
- No soporta tool calling, agentes ni generacion abierta: el pipeline es text-ranking y la ejecucion usa --continuation-only sobre dos tokens de salida.

## Casos de uso

- Reordenacion en pipelines RAG: tras la recuperacion vectorial inicial, el modelo puntua los 16-50 candidatos con P(yes) y filtra los irrelevantes; encaja en despliegues sin GPU donde la NPU DX-M1 queda residente con 0.56 GiB.
- Busqueda empresarial en el borde: en servidores ligeros o equipos embebidos con NPU DX-M1, reordena resultados en distintos idiomas usando 32k de contexto para documentos largos.
- Clasificacion y filtrado de contenido: el score P(yes) permite decidir si un documento cumple una instruccion (por ejemplo, "responde a la consulta"), integrándose como etapa de preprocesado.
- Atencion al cliente con base de conocimiento: reordena fragmentos de FAQ y politica de producto antes de pasarlos al LLM generador, mejorando la precision del contexto.
- Recuperacion de codigo en herramientas internas: ordena fragmentos de codigo respecto a una consulta tecnica multilingue, útil para asistentes de programacion.
- Evaluacion offline de calidad de busqueda: se pueden calcular metricas de solapamiento contra PyTorch FP32 usando los logits exportados en out/pair.logits.f32.
- Seleccion de pasajes en sistemas de extraccion de datasheets: con hasta 32k de contexto, puntua secciones largas frente a una consulta de producto o especificacion.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs en DX-M1 M.2 (firmware y versiones de runtime indicadas en la tabla). La similitud de reranking compara P(yes) con PyTorch FP32 sobre 16 pares EN/KO.

| Metrica | Valor |
|---|---:|
| Live silicon 16-pair Pearson r / ROC-AUC | 0.999851 / 1.0000 |
| Live silicon pairwise / binary match | 8/8 / 16/16 (MAE 0.0042) |
| Live silicon 16-pair mean vocab KL / cosine | 0.0254 / 0.9899 |
| Latencia media de rerank (106.1 tok/pair de media) | 1.62 s/pair (15.3 ms/tok) |
| Huella en NPU | 0.56 GiB (48 grafos, carga de 0.40-0.44 s) |
| Decode 128-in/128-out, KV FP32 (media de 4 ejecuciones, firmware 2.8.1, v0.5.0) | 46.69 tok/s |
| Decode 128-in/128-out, --async-reap / KV INT8 (firmware 2.7.6, 63 C) | 45.70 / 49.73 tok/s |

## Requisitos de hardware

- NPU: DEEPX DX-M1 (formato M.2 en las pruebas), con 0.56 GiB de DRAM ocupados por los 48 grafos.
- Host de pruebas: Ubuntu 26.04 x86-64 con extensiones AVX2/FMA, dxm1-open y curl; dependencias de instalacion via uv (huggingface-hub y tokenizers<1).
- No requiere GPU: la inferencia se ejecuta en la NPU; no se documenta uso de VRAM ni soporte de CUDA.
- Opciones de despliegue: dx-open-runtime v0.7.4 con dx_open_llm (--pack, --graphs, --ctx, --continuation-only, --fast, --spin-us, --output). No hay soporte anunciado de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 15.3 ms/token y 1.62 s por par en media con 106.1 tokens por par; el throughput de decode del modelo base en la NPU ronda 46-50 tok/s en la configuracion 128-in/128-out.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-DEEPX | 0.6B | 32k | DXNN v9 8 bits | Apache 2.0 | Requiere NPU DX-M1 y dx-open-runtime; 0.56 GiB NPU |
| Qwen3-Reranker-0.6B | 0.6B | 32k | safetensors (PyTorch) | Apache 2.0 | Modelo base; requiere GPU o CPU para inferencia |
| Qwen3-Reranker-4B | 4B | no disponible | safetensors | Apache 2.0 | Misma familia, mayor calidad esperada; mas recursos |
| Qwen3-Reranker-8B | 8B | no disponible | safetensors | Apache 2.0 | Misma familia; la model card cita el ranking 1 en MTEB multilingual con el embedding 8B (70.58, 5 de junio de 2025) |

No hay datos comparativos de los modelos 4B y 8B en la informacion disponible.

## Limitaciones y advertencias

- Es una portabilidad de inferencia, no un modelo nuevo: la calidad depende de Qwen3-Reranker-0.6B y de la cuantizacion a 8 bits (KL media 0.0254 sobre el vocabulario en 16 pares).
- La validacion publicada cubre solo 16 pares EN/KO: no hay garantia de que el comportamiento se mantenga en otros idiomas o dominios.
- El uso fuera del NPU DX-M1 implicaria reconvertir los grafos DXNN; no se distribuyen pesos safetensors ni GGUF.
- El modelo no genera texto libre: solo produce una puntuacion binaria P(yes) sobre dos logits, por lo que no sirve para tareas generativas ni de razonamiento multi-paso.
- La model card no documenta sesgos ni tasa de alucinacion del modelo base; el riesgo se limita al reranking por score.
- Restriccion de licencia: Apache 2.0 permite uso comercial; el aviso de marcas aclara que es un proyecto comunitario independiente de DEEPX Co., Ltd.
- Requisitos estrictos de entorno: Ubuntu 26.04, AVX2/FMA y versiones fijadas de runtime (v0.7.4) y uv (0.14.0); los benchmarks mezclan builds de desarrollo y firmware 2.8.1/2.7.6 segun la prueba.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: bajo respaldo de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-reranker-0.6b-deepx/
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repositorio de referencia Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Paper citado en los tags: arxiv:2506.05176
