# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B desarrollado por BottleCap AI. El modelo base es una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con 3.000 millones activos por token, y ThinkingCap introduce un ajuste fino que reduce la salida de tokens de razonamiento en un 29 % de media manteniendo la precisión cercana al modelo original.

La relevancia de esta publicación reside en el formato BCQ, un formato de pesos nativo para GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) que no es compatible con GGUF ni con los runtimes habituales. Los pesos del modelo caben en 11,81 GiB de memoria de GPU, con una tabla PLE n-gram de 10,13 GiB mapeada desde host y una cabeza MTP opcional de 259,7 MiB. El modelo soporta ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y se distribuye bajo licencia Apache 2.0.

Este repositorio solo cambia el formato de los pesos: todo el crédito del modelo corresponde a BottleCap AI. El uso está restringido al runtime PreonStar (p36), commit `4882b3d` o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B, con GatedDeltaNet, hyper-connections y cabeza MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo); 20.480.458.752 parametros de pesos completos en metadatos del Hub |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible (los benchmarks de velocidad se midieron con contexto de 2K) |
| Tipos de cuantizacion | BCQ v3.0: expertos enrutados a 2,670 bpw, trunk a 7,05 bpw (q8r/q6r), cabeza bucketed (q8r para filas calientes, nf4b para filas frias), tabla PLE n-gram en q4 (opcionalmente Q8_0) |
| Idiomas soportados | Ingles, chino, portugues, espanol, japones, coreano, ruso, arabe y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (no GGUF); safetensors por capas y ficheros binarios (ple_ngram.bin, mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos enrutados por capa y un experto compartido, junto con proyecciones GatedDeltaNet y hyper-connections en el trunk. ThinkingCap es un fine-tune de BottleCap AI que modifica las proyecciones de atención (q/k/v/o), las proyecciones de entrada/salida de GatedDeltaNet y el experto compartido (cambios de hasta un 0,25 % relativo), mientras que los 256 expertos enrutados, los routers, las normas, las hyper-connections, `lm_head`, `embed_tokens`, las tablas PLE n-gram y la cabeza MTP permanecen idénticos al modelo Qwen4-35B-A3B original.

La cuantización BCQ se generó regenerando cada calibración y referencia de teacher a partir de los pesos BF16 de ThinkingCap, usando la misma receta que Trecto/Qwen4-35B-A3B-BCQ v3.0. El resultado son 11,81 GiB de pesos residentes en GPU, 10,13 GiB de tabla PLE n-gram mapeada desde host (q4, 68 B/fila) y 259,7 MiB de cabeza MTP opcional. La cabeza de salida emplea un esquema bucketed: 72.791 filas calientes en q8r (28.193 filas que cubren el 99,5 % de la masa de eval6 más 44.598 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas) y 175.529 filas frías en nf4b. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con una reducción media del 29 % en tokens de salida de razonamiento respecto al modelo base.
- Generación de código y tareas agénticas de programación (dominio `agentic_code` evaluado).
- Razonamiento matemático (dominio `math` evaluado).
- Soporte de tool calling y function calling (dominio `tools` evaluado).
- Capacidades multilingües en ocho idiomas: inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Cabeza MTP (Multi-Token Prediction) opcional para decodificación especulativa, aunque con menor tasa de aceptación que en el modelo base.
- Conversación multi-turno (dominio `chat` evaluado).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas (español, inglés, chino, etc.) con una calidad de chat evaluada (KL de 0,0833 frente al teacher BF16 y top-1 del 89,85 %), adecuado para despliegues en hardware AMD BC-250 con memoria unificada limitada.
- Generación de código en producción: el dominio `agentic_code` obtiene un KL de 0,0598 y un top-1 del 92,23 %, lo que lo hace apto para pipelines de generación de código asistida integrados en flujos de CI/CD con tool calling.
- Asistentes de razonamiento matemático: el dominio `math` mantiene un KL de 0,0734 y un top-1 del 94,63 %; la reducción del 29 % en tokens de pensamiento disminuye el tiempo hasta la respuesta en problemas de varios pasos.
- Agentes con uso de herramientas: el dominio `tools` alcanza un KL de 0,0323 y un top-1 del 97,09 %, el mejor de los dominios evaluados, lo que lo hace adecuado para agentes que invocan APIs y funciones.
- Despliegue en hardware de bajo consumo: al ocupar 11,81 GiB de pesos en GPU más 10,13 GiB de tabla PLE mapeada desde host, el modelo cabe en una AMD BC-250 con 15,34 GiB de memoria unificada, un escenario de borde o laboratorio con hardware asequible.
- Evaluación y experimentación con formatos de cuantización: útil para investigadores que comparan recetas de cuantización (BCQ frente a GGUF o GSQ-RCO) sobre el mismo modelo base, con métricas de KL y top-1 publicadas por dominio.
- Procesamiento multilingüe en producción: la cabeza bucketed mantiene un KL de 0,0021 en siete idiomas (portugués, español, chino, japonés, ruso, árabe y coreano) frente a la cabeza completa, con una concordancia top-1 del 99,09 %.

## Benchmarks y rendimiento

Calidad en eval6 (tokens de turno de asistente, teacher BF16 de ThinkingCap, top-4096, runtime `p36` con K en `q8_0` y V en `q4_0`):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| Todos los tokens de asistente | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador Torch (`bcq_eval6.py`, sin cuantización KV del runtime), cada pack frente a su propio teacher:

| Modelo | KL todos los asistentes | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta) | 0,0671 | 92,79 % |

Cabeza bucketed frente a cabeza completa `q8r`:

| Metrica | Valor |
|---|---:|
| KL de asistente en eval6, bucket vs cabeza completa | 0,0694 vs 0,0694, IC 95 % emparejado de la diferencia [−0,0001, 0,0000] |
| KL en 7 idiomas vs cabeza completa | 0,0021, concordancia top-1 del 99,09 % |

Desglose por idioma (KL vs cabeza completa): portugués 0,0015; español 0,0010; chino 0,0034; japonés 0,0017; ruso 0,0017; árabe 0,0018; coreano 0,0038.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11, 3 repeticiones intercaladas):

| Decodificacion | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP off | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 150,1–154,0 t/s | 110,9–111,7 t/s |

La cabeza MTP aporta aproximadamente un 16 % sobre la decodificación simple en ThinkingCap, menos que en el modelo base, porque el cuerpo se reentrenó pero la cabeza MTP de Qwen no se modificó, reduciendo la tasa de aceptación de borradores.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,81 GiB de pesos residentes en GPU, más 10,13 GiB de tabla PLE n-gram mapeada desde host (memoria unificada de la BC-250, 15,34 GiB totales), más 259,7 MiB de cabeza MTP opcional.
- GPU recomendada: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El formato BCQ no está pensado para otras GPU.
- Cabe en GPU de consumo: no en GPUs NVIDIA o AMD de consumo habituales; requiere específicamente una AMD BC-250.
- Opciones de despliegue: únicamente el runtime PreonStar (`p36`), commit `4882b3d` o posterior (tag `bcq-v3.0`); para la tabla PLE Q8_0 opcional, commit `9c7d94e` o posterior. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 95,9–96,5 t/s con MTP desactivado y 110,9–111,7 t/s con MTP activado en BC-250 con contexto de 2K.
- Disco: el repositorio ocupa 46,6 GB; la tabla PLE Q8_0 opcional añade 10 GiB adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ | 35B totales / 3B activos (aprox.) | No disponible | Apache 2.0 | BCQ | PreonStar (AMD BC-250) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos (aprox.) | No disponible | No disponible | BF16 (modelo base) | Runtimes con soporte BF16 |
| Trecto/Qwen4-35B-A3B-BCQ v3.0 | 35B totales / 3B activos (aprox.) | No disponible | Apache 2.0 | BCQ | PreonStar (AMD BC-250) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (aprox.) | No disponible | No disponible | BF16 | Runtimes con soporte Qwen4 |

Frente a Trecto/Qwen4-35B-A3B-BCQ v3.0, la misma receta de cuantización con el cuerpo de ThinkingCap obtiene un KL de 0,0663 frente a 0,0671 en el evaluador Torch y un top-1 de 92,93 % frente a 92,79 %, dentro del ruido. En el runtime `p36`, ThinkingCap mide 0,0694 frente a 0,0655 del pack base, pero la diferencia cambia de signo entre evaluadores, lo que se interpreta como ruido de la ruta del runtime. La ventaja diferencial de ThinkingCap es la reducción del 29 % en tokens de salida de razonamiento.

## Limitaciones y advertencias

- El formato BCQ no es GGUF y solo funciona en el runtime PreonStar (`p36`), commit `4882b3d` o posterior; binarios anteriores rechazan la cabeza bucketed al cargar. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El hardware objetivo es exclusivamente la AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada); no se ha validado en otras GPU.
- La cabeza MTP no se reentrenó para ThinkingCap, por lo que la decodificación especulativa rinde menos que en el modelo base (110,9–111,7 t/s frente a 150,1–154,0 t/s).
- El modelo base ThinkingCap reduce los tokens de pensamiento un 29 % de media; no se ha medido el tiempo hasta la respuesta en este repositorio.
- La cuantización introduce pérdida de precisión: KL de 0,0694 y top-1 del 92,68 % en todos los tokens de asistente frente al teacher BF16, con el dominio `chat` como el peor evaluado (KL 0,0833, top-1 89,85 %).
- El modelo puede alucinar; no se han publicado análisis específicos de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue está condicionado por la disponibilidad del runtime PreonStar y del hardware BC-250.
- No se dispone de información sobre la longitud de contexto máxima soportada ni sobre el proceso de entrenamiento del modelo base (tokens, dataset, RLHF/DPO).
- El repositorio ocupa 46,6 GB y la tabla PLE Q8_0 opcional añade 10 GiB de disco y caché de páginas.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Pack BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Tabla PLE Q8_0 de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
