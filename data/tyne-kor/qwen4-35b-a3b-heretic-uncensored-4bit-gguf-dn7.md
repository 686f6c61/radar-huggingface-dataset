# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7 es una cuantizacion GGUF de 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B de Qwen, modificado mediante la herramienta Heretic ARA para reducir sustancialmente las negativas a responder (abliteration). Lo publica el usuario Tyne-kor como sucesor de su release de diciembre de 2026, y esta pensado para ejecutarse en una GPU junto con RAM del sistema, con un peso de ficheros principales de 35,18 GB.

El modelo parte de la arquitectura MoE (Mixture of Experts) de Qwen4-35B-A3B, con 35B de parametros totales y 3B activos por token, y conserva la capacidad vision-language (pipeline image-text-to-text) del modelo original. La edicion con Heretic reduce las frases de rechazo de 88 a 7 sobre 100 prompts daninos, con una divergencia KL media de 0,029 / 0,028 / 0,027 respecto al original en tres posiciones de la respuesta.

Es relevante porque ofrece una alternativa sin filtros de rechazo manteniendo la estructura y capacidades del modelo base, con un proceso de seleccion mas estricto que el release anterior (tres limites de KL independientes y menos matrices de pesos modificadas), y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), vision-language; tipo transformer no detallado en la informacion disponible |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit (Q4_K_M); el autor menciona tambien 2-bit GGUF, Basalt NVFP4 y Basalt MXFP8 en el release |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint BF16 base en safetensors no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M de un checkpoint BF16 de Qwen4-35B-A3B modificado con Heretic 2.1.0 (ARA). Heretic aplica una edicion tipo LoRA (rank 24, capas 20-38, 19 capas) sobre las matrices de pesos originales, fusionada antes de la cuantizacion. La arquitectura subyacente es MoE con 35B de parametros totales y 3B activos, y mantiene la modalidad vision-language del modelo base Qwen4-35B-A3B.

El proceso de seleccion de la edicion realizo 319 trials de busqueda en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales con el modo thinking desactivado. Los criterios exigian tres limites de KL independientes (inicio, medio y fin de la respuesta, cada uno por debajo de 0,04) y como maximo 10 rechazos sobre 100 prompts daninos. La edicion final modifica 32 matrices de pesos (23,8% menos que el release anterior) y reduce las frases de rechazo de 88 a 7 sobre 100 prompts. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline conversational, endpoints_compatible).
- Capacidad vision-language: procesamiento de imagen y texto (image-text-to-text).
- Razonamiento con modo thinking (las mediciones de rechazo se hicieron con thinking desactivado; el modelo soporta etiquetas think).
- Reduccion sustancial de negativas a responder (abliteration / uncensored), con 7 rechazos sobre 100 prompts daninos en las pruebas del autor.
- Soporte multilingue limitado a en y ko.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no establecido; el autor indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes queda por establecer mediante uso practico.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene la arquitectura MoE del base Qwen4-35B-A3B con 3B activos, lo que permite inferencia eficiente en GPU; puede integrarse en pipelines de CI/CD para generacion y revision de codigo, aunque la estabilidad en codigo queda por validar segun el autor.
- Atencion al cliente automatizada: el pipeline conversational y la compatibilidad con endpoints permiten gestionar conversaciones multi-turno; la longitud de contexto no esta disponible, por lo que habria que validarla antes de desplegar.
- Analisis de imagenes y documentos: la modalidad image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio de abliteration con control de divergencia KL (0,029 / 0,028 / 0,027), util para estudiar el equilibrio entre utilidad y rechazo.
- Generacion de contenido creativo sin filtros: la reduccion de rechazos (7/100 frente a 88/100 del original) lo hace adecuado para tareas creativas donde el modelo base rechaza peticiones legitimas.
- Despliegue local en estaciones de trabajo: el formato GGUF Q4_K_M (35,18 GB) permite ejecutarlo con llama.cpp en una GPU consumer de gama alta junto con RAM del sistema, sin necesidad de infraestructura de datacenter.
- Asistentes multilingues en y ko: el soporte de ingles y coreano permite desplegarlo en aplicaciones para esos mercados.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definicion) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,0269 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ejecutaron otros benchmarks y que las cifras no se volvieron a medir sobre los ficheros fusionados o cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el 4-bit GGUF (35,18 GB de ficheros principales) esta pensado para una GPU junto con RAM del sistema; no se detalla el reparto exacto entre VRAM y RAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el tamano de 35,18 GB excede la VRAM de la mayoria de GPU consumer, por lo que el autor asume uso combinado con RAM del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF con imatrix), endpoints compatibles; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts daninos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 88 / 100 | Apache 2.0 | Hugging Face |
| Este modelo (Dn7, 4-bit GGUF) | 35B totales / 3B activos | no disponible | 7 / 100 | Apache 2.0 | Hugging Face |
| Release anterior (trial 78, dic. 2026) | 35B totales / 3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face |

Comparado con el release anterior, este modelo modifica menos matrices de pesos (32 frente a 42), usa un LoRA de menor rango (24 frente a 50) y aplica tres controles de KL en lugar de uno, a costa de dos rechazos adicionales (7 frente a 5). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero puede degradar la calidad en tareas que dependen de las capas modificadas; el autor indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes queda por establecer.
- Las mediciones de rechazo y KL se hicieron sobre el modelo BF16 editado antes de fusionar y cuantizar, y no se repitieron sobre los ficheros GGUF finales.
- La cuantizacion Q4_K_M introduce perdida adicional de precision respecto al BF16.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo sin censura, puede generar contenido danino o inexacto sin advertir.
- Soporte de idiomas limitado a en y ko; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y conviene revisar la licencia del modelo base (enlazada en la model card).
- Longitud de contexto no disponible, lo que impide planificar despliegues que requieran ventanas largas.
- El modelo incluye un aviso sobre la muerte del creador de Heretic (Philipp Emanuel Weidmann) en noviembre de 2026; no afecta tecnicamente al uso, pero es contexto del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7
- Checkpoint BF16 base: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Release anterior Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
