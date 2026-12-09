# s1mply-parad0x1cal/Qwen4-35B-A3B-IDP-PDX

## Resumen

Qwen4-35B-A3B-IDP-PDX es una conversión del modelo base Qwen/Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba Cloud) a un contenedor propietario denominado `.pdx v2`, empaquetado por el usuario s1mply-parad0x1cal bajo el ecosistema Paradox Engine. No se trata de un fine-tune de pesos en el sentido tradicional, sino de una imagen de inferencia estática ("static-arena") que requiere el runtime `paradox-run` (versión `>=0.5.1`) para ejecutarse. El objetivo declarado es permitir inferencia de un modelo de 35B parámetros con arquitectura MoE (3B activos, según el sufijo A3B) en una GPU de consumo de 16 GiB, concretamente una RX 6900 XT, manteniendo un contexto de 65.536 tokens.

La relevancia de esta ficha radica en que el artefacto no es compatible con las herramientas estándar del ecosistema (llama.cpp, Ollama, LM Studio, Transformers, vLLM), lo que lo convierte en un caso singular de empaquetado alternativo con cuantización propia (denominada B2_PDXE_Q6 en el sidecar Engram) y optimizaciones específicas de memoria. El repositorio ocupa 29,1 GB, combinando un contenedor `.pdx` de 12.418.711.552 bytes con un sidecar `.pdxe` de 16.640.376.832 bytes.

La información disponible proviene exclusivamente de la model card del autor y de los metadatos de Hugging Face; no hay datos publicados sobre el dataset de entrenamiento del modelo base ni sobre evaluación estándar en benchmarks académicos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según sufijo A3B del modelo base) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | B2_PDXE_Q6 (formato propietario del sidecar Engram); no compatible con GGUF/AWQ/GPTQ estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (contenedor propietario) + `.pdxe` (sidecar Engram) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts, con 35B parámetros totales y 3B activos por token, según se deduce de la nomenclatura. La model card del artefacto `.pdx` no aporta detalles adicionales sobre la arquitectura interna, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica del modelo base en la información proporcionada.

Lo que sí documenta la model card es la innovación del empaquetado: un contenedor `.pdx v2` de arena estática de 64K en una sola GPU, con un sidecar Engram `B2_PDXE_Q6` mapeado en host (16,6 GB, 0 B de delta GTT). El sistema reporta métricas de calidad de cuantización: 0,05954 nats de KL medio y 0,00050 nats de KL mediano, así como una aceptación MTP (multi-token prediction) de 4,508 sobre 6,0. Además, soporta los modos `reasoning_effort` `off|low|high|xhigh` y `preserve_thinking`, lo que sugiere que el modelo base incorpora modos de razonamiento configurables y etiquetas think preservables.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) y preservación de etiquetas think.
- Decodificación especulativa mediante multi-token prediction (MTP) con aceptación reportada de 4,508/6,0.
- Inferencia con contexto largo de hasta 65.536 tokens en una GPU de 16 GiB.
- Reutilización de prefijo QSA/GDN reportada en `>= 99,1%` para cargas estocásticas en modo `--serve`.
- Soporte de modo `--coexist` para convivencia con otras cargas en la misma GPU.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque los modos de razonamiento y MTP son compatibles con flujos multi-paso.

## Casos de uso

- Inferencia local en GPU de consumo: el caso de uso central del artefacto es ejecutar un MoE de 35B (3B activos) en una RX 6900 XT de 16 GiB con contexto de 65.536 tokens, algo que los formatos estándar no permiten a esa resolución de memoria. Adecuado para desarrolladores con hardware AMD de gama alta que quieran probar modelos grandes sin depender de la nube.
- Experimentación con modos de razonamiento: los modos `off|low|high|xhigh` permiten ajustar el coste computacional por consulta, útil para comparar calidad frente a latencia en tareas de razonamiento matemático o lógico.
- Procesamiento de documentos largos: con 65.536 tokens de contexto, el modelo puede ingerir contratos, informes o bases de código extensas en una sola pasada, siempre que el runtime `paradox-run` esté disponible.
- Investigación en cuantización: las métricas de KL reportadas (0,05954 nats medio, 0,00050 nats mediano) permiten estudiar el impacto de la cuantización B2_PDXE_Q6 frente al modelo base en flotante, un caso de interés para quienes investigan técnicas de compresión.
- Servicio de inferencia con reutilización de prefijo: el modo `--serve` con reutilización QSA/GDN `>= 99,1%` es adecuado para aplicaciones con prompts de sistema largos y repetidos, como asistentes con instrucciones extensas.
- Benchmarking de decodificación especulativa: la aceptación MTP de 4,508/6,0 y los throughputs medidos (hasta 241,6 tok/s en modo estocástico no-thinking a 64K) permiten evaluar el rendimiento de MTP en hardware de consumo.
- Despliegue con convivencia de cargas: el modo `--coexist` con arena estática de 5,17 GiB y gráficos CUDA capturados permite compartir GPU con otras tareas, útil en estaciones de trabajo.

## Benchmarks y rendimiento

La model card reporta métricas de rendimiento de inferencia (no benchmarks académicos como MMLU o HumanEval) medidas sobre RX 6900 XT de 16 GiB:

| Contexto | pp512 | Greedy K=0 | Greedy Hot K=6 | Energía Hot K=6 | Estocástico (64K --serve) |
|---:|---:|---:|---:|---:|---|
| 4.096 | 543,84 tok/s | 84,32 tok/s | 127,06 tok/s | 1,5371 J/tok | Thinking (T=1,0): 174,26 tok/s |
| 32.768 | 534,87 tok/s | 82,07 tok/s | 123,58 tok/s | 1,5958 J/tok | Non-Thinking (T=0,7): 241,6 tok/s |
| 65.536 | 523,53 tok/s | 79,54 tok/s | 148,89 tok/s | 1,3398 J/tok | (>= 99,1% QSA/GDN prefix reuse) |

Métricas de calidad de cuantización: KL medio 0,05954 nats, KL mediano 0,00050 nats, aceptación MTP 4,508/6,0.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor `.pdx` ocupa 12.418.711.552 bytes (aproximadamente 11,6 GiB) y el sidecar `.pdxe` 16.640.376.832 bytes (aproximadamente 15,5 GiB). La arena estática declarada es de 13.675.626.496 bytes (aproximadamente 12,7 GiB), y el worker residente en modo `--coexist` ocupa 5,17 GiB.
- GPU validadas: RX 6900 XT de 16 GiB (plataforma principal reportada); GTX 1070 FE (`sm_61`) bajo driver NVIDIA 580.196.07 para el modo `--coexist` con consumo idle de 4,894 W.
- Cabe en GPU de consumo: sí, según la model card, en RX 6900 XT de 16 GiB con contexto de 65.536 tokens.
- Opciones de despliegue: exclusivamente `paradox-run` (versión `>=0.5.1`) junto con `paradox-probe v0.2.1` para verificación y cualificación. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni Transformers.
- Latencia y throughput: ver tabla de benchmarks; el throughput en decodificación greedy varía entre 79,54 y 84,32 tok/s según contexto, y en modo Hot K=6 entre 123,58 y 148,89 tok/s. El consumo energético se sitúa entre 1,3398 y 1,5958 J/tok.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks académicos ni comparaciones con otros modelos, y el formato `.pdx` es propietario, lo que impide una comparación directa con alternativas en GGUF o safetensors. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B sería el punto de comparación natural, pero no se dispone de sus especificaciones detalladas en esta información.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estándar: no funciona en llama.cpp, Ollama, LM Studio, Transformers ni vLLM. Requiere el runtime propietario `paradox-run >=0.5.1`.
- Dependencia de un único mantenedor (s1mply-parad0x1cal): 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Sin benchmarks académicos publicados: las métricas reportadas son de inferencia (throughput, KL, MTP), no de calidad en tareas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, con obligación de conservar `LICENSE` y `NOTICE` según la model card.
- El proceso de verificación requiere descargar una revisión concreta mediante `jq` sobre `manifests/models.json` y comprobar `SHA256SUMS`; un fallo en este paso invalida la integridad del contenedor.
- El ajuste de consumo en reposo bajo drivers 590+ puede requerir variables de entorno externas (`CUDA_DISABLE_PERF_BOOST=1`, `CUDA_DROP_TO_IDLE=1000`), lo que añade complejidad operativa.
- La fecha de creación (2026-12-09) y la naturaleza del artefacto sugieren que se trata de un experimento de empaquetado más que de un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen4-35B-A3B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio paradox-engine (referenciado en la model card para `docs/power-tuning.md`): no disponible como URL directa en la información proporcionada.
