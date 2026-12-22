# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

`reaperdoesntknow/qwen3.5-4B-Code-GGUF` es un repositorio de cuantizaciones GGUF derivadas de un modelo Qwen3.5 de 4B orientado a codigo, publicado por el usuario `reaperdoesntknow`. Segun la model card, la conversion se realizo con Unsloth y el `config.json` incluido identifica la arquitectura `Qwen3_5ForConditionalGeneration`, con componentes de texto y vision, lo que indica que el modelo base es un modelo de lenguaje y vision (VLM) y no solo un LLM de texto.

El repositorio ofrece tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) mas un proyector multimodal en BF16 (`BF16-mmproj.gguf`), necesario para el procesamiento de imagenes en runtimes compatibles. Los metadatos del Hub indican 4.326.350.848 parametros de pesos y un tamano de repositorio de 10,7 GB. Es relevante ahora porque permite ejecutar localmente un modelo Qwen3.5 de 4B con capacidades multimodales en hardware de consumo mediante llama.cpp, aunque la propia model card advierte de que no hay evaluaciones publicadas, ni auditoria de licencia, ni comparativa entre cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (componentes de texto y vision; transformer, detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje) y BF16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los metadatos GGUF no declaran licencia ni modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El `config.json` incluido identifica la clase `Qwen3_5ForConditionalGeneration`, con configuracion de texto y vision. La configuracion de texto especifica `bfloat16`, lo que describe la precision del checkpoint original y no la de los ficheros GGUF cuantizados. El repositorio incluye un proyector multimodal separado (`Qwen3.5-4B.BF16-mmproj.gguf`), que debe emparejarse con el modelo de lenguaje para entradas de imagen en runtimes como `llama-mtmd-cli`.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta la revision exacta del checkpoint fuente, el comando de conversion ni la version de la herramienta de cuantizacion empleada. La model card indica explicitamente que no se afirma una relacion de conversion exacta con el repositorio relacionado `Qwen3.5-4B-Coder`.

## Capacidades

- Generacion de texto y codigo, segun el nombre y la orientacion del modelo; no hay benchmarks que lo respalden.
- Procesamiento de imagenes mediante el proyector multimodal BF16 y runtimes compatibles con Qwen3.5.
- Conversacion multi-turno (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible; la model card menciona ejemplos con `--jinja`, pero no documenta capacidades de herramientas.
- Razonamiento multi-paso y modo thinking: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentacion local con modelos multimodales: cargar el GGUF Q4_K_M junto con el proyector BF16 en llama.cpp para probar entradas de texto e imagen en una maquina de consumo, evaluando la calidad real antes de adoptarlo.
- Asistencia de codigo en el editor: usar el modelo como autocompletado o chat de codigo en local mediante extensiones que hablen con llama.cpp, aceptando que la calidad de codigo no esta verificada y requiere revision humana.
- Prototipado de pipelines de vision-lenguaje: emplear el proyector multimodal para tareas de descripcion de imagenes o preguntas sobre capturas en entornos de investigacion, con la advertencia de que no hay evaluacion publicada de rendimiento multimodal.
- Evaluacion comparativa de cuantizaciones: ejecutar Q4_0, Q4_K_M y Q8_0 sobre el mismo conjunto de prompts para medir degradacion de calidad y consumo de memoria, tal como sugiere la propia model card.
- Despliegue en entornos sin GPU dedicada: el formato GGUF permite inferencia en CPU con llama.cpp, util para pruebas de integracion o demos internas.
- Base para fine-tuning o experimentacion posterior: al ser un checkpoint de 4B en GGUF, puede servir como referencia para comparar con el checkpoint Transformers relacionado antes de decidir una ruta de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que no incluye benchmark de codigo, comparativa entre cuantizaciones ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada: no documentada por el autor. Como referencia orientativa por tamano (4,3B parametros), Q4_0 y Q4_K_M rondarian los 2,5-3 GB de pesos y Q8_0 unos 4,5-5 GB, mas overhead de contexto y del proyector BF16; estas cifras no estan verificadas en la model card.
- GPU recomendadas: no disponibles; el autor no documenta requisitos de memoria por hardware.
- GPU de consumo: por tamano, las cuantizaciones Q4 deberian caber en GPUs de 8 GB o superiores y Q8_0 en 8-12 GB, pero no hay prueba de inferencia publicada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal) con `--jinja`; otros runtimes GGUF que soporten explicitamente Qwen3.5.
- Latencia y throughput: no disponibles; no se ha documentado ninguna prueba de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | 4,33B | no disponible | no disponible | GGUF | Cuantizaciones Q4_0, Q4_K_M, Q8_0 + proyector multimodal |
| reaperdoesntknow/Qwen3.5-4B-Coder | no disponible | no disponible | no disponible | Transformers | Repositorio relacionado citado en la model card; relacion exacta no afirmada |
| Otros modelos Qwen3.5 4B GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay evaluacion publicada: el nombre "Code" no garantiza mejor rendimiento en codigo; no existe benchmark que lo respalde.
- Licencia no declarada: los metadatos GGUF no incluyen licencia ni modelo base; hay que confirmar los terminos del modelo fuente antes de redistribuir o usar comercialmente.
- Sin auditoria de cuantizacion: no se documenta comparativa de calidad entre Q4_0, Q4_K_M y Q8_0; la cuantizacion puede alterar las salidas.
- Sin prueba de inferencia: no se ha verificado el funcionamiento de los ficheros ni los requisitos de memoria.
- Riesgo de codigo defectuoso o vulnerable: la model card recomienda revisar y probar el codigo generado antes de ejecutarlo y no exponer secretos ni sistemas de produccion.
- Capacidades multimodales no evaluadas: el proyector BF16 existe, pero no hay evidencia de rendimiento en tareas de vision.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Procedencia incompleta: no se identifica la revision exacta del checkpoint fuente ni la version de la herramienta de conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio relacionado: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
