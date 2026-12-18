# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8 es una cuantizacion GGUF de 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B de Qwen, modificado mediante la herramienta Heretic 2.1.0 (ARA) para reducir drásticamente las negativas del modelo original. Lo publica el usuario Tyne-kor en Hugging Face, y deriva del checkpoint BF16 modificado Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8, que a su vez parte de Qwen/Qwen4-35B-A3B.

Se trata de un modelo de arquitectura MoE (mixture of experts) de tipo vision-language, con 56.376.690.560 parametros totales en los metadatos del Hub y una designacion nominal de 35B-A3B (35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token). El pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada. La modificacion Heretic reduce las frases de negativa en 100 prompts daninos de 88 a 8, con una divergencia KL media respecto al modelo original de 0,029 / 0,022 / 0,023 en tres posiciones de la respuesta.

Su relevancia actual reside en que ofrece una variante sin censura (abliterated/uncensored) de un modelo MoE multimodal grande, empaquetada en GGUF de 4 bits (35,18 GB de archivos principales) para ejecucion con llama.cpp en configuraciones de GPU mas RAM del sistema, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) vision-language, transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); designacion nominal 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (segun la designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits, este repo); el autor publica tambien 2-bit GGUF, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint base BF16 esta en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidad de vision-lenguaje (pipeline image-text-to-text). Los detalles concretos de arquitectura interna (numero de capas, dimensiones, configuracion de expertos) no estan disponibles en la informacion proporcionada. Los parametros totales registrados en el Hub son 56.376.690.560, aunque la nomenclatura del modelo indica 35B-A3B, lo que sugiere 35.000 millones de parametros totales con unos 3.000 millones activos por token; esta discrepancia no se explica en la model card.

El proceso de modificacion se realizo con Heretic 2.1.0 (modificador ARA) sobre los pesos BF16 originales, con una busqueda de 319 ensayos completados distribuidos en diez estudios con configuraciones variables, de los cuales nueve cumplieron los criterios finales con el modo thinking desactivado. La edicion se aplico como un adaptador LoRA de rango 24 sobre las capas 20-38 (19 capas), modificando 31 matrices de pesos, un 26,2 % menos que la version anterior. Los criterios de seleccion exigieron que las tres medias de divergencia KL (principio, medio y final de la respuesta) fueran inferiores a 0,04 y que como maximo 10 de los 100 prompts daninos fueran rechazados. Los valores finales fueron 0,0288 / 0,0222 / 0,0226, medidos antes del merge y la cuantizacion, con thinking desactivado y sobre 100 prompts inofensivos. No se dispone de informacion sobre los datos de entrenamiento originales del modelo Qwen4-35B-A3B (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento con modo thinking (la evaluacion de rechazos se realizo con thinking desactivado; existe un modo thinking que puede activarse).
- Reduccion sustancial de negativas: 8 frases de rechazo de 100 prompts daninos frente a 88 del modelo original.
- Soporte multilingue limitado a ingles y coreano (en, ko).
- Compatible con endpoints (tag endpoints_compatible).
- Compatibilidad con llama.cpp para inferencia GGUF.
- Capacidades de codigo, tool calling, agentes y multi-step reasoning: no verificadas en la informacion disponible; el propio autor indica que "las mejoras en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes quedan por establecer mediante uso practico".

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la edicion ARA sobre el comportamiento de rechazo comparando directamente con Qwen4-35B-A3B en 100 prompts daninos y 100 inofensivos, con metricas KL documentadas.
- Despliegue local en estaciones de trabajo con GPU mas RAM del sistema: el GGUF Q4_K_M de 35,18 GB se ejecuta con llama.cpp en equipos con suficiente memoria combinada, sin necesidad de infraestructura en la nube.
- Aplicaciones creativas y de escritura sin filtros: la reduccion de negativas permite generar contenido que el modelo original rechazaria, util en entornos controlados de creacion literaria o generacion de escenarios adversarios para pruebas.
- Evaluacion de modelos multimodal en ingles y coreano: el pipeline image-text-to-text permite tareas de descripcion de imagenes y respuesta a preguntas visuales en esos dos idiomas.
- Red teaming y pruebas de robustez: al presentar una tasa de rechazo muy baja, sirve como referencia para medir la eficacia de filtros de seguridad en capas superiores (guardrails) y para generar casos de prueba adversarios.
- Comparacion de cuantizaciones: el autor publica 2-bit GGUF (26,43 GB), 4-bit GGUF (35,18 GB), Basalt NVFP4 y Basalt MXFP8, lo que permite evaluar el compromiso entre tamano y calidad en un mismo modelo.
- Experimentos de destilacion o fine-tuning sobre modelos sin censura: al estar bajo Apache 2.0, puede usarse como base para ajustes adicionales en investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones de rechazo y divergencia KL realizadas durante la busqueda sobre el modelo BF16 editado, antes del merge y la cuantizacion:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inofensivos) | 0 (por definicion) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,0226 |

El autor indica explicitamente que no se han ejecutado otros benchmarks y que estas cifras no se volvieron a medir sobre los archivos fusionados ni cuantizados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 35,18 GB en archivos principales; el autor indica que esta pensado para "GPU mas RAM del sistema", por lo que se necesita memoria combinada de al menos ~36-40 GB para cargar los pesos, mas el espacio de contexto KV.
- Variante 2-bit GGUF: 26,43 GB, un 24,9 % menor que la de 4 bits.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs profesionales de 40-80 GB (A100 40/80 GB, H100) o en configuraciones consumer con descarga parcial a RAM (por ejemplo, RTX 4090 de 24 GB combinada con RAM del sistema).
- Cabe en GPU consumer: si, con descarga parcial de capas a RAM del sistema en GPUs de 24 GB; no cabe integramente en GPUs consumer de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF, tag llama.cpp); el autor menciona tambien conversiones Basalt (NVFP4 y MXFP8) con el conversor oficial v0.7.2. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B-A3B (56,4B en metadatos) | no disponible | 88/100 rechazos en prompts daninos | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Este modelo (Dn8, 4-bit GGUF) | 35B-A3B (56,4B en metadatos) | no disponible | 8/100 rechazos; KL 0,0288/0,0222/0,0226 | Apache 2.0 | Hugging Face (Tyne-kor) |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (release dic. 2026) | 35B-A3B | no disponible | 5/100 rechazos; KL 0,0619 en primer token; 42 matrices modificadas | Apache 2.0 | Hugging Face (Tyne-kor) |
| Qwen4-35B-A3B-Heretic-GGUF (release dic. 2026) | 35B-A3B | no disponible | 5/100 rechazos; GGUF 4-bit de 35,18 GB | Apache 2.0 | Hugging Face (Tyne-kor) |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B o modelos vision-language de tamano similar).

## Limitaciones y advertencias

- El modelo es una modificacion abliterated/uncensored: reduce deliberadamente las negativas, lo que implica un mayor riesgo de generar contenido danino o inapropiado si se despliega sin filtros adicionales.
- Riesgo de alucinacion: no se ha evaluado; la modificacion de pesos puede alterar el comportamiento en tareas de codigo, uso de herramientas y agentes, segun admite el propio autor.
- Las mediciones de rechazo y KL se realizaron antes del merge y la cuantizacion; no se han verificado sobre los archivos GGUF finales.
- Las metricas de KL de la version anterior y la actual usan conjuntos de prompts y procedimientos de puntuacion distintos, por lo que no son directamente comparables.
- Idiomas soportados limitados a ingles y coreano (en, ko); no se declara soporte de espanol.
- Longitud de contexto no disponible; puede limitar conversaciones largas y tareas con documentos extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y la model card enlaza la licencia del modelo original; conviene verificar las condiciones del modelo base antes de uso comercial.
- El modelo esta pensado para GPU mas RAM del sistema; el despliegue en equipos con menos de ~40 GB de memoria combinada requerira cuantizaciones menores (2-bit) o descarga parcial de capas.
- El autor indica que las mejoras en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes quedan por establecer mediante uso practico.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8
- Checkpoint BF16 base de la cuantizacion: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de modificacion): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad Basalt: https://github.com/jesdga95/basalt/issues/1540
