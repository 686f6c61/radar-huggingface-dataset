# sqxart/ashwood-spell-4b-rft-gguf

## Resumen

Ashwood Spell 4B RFT GGUF es una cuantizacion GGUF de un modelo ajustado de 4.022 millones de parametros derivado de `Qwen/Qwen3-4B-Instruct-2507` y publicado por el usuario `sqxart`. Su proposito es una tarea muy concreta: la generacion de "hechizos" en tiempo real para el juego de navegador *Ashwood Outpost*, emitidos como JSON que se ejecutan en un sandbox fisico de QuickJS (WASM) sobre un contrato de juego fijo de 12 primitivas deterministas, 7 elementos, 27 auto-buffs y 7 estados enemigos.

El ajuste se realizo mediante rejection sampling on-policy (RFT) con verificación dentro del sandbox de QuickJS, filtrando las respuestas en dos orientaciones de punteria (norte y este) para eliminar atajos del tipo "proyectil con +X fijo". El resultado se distribuye en dos cuantizaciones, Q6_K (3,08 GiB) y Q4_K_M (2,33 GiB), con Modelfiles listos para `ollama create` y parametros por defecto `temperature=0`, `repeat_penalty=1.05` y `num_ctx=8192`.

Su relevancia es acotada pero clara: demuestra un caso de RLVR/RFT aplicado a un modelo pequeno (4B) que iguala en su dominio cerrado a un modelo insignia de 14B del mismo autor y supera ampliamente a un `Qwen2.5-Coder-32B-Instruct` en zero-shot, con una huella de 3,1 GiB ejecutable a unos 269 tok/s en GPU de consumo. No es un modelo de proposito general: su rendimiento esta medido exclusivamente contra el contrato del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507; detalles de atencion no disponibles) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor `num_ctx` por defecto en Ollama); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF `Q6_K` (3,08 GiB) y `Q4_K_M` (2,33 GiB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna mas alla de su base, `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4,02B de parametros. Lo relevante del ajuste es el procedimiento: rejection sampling on-policy (RFT) sobre un contrato de juego deterministico, donde las candidaturas generadas se ejecutan en un runtime QuickJS aislado (WASM) y se conservan solo las que pasan la validacion. El filtrado se hace en dos orientaciones de punteria, norte y este, lo que elimina atajos como incrustar un `+X` fijo en los proyectiles que funcionaria en una orientacion pero no en la otra.

El material disponible no indica el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. Si se explicita que el thinking mode debe desactivarse en el uso previsto y que los parametros de muestreo recomendados son `temperature=0` y `repeat_penalty=1.05`, con los que el Q6_K alcanza un 100,0% de validez de parseo JSON segun el autor. Para Q4_K_M, el autor indica que `repeat_penalty=1.0` rinde mejor que 1.05.

## Capacidades

- Generacion de texto en formato JSON estricto conforme a un contrato de esquema cerrado (12 primitivas deterministas, 7 elementos, 27 auto-buffs, 7 estados enemigos).
- Generacion de "hechizos" declarativos para el juego Ashwood Outpost, con dos orientaciones de punteria (norte/este).
- Salida compatible con los endpoints de Ollama y con la pasarela local de la demo web del juego.
- Conversacional (`conversational` en los tags del Hub) y pipeline de `text-generation`.
- Ejecucion bajo demanda en llama.cpp y Ollama.
- Multilingue limitado a chino e ingles.
- Modo "thinking" heredado del modelo base, que el autor recomienda desactivar en el uso del juego.

No se documentan capacidades de vision, audio, tool calling, function calling, agentes o razonamiento multi-paso fuera del dominio del juego, y no conviene asumir que se conserven en el ajuste.

## Casos de uso

- Generacion de hechizos en tiempo real en Ashwood Outpost: el modelo produce el JSON del hechizo que el cliente ejecuta en QuickJS; es el caso para el que se diseno y el unico evaluado con rigor.
- Demostracion local sin backend: mediante `OLLAMA_ORIGINS=* ollama run hf.co/sqxart/ashwood-spell-4b-rft-gguf:Q6_K` y la pasarela "External AI Bridge" de la demo web, algo viable en un portatil con GPU de 4-6 GB.
- Prototipado de agentes con contrato de salida cerrado: sirve como ejemplo de como plantear un problema instruccional como esquema JSON verificable en un runtime aislado, replicable en otros dominios con validacion determinista.
- Benchmark de RFT/RLVR para equipos de investigacion: el autor publica una evaluacion de 190 prompts sin fuga (`eval_100`, `eval_v58_30`, `eval_wild_60`) que puede servir de plantilla metodologica para medir consistencia bajo variacion de registro (lenguaje coloquial en `eval_wild_60`).
- Generacion de contenido de juego en pipelines offline: el modelo puede pre-generar catalagos de hechizos para el modo "Forbidden Workshop", validandose antes con el mismo sandbox.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto real de Q6_K frente a Q4_K_M sobre una tarea de formato estricto (el autor reporta 97,89% frente a 90,53% en R1 sobre 190 prompts).

## Benchmarks y rendimiento

Evaluacion del autor sobre 190 prompts "zero-leak" contra el contrato V5.9 del juego, en tres conjuntos: `eval_100` (100 prompts), `eval_v58_30` (30) y `eval_wild_60` (60, lenguaje coloquial). La columna R2 "+Heal" corresponde a la segunda ronda con correccion.

| Modelo | Tamano | `eval_100` (R1→R2 Raw / +Heal) | `eval_v58_30` (R1→R2) | `eval_wild_60` (R1→R2 Raw / +Heal) | Global 190 (R1 / R2 +Heal) | Velocidad |
|---|---:|---|---|---|---|---:|
| X4-RFT 4B Q6_K (`rp=1.05`) | 3,1G | 87→92% / 98→99% | 96,67% / 100% | 75→85% / 96,67→98,33% | 97,89% / 98,95% (188/190) | ~269 tok/s |
| X4-RFT 4B Q4_K_M (por defecto) | 2,4G | 80→85% / 88→98% | 90→96,67% / 96,67% | 73,33→85% / 93,33→96,67% | 90,53% / 97,37% | ~299 tok/s |
| Flagship 14B-RFT Q6_K (`rp=1.05`) | 11,3G | 89→94% / 97→99% | 100% / 100% | 78,33→90% / 98,33→98,33% | 97,89% / 98,95% (0/0 dual-aim drops) | ~106 tok/s |
| Zero-shot Qwen2.5-Coder-32B-Instruct BF16 | 65,0G | 46→58% / 86→88% | 70→83,33% / 93,33% | 45→65% / 78,33→90% | 83,68% / 89,47% | 21,1 tok/s |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son del autor y estan acotadas al contrato del juego; la comparacion con el modelo de 32B es zero-shot y no equivale a un ajuste comparable.

## Requisitos de hardware

- VRAM estimada: 3,08 GiB para Q6_K y 2,33 GiB para Q4_K_M en pesos; el autor indica 4-6 GB de VRAM para Q6_K y 3-4 GB para Q4_K_M en uso real (el pico incluye buffers de KV y el contexto de 8192 tokens).
- GPU de consumo: cabe en cualquier GPU con 4-6 GB o mas (serie RTX xx60/xx70, portatiles con GPU dedicada de gama media); el Q4_K_M baja el umbral a 3-4 GB.
- GPU profesionales: A100, H100 o L40S lo ejecutaran con folgadez, aunque el modelo esta pensado para despliegue local de baja latencia.
- Opciones de despliegue: Ollama (con Modelfiles incluidos), llama.cpp y cualquier runtime GGUF; los tags indican `endpoints_compatible`.
- Rendimiento reportado: ~269 tok/s con Q6_K y ~299 tok/s con Q4_K_M en "GPU mainstream" segun el autor (no se especifica modelo de GPU ni longitud de prompt). El 14B del mismo autor rinde ~106 tok/s y el Qwen2.5-Coder-32B BF16 ~21,1 tok/s en la misma evaluacion.
- Latencia: no disponible de forma explicita; a 269 tok/s, un JSON de hechizo de ~150 tokens se resolveria en torno a medio segundo, pero es una inferencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en su dominio | Licencia | Tamano en disco |
|---|---|---|---|---:|---:|
| ashwood-spell-4b-rft Q6_K | 4,02B | 8192 (Ollama) | 97,89% / 98,95% (190 prompts del contrato) | Apache-2.0 | 3,08 GiB |
| ashwood-spell-4b-rft Q4_K_M | 4,02B | 8192 (Ollama) | 90,53% / 97,37% | Apache-2.0 | 2,33 GiB |
| ashwood-spell-14b-rft Q6_K | ~14B | no disponible | 97,89% / 98,95% (113 GiB) | Apache-2.0 (según ficha del autor) | 11,3 GiB |
| Qwen2.5-Coder-32B-Instruct BF16 (zero-shot) | 32B | no disponible | 83,68% / 89,47% | no disponible en la informacion | 65,0 GiB |

No hay comparativa con alternativas de proposito general fuera del dominio del juego en la informacion disponible.

## Limitaciones y advertencias

- Dominio cerrado: el rendimiento solo esta medido contra el contrato V5.9 del juego. No hay evidencia de que conserve capacidades generales del modelo base (mateaticas, codigo, razonamiento abierto) tras el ajuste.
- Riesgo de alucinacion estructural: en Q4_K_M la validez de parseo JSON baja respecto a Q6_K; el autor solo garantiza 100,0% de validez para Q6_K con `repeat_penalty=1.05`.
- Sensibilidad a hiperparametros: `repeat_penalty=1.05` es optimo para Q6_K y contraproducente para Q4_K_M (por defecto 1,0).
- Modo thinking: debe desactivarse; dejarlo activo degrada el formato esperado de salida.
- Sesgos: no se ha documentado evaluacion de sesgos del modelo base ni del ajuste.
- Idiomas: solo chino e ingles; el castellano no esta declarado como soportado.
- Uso comercial: Apache-2.0 permite uso comercial, pero la utilidad fuera del juego es dudosa y el contrato de salida esta atado a un esquema propietario del proyecto Ashwood Outpost.
- Metadatos pobres: 0 descargas y 0 likes en el Hub en el momento de la consulta; creado y actualizado el mismo dia (2026-12-27), por lo que no hay validacion externa de la comunidad.
- Reproduccion: la metodologia de evaluacion la provee el autor y no hay un paper ni un script independiente referencia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sqxart/ashwood-spell-4b-rft-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del juego: https://github.com/sqxart/ashwood-outpost
- Demo web (sin backend): https://sqxart.github.io/ashwood-outpost/
- Version insignia 14B del mismo autor: https://huggingface.co/sqxart/ashwood-spell-14b-rft-gguf
