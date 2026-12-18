# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7 es una version modificada del modelo Qwen4-35B-A3B de Qwen, en la que se han reducido de forma sustancial los rechazos (refusals) mediante la herramienta Heretic 2.1.0 (ARA) aplicada sobre los pesos BF16 originales. El resultado se ha empaquetado para el motor de inferencia Basalt con expertos cuantizados a 8 bits en formato MXFP8. El autor del repositorio es Tyne-kor, y la licencia declarada es Apache 2.0, heredada del modelo base.

La modificacion se caracteriza por ser selectiva: se han alterado 32 matrices de pesos mediante adaptadores LoRA de rango 24 en 19 capas (20-38), frente a las 42 matrices y rango 50 en 23 capas de la version anterior de diciembre de 2026. La seleccion del checkpoint final (denominado Dn7, donde 7 indica cuantos de 100 prompts daninos siguen siendo rechazados) se realizo entre 319 ensayos de busqueda, exigiendo que la divergencia KL respecto al modelo original permaneciera por debajo de 0,04 en tres posiciones distintas de la respuesta (inicio, mitad y final).

El modelo es relevante en el contexto de despliegues que requieren menos restricciones de contenido manteniendo el comportamiento del modelo base en tareas generales, y ofrece una variante cuantizada a 8 bits MXFP8 pensada para el motor Basalt, con un tamano de repositorio de 61,9 GB. No obstante, no se han publicado benchmarks estandar de rendimiento (MMLU, HumanEval, etc.) ni evaluaciones de capacidades tras la fusion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, segun tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MXFP8 (este repo); el autor publica tambien 2-bit GGUF, 4-bit GGUF y Basalt NVFP4 en otros repositorios |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (motor propietario); repo de 61,9 GB |
| Libreria | basalt |
| Pipeline | image-text-to-text (vision-language) |
| Modelo base | Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7 |
| Descargas / likes | 41 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos por token, segun la nomenclatura del modelo base. Sobre los pesos BF16 originales se aplico Heretic 2.1.0 (ARA), una tecnica de edicion de pesos orientada a reducir rechazos sin reentrenamiento completo. La edicion consistio en adaptadores LoRA de rango 24 aplicados en 19 capas (20-38), modificando 32 matrices de pesos. La seleccion del checkpoint final se realizo entre 319 ensayos de busqueda en diez estudios con configuraciones distintas, de los cuales nueve cumplieron los criterios finales con el modo thinking desactivado.

Los criterios de seleccion exigieron que la divergencia KL entre el modelo original y el editado, medida en nats sobre 100 prompts inofensivos, fuera inferior a 0,04 en tres posiciones de la respuesta (inicio, mitad y final), y que como maximo 10 de los 100 prompts daninos fueran rechazados. Los valores obtenidos fueron 0,0292 (inicio), 0,0280 (mitad) y 0,0269 (final), con 7 rechazos sobre 100 en los prompts daninos (frente a 88 del modelo original). Estas mediciones se realizaron sobre el modelo BF16 editado antes de la fusion y la cuantizacion. La cuantizacion a 8 bits MXFP8 se realizo con el conversor oficial de Basalt v0.7.2, con verificacion de integridad de ficheros. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades de vision-lenguaje (pipeline image-text-to-text), segun el pipeline declarado y los tags vision-language.
- Razonamiento y modo thinking: el modelo base lo soporta; las mediciones de rechazo se realizaron con thinking desactivado.
- Reduccion sustancial de rechazos: 7 de 100 prompts daninos rechazados frente a 88 del original, segun mediciones del autor en fase de busqueda.
- Soporte multilingue limitado a ingles y coreano (en, ko).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes "queda por establecer mediante uso practico".

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la edicion de pesos (Heretic ARA) sobre la tasa de rechazos y la divergencia KL respecto al original, con metricas documentadas (7/100 rechazos, KL ~0,027-0,029).
- Evaluacion de cuantizacion MXFP8 en motores Basalt: util para medir el impacto de la cuantizacion a 8 bits en un MoE de 35B/3B activos dentro del ecosistema Basalt v0.7.2.
- Despliegue en entornos donde se requiere menor tasa de rechazo en contenido sensible: el modelo reduce refusals de 88 a 7 sobre el conjunto de prueba del autor, aunque sin garantias fuera de ese conjunto.
- Procesamiento de imagenes y texto en ingles y coreano: el pipeline image-text-to-text permite tareas de descripcion, VQA o extraccion de informacion en esos dos idiomas.
- Comparacion de variantes cuantizadas del mismo checkpoint: el autor publica 2-bit GGUF (26,43 GB), 4-bit GGUF, NVFP4 y MXFP8, lo que permite estudios comparativos de precision frente a calidad.
- Base para fine-tuning o edicion adicional: al estar bajo Apache 2.0 y con pesos en formato Basalt, puede servir como punto de partida para experimentos de edicion de pesos con Heretic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente: "No other benchmarks have been run". Las unicas metricas publicadas son las de la fase de busqueda sobre el modelo BF16 editado, antes de fusion y cuantizacion:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (thinking cerrado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta | 0 (por definicion) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,0269 |

Estas cifras no se han vuelto a medir tras la fusion y la cuantizacion MXFP8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 61,9 GB en formato Basalt MXFP8, lo que orienta a un despliegue en GPU con al menos 80 GB de VRAM (A100 80GB, H100 80GB) para cargar los pesos completos, aunque el autor no publica requisitos oficiales.
- GPU recomendadas: no disponible; por tamano del repo, cabe esperar A100/H100 de 80 GB o configuraciones multi-GPU. No hay datos sobre consumer GPU.
- Cabe en consumer GPU: no disponible; el tamano de 61,9 GB del repositorio hace improbable su carga en GPUs de consumo de 24 GB sin cuantizacion adicional (el autor ofrece una variante 2-bit GGUF de 26,43 GB en otro repositorio).
- Opciones de despliegue: motor Basalt (libreria declarada, version recomendada v0.7.2 o superior; el autor menciona un bug de compatibilidad con prompts largos en Basalt 0.7.0, corregido en 0.7.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo concreto, aunque el autor publica variantes GGUF compatibles con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts daninos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 88 / 100 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Este modelo (Dn7, MXFP8) | 35B totales / 3B activos | no disponible | 7 / 100 | Apache 2.0 | Hugging Face (Tyne-kor) |
| Release anterior (trial 78, dic. 2026) | 35B totales / 3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face (Tyne-kor, Basalt NVFP4 y GGUF 4-bit) |
| Checkpoint BF16 Dn7 | 35B totales / 3B activos | no disponible | 7 / 100 | Apache 2.0 | Hugging Face (Tyne-kor, BF16) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias. El release anterior logra 5 rechazos frente a 7 de este, pero con mayor divergencia KL (0,0619 en el primer token) y mas matrices modificadas (42 frente a 32).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la edicion de pesos orientada a reducir rechazos puede alterar el comportamiento en dominios sensibles y no se han evaluado sesgos de forma independiente.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fidelidad ni de alucinacion tras la edicion.
- Limitaciones de contexto o idioma: solo se declaran ingles y coreano (en, ko); la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia del modelo base Qwen/Qwen4-35B-A3B. Uso comercial permitido segun la licencia, pero el modelo base y la edicion deben cumplir las condiciones de Qwen.
- Caveat importante para produccion: las metricas de rechazo y KL son mediciones de fase de busqueda sobre el modelo BF16 editado, no se han vuelto a medir tras la fusion y la cuantizacion MXFP8; el autor indica que la mejora en conversaciones largas, codigo, uso de herramientas y agentes "queda por establecer mediante uso practico".
- Dependencia de un motor propietario: los pesos estan en formato Basalt, lo que limita su uso fuera de ese ecosistema; el autor publica variantes GGUF (2-bit y 4-bit) para otros entornos.
- Compatibilidad de version: se recomienda Basalt v0.7.2 o superior; la version 0.7.0 presenta un bug conocido con prompts largos (basalt#1540).
- El modelo esta marcado como "uncensored" y "abliterated"; su uso en produccion debe valorar riesgos legales y de contenido en el contexto de aplicacion.
- Repositorio con muy poca traccion (41 descargas, 0 likes) y creado en diciembre de 2026; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn7
- Modelo base BF16 editado: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de edicion): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt sobre prompts largos: https://github.com/jesdga95/basalt/issues/1540
