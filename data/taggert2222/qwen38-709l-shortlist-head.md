# Taggert2222/qwen38-709l-shortlist-head

## Resumen

`Taggert2222/qwen38-709l-shortlist-head` no es un modelo de lenguaje completo, sino un artefacto auxiliar de 32,4 MB denominado *shortlist draft head*. Consiste en una factorización de rango 512, ponderada por covarianza, de la cabeza de borrador (draft head) cuantizada a int4 del borrador MTP (multi-token prediction) asociado al checkpoint cuantizado W4A16/AWQ de TheUnderscore sobre el merge 709-L de DavidAU, basado en Qwen3.8-27B.

Su proposito es acelerar la decodificacion especulativa en vLLM 0.32 (backend XPU de Intel) sobre una GPU Intel Arc Pro B70. En lugar de leer las 98.816 filas de la cabeza de borrador en cada pasada de drafting, el artefacto puntua 128 filas candidatas mediante una GEMM int4 contra la matriz `P` y un top-k, y solo re-puntua esas 128 filas con la cabeza real. Segun el autor, esto ahorra 0,33 ms por pasada de drafting y en torno a un 3,4 % del tiempo por paso de decodificacion en contextos de 23k a 120k tokens.

Es relevante porque muestra una tecnica concreta de optimizacion de inferencia especulativa (shortlisting de vocabulario de borrador) aplicada a hardware Intel Arc, un nicho poco cubierto frente a CUDA. No es un modelo reutilizable de forma generica: solo funciona con el checkpoint exacto, el recorte de vocabulario de borrador de 98.816 filas y el parche de vLLM del cookbook del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto auxiliar de decodificacion especulativa: factorizacion de rango 512 de una cabeza de borrador MTP int4 (no es un modelo completo) |
| Parametros totales | No disponible (el artefacto pesa 32,4 MB; matriz `P` de 512 x 98.816 en int4, matriz `Q` de 5120 x 512 en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el checkpoint base se evalua de 23k a 120k tokens en las mediciones del autor) |
| Tipos de cuantizacion | Artefacto en int4 (qweight/scales/qzeros) para `P` y fp16 para `Q`; el checkpoint base es W4A16-AWQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `shortlist_r512.pt` (PyTorch) y `shortlist_r512.json` (metadatos) |

## Arquitectura y entrenamiento

El artefacto no se entrena en el sentido habitual. Se construye con el script `build_factors.py` del B70 Inference Cookbook el 22 de octubre de 2026, a partir de los pesos `lm_head.weight` del checkpoint base y de una matriz de covarianza calculada sobre 287.000 entradas de cabeza de borrador capturadas del trafico real de agentes del autor (6 sesiones, mayoritariamente codigo y contexto largo). El resultado es una factorizacion de rango 512 de la cabeza de borrador int4: `P` almacenada en el layout de vLLM-XPU con forma `[512/8, 98816]` y `Q` en fp16 con forma `[5120, 512]`, junto con los 98.816 identificadores del vocabulario de borrador.

El mecanismo de inferencia es un shortlist en dos fases: primero se calculan 128 filas candidatas mediante `h @ Q` seguido de una GEMM int4 contra `P` y un top-k; despues esas 128 filas se re-puntuan con la cabeza real. El modulo verifica al arrancar una huella (fingerprint) del artefacto contra la cabeza que encuentra en el checkpoint y se desactiva automaticamente, registrando una linea de log, si el checkpoint, las filas de vocabulario o el numero de filas no coinciden. Para trafico distinto, el autor indica que reconstruir los factores con entradas propias lleva unos minutos en una GPU de escritorio.

## Capacidades

- Aceleracion de decodificacion especulativa en vLLM 0.32 con backend XPU (Intel Arc Pro B70).
- Reduccion del coste por pasada de drafting: 0,33 ms menos por pasada segun las mediciones del autor.
- Reduccion del tiempo por paso de decodificacion de aproximadamente un 3,4 % entre 23k y 120k tokens de contexto.
- Mejora de aproximadamente un 4 % en codigo corto y un 2 % en ediciones de fichero completo.
- Sin coste medible de aceptacion en codigo o prosa muestreada; coste de aproximadamente un 2 a un 3 % en prosa corta con decodificacion greedy.
- Autodesactivacion segura ante desajuste de checkpoint, vocabulario o numero de filas.
- No soporta generacion de texto, razonamiento, tool calling, agentes, vision ni capacidades multilingues por si mismo: es un componente interno del pipeline de inferencia.
- No dispone de modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Servir el checkpoint TheUnderscore W4A16-AWQ en una Intel Arc Pro B70: el artefacto se carga con `B70_DRAFT_SHORTLIST=/ruta/shortlist_r512.pt` y `B70_DRAFT_SHORTLIST_N=128` tras aplicar `patch_shortlist_032.py` sobre el arbol de vLLM 0.32, reduciendo el coste por paso de decodificacion en torno a un 3,4 % en contextos largos.
- Asistentes de codigo con contexto largo: al operar de 23k a 120k tokens con trafico mayoritariamente de codigo, el shortlist mantiene la tasa de aceptacion y ahorra tiempo por paso, lo que es adecuado para sesiones de edicion sobre repositorios grandes.
- Edicion de ficheros completos en pipelines de agentes: la mejora del 2 % en ediciones de fichero completo y del 4 % en codigo corto lo hace util en flujos donde el borrador MTP genera secuencias largas y repetitivas.
- Investigacion sobre decodificacion especulativa en hardware Intel: el artefacto y los scripts del cookbook permiten reproducir el barrido offline que selecciono rango 512 y N = 128, y comparar con otras configuraciones de shortlist.
- Reconstruccion de factores para dominios propios: con `build_factors.py` y entradas de cabeza capturadas de trafico propio (por ejemplo, documentacion tecnica o conversacion), se puede regenerar el artefacto en minutos en una GPU de escritorio para ajustar el shortlist al dominio.
- Evaluacion de robustez de despliegue: el mecanismo de fingerprint y autodesactivacion permite validar en produccion que el artefacto solo se aplica al checkpoint y vocabulario correctos, evitando degradaciones silenciosas.
- Benchmarking de backend XPU frente a CUDA: sirve como pieza de referencia para medir el impacto de optimizaciones de drafting en vLLM-XPU con un checkpoint cuantizado W4A16-AWQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas proporcionadas por el autor son de rendimiento de inferencia:

| Metrica | Resultado |
|---|---|
| Ahorro por pasada de drafting | 0,33 ms |
| Reduccion de tiempo por paso de decodificacion (23k-120k tokens) | ~3,4 % |
| Codigo corto | +4 % |
| Ediciones de fichero completo | +2 % |
| Coste de aceptacion en codigo o prosa muestreada | No medible |
| Coste de aceptacion en prosa corta greedy | ~2-3 % |
| Filas candidatas puntuadas por pasada | 128 (frente a 98.816) |
| Rango de la factorizacion | 512 |

## Requisitos de hardware

- VRAM estimada para el artefacto: 32,4 MB para `shortlist_r512.pt`, mas el checkpoint base cuantizado W4A16-AWQ, cuyo requisito de VRAM no se detalla en la informacion disponible.
- GPU objetivo: Intel Arc Pro B70 con vLLM 0.32 (XPU). No se mencionan otras GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible; el artefacto usa el layout int4 especifico de vLLM-XPU.
- Opciones de despliegue: exclusivamente vLLM 0.32 (XPU) con el parche `patch_shortlist_032.py` del B70 Inference Cookbook. No hay soporte documentado para llama.cpp, Ollama, TGI ni vLLM CUDA.
- Variables de entorno requeridas: `B70_DRAFT_SHORTLIST` y `B70_DRAFT_SHORTLIST_N=128`.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo las mejoras relativas indicadas en la seccion de benchmarks.
- Construccion de factores: unos minutos en una GPU de escritorio segun el autor.

## Comparativa con modelos similares

No disponible. El artefacto es especifico del checkpoint TheUnderscore/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-W4A16-AWQ y del backend vLLM-XPU, y no se han encontrado en la informacion proporcionada alternativas comparables de shortlist de cabeza de borrador.

## Limitaciones y advertencias

- Solo funciona con el checkpoint exacto TheUnderscore/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-W4A16-AWQ y con el recorte de vocabulario de borrador de 98.816 filas generado por `scripts/make_draft_vocab.py`.
- Requiere el parche `patch_shortlist_032.py` sobre el arbol de vLLM 0.32; no hay soporte para otras versiones ni para backends CUDA.
- El artefacto se desactiva automaticamente si la huella no coincide con la cabeza encontrada, el vocabulario o el numero de filas difieren; en ese caso no aporta ninguna mejora.
- Los factores se construyeron con 287.000 entradas de cabeza de trafico propio (6 sesiones, mayoritariamente codigo y contexto largo); con trafico muy distinto el shortlist puede no capturar las filas mas probables y conviene reconstruirlo.
- Coste de aceptacion de aproximadamente un 2 a un 3 % en prosa corta con decodificacion greedy.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB reportado por Hugging Face; el artefacto es de 32,4 MB segun la model card.
- La licencia Apache-2.0 se hereda del modelo base; el artefacto es funcion unicamente de los pesos `lm_head` del modelo.
- No es un modelo desplegable por si mismo: no genera texto ni soporta tool calling, agentes o vision.
- La model card no documenta sesgos, riesgos de alucinacion ni idiomas soportados; esos aspectos dependen del checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/Taggert2222/qwen38-709l-shortlist-head
- Modelo base: https://huggingface.co/TheUnderscore/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-W4A16-AWQ
- Merge original 709-L de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- B70 Inference Cookbook: https://github.com/Treggat/B70-Inference-Cookbook
- Parche shortlist: https://github.com/Treggat/B70-Inference-Cookbook/tree/main/vllm/qwen38-709l/patches/shortlist
- Resultados y barrido offline: https://github.com/Treggat/B70-Inference-Cookbook/blob/main/vllm/qwen38-709l/docs/RESULTS.md#shortlist-draft-head
