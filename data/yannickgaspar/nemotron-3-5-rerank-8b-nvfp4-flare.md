# YannickGaspar/Nemotron-3.5-Rerank-8B-NVFP4-FLARE

## Resumen

Nemotron-3.5-Rerank-8B-NVFP4-FLARE es un port comunitario del checkpoint cuantizado en NVFP4 de NVIDIA (`nvidia/Nemotron-3.5-Rerank-8B-NVFP4`), empaquetado por YannickGaspar para ejecutarse en una unica GPU NVIDIA GB10 (SM121, DGX Spark) mediante el runtime HyperFlare. El modelo es un cross-encoder de reordenamiento (pipeline `text-ranking`): puntua pares consulta-pasaje y devuelve el logit crudo de relevancia de cada par, sin generar texto.

El modelo conserva unicamente el codificador de texto del checkpooint original, con backbone bidireccional Ministral 3 de 34 capas, anchura de 4.096 y atencion con 32 cabezas de consulta y 8 de clave/valor. La cuantizacion NVFP4 empaqueta 238 proyecciones con escalas del checkpoint, mantiene estados ocultos en BF16 y produce una salida FP32. La ventana maxima es de 32.768 tokens, incluyendo el formateo de la plantilla.

Su relevancia inmediata es practica: permite desplegar un reranker de 8B en hardware de consumo profesional (una DGX Spark) con 4,9 GiB de pesos y 14,76 GiB medidos al cargar, cuando el checkpoint en precision completa exigiria mucha mas memoria. No obstante, el autor lo etiqueta como "concept build, not yet fully optimized or tested", y tiene 0 descargas y 0 likes, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder bidireccional basado en Ministral 3 (34 capas, anchura 4.096, 32 cabezas de consulta y 8 de clave/valor) |
| Parametros totales | 8.000 millones (denominacion del checkpoint; 4,9 GiB en pesos NVFP4) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens incluido el formateo |
| Tipos de cuantizacion | NVFP4 (238 proyecciones empaquetadas), estados ocultos BF16, salida FP32 |
| Idiomas soportados | Multilingue: en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | OpenMDW 1.1 y Apache 2.0 (base Mistral) |
| Formato de pesos | Checkpoint NVFP4 empaquetado para el runtime Flare (revision `gb10`) |

## Arquitectura y entrenamiento

El backbone del modelo es un transformer bidireccional Ministral 3 de 34 capas con anchura de 4.096 y configuracion GQA (32 cabezas de consulta, 8 de clave/valor). Al ser un cross-encoder, la consulta y el pasaje se codifican conjuntamente, lo que permite que la atencion cruce informacion entre ambos y produzca una puntuacion de relevancia mas precisa que un modelo bi-encoder. El pooling es una media sobre los tokens validos y la salida es un unico logit de relevancia FP32 procedente de la cabeza de scoring del checkpoint.

La cuantizacion es NVFP4: 238 proyecciones empaquetadas con las escalas del checkpoint, mientras que los estados ocultos permanecen en BF16. El grafo empaquetado soporta capacidades de 512, 2.048, 8.192 y 32.768 tokens repartidos entre filas activas, con un maximo de cuatro filas concurrentes y tensor-parallel 1 (TP1). No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si NVIDIA aplico RLHF o DPO en la fase original de entrenamiento del modelo.

## Capacidades

- Puntuacion de pares consulta-pasaje mediante cross-encoder, devolviendo un logit crudo de relevancia.
- Reordenamiento de listas cortas de candidatos (reranking) en pipelines de recuperacion.
- Procesamiento multilingue en mas de 30 idiomas, incluidos espanol, ingles, arabe, chino, hindi y la mayoria de idiomas europeos.
- Interfaz via API HTTP `POST /v1/rerank` y operacion de grafo `GraphOperation::ENCODE`.
- Capacidades de generacion, vision, OCR, tool calling y agentes: no disponibles (el modelo solo expone el endpoint de codificacion y scoring).

## Casos de uso

- Reordenamiento en pipelines RAG: tras una primera recuperacion con el modelo de embedding complementario, el reranker puntua los 20-50 candidatos con su cross-encoder y reordena segun el logit de relevancia, mejorando la precision de contexto que se envia al LLM generador.
- Busqueda documental empresarial multilingue: al cubrir mas de 30 idiomas, permite puntuar consultas en un idioma frente a documentos en otro dentro del mismo indice, algo que reduce a la mitad el numero de modelos a mantener.
- Atencion al cliente con base de conocimiento: para consultas en espanol, el modelo puntua articulos y FAQs existentes; el cliclo completo cabe en una DGX Spark con la ventana de 32.768 tokens, suficiente para pasajes largos.
- Filtrado de resultados en buscadores internos: con latencia baja y 14,76 GiB de memoria cargada, puede ejecutarse junto al retriever en una sola maquina para puntuar cada resultado antes de mostrarlo.
- Seleccion de contexto para agentes con ventana limitada: dado un presupuesto de tokens, el reranker ordena los fragmentos recuperados para que solo los mas relevantes entren en el prompt.
- Evaluacion de calidad de corpus: durante la construccion de datasets, puntuar pares (consulta, fragmento) para descartar pasajes irrelevantes antes de usarlos en entrenamiento o en pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,76 GiB reportados por Flare al cargar, que incluyen 4,9 GiB de pesos, 4 grafos CUDA y 47 kernels. Esa cifra no incluye el margen adicional del sistema sobre la memoria unificada del Spark.
- GPU recomendadas: exclusivamente NVIDIA GB10 (SM121, DGX Spark). Los tags indican requisitos concretos de arquitectura Blackwell y NVFP4.
- Cabe en consumer GPU: no se confirma. El modelo esta empaquetado para GB10; otros modelos de consumidor (RTX 40/50) no estan soportados por este build FLARE.
- Opciones de despliegue: runtime HyperFlare con soporte ENCODE (revision probada `c07d799053a16500a90d4061ebb54ed0287a5a3d`), mediante `flare run` sobre la revision `gb10` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-NVFP4-FLARE (este modelo) | 8B | 32.768 | OpenMDW 1.1 + Apache 2.0 | GB10 / SM121 | Repositorio comunitario, 0 descargas |
| nvidia/Nemotron-3.5-Rerank-8B-NVFP4 | 8B | no disponible | OpenMDW 1.1 | Blackwell con NVFP4 | Hugging Face, repo NVIDIA |
| Companion embedding Nemotron-3.5-Embed-8B-NVFP4-FLARE | 8B | no disponible | OpenMDW 1.1 | GB10 | Hugging Face, repo comunitario |

No se dispone de datos de benchmarks comparativos para los modelos listados en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo etiqueta explicitamente como "Concept build - not yet fully optimized or tested", con 0 descargas y 0 likes; no es una version estable para produccion.
- El modelo solo dispone de endpoint de codificacion/scoring: no hay generacion de texto, vision, OCR, tool calling ni agentes.
- Las entradas de mas de 32.768 tokens deben trocearse antes de enviarse; una fila a maxima longitud ocupa todo el grafo mas grande, limitando el batching a una unica fila en ese caso.
- Los logits son valores crudos sin calibrar: pueden ser negativos y no deben interpretarse como probabilidades.
- El formato de entrada es estricto: la consulta debe terminar en dos saltos de linea y `passage:`, y cada documento debe empezar por un espacio. Con `[` o `<` en el contenido debe insertarse un zero-width non-joiner (U+200C) segun la plantilla de NVIDIA.
- Requiere firma previa: el repositorio contiene codigo GPU ejecutable; el autor pide revisar `publisher.json` y verificar la huella SHA-256 de la clave publica antes de ejecutar.
- No hay datos sobre sesgos conocidos, riesgo de alucinacion (es un modelo de scoring, no de generacion) ni sobre rendimiento real; la informacion solo incluye una medicion parcial en dos pasadas que queda cortada.
- Licencia OpenMDW 1.1: condiciona el uso comercial a los terminos de ese acuerdo; conviene revisarla antes de desplegar el modelo en productos.

## Enlaces

- Repositorio: https://huggingface.co/YannickGaspar/Nemotron-3.5-Rerank-8B-NVFP4-FLARE
- Checkpoint base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Revision con el core ejecutable: https://huggingface.co/YannickGaspar/Nemotron-3.5-Rerank-8B-NVFP4-FLARE/tree/gb10
- Modelo de embedding complementario: https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference/tree/c07d799053a16500a90d4061ebb54ed0287a5a3d
- Correccion (fix) del runtime: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Guia de firma: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- Receta original BGE: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/813
- Guia de descarga con Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Paper asociado: https://arxiv.org/abs/2612.02850
