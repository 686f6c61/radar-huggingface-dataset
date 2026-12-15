# zhyGuGu/Tacit-Qwen3-8B-r128

## Resumen

Tacit-Qwen3-8B-r128 es un conjunto de pesos de adaptador publicados por zhyGuGu (Xiaohongshu y Georgia Institute of Technology) para el modelo base Qwen/Qwen3-8B. No es un modelo de lenguaje completo, sino un "compilador de documentos" forward-only: un modulo TacitWriter de rango r=128 con K=4 pasadas internas que transforma un documento en un estado latente B de 37,8 MB en BF16, constante independientemente de la longitud del documento (hasta mas de 60K tokens). El modelo base permanece congelado y se carga por separado.

El objetivo es la internalizacion de documentos sin backpropagation y sin retener el documento original ni su cache KV: el estado compilado se usa despues para responder preguntas. Esto reduce drasticamente la memoria necesaria en contextos largos (pico de 19,7 GiB en H800 para documentos de hasta 60K tokens) y permite reutilizar el estado entre consultas.

Es relevante ahora porque propone una alternativa al enfoque clasico de RAG o de ventanas de contexto gigantes, con un coste de almacenamiento por documento de 37,8 MB en lugar de mantener el texto completo o su KV cache. El adaptador se distribuye bajo licencia MIT, mientras que el modelo base Qwen3-8B mantiene su licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador TacitWriter (LoRA, rango 128) sobre transformer Qwen3-8B congelado; compilacion forward-only con K=4 pasadas internas |
| Parametros totales | No disponible (el adaptador pesa 605,0 MB en BF16; el modelo base Qwen3-8B se carga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 60K+ tokens en compilacion (estado B constante); longitud de contexto del host Qwen3-8B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); Apache-2.0 para el modelo base Qwen/Qwen3-8B |
| Formato de pesos | safetensors (model.safetensors en BF16) + tacit_config.json (formato tacit_writer_v1) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-8B congelado (con el modo thinking desactivado) y actua como un compilador de documentos forward-only. En lugar de actualizar los pesos del modelo base mediante backpropagation, el TacitWriter realiza K=4 pasadas internas con pesos compartidos de rango r=128 y produce un estado por documento B de 37,8 MB en BF16. Ese estado es constante hasta 60K+ tokens, lo que evita almacenar el documento o su cache KV.

El entrenamiento se enmarca en el articulo "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization" (Gu et al., 2026), que propone meta-aprendizaje y test-time training con gradientes pobres para internalizar documentos sin retropropagacion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Compilacion de documentos forward-only: transforma un documento en un estado latente B reutilizable para consultas posteriores.
- Respuesta a preguntas sobre documentos compilados sin retener el texto original ni la cache KV.
- Funcionamiento con el modelo base Qwen3-8B en modo thinking desactivado.
- Integracion mediante la libreria `tacit` (FrozenHost, TacitCompiler, TacitWriter) y generacion greedy con el adaptador.
- Capacidades heredadas del host Qwen3-8B (generacion de texto, razonamiento, codigo, matematicas): no detalladas en la informacion proporcionada para este adaptador.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre bases documentales: compilar manuales o politicas una vez y responder consultas con el estado B de 37,8 MB, evitando reenviar el documento completo en cada peticion.
- Analisis de contratos y documentacion legal: internalizar contratos largos (hasta 60K+ tokens) y responder preguntas concretas sin almacenar el texto ni su KV cache.
- Procesamiento de informes tecnicos extensos: compilar informes de ingenieria o auditoria y consultarlos repetidamente con un coste de memoria fijo por documento.
- Sistemas de conocimiento interno: mantener un repositorio de estados compilados (37,8 MB cada uno) como alternativa ligera a un indice RAG clasico.
- Evaluacion de documentos largos en entornos con VRAM limitada: el pico de compilacion de 19,7 GiB en H800 para 60K tokens permite procesar documentos extensos en GPUs de gama alta sin ventanas de contexto gigantes.
- Investigacion en test-time training y meta-aprendizaje: reproducir el pipeline del paper con el codigo oficial para estudiar internalizacion forward-only.
- Preguntas y respuestas sobre documentacion de producto: compilar fichas tecnicas y responder consultas de soporte con latencia reducida al no cargar el documento completo.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 / Binding):

| Benchmark | F1 | Binding |
|---|---|---|
| In-Domain Val | 53,60 | 35,15 |
| In-Domain Test | 51,01 | 35,44 |
| LongBench Zero-Shot | 24,31 | 8,93 |
| Cross-Domain Zero-Shot | 40,82 | 31,61 |
| Media de 4 benchmarks | 42,43 | 27,78 |

No se han publicado en la informacion disponible comparaciones directas con modelos similares en estos benchmarks.

## Requisitos de hardware

- Pico de memoria de compilacion: 19,7 GiB en H800 para documentos de hasta 60K tokens.
- Estado por documento B: 37,8 MB en BF16, constante hasta 60K+ tokens.
- Pesos del adaptador: 605,0 MB en BF16, mas los pesos del host Qwen3-8B cargados por separado.
- GPU recomendadas: H800 segun la model card; no se especifican otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (depende del host Qwen3-8B y de la cuantizacion, no detallada).
- Opciones de despliegue: libreria oficial `tacit` sobre transformers (FrozenHost, TacitCompiler, TacitWriter); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (compiladores de documentos forward-only sobre Qwen3-8B) ni datos de comparacion con alternativas como RAG o modelos de contexto largo.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3-8B congelado y la libreria `tacit` para funcionar.
- El modelo base se ejecuta con thinking desactivado; no se documentan capacidades de razonamiento extendido.
- Los resultados zero-shot en LongBench son bajos (F1 24,31 y Binding 8,93), lo que sugiere degradacion fuera del dominio de entrenamiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador.
- La licencia MIT cubre el adaptador, pero el uso del modelo base Qwen3-8B queda sujeto a Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan opciones de cuantizacion ni despliegue en servidores de inferencia estandar (vLLM, TGI, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Qwen3-8B-r128
- Repositorio de codigo: https://github.com/zhyGuGu/Tacit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper (referencia en la model card): "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization", Gu et al., arXiv preprint, 2026 (sin enlace directo en la informacion proporcionada)
