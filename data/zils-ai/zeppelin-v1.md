# zils-ai/zeppelin-v1

## Resumen

Zeppelin v1 es un ensemble de decisión cross-family desarrollado por zils-ai que combina tres partes de modelos de dos familias distintas (Qwen3.8 27B y Gemma-4 31B) para responder a cada consulta con probabilidades calibradas sobre opciones, en una sola pasada. En lugar de re-alojar los pesos, el repositorio descarga las tres partes a revisiones fijadas (unos 94 GB en total) y las combina mediante media lineal ponderada: 0.25 para cada una de las dos partes Gemma-4 de 31B calibradas en NVFP4 y 0.50 para la parte Qwen3.8 27B en FP8.

El modelo está pensado para ejecutarse en una única GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB con CUDA 13 y Docker, y publica resultados propios sobre el conjunto público Decision Index 0.3 con más de 140.000 peticiones registradas. Su relevancia ahora radica en que ofrece una arquitectura de ensemble heterogéneo con calibración de probabilidades y una precisión declarada del 97,48 % de concordancia argmax frente a BF16 en H200, con latencias medianas de 161,6 ms.

La licencia es Apache-2.0 y el modelo declara soporte únicamente para inglés. La documentación advierte de que el repositorio no contiene los pesos y que el motor de inferencia se basa en REAX Engine (MIT) con kernels de la familia karpo-decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble cross-family de 3 partes: Qwen3.8 27B (FP8, peso 0.50) + 2 x Gemma-4 31B (NVFP4 calibrado, peso 0.25 cada una) |
| Parametros totales | 89B efectivos en el ensemble (27B + 31B + 31B); 27B en la parte Qwen3.8 y 31B por cada parte Gemma-4 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor de configuracion; se han evaluado peticiones de ~200k caracteres |
| Tipos de cuantizacion | FP8 (parte Qwen3.8) y NVFP4 calibrado (partes Gemma-4) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos se descargan mediante `fetch.sh` desde las revisiones fijadas de los repositorios upstream) |

## Arquitectura y entrenamiento

Zeppelin v1 es un ensemble de decision disenado por zils-ai que ejecuta las tres partes en cada peticion (`gate.enabled: false`) y combina sus probabilidades mediante media lineal ponderada: `0.25 * p_k78 + 0.25 * p_soup + 0.50 * p_z3`. La parte `part-k78` es un merge 1:1 de `karpo-decision-31B` y `rustic-tundra`, y `part-soup` es un merge 1:1:1 de `hogwarts-r2-w3-v1`, `utopia-r2-v3` y `rustic-tundra`, ambos de la familia Gemma-4 31B calibrados en NVFP4 por mineros de Bittensor Subnet 92. La parte `part-z3` proviene de `zils-ai/z3-weekly` (semana 2026-w52), un soup semanal de Bittensor Subnet 127 sobre la familia Qwen3.8-27B, con temperatura calibrada `1.359356`.

La contribucion propia de zils-ai incluye el diseno y la configuracion del ensemble 50/50, la parte `part-z3` y una modificacion de 8 lineas en `engine/engine/backends/qwen35.py` para que el backend `d3u` respete la temperatura calibrada de `model.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; los pesos se descargan a revisiones fijadas de los repositorios upstream en lugar de re-alojarse. El motor de inferencia procede de REAX Engine (MIT) con kernels de la familia karpo-decision (Apache-2.0).

## Capacidades

- Decision con probabilidades calibradas sobre opciones en una sola pasada, con combinacion ponderada de tres modelos de dos familias distintas.
- Cobertura de 37 benchmarks en cinco areas evaluadas: herramientas (89,66), lenguaje (79,20), recuperacion (77,95), artes (68,54) y conocimiento (68,43).
- Soporte de herramientas y funciones dentro del area `tools`, que obtiene la mejor puntuacion parcial del ensemble.
- Manejo de peticiones largas: se han evaluado peticiones de hasta ~200k caracteres con 0 errores en el conjunto publico.
- Capacidades multilingues limitadas al ingles.
- Inferencia determinista con temperatura calibrada (`1.359356390878526`) para la parte Qwen3.8.

## Casos de uso

- **Sistemas de decision automatizada**: el modelo devuelve probabilidades calibradas sobre opciones en una sola pasada, lo que permite umbralizar decisiones y estimar incertidumbre en flujos de clasificacion o enrutado.
- **Enrutado y seleccion de herramientas**: el area `tools` obtiene 89,66 sobre 37 benchmarks, por lo que es adecuado para decidir que herramienta o funcion invocar en pipelines de agentes.
- **Recuperacion y ranking**: el area `retrieval` alcanza 77,95; el modelo puede puntuar y ordenar candidatos en sistemas de recuperacion de informacion cuando se formulan como opciones.
- **Procesamiento de documentos extensos**: soporta peticiones de hasta ~200k caracteres con 0 errores en el conjunto publico, util para decidir sobre documentos largos en una sola pasada.
- **Evaluacion y control de calidad de modelos**: al tratarse de un ensemble cross-family con calibracion declarada, sirve como referencia para comparar salidas de modelos individuales frente a la combinacion ponderada.
- **Despliegue on-premise en una GPU**: requiere una unica RTX PRO 6000 de 96 GB y Docker, lo que permite ejecutar el ensemble completo en un servidor con una sola GPU y sin dependencia de la nube.
- **Investigacion en ensembles heterogeneos**: el codigo y la configuracion del diseno 50/50 son reutilizables con otros pesos y temperaturas calibradas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto publico Decision Index 0.3 completo, ejecutado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con 4 shards round-robin de 35.155 peticiones cada uno (0 faltantes, 0 duplicados):

| Metrica | Zeppelin v1 |
|---|---|
| Decision Index 0.3 Public Score | 77,01 (raw 82,33; breadth skill 76,69) |
| Peticiones respondidas / puntuadas | 140.620 respondidas (0 errores), 140.178 puntuadas, `complete: true` |
| Cobertura | 1,0000 en 37 benchmarks |
| Areas | tools 89,66 · language 79,20 · retrieval 77,95 · arts 68,54 · knowledge 68,43 |
| Latencia (140.620 peticiones, 1x RTX PRO 6000) | mediana 161,6 ms · media 456,1 ms · p80 366,3 ms · p95 826,5 ms |
| Paridad de cuantizacion vs H200 BF16 (muestra `pubs` de 23.510 casos) | 97,48 % de concordancia argmax (22.917/23.510), MAE = 0,00583 |
| VRAM pico (96 GB RTX PRO 6000) | 63,26 GiB cargados · 81,91 GiB pico en las 25 peticiones mas largas (~200k caracteres) |

El autor indica que se trata de mediciones propias sobre el conjunto publico y no de puntuaciones oficiales del leaderboard; el ranking de Decision Index 0.4 se calcula con pruebas privadas Same-Skills (60 %) y New-Domains (40 %).

## Requisitos de hardware

- VRAM estimada para inferencia: 63,26 GiB cargados y 81,91 GiB pico en peticiones de ~200k caracteres, medidos en una RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: una unica NVIDIA RTX PRO 6000 Blackwell de 96 GB con CUDA 13; se usa una H200 en BF16 como referencia de paridad de cuantizacion.
- No cabe en GPU consumer: el ensemble requiere 94 GB de pesos descargados y un pico de VRAM de 81,91 GiB.
- Opciones de despliegue: solo servidor Docker con NVIDIA Container Toolkit sobre el motor REAX Engine incluido (`GET /healthz`, `POST /v1/systemone` en 127.0.0.1:8080); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos adicionales: Linux, unos 200 GB de disco libre y 64+ GiB de RAM de host (se recomienda 128 GiB durante la carga).
- Latencia y throughput: mediana 161,6 ms, media 456,1 ms, p80 366,3 ms y p95 826,5 ms sobre 140.620 peticiones con una sola GPU; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeppelin v1 | 89B en ensemble (27B + 31B + 31B) | no disponible (~200k caracteres evaluados) | Decision Index 0.3 publico 77,01 | Apache-2.0 | Pesos descargados via `fetch.sh` desde repositorios upstream |
| zils-ai/z3-weekly (2026-w52) | 27B (Qwen3.8) | no disponible | no disponible | Apache-2.0 | Hugging Face, revision fijada `1eec8d67` |
| REAX 1.5 Pro (decisionmodels) | 2 x Gemma-4 31B (NVFP4) | no disponible | no disponible | Apache-2.0 | Hugging Face, revision fijada `7ac4211f` |
| MachinePulseAI/karpo-decision-31B | 31B (Gemma-4) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con otras alternativas de la misma categoria no esta disponible mas alla de los componentes que integran el propio ensemble. No se publican metricas de Decision Index de los modelos base en la informacion disponible.

## Limitaciones y advertencias

- Solo idioma ingles: el modelo declara `language: en`, por lo que no hay garantia de calidad en castellano ni en otros idiomas.
- La puntuacion de Decision Index 0.3 publico (77,01) es una medicion propia del autor sobre el conjunto publico, no una puntuacion oficial del leaderboard, que usa pruebas privadas.
- El repositorio no re-aloja los pesos: hay que descargar ~94 GB desde las revisiones fijadas de `zils-ai/z3-weekly` y `decisionmodels/REAX-1.5-Pro`, y el script `fetch.sh` depende de que esas revisiones sigan disponibles.
- Requisito de hardware muy restrictivo: una unica RTX PRO 6000 de 96 GB con CUDA 13, ~200 GB de disco y 64-128 GiB de RAM de host; no se documenta soporte para otras GPUs ni para cuantizaciones mas agresivas.
- Las partes Gemma-4 son pesos NVFP4 calibrados por terceros (Bittensor Subnet 92); la paridad de cuantizacion declarada es del 97,48 % de concordancia argmax frente a BF16 en H200, con MAE de 0,00583, por lo que existen divergencias frente al calculo en BF16.
- El autor no detalla datos de entrenamiento (tokens, dataset, RLHF/DPO) ni la longitud de contexto formal de las partes; la ventana de 200k caracteres se menciona solo como caso evaluado.
- La documentacion del modelo esta truncada en la informacion disponible, por lo que podrian existir instrucciones de despliegue adicionales no recogidas aqui.
- Riesgo de alucinacion no cuantificado en la informacion disponible: el modelo esta orientado a emitir probabilidades sobre opciones, pero no se publican tasas de acierto por dominio individual mas alla de las areas agregadas.

## Enlaces

- Hugging Face: https://huggingface.co/zils-ai/zeppelin-v1
- Resultados publicos: https://huggingface.co/datasets/zils-ai/zeppelin-v1-results
- Parte Qwen3.8: https://huggingface.co/zils-ai/z3-weekly
- REAX 1.5 Pro: https://huggingface.co/decisionmodels/REAX-1.5-Pro
- Motor de inferencia REAX Engine: https://github.com/reaxlabs/reax-engine
- Kernels karpo-decision: https://github.com/machinepulse-ai/karpo-decision
- Modelo base karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Kit de evaluacion Decision Index: apolinario/decision-index @ 25c6ec7b (repositorio de Hugging Face)
