# Prometheus-Project/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

`DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` es una coleccion de cuantizaciones GGUF (generadas por mradermacher) del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un modelo de lenguaje de aproximadamente 9.200 millones de parametros construido sobre la arquitectura Qwen 3.5 y destilado a partir de DeepSeek V4 Pro. El repositorio lo publica la organizacion Prometheus-Project y esta orientado a inferencia local en transformers, llama.cpp y servidores compatibles con text-generation-inference.

El modelo se presenta como una variante "uncensored" / "abliterated" (etiquetas heretic, decensored, abliterated) que elimina o reduce los mecanismos de rechazo del modelo base, manteniendo capacidades de razonamiento, matematicas, STEM, tool use y function calling. Su pipeline de entrenamiento combina destilacion, SFT, RL (GSPO) y multi-token prediction (MTP), segun las etiquetas del repositorio. Soporta seis idiomas: ingles, chino, coreano, japones, espanol y ruso.

La relevancia practica radica en que ofrece un modelo de ~9B con capacidades de razonamiento y uso de herramientas en un formato GGUF cuantizado (desde 4,0 GB en Q2_K hasta 18,5 GB en f16), lo que permite ejecutarlo en GPUs de consumo y estaciones de trabajo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (etiqueta `qwen3_5`); detalles de capas y atencion no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 (multimodal) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Qwen 3.5, con 9.197.093.888 parametros totales y pesos completos en el Hub. El repositorio incluye archivos `mmproj` (Q8_0 y f16), lo que indica soporte multimodal en el modelo base, aunque la model card no detalla la naturaleza exacta de las modalidades (vision u otras).

Las etiquetas del repositorio documentan un pipeline de entrenamiento que incluye destilacion desde DeepSeek V4 Pro, SFT (supervised fine-tuning), RL con GSPO (Group Sequence Policy Optimization), y MTP (multi-token prediction). Tambien aparece la etiqueta `unsloth`, lo que sugiere que el fine-tuning se realizo con el framework Unsloth. La variante "heretic" / "abliterated" implica una intervencion de abliteracion para reducir los rechazos del modelo. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiqueta `reasoning`).
- Matematicas y tareas STEM (etiquetas `math`, `stem`).
- Tool calling y function calling (etiquetas `tool-use`, `function-calling`).
- Razonamiento multi-paso y uso de herramientas en modo agente.
- Capacidades multilingues en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Modo de razonamiento explicito (etiquetas think, segun la etiqueta `reasoning`).
- Soporte multimodal indicado por los archivos `mmproj` (modalidad concreta no disponible).
- Variante "uncensored" orientada a reducir rechazos en contenido sensible.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre seis idiomas (en, zh, ko, ja, es, ru) y puede gestionar conversaciones multi-turno; la longitud de contexto no esta documentada, por lo que conviene validarla antes de desplegar en produccion.
- Generacion y asistencia de codigo con tool calling: las etiquetas `tool-use` y `function-calling` permiten integrarlo en pipelines que invocan APIs o ejecutan funciones, por ejemplo en asistentes de IDE o revision de codigo.
- Razonamiento matematico y STEM: las etiquetas `math` y `stem` y el entrenamiento por destilacion desde DeepSeek V4 Pro lo hacen adecuado para tutoria o resolucion asistida de problemas tecnicos.
- Agentes autonomos multi-paso: el soporte de razonamiento y function calling permite construir agentes que planifican y ejecutan acciones encadenadas.
- Inferencia local en estaciones de trabajo: las cuantizaciones GGUF (Q4_K_M de 5,9 GB, Q5_K_M de 6,7 GB) permiten ejecutarlo en GPUs de consumo con llama.cpp u Ollama.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la abliteracion en el comportamiento de rechazo y la calidad del razonamiento en modelos de ~9B.
- Procesamiento de documentos en varios idiomas: con soporte para espanol, ruso, chino, japones y coreano, puede usarse en tareas de resumen o extraccion multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~4,0 GB (Q2_K), ~5,6-5,9 GB (Q4_K_S / Q4_K_M), ~6,6-6,7 GB (Q5_K_S / Q5_K_M), ~7,7 GB (Q6_K), ~9,9 GB (Q8_0), ~18,5 GB (f16). Anadir VRAM adicional para la cache KV segun la longitud de contexto, que no esta documentada.
- Archivos multimodales `mmproj`: 0,7 GB (Q8_0) y 1,0 GB (f16) adicionales si se usa la modalidad multimodal.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB o mas de VRAM; Q8_0 requiere ~10 GB; f16 requiere ~19 GB.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 6-8 GB; Q6_K y Q8_0 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (etiqueta `text-generation-inference`), transformers, y servidores compatibles con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | ~9,2B | no disponible | Apache 2.0 | GGUF en HF |
| Modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9,2B | no disponible | Apache 2.0 | HF (transformers) |
| Alternativas de ~9B de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- La variante "uncensored" / "abliterated" reduce los rechazos del modelo, lo que puede aumentar el riesgo de generar contenido sensible, sesgado o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues que dependan de ventanas largas.
- La modalidad multimodal (archivos `mmproj`) no esta descrita; su comportamiento y calidad no estan documentados.
- La abliteracion puede degradar la calidad del razonamiento y la adherencia a instrucciones en comparacion con el modelo base; no hay evaluaciones publicadas que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion pueden introducir obligaciones o riesgos adicionales no detallados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- La fecha de creacion (2026-12-15) y la ausencia de benchmarks publicados hacen recomendable validar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Prometheus-Project/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
