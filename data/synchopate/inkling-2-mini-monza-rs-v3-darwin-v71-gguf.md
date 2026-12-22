# Synchopate/Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF

## Resumen

Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF es un checkpoint cuantizado en formato GGUF publicado por el usuario Synchopate, derivado de `Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF` y, en ultima instancia, de `thinkingmachines/Inkling-2-Mini`. Se trata de una variante "Darwin Reverse Engineering (Frozen)" que compila en pesos GGUF estandar la competencia de ingenieria inversa de binarios aprendida por el modelo Darwin v7.1, de modo que pueda ejecutarse sin hooks ni codigo propietario.

El modelo emplea una arquitectura MoE con transformer "looped" (24 capas fisicas, 48 logicas), con 26.070.385.152 parametros fisicos y 3,4B activos por token. El archivo principal pesa 18,20 GiB (19.538.982.272 bytes) y esta pensado para ejecutarse en hosts CPU con 24-32 GB de RAM, Macs Apple Silicon con 24 GB o superiores, o GPUs con 24 GB de VRAM. La licencia es Apache 2.0 y los idiomas declarados son ingles e italiano.

Su relevancia radica en que permite verificar de forma independiente el comportamiento de Darwin v7.1 sobre tareas de reparacion de binarios (conjunto OOD-454) usando software estandar como `llama.cpp`, Ollama o LM Studio, sin necesidad del runtime propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer "looped" (24 capas fisicas / 48 logicas) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 3,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (snapshot concreto de 18,20 GiB; no se detalla el esquema exacto de cuantizacion) |
| Idiomas soportados | en, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas repetidas ("looped-transformer") y mezcla de expertos (MoE): 24 capas fisicas que se recorren formando 48 capas logicas, con 3,4B parametros activos por token sobre un total de 26,07B. El modelo base es `thinkingmachines/Inkling-2-Mini`, sobre el que Synchopate aplico su variante Monza-RS v3 y, posteriormente, el ajuste Darwin v7.1.

Darwin v7.1 se describe como una actualizacion de aprendizaje continuo con backbone congelado de menos del 0,05% de los parametros (aproximadamente 22 MB). En esta release ese ajuste se ha "compilado" directamente en pesos GGUF estandar, de forma que el comportamiento aprendido queda embebido sin tensores adicionales ni hooks de inferencia. El autor declara que el motor de aprendizaje continuo, el pipeline de entrenamiento y el compilador siguen siendo propietarios; solo se publican los pesos resultantes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Razonamiento y reparacion de codigo orientada a ingenieria inversa de binarios (tareas CEGAR de dos turnos con oraculo diferencial `clang` ASan/UBSan).
- Reparacion "single-shot" y en dos turnos sobre tareas del conjunto OOD-454.
- Capacidades generales de QA, generacion y control evaluadas en el subconjunto General-36 (QA20 + GEN10 + CTRL6).
- Inferencia en CPU y en configuraciones hibridas mediante `llama-modchip v4.2.0`, y en stock `llama.cpp`, Ollama y LM Studio sin hooks.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo "thinking" explicito.

## Casos de uso

- Verificacion reproducible de resultados de investigacion: un revisor puede descargar el GGUF y ejecutar las 21 tareas discordantes del conjunto OOD-454 en `llama-server` estandar para comprobar los 15/21 de reparacion ciega reportados por el autor.
- Reparacion automatizada de fallos en codigo C/C++: el modelo puede usarse en pipelines que reciben un binario o fuente con un fallo detectado por ASan/UBSan y proponer un parche en dos turnos de refinamiento.
- Analisis de regresiones en herramientas de ingenieria inversa: comparar el comportamiento del modelo frente a la version base Monza-RS v3 sobre tareas concretas para decidir si conviene desplegar la variante Darwin.
- Asistente conversacional bilingue (ingles/italiano) en entornos con recursos limitados: al caber en 24 GB de RAM/VRAM, puede servir como chatbot local en equipos de desarrollo sin GPU dedicada.
- Evaluacion comparativa de tecnicas de aprendizaje continuo: usar el checkpoint como referencia congelada para medir el efecto de ajustes con backbone congelado frente a LoRA o fine-tuning completo.
- Despliegue en CPU para entornos aislados: al ejecutarse con `llama.cpp` en CPU y sin dependencias propietarias, encaja en entornos air-gapped donde no se permite instalar runtimes personalizados.
- Integracion en flujos de CI para analisis estatico asistido: el modelo puede generar hipotesis de reparacion sobre fallos de compilacion o de sanitizers antes de pasar a revision humana.

## Benchmarks y rendimiento

| Subconjunto | Monza-RS v3 Base (GGUF stock) | Darwin v7.1 Raw Hook (scorecard certificado) | Darwin Reverse Engineering (Frozen, sin hooks) |
|---|---:|---:|---:|
| General-36 (QA20 + GEN10 + CTRL6) | 36/36 | 36/36 | 36/36 (20/20, 10/10, 6/6 C11) |
| OOD-454 Discordant-21: reparacion ciega (CG) | 6/21 (28,6%) | 15/21 (71,4%) | 15/21 (71,4%) |
| OOD-454 Discordant-21: single-shot Pass 1 (1P) | 3/21 (14,3%) | 8/21 (38,1%) | 12/21 (57,1%) |
| Tamano en disco | 14,34 GiB | 14,34 GiB + ~22 MB | 18,20 GiB (19.538.982.272 B) |

Nota del autor: no se han reejecutado las 433 tareas concordantes restantes del conjunto OOD-454 sobre este GGUF compilado, por lo que no se reclama un 434/454 recertificado de forma independiente. El scorecard original de Darwin v7.1 reporta 434/454 en reparacion ciega de dos turnos frente a 429/454 de Rosetta rank-32 LoRA GRPO (p = 0,3593) y 425/454 de Monza Base congelado.

## Requisitos de hardware

- VRAM/RAM estimada: 18,20 GiB en disco; se recomienda un minimo de 24 GB de RAM o VRAM para cargar el modelo, con margen para la cache KV (que crece con el contexto).
- Hosts CPU: 24-32 GB de RAM.
- Apple Silicon: Macs con 24 GB o mas de memoria unificada.
- GPUs: 24 GB de VRAM o superiores (el autor menciona esta franja; no especifica modelos concretos como A100, H100 o RTX 4090).
- Consumer GPU: no se confirma en la informacion disponible si cabe en GPUs de consumo de 24 GB; el autor solo indica "24 GB de VRAM o superiores".
- Despliegue: `llama.cpp` (b12604+), `llama-server`, Ollama, LM Studio, CUDA, Metal, Vulkan; aceleracion en CPU o configuraciones hibridas con `llama-modchip v4.2.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-454 (reparacion ciega) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF (este) | 26,07B totales / 3,4B activos | no disponible | 15/21 en Discordant-21 (36/36 General-36) | Apache 2.0 | GGUF publico en Hugging Face |
| Inkling-2-Mini-Monza-RS-v3-GGUF (base) | 26,07B totales / 3,4B activos | no disponible | 6/21 en Discordant-21 (36/36 General-36) | Apache 2.0 | GGUF publico |
| Darwin v7.1 (raw hook, propietario) | 26,07B totales / 3,4B activos + ~22 MB | no disponible | 15/21 en Discordant-21 (certificado 434/454 en suite completa) | Apache 2.0 (pesos); runtime propietario | Requiere runtime propietario |
| Rosetta rank-32 LoRA GRPO | no disponible | no disponible | 429/454 en suite completa | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no ha reejecutado las 433 tareas concordantes del conjunto OOD-454 sobre el GGUF compilado; la cifra de 434/454 corresponde al scorecard original de Darwin v7.1 con hooks, no a este archivo.
- No se detalla el esquema exacto de cuantizacion dentro del GGUF de 18,20 GiB, por lo que puede haber perdida de precision respecto al modelo en precision completa.
- El modelo solo declara soporte para ingles e italiano; no hay informacion sobre otros idiomas.
- La longitud de contexto no esta documentada; el autor advierte de que contextos largos incrementan el consumo de memoria de la cache KV.
- El comportamiento de ingenieria inversa se ha medido con un oraculo concreto (`clang` ASan/UBSan) y un harness especifico; la generalizacion a otros dominios o compiladores no esta verificada.
- El pipeline de entrenamiento y el compilador de Darwin siguen siendo propietarios, lo que limita la reproducibilidad del proceso de ajuste (aunque no de la inferencia).
- Riesgo de alucinacion en tareas de generacion de parches fuera del dominio OOD-454: no hay evaluaciones publicadas en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF
- Modelo base GGUF: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scorecard OOD-454 y verificador SHA-256: https://github.com/synchopate/darwin-ood454-scorecard
- Runtime llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip
- Notebook de Colab: https://colab.research.google.com/github/synchopate/llama-modchip/blob/main/notebooks/darwin_re_frozen_colab.ipynb
