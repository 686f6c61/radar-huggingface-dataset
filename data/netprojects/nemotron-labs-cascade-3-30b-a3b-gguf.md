# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones activos por token. Emplea una arquitectura híbrida de 52 capas que combina 23 capas Mamba-2, 23 capas MoE con 128 expertos (6 activos) y 6 capas de atención, y está orientado a programación agéntica, uso de herramientas y razonamiento. Su ventana de contexto alcanza 1.000.000 de tokens.

Esta ficha corresponde a la redistribución en formato GGUF realizada por NetProjects (Paris Michalas), no afiliada a NVIDIA, a partir de los pesos BF16 de la revisión `69f8b672` del modelo original. La cuantización permite ejecutar el modelo con llama.cpp y aplicaciones derivadas en hardware de consumo, algo inviable con los pesos BF16 originales de unos 63 GB. La relevancia actual radica en que combina una ventana de contexto de un millón de tokens con un coste de inferencia de solo 3.000 millones de parámetros activos, lo que facilita tareas de agente sobre repositorios completos.

El repositorio ofrece cuatro cuantizaciones (Q8_0, Q5_K_M, Q4_K_XL e IQ4_NL) generadas con una matriz de importancia calculada sobre respuestas propias del modelo a prompts de código, agentes, depuración y matemáticas. La licencia es OpenMDW 1.1, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + atención (52 capas: 23 Mamba-2, 23 MoE, 6 atención) |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | ~3 B (MoE con 128 expertos, 6 activos) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Q8_0 (33,6 GB), Q5_K_M (26,0 GB), Q4_K_XL (22,8 GB), IQ4_NL (18,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con estado (SSM) y mezcla de expertos. De las 52 capas, 23 son Mamba-2 (atención lineal con estado recurrente), 23 son capas MoE con 128 expertos y 6 expertos activos por token, y 6 son capas de atención clásica. Las anchuras de entrada de expertos y atención son 2688, 1856 y 3712, valores que no son múltiplos de 256; por eso llama.cpp almacena esos pesos en formatos de 32 elementos (IQ4_NL, Q4_0, Q5_0, Q8_0), lo que explica que el archivo más pequeño razonable ronde los 18 GB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta redistribución no los incluye. La model card del autor de la cuantización sí documenta el proceso de cuantización: los archivos se generaron desde los pesos BF16 con una matriz de importancia (imatrix) calculada sobre las propias respuestas del modelo a prompts de código, agentes, depuración y matemáticas. El layout de tensores de Q4_K_XL sigue el UD-Q4_K_XL de Unsloth para Nemotron 3 Nano, aunque los pesos y la imatrix son propios de NetProjects.

La fidelidad frente al modelo BF16 se midió con `llama-perplexity` en fragmentos de 512 tokens, con divergencia KL y tasa de mismo token superior:

| Archivo | KL, respuestas propias | Mismo token superior, respuestas propias | KL, documentación | Mismo token superior, documentación |
|---|---|---|---|---|
| Q8_0 | 0,0063 | 97,9 % | 0,0132 | 95,2 % |
| Q5_K_M | 0,0132 | 96,9 % | 0,0312 | 92,5 % |
| Q4_K_XL | 0,0230 | 95,4 % | 0,0543 | 90,3 % |
| IQ4_NL | 0,0494 | 93,2 % | 0,1180 | 85,4 % |

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento activado por defecto (la respuesta comienza con razonamiento que termina en la etiqueta think); se puede desactivar en modo instruct.
- Programación agéntica: resolución de incidencias en repositorios, edición de código y depuración, según la orientación declarada del modelo (SWE Verified, SWE Pro V1, Terminal Bench 2.1, NL2Repo).
- Uso de herramientas y function calling mediante el formato XML `qwen3_coder`, gestionado por `--jinja` en llama.cpp.
- Razonamiento matemático y de conocimiento científico evaluado en AIME26 y GPQA-Diamond.
- Contexto largo de hasta 1.000.000 de tokens, adecuado para repositorios completos y conversaciones multi-turno extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir el árbol de ficheros y el historial de un proyecto gracias a su contexto de 1.000.000 de tokens, localizar el fallo y proponer un parche, un escenario alineado con su puntuación en SWE Verified (75,7).
- Asistente de terminal y operaciones: con Terminal Bench 2.1 en 85,3, es adecuado para agentes que ejecutan comandos, interpretan la salida y encadenan pasos de depuración en entornos de CI/CD.
- Generación de código a partir de especificaciones en lenguaje natural: NL2Repo (55,6) indica capacidad para construir proyectos completos desde una descripción, útil en prototipado rápido.
- Agentes de larga duración con memoria de contexto: la ventana de un millón de tokens permite mantener el estado de tareas multi-paso sin resúmenes agresivos, reduciendo la pérdida de información en flujos de trabajo prolongados.
- Automatización de análisis matemático y científico: AIME26 (93,8) y GPQA-Diamond (84,8) lo hacen apto para asistencia en problemas cuantitativos, con el modo de pensamiento activado para mejorar la precisión.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_XL (22,8 GB) e IQ4_NL (18,0 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB o en configuraciones con memoria unificada, con una pérdida de fidelidad acotada (KL de 0,0230 y 0,0494 respectivamente).
- Servidor de inferencia ligero con llama-server: el comando `llama-server -hf netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF:Q5_K_M --jinja -c 65536` habilita un endpoint compatible con clientes de chat y tool calling.

## Benchmarks y rendimiento

Los datos proceden de la model card de NVIDIA para el modelo BF16, no de los archivos GGUF:

| Benchmark | Cascade-3-30B-A3B |
|---|---|
| SWE Verified | 75,7 |
| SWE Pro V1 | 59,4 |
| Terminal Bench 2.1 | 85,3 |
| NL2Repo | 55,6 |
| LiveCodeBench v6 | 84,2 |
| AIME26 | 93,8 |
| GPQA-Diamond | 84,8 |

No se han publicado resultados de benchmarks de los archivos GGUF en la información disponible; solo se documenta la fidelidad frente a BF16 mediante divergencia KL y tasa de coincidencia de token superior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB (IQ4_NL), 22,8 GB (Q4_K_XL), 26,0 GB (Q5_K_M) y 33,6 GB (Q8_0), más la memoria de la caché KV para el contexto configurado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_XL o IQ4_NL con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 o similares de 24 GB con IQ4_NL o Q4_K_XL; en GPUs de 16 GB no cabe ninguna de las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp y llama-server (soporte nativo de `nemotron_h_moe`), así como aplicaciones construidas sobre llama.cpp; no se mencionan otros motores en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de contexto: el ejemplo de la model card usa `-c 65536`; el contexto de 1.000.000 de tokens requiere memoria KV muy superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF) | ~31,6 B totales / ~3 B activos | 1.000.000 | OpenMDW 1.1 | Hugging Face (netprojects) |
| Nemotron-3-Nano-30B-A3B | no disponible | no disponible | no disponible | Hugging Face (unsloth, GGUF) |
| Alternativas de ~30 B MoE | no disponible | no disponible | no disponible | no disponible |

La model card menciona que el layout de Q4_K_XL sigue el de Unsloth para Nemotron 3 Nano, pero no se proporcionan especificaciones ni resultados de ese modelo en la información disponible, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia: OpenMDW 1.1; es necesario revisar el texto completo en openmdw.ai para confirmar las condiciones de uso comercial y de redistribución.
- Los archivos GGUF son una redistribución de terceros (NetProjects), no afiliada a NVIDIA; la responsabilidad de la cuantización recae en el autor de la réplica.
- Las cuantizaciones de 4 bits pierden fidelidad medible: IQ4_NL baja la coincidencia de token superior al 85,4 % en documentación técnica, lo que puede degradar tareas sensibles a la precisión.
- Las anchuras de capa no múltiplos de 256 obligan a formatos de 32 elementos en llama.cpp, lo que eleva el tamaño mínimo a unos 18 GB.
- El modo de pensamiento está activado por defecto y consume tokens de salida; desactivarlo con `--chat-template-kwargs '{"enable_thinking":false}'` en modo instruct.
- Para tool calling se requiere `--jinja` y el formato XML `qwen3_coder`; no se garantiza compatibilidad con otros esquemas de función.
- El contexto de 1.000.000 de tokens no es práctico en hardware de consumo por el tamaño de la caché KV; la model card de la cuantización ejemplifica con 65.536 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
- GGUF de referencia de Unsloth (Nemotron 3 Nano): https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
