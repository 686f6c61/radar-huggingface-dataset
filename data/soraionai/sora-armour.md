# SoraionAI/Sora-Armour

## Resumen

Sora-Armour es un ajuste fino (fine-tuning) multimodal publicado por SoraionAI y distribuido en formato GGUF para su uso con llama.cpp y Ollama. Los metadatos del repositorio indican una base Qwen3.5 de aproximadamente 9.200 millones de parametros (9.197.093.888 segun los metadatos del Hub), por lo que se trata de un modelo de vision-lenguaje de tamano medio optimizado para ejecucion local en cuantizacion de 4 bits.

El repositorio contiene dos artefactos principales: el peso del modelo en cuantizacion `Q4_K_M` y un proyector multimodal `F16-mmproj.gguf`. La model card explica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth, y que el modelo debe invocarse con `llama-cli` (solo texto) o `llama-mtmd-cli` (multimodal) usando la plantilla Jinja.

Es relevante porque demuestra el flujo actual de adaptacion de modelos Qwen3.5 con vision a entornos de inferencia local de bajo consumo y porque incorpora instrucciones concretas para sortear la limitacion de Ollama con ficheros mmproj separados. Sin embargo, el repositorio no publica licencia, idiomas, pipeline ni resultados de evaluacion, lo que limita su adopcion en produccion sin verificacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aprox. 9,2 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (ficheros `Qwen3.5-9B.Q4_K_M.gguf` y `Qwen3.5-9B.F16-mmproj.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni la composicion del dataset. Los metadatos y las etiquetas del repositorio indican que se trata de un modelo vision-lenguaje derivado de Qwen3.5, con un proyector multimodal separado en formato `mmproj` compatible con llama.cpp. El tamano de pesos (9,2 mil millones de parametros) y la nomenclatura de los ficheros (`Qwen3.5-9B.*`) confirman que el punto de partida es una variante de 9B de la familia Qwen3.5.

El procedimiento de entrenamiento documentado se limita a la herramienta utilizada: ajuste fino y conversion a GGUF con Unsloth, que el autor anuncia como 2x mas rapido. No se indican el numero de tokens de entrenamiento, la mezcla del dataset, ni si se aplico RLHF, DPO o entrenamiento supervisado de instructivos. Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun las etiquetas `conversational` y `endpoints_compatible`.
- Comprension de imagenes y entrada multimodal, ya que el repositorio incluye un proyector `F16-mmproj.gguf` y la model card describe el uso con `llama-mtmd-cli`.
- Compatibilidad con la plantilla de conversacion de llama.cpp mediante la opcion `--jinja`.
- Ejecucion local con llama.cpp y llama-cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y razonamiento multietapa: no disponibles en la informacion proporcionada.
- Ampliacion multilingue: no disponible.
- Modo de razonamiento explicito y otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de vision en local para centros con requisitos de privacidad: el modelo se ejecuta con `llama-mtmd-cli` sobre ficheros GGUF y permite describir imagenes sin enviar datos a servicios externos, lo que encaja en escenarios de analisis documental interno o inspeccion de imagenes en entornos regulados.
- Prototipado rapido de aplicaciones de imagen y texto con llama.cpp: los dos ficheros GGUF permiten levantar una demo con un solo comando, ideal para validar la calidad de las respuestas antes de invertir en un despliegue mayor.
- Clasificacion y etiquetado de imagenes por lotes en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M reduce la huella de memoria, y el modelo puede procesar descripciones y preguntas sobre un lote de capturas.
- Evaluacion comparativa de ajustes finos de Qwen3.5: el modelo sirve como punto de partida para medir el efecto de un fine-tuning sobre la sincronia texto-imagen frente al modelo base, usando los mismos comandos documentados.
- Asistencia de accesibilidad: generacion de descripciones textuales de imagenes y respuestas a preguntas sobre contenido visual en entornos de escritorio, gracias al soporte multimodal y a la ejecucion offline.
- Integracion en pipelines de procesamiento documental que requieran OCR asistido o comprension de capturas: el modelo combinado con prompts simples puede resumir formularios, capturas de pantalla o fotografias antes de pasar el resultado a otra etapa del pipeline.
- Adaptacion a Ollama para equipos que prefieran un despliegue unificado: siguiendo las instrucciones de la model card (crear modelo a partir del fuse bf16 con `Modelfile`), el modelo se puede registrar en Ollama y exponer mediante su API local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tareas multimodales como MMMU o DocVQA.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en Q4_K_M ocupa aproximadamente 6,8 GB junto con el proyector `F16-mmproj.gguf`, por lo que se recomienda un minimo de 8 GB de VRAM para uso con contexto corto y entre 10 y 12 GB para margen con contexto mas largo.
- GPU recomendadas para el modelo Q4_K_M: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, L4, A10G y superiores. Las tarjetas de 8 GB (RTX 3060 8 GB, RTX 4060) son suficientes para el peso pero con poco margen para batch o contexto extenso.
- Tambien cabe en GPU de consumo de 8-12 GB, en CPU con 12-16 GB de RAM y en Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue documentadas: llama.cpp, llama-cli, llama-mtmd-cli y Ollama (este ultimo requiere fusion previa del modelo bf16 con `Modelfile`, porque no admite mmproj separado).
- No se ha documentado latencia ni throughput estimados.
- vLLM y TGI no aparecen mencionados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Disponibilidad |
|---|---|---|---|---|---|
| Sora-Armour | 9,2B (segundo metadatos) | no disponible | no disponible | GGUF (Q4_K_M, mmproj F16) | solo GGUF en el Hub |
| Qwen3.5-9B (base) | aprox. 9B | no disponible | no disponible en la informacion proporcionada | safetensors/GGUF segun variante | disponible en el ecosistema Qwen |
| Modelos vision-lenguaje GGUF de tamano 7-10B | no disponible | no disponible | no disponible | GGUF | no disponible |

Los benchmarks y la disponibilidad exacta de alternativas no estan documentados en la informacion proporcionada, por lo que no se puede realizar una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La licencia no aparece en los metadatos ni en la model card, de modo que no se puede confirmar el uso comercial sin verificar la licencia del modelo base Qwen3.5 y los terminos del autor.
- No hay datos sobre idiomas soportados; el comportamiento multilingue es una incognita.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- El repositorio apenas tiene descargas y likes, lo que sugiere un modelo nuevo sin validacion comunitaria.
- La integracion con Ollama requiere fusionar el modelo bf16 con el `Modelfile`; usar los GGUF directamente puede fallar en modelos de vision por la limitacion de mmproj separado.
- La cuantizacion Q4_K_M introduce una perdida de precision respecto al bf16, especialmente sensible en tareas de vision fina (texto en imagenes, lectura de graficos).
- Riesgo de alucinacion inherente a los modelos generativos de 9B; en tareas multimodales conviene validar con muestras antes de pasar a produccion.
- No hay informacion sobre sesgos ni composicion de los datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SoraionAI/Sora-Armour
- Unsloth (herramienta de fine-tuning y cuantizacion): https://github.com/unslothai/unsloth
