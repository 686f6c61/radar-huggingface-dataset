# Rumiii/Qwen4-35B-A3B-Supervise-GGUF

## Resumen

Qwen4-35B-A3B-Supervise-GGUF es la version cuantizada en formato GGUF de Qwen4-35B-A3B-Supervise, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) afinado para actuar como agente de terminal Linux e ingenieria de software. Lo publica el usuario Rumiii en Hugging Face como cuantizacion del modelo base Rumiii/Qwen4-35B-A3B-Supervise, que a su vez deriva de Qwen/Qwen4-35B-A3B. El modelo combina unos 35.000 millones de parametros regulares con una tabla n-gram de unos 20.000 millones de parametros (55.518.065.792 parametros totales segun los metadatos del Hub), de los cuales solo unos 3.000 millones estan activos por token.

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones listas para llama.cpp, Ollama y LM Studio, con soporte de contexto largo (1 millon de tokens segun la model card), entrada de imagenes mediante proyector multimodal, cabeza MTP para decodificacion especulativa y un enfoque explicito de defensa frente a inyeccion de prompts. El pipeline declarado es image-text-to-text y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla n-gram adicional y cabeza MTP |
| Parametros totales | 55.518.065.792 (35B regulares + ~20B de tabla n-gram) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; mmproj en BF16; MTP en Q8_0 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision y fichero MTP separado |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parametros regulares y unos 3.000 millones activos por token, al que se anade una tabla n-gram de unos 20.000 millones de parametros que se consulta por busqueda y puede permanecer en disco (SSD) sin cargarse en memoria. Incluye ademas una cabeza MTP (multi-token prediction) para decodificacion especulativa y un proyector multimodal (mmproj) que habilita la entrada de imagenes. Segun la model card, el modelo base fue afinado con el modo de razonamiento activado (thinking on) y sobre el dataset open-thoughts/OpenThoughts-Agent-SFT-10K, orientado a tareas de agente.

La model card indica que el modelo fue entrenado para tratar la salida de terminal, ficheros y logs como datos y no como ordenes, lo que apunta a un entrenamiento especifico en defensa frente a inyeccion de prompts. No se dispone de informacion sobre el numero total de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF la realiza Rumiii sobre el modelo base Qwen4-35B-A3B-Supervise.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), que la model card recomienda mantener activado.
- Agente de terminal Linux: ejecucion de comandos, lectura de resultados, comprobacion del propio trabajo y uso de bash.
- Ingenieria de software y tareas de tipo SWE-bench (segun las etiquetas del modelo).
- Soporte de tool calling y function calling, con salida estructurada en JSON.
- Razonamiento multi-paso y cadenas de pensamiento (chain-of-thought).
- Contexto largo de hasta 1 millon de tokens, adecuado para sesiones de agente extensas.
- Capacidades multimodales de vision mediante el proyector mmproj (entrada de imagenes).
- Defensa frente a inyeccion de prompts (prompt-injection-defense).
- Decodificacion especulativa mediante la cabeza MTP.
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Agente de terminal autonomo: el modelo puede inspeccionar el entorno, ejecutar comandos bash, leer la salida y verificar sus resultados en bucle, gracias a su entrenamiento especifico en tareas de terminal y a su contexto de 1M tokens.
- Automatizacion de DevOps: gestion de despliegues, diagnostico de logs y ejecucion de scripts en maquinas Linux, tratando la salida de terminal como datos no confiables para resistir inyeccion de prompts.
- Asistente de ingenieria de software: resolucion de issues y generacion de parches en repositorios, con soporte de tool calling para invocar herramientas de compilacion y pruebas.
- Pipelines de CI/CD: integracion como agente que ejecuta pruebas, interpreta fallos y propone correcciones, con salida JSON estructurada para encadenar con otras herramientas.
- Analisis de imagenes tecnicas: capturas de pantalla de terminales, diagramas de arquitectura o interfaces de error, procesadas mediante el proyector multimodal mmproj.
- Sesiones de agente de larga duracion: tareas que requieren mantener contexto extenso (hasta 1M tokens) con cuantizaciones Q5_K_M o Q8_0 para preservar la calidad del JSON estructurado.
- Despliegue local en estaciones de trabajo: ejecucion con llama.cpp, Ollama o LM Studio en equipos con GPU de consumo, aprovechando el offload de expertos a CPU y la tabla n-gram en SSD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del modelo mencionan terminal-bench, terminus-2 y swe-bench, pero la model card no incluye cifras numericas de evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card (con la tabla n-gram en SSD / con todo cargado):
  - Q2_K: ~18 GB / ~31 GB (24,7 GB en disco)
  - Q3_K_M: ~21 GB / ~35 GB (28,5 GB en disco)
  - IQ4_XS: ~22 GB / ~37 GB (30,7 GB en disco)
  - Q4_K_M: ~25 GB / ~42 GB (35,5 GB en disco)
  - Q5_K_M: ~28 GB / ~47 GB (40,4 GB en disco)
  - Q8_0: ~40 GB / ~65 GB (59,1 GB en disco)
- Proyector de vision mmproj BF16: 0,90 GB adicionales; cabeza MTP Q8_0: 2,0 GB adicionales.
- GPU recomendadas: no disponibles de forma explicita; por los tamanos, Q4_K_M con offload de expertos a CPU cabe en GPU de consumo de 24 GB (por ejemplo RTX 4090) combinando RAM del sistema, y las cuantizaciones mayores requieren GPU de 40-80 GB (A100, H100) o configuraciones con offload.
- Opciones de despliegue: llama.cpp (soporte de Qwen4 desde el PR #33626), Ollama (build que soporte la arquitectura Qwen4), LM Studio.
- Ajustes recomendados por la model card: `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` para mantener la tabla n-gram en disco; `--n-cpu-moe N` o `--cpu-moe` para offload de expertos a RAM; temperatura 1.0, top-p 0.95, top-k 20, min-p 0.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Supervise-GGUF | 55,5B totales (~3B activos) | 1M tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | ~35B regulares + tabla n-gram | no disponible | Apache 2.0 (segun modelo base) | Pesos completos en Hugging Face |
| Qwen4-35B-A3B-Supervise (sin cuantizar) | 55,5B totales (~3B activos) | 1M tokens | Apache 2.0 | Pesos completos en Hugging Face |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion agresiva (Q2_K, Q3_K_M) puede degradar la salida JSON estructurada; la model card recomienda Q5_K_M o Q8_0 para sesiones de agente largas.
- Requiere una version reciente de llama.cpp (PR #33626 o posterior); versiones antiguas fallan con error de arquitectura desconocida.
- Ollama necesita una build que soporte la arquitectura Qwen4.
- El modelo fue afinado con el modo de pensamiento activado; desactivarlo puede degradar el rendimiento.
- Las estimaciones de memoria de la model card son aproximadas y deben medirse en cada maquina.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base Qwen4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise-GGUF
- Pesos completos: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-10K
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Documentacion de Unsloth sobre Qwen4: https://unsloth.ai/docs/models/qwen4
