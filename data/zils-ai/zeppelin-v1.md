# zils-ai/zeppelin-v1

## Resumen

Zeppelin v1 es un ensamblado de decisión (decision ensemble) de código abierto publicado por zils-ai que combina tres modelos de dos familias distintas para responder cada consulta con probabilidades calibradas sobre un conjunto de opciones, todo en una sola pasada. No es un modelo generativo de texto al uso: su interfaz es la de un "decision model" compatible con el formato JEV, orientado a tareas de clasificación, selección de herramientas y razonamiento estructurado con salida probabilística.

El ensamblado es 50/50 entre familias: un 50 % corresponde a `part-z3`, un modelo de la familia Qwen3.8 de 27B en FP8 procedente de `zils-ai/z3-weekly` (sopa semanal de Bittensor Subnet 127), y el 50 % restante se reparte a partes iguales entre dos piezas de 31B de la familia Gemma-4 en NVFP4 calibrado (`part-k78` y `part-soup`), extraídas de REAX 1.5 Pro. Las tres piezas se ejecutan en cada petición y sus probabilidades se combinan por media lineal ponderada.

Su relevancia radica en que demuestra un patrón poco habitual: fusionar modelos de familias diferentes (Qwen y Gemma) en lugar de hacer souping dentro de una misma familia, manteniendo calibración de probabilidades y ejecutándose en una única GPU de 96 GB (NVIDIA RTX PRO 6000 Blackwell) con latencias de mediana 161,6 ms sobre 140.620 peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de decisión de tres partes: Qwen3.8 27B (FP8) + 2 x Gemma-4 31B (NVFP4 calibrado); combinación por media lineal ponderada (0.50 / 0.25 / 0.25) |
| Parametros totales | 27B + 31B + 31B = 89B agregados (tres modelos independientes, no fusionados en pesos) |
| Parametros activos | No aplica (no es MoE; se ejecutan las tres partes en cada petición, `gate.enabled: false`) |
| Longitud de contexto | No disponible (la suite de evaluación incluye peticiones de hasta ~200k caracteres) |
| Tipos de cuantizacion | FP8 (part-z3) y NVFP4 calibrado (part-k78, part-soup) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos no re-alojados en el repositorio; `fetch.sh` descarga las tres partes fijadas por revisión (~94 GB). Motor de inferencia basado en REAX Engine (MIT) con kernels karpo-decision (Apache-2.0) |

## Arquitectura y entrenamiento

Zeppelin v1 no entrena un modelo nuevo: construye un ensamblado por promedio de probabilidades sobre tres modelos preentrenados y ajustados por terceros. La parte `part-z3` proviene de `zils-ai/z3-weekly` (revisión `1eec8d67`, semana 2026-w52), una "sopa" semanal de fine-tunes de `vllm-sr/d3-ultra` producida por mineros y validadores de Bittensor Subnet 127, con temperatura calibrada de 1,359356. Las partes `part-k78` y `part-soup` provienen de REAX 1.5 Pro (revisión `7ac4211f`), construidas por mineros de Bittensor Subnet 92: `part-k78` es un merge 1:1 de `karpo-decision-31B` y `rustic-tundra`, y `part-soup` es un merge 1:1:1 de `hogwarts-r2-w3-v1`, `utopia-r2-v3` y `rustic-tundra`.

La innovación técnica principal es el diseño cross-family del ensamblado y la calibración de probabilidades. El repositorio incluye una modificación de ocho líneas en `engine/engine/backends/qwen35.py` para que el backend `d3u` respete la temperatura calibrada en held-out (`1.359356390878526`) definida en `model.json`. El motor de inferencia deriva de REAX Engine (MIT) e incorpora kernels de la familia karpo (Apache-2.0). No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en las partes constituyentes.

## Capacidades

- Respuesta a preguntas con probabilidades calibradas sobre opciones en una sola pasada (interfaz de decision model, compatible con JEV).
- Evaluación sobre 37 benchmarks organizados en cinco áreas: herramientas, lenguaje, recuperación, artes y conocimiento.
- Razonamiento estructurado para selección de herramientas y decisión entre alternativas (área `tools` con la puntuación más alta del ensamblado: 89,66).
- Capacidades multilingües limitadas al inglés.
- Ejecución determinista de las tres partes en cada petición (sin gating), lo que evita decisiones de enrutamiento variables.
- Soporte de peticiones de contexto largo (la suite de evaluación incluye casos de ~200k caracteres).
- No se documentan capacidades de visión, audio, tool calling conversacional ni modo de razonamiento explícito (etiquetas think); el modelo está orientado a decisión, no a generación libre.

## Casos de uso

- Clasificación y enrutamiento de consultas en producción: el modelo devuelve probabilidades calibradas sobre opciones, lo que permite fijar umbrales de confianza y derivar a revisión humana las peticiones con baja probabilidad máxima.
- Selección de herramientas en pipelines de agentes: el área `tools` obtiene 89,66 en la suite pública, por lo que el ensamblado es adecuado para decidir qué herramienta invocar dado un contexto, siempre que el sistema externo gestione la ejecución.
- Evaluación comparativa de modelos de decisión: el repositorio publica la suite completa (140.620 peticiones, 140.178 puntuadas) en `zils-ai/zeppelin-v1-results`, lo que permite reproducir y auditar resultados frente a otros decision models.
- Sistemas de moderación o filtrado por categorías: la salida probabilística por opción facilita aplicar políticas de umbral sin necesidad de generar texto.
- Investigación en ensamblados cross-family: sirve como referencia reproducible para estudiar si combinar familias distintas (Qwen + Gemma) mejora la calibración frente a souping intra-familia.
- Servicio de decisión con requisitos de latencia estrictos en una sola GPU: con mediana de 161,6 ms y p95 de 826,5 ms sobre 140.620 peticiones en una RTX PRO 6000, encaja en escenarios de baja latencia donde no se quiere un clúster multi-GPU.
- Validación de paridad de cuantización: el dato de 97,48 % de acuerdo de argmax frente a H200 BF16 permite usar el ensamblado como banco de pruebas para evaluar NVFP4 y FP8 en tareas de decisión.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la suite pública Decision Index 0.3 (kit `apolinario/decision-index@25c6ec7b`, 4 shards round-robin de 35.155 peticiones, 0 duplicados y 0 errores):

| Metrica | Zeppelin v1 |
|---|---|
| Decision Index 0.3 Public Score | 77,01 (raw 82,33; breadth skill 76,69) |
| Peticiones respondidas / puntuadas | 140.620 respondidas (140.620 ok, 0 errores), 140.178 puntuadas, `complete: true` |
| Cobertura | 1,0000 en los 37 benchmarks |
| Area `tools` | 89,66 |
| Area `language` | 79,20 |
| Area `retrieval` | 77,95 |
| Area `arts` | 68,54 |
| Area `knowledge` | 68,43 |
| Latencia mediana (1x RTX PRO 6000) | 161,6 ms |
| Latencia media | 456,1 ms |
| Latencia p80 | 366,3 ms |
| Latencia p95 | 826,5 ms |
| Paridad de cuantizacion vs H200 BF16 (muestra `pubs` de 23.510 casos) | 97,48 % de acuerdo de argmax (22.917 / 23.510), MAE = 0,00583 |
| VRAM en carga | 63,26 GiB |
| VRAM pico (25 peticiones mas largas, ~200k caracteres) | 81,91 GiB, 0 errores |

Los propios autores advierten de que son mediciones sobre la suite pública, no puntuaciones oficiales del leaderboard Full del Decision Index 0.4, que se basa en pruebas privadas Same-Skills (60 %) y New-Domains (40 %).

## Requisitos de hardware

- VRAM estimada: 63,26 GiB en carga y 81,91 GiB de pico con las peticiones más largas (~200k caracteres) sobre una GPU de 96 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB con CUDA 13. El autor no documenta soporte para otras GPU; la comparación de paridad se hizo frente a H200 en BF16, pero no se indica que el ensamblado se ejecute en H200.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) dado el pico de 81,91 GiB y los tres modelos cargados simultáneamente.
- Requisitos de sistema: Linux, Docker con NVIDIA Container Toolkit, ~200 GB de disco libre y 64+ GiB de RAM de host (128 GiB recomendados durante la carga).
- Despliegue: imagen Docker propia construida con `docker build -f reax14/Dockerfile`; servidor en `127.0.0.1:8080` con `GET /healthz` y `POST /v1/systemone`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 161,6 ms, media 456,1 ms, p80 366,3 ms, p95 826,5 ms sobre 140.620 peticiones en una sola RTX PRO 6000. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeppelin v1 | 89B agregados (27B + 31B + 31B) | No disponible | Ensamblado cross-family de decision (Qwen3.8 + Gemma-4) | Apache-2.0 | Pesos no re-alojados; descarga via `fetch.sh` (~94 GB) |
| REAX 1.5 Pro (origen de `part-k78` y `part-soup`) | 2 x 31B Gemma-4 NVFP4 | No disponible | Decision model de la familia Gemma-4 | Apache-2.0 | Hugging Face (`decisionmodels/REAX-1.5-Pro`) |
| `zils-ai/z3-weekly` (origen de `part-z3`) | 27B Qwen3.8 FP8 | No disponible | Sopa semanal Bittensor Subnet 127 | Apache-2.0 | Hugging Face (`zils-ai/z3-weekly`) |
| `MachinePulseAI/karpo-decision-31B` (base de `part-k78`) | 31B | No disponible | Decision model Gemma-4 | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la información proporcionada; la única referencia cuantitativa es la paridad del 97,48 % frente a H200 BF16.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un decision model, no un generador de texto: no debe esperarse diálogo abierto, redacción ni tool calling conversacional.
- El repositorio no re-aloja los pesos: la reproducibilidad depende de que las revisiones fijadas de `zils-ai/z3-weekly` y `decisionmodels/REAX-1.5-Pro` sigan disponibles.
- Requiere hardware muy específico (RTX PRO 6000 Blackwell de 96 GB con CUDA 13); no hay ruta documentada para GPU de consumo ni para otros aceleradores.
- Los resultados publicados son mediciones propias sobre la suite pública 0.3, no puntuaciones oficiales del leaderboard privado del Decision Index 0.4.
- La calibración de probabilidades depende de la temperatura fijada en `model.json`; modificarla sin recalibrar puede degradar la fiabilidad de las probabilidades de salida.
- Riesgo de alucinación no evaluado en la información disponible; al ser un ensamblado de tres modelos, los errores pueden ser correlacionados si las partes comparten sesgos en dominios concretos.
- Las áreas `arts` (68,54) y `knowledge` (68,43) son las de menor rendimiento, por lo que conviene no confiar en el modelo para decisiones en esos dominios sin validación adicional.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las partes constituyentes tienen avisos de atribución propios (`NOTICE.reax`, `ATTRIBUTION.reax.md`, `upstream/`) que deben conservarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zils-ai/zeppelin-v1
- Resultados de la suite publica: https://huggingface.co/datasets/zils-ai/zeppelin-v1-results
- Parte `part-z3` (Qwen3.8 27B): https://huggingface.co/zils-ai/z3-weekly/tree/1eec8d67cd503b99c397801c33f2f1d5e0cdeb61
- Origen de `part-k78` y `part-soup` (REAX 1.5 Pro): https://huggingface.co/decisionmodels/REAX-1.5-Pro/tree/7ac4211fed83409d9bd100e8de40b2253e8d1bb9
- Motor de inferencia REAX Engine: https://github.com/reaxlabs/reax-engine/tree/e953c57ea34aa9b5b6384d94741e3d712938c9a3
- Kernels karpo-decision: https://github.com/machinepulse-ai/karpo-decision
- Kit de evaluacion Decision Index 0.3: `apolinario/decision-index@25c6ec7b`
