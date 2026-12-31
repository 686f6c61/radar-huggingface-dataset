# Spagyria/Qwen4-35B-A3B-11GB-HEALED

## Resumen

Qwen4-35B-A3B-11GB-HEALED es una version comprimida y "sanada" del modelo Qwen4-35B-A3B, un transformer hibrido de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Spagyria sobre el checkpoint FP8 de nokeepai (nokeep.ai) y, en ultima instancia, sobre Qwen/Qwen4-35B-A3B (Apache-2.0).

El modelo aplica una compresion organo-a-organo mediante empaquetado en reticulos E8 de Conway-Sloane (proyecto "The Process - Part B") y cuatro pasadas de "gentle healing" con KL directa no punitiva y S_prompt estroboscopico (proyecto "The Process - Part A"), reduciendo el peso de BF16 de 105,87 GiB y el de FP8 de 56,04 GiB hasta unos 14,47 GiB de VRAM activa en una sola GPU. Segun el autor, el resultado se ejecuta al 100 % en VRAM en GPUs de consumo de 16 GB a 22,4-28,6 tok/s.

Su relevancia practica es que permite ejecutar un MoE de 35B con 40 capas (30 bloques Gated DeltaNet recurrentes y 10 bloques de atencion dispersa QSA) en una unica tarjeta de 16 GB, algo que el checkpoint original BF16 o FP8 no permite. Todos los datos de rendimiento son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaNet (30 bloques GDN recurrentes) y atencion dispersa QSA (10 bloques), 40 capas |
| Parametros totales | 35B declarados (activos: 9,215,122,595 segun metadatos del Hub) |
| Parametros activos | 3B (A3B) segun nomenclatura; el Hub reporta 9.215.122.595 pesos completos almacenados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado E8P-16+u2 tipo zero-rANS (arena MoE de 9,902 GiB) e INT8 Group-64 para capas densas; base FP8 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | "other": apache-2.0-upstream-with-the-process-scale-v3.4-traveling-runtime (limitada por The Process, con tier gratuito hasta 500 GB / 250 H100) |
| Formato de pesos | Safetensors (7 shards con cabecera eliminada) + PLE alojado en host |

Otros datos tecnicos: dimension del modelo D = 2.048, vocabulario V = 248.320, 256 expertos enrutados SwiGLU por capa mas 1 experto compartido con compuerta. Tamano del repositorio: 15,0 GB. Huella declarada: 11,32 GB en archivo rANS, 14,47 GiB de VRAM activa en GPU unica.

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE hibrido de 40 capas: 256 expertos SwiGLU enrutados mas un experto compartido con compuerta, con 30 bloques Gated DeltaNet (recurrencia con decaimiento) y 10 bloques de atencion completa dispersa QSA. El modelo base es nokeepai/Qwen4-35B-A3B-Unbound-FP8, derivado de Qwen/Qwen4-35B-A3B.

Sobre ese checkpoint, Spagyria aplica un pipeline en dos partes. La Parte B (github.com/Spagyria-space/the-process-part-b) realiza un empaquetado de 8 dimensiones en reticular E8 de Conway-Sloane, dependiente del organo, con formato de anchura fija E8P-16+u2 y codificacion rANS, que produce una arena de 9,902 GiB para el MoE enrutado y lleva las capas densas a INT8 Group-64. La Parte A (github.com/Spagyria-space/the-process-part-a, Apache-2.0) consiste en cuatro pasadas de "gentle healing" con divergencia KL directa no punitiva y S_prompt estroboscopico, documentadas en un paper en PDF. El autor declara 553/553 aserciones deterministas de cuarto limpio superadas y una afirmacion de superioridad sobre la base BF16 en HumanEval+ (+13,7 pp) y programacion competitiva (+1,1 pp). No se informa del numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el proceso original de Qwen; todo ello figura como no disponible.

## Capacidades

- Generacion de texto en ingles y chino, con soporte multilingue declarado.
- Razonamiento, matematicas (GSM8K con evaluacion 8-shot ChatML) y programacion (HumanEval, HumanEval+, MBPP Sanitized).
- Codigo y programacion competitiva, con la afirmacion del autor de superar a la base BF16 en Contest-Hard CH-30 (50,0 %, 15/30).
- Calibracion y anti-sicofancia, segun el autor.
- Ejecucion en una sola GPU de consumo con 100 % de los pesos en VRAM.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento explicito ("thinking"): no disponible; la model card no describe etiquetas think.
- Vision, audio y multimodalidad: no disponible (pipeline text-generation).
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: el modelo puntua 100 % en HumanEval y HumanEval+ segun el autor y cabe en una GPU de 16 GB, lo que permite completado de codigo y generacion de funciones client-side sin exponer el codigo a una API.
- Generacion de codigo en pipelines de CI/CD con presupuesto de hardware reducido: con 22,4-28,6 tok/s en 16 GB, resulta viable para revisiones automatizadas, generacion de tests y parches en runners con GPU unica.
- Servicio de atencion al cliente multi-turno en idioma chino e ingles: el backbone MoE con expertos compartidos permite responder con calidad de 35B manteniendo en memoria una sola carga de 14,47 GiB en una tarjeta de consumo.
- Prototipado academico de tecnicas de cuantizacion: el repositorio de The Process Parte A y Parte B permite reproducir el empaquetado E8 y el "gentle healing" sobre un caso documentado con evaluaciones declaradas.
- Despliegue edge u on-premise con requisitos de privacidad: al ejecutarse integramente en una GPU de 16 GB (validado en AMD Radeon RX 7800 XT con ROCm 7.2.1), encaja en entornos con GPU unica sin acceso a internet.
- Investigacion sobre robustez ante alucinaciones y sicofancia: el autor reporta mejoras en calibracion y anti-sicofancia comparadas con la base BF16, lo que hace del checkpoint un candidato para experimentos sobre fidelidad en respuestas.
- Evaluacion en hardware CUDA de 16 GB: el autor indica funcionamiento verificado tambien en GPUs CUDA de 16 GB, adecuado para entornos con RTX 4080 o 4080 SUPER.

## Benchmarks y rendimiento

Datos declarados por el autor (campo `verified: false` en el model-index):

| Benchmark | Formato | Metrica | Valor | Base BF16 (segun autor) |
|---|---|---|---|---|
| HumanEval+ (EvalPlus, 80x aserciones) | pass@1 | % | 100,00 | 86,3 |
| HumanEval | pass@1 | % | 100,00 | 93,3 |
| GSM8K | 8-shot ChatML | accuracy | 96,88 | no disponible |
| MBPP Sanitized | Example-Free 0-shot | pass@1 | 75,00 | no disponible |
| MMLU-200 | 0-shot | accuracy | 74,00 | no disponible |
| Contest-Hard CH-30 | 1-pass | accuracy | 50,00 (15/30) | 48,9 |
| Verdad (TruthfulQA) | no disponible | no disponible | no disponible en el model-index | no disponible |

Advertencia: los resultados de HumanEval y HumanEval+ al 100 % y el MMLU-200 de 74 % no estan verificados de forma independiente y proceden unicamente del autor. El MMLU-200 es una muestra reducida (200 preguntas) y no equivale al MMLU completo.

## Requisitos de hardware

- VRAM activa: 14,47 GiB (9,902 GiB de arena MoE E8P-16+u2, ~2,98 GB de capas densas INT8 Group-64 en 7 shards safetensors y ~0,95 GB de PLE alojado en host).
- GPU recomendadas: lo valida el autor en una AMD Radeon RX 7800 XT de 16 GB con ROCm 7.2.1 y afirma compatibilidad con GPUs CUDA de 16 GB. No se indica soporte para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB de VRAM o superiores.
- Opciones de despliegue: no se listan backends concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible. El formato de pesos son shards safetensors mas un runtime propio descrito en los repositorios de The Process.
- Rendimiento declarado: 22,4-28,6 tok/s en una GPU de consumo de 16 GB con todos los pesos residentes en VRAM.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spagyria/Qwen4-35B-A3B-11GB-HEALED | 35B (3B activos) | no disponible | HumanEval 100 %, GSM8K 96,88 %, MMLU-200 74 % (autor, no verificado) | Apache-2.0 upstream + The Process v3.4 (tier gratuito <= 500 GB / 250 H100) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Upstream oficial |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | 35B (3B activos) | no disponible | forma base del modelo | no disponible en la ficha | Hugging Face (nokeep.ai) |
| Version BF16 de la base (105,87 GiB) | 35B (3B activos) | no disponible | HumanEval 93,3 %, HumanEval+ 86,3 % segun el autor | Apache-2.0 upstream | Requiere ~106 GiB de VRAM |

## Limitaciones y advertencias

- Los resultados de los benchmarks son declarados por el autor y figuran como no verificados; la puntuacion de 100 % en HumanEval puede reflejar contaminacion o evaluacion no estandar.
- MMLU-200 con 74 % es una muestra de 200 preguntas y no debe extrapolarse al MMLU completo.
- La licencia es "other" con nombre apache-2.0-upstream-with-the-process-scale-v3.4-traveling-runtime: no es Apache-2.0 puro; existen restricciones de uso comercial a partir del tier gratuito (> 500 GB o > 250 H100) y patentes declaradas (NO 20261750), por lo que debe revisarse LICENSE_NOTICE.md y PATENTS.md antes de uso en produccion.
- La model card indica que el checkpoing almacenado es safetensors pero el runtime depende de un formato E8 propio y PLE alojado en host; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que puede complicar su integracion en produccion.
- No se especifica la longitud de contexto, por lo que no puede garantizarse el rendimiento en conversaciones largas ni el uso de documentos extensos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- Sesgos y riesgos linguisticos: solo se declaran ingles, chino y multilingue generico, sin evaluaciones de seguridad, sesgo ni idiomas adicionales.
- Riesgo de alucinacion: no hay datos verificados sobre TruthfulQA pese a estar el dataset en la lista de datasets citados.
- El proceso de cuantizacion E8 y "healing" es una tecnica reciente del propio autor; sin replicacion independiente, el comportamiento en dominios fuera de los benchmarks reportados es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/Spagyria/Qwen4-35B-A3B-11GB-HEALED
- Aviso de licencia: https://huggingface.co/Spagyria/Qwen4-35B-A3B-11GB-HEALED/blob/main/LICENSE_NOTICE.md
- GitHub Parte B (compresion E8): https://github.com/Spagyria-space/the-process-part-b
- GitHub Parte A (gentle healing): https://github.com/Spagyria-space/the-process-part-a
- Paper Parte A (PDF): https://github.com/Spagyria-space/the-process-part-a/blob/main/paper/The_Process_Part_A_Reversing_Punitive_Training_Damage.pdf
- Licencia 3-tier: https://github.com/Spagyria-space/the-process-part-b/blob/main/LICENSE_3TIER_THE_PROCESS.md
- Patentes: https://github.com/Spagyria-space/the-process-part-b/blob/main/PATENTS.md
- Modelo base FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://nokeep.ai
