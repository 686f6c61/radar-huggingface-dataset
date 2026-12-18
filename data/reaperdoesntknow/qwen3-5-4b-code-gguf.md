# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

`reaperdoesntknow/qwen3.5-4B-Code-GGUF` es un repositorio de cuantizaciones GGUF publicadas por el usuario reaperdoesntknow a partir de un modelo Qwen3.5 de 4B orientado a código. El paquete incluye tres ficheros de cuantización del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) y un proyector multimodal en BF16 (mmproj), lo que indica que el checkpoint subyacente es un modelo vision-language con componentes de texto y visión, identificado en el `config.json` como `Qwen3_5ForConditionalGeneration`.

El interés de esta ficha radica en que permite ejecutar localmente un modelo de 4.326.350.848 parámetros en runtimes GGUF como llama.cpp, con opciones de cuantización que van desde 4 bits hasta 8 bits, y con soporte experimental de entrada de imagen mediante el proyector multimodal. No obstante, la model card no documenta licencia, idiomas, datos de entrenamiento, benchmarks ni comparativas entre cuantizaciones, por lo que la mayor parte de las afirmaciones sobre calidad o capacidades deben tratarse como no verificadas.

El repositorio ocupa 10,7 GB y acumula 5.281 descargas en el momento de la consulta. La conversión se realizó, según la card original, con Unsloth, aunque no se identifica la revisión exacta del checkpoint fuente ni la herramienta de cuantización empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (componentes de texto y visión; transformer, detalles no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la metadata GGUF no declara licencia ni modelo base) |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |
| Precision del checkpoint de texto | bfloat16 (según config.json; no describe la precisión de los GGUF) |
| Tamano del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

La arquitectura declarada en el `config.json` es `Qwen3_5ForConditionalGeneration`, con configuración de texto en bfloat16 y un componente de visión, lo que confirma que se trata de un modelo vision-language. El repositorio distribuye tres cuantizaciones GGUF del modelo de lenguaje y un proyector multimodal BF16 (`Qwen3.5-4B.BF16-mmproj.gguf`) que actúa como adaptador entre el codificador de imagen y el modelo de lenguaje; el proyector no es un modelo autónomo y debe emparejarse con uno de los ficheros principales.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La card indica explícitamente que no se documenta el checkpoint fuente exacto, el comando de conversión ni la revisión de la herramienta de cuantización, por lo que no se puede establecer una relación de conversión verificada con el modelo original. Existe un repositorio relacionado en Transformers, `reaperdoesntknow/Qwen3.5-4B-Coder`, pero la card no afirma que sea el origen exacto de estos GGUF.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Capacidad multimodal declarada: entrada de imagen mediante el proyector `BF16-mmproj.gguf` y un runtime compatible (llama.cpp con soporte mtmd).
- Orientación a código por el nombre del repositorio, aunque la card advierte que el nombre no establece una mejora verificada en capacidad de programación.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, según los ejemplos de la card original.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Experimentación local con modelos de código: cargar `Qwen3.5-4B.Q4_K_M.gguf` en llama.cpp para autocompletado y generación de fragmentos de código en un entorno de desarrollo sin GPU dedicada, aprovechando el tamaño reducido de 4B parámetros.
- Asistente de código en el IDE: integrar el GGUF en un runtime local compatible con endpoints para ofrecer sugerencias de código y explicaciones, revisando siempre la salida antes de aplicarla.
- Evaluación de cuantizaciones: comparar Q4_0, Q4_K_M y Q8_0 sobre el mismo conjunto de prompts de código para medir la degradación introducida por la cuantización en el runtime concreto que se vaya a desplegar.
- Prototipos de visión-lenguaje: emparejar el modelo principal con `BF16-mmproj.gguf` en llama.cpp con soporte mtmd para describir capturas de pantalla de interfaces o diagramas de arquitectura y generar explicaciones textuales.
- Generación de documentación técnica: usar el modelo para redactar docstrings, README y comentarios de código a partir de fragmentos de fuente, con revisión humana obligatoria.
- Automatización de tareas de refactorización asistida: ejecutar el modelo en pipelines locales para proponer cambios de estilo o renombrado de símbolos, validando los resultados con tests antes de fusionar.
- Educación y formación: desplegar el modelo en un aula o laboratorio para que estudiantes experimenten con inferencia local en GGUF sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no incluye documentación de datos de entrenamiento, benchmarks de código, comparativas entre cuantizaciones ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada en la card. Como referencia orientativa basada en el tamaño del checkpoint (4,33B parámetros), Q4_0 y Q4_K_M requieren aproximadamente 2,5-3 GB de pesos, Q8_0 alrededor de 4,5-5 GB, y el proyector BF16 añade unos cientos de MB; estas cifras son estimaciones y no han sido verificadas por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el modelo debería caber en GPUs consumer con 8 GB o más de VRAM en cuantizaciones de 4 bits.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) usando Q4_K_M o Q4_0; Q8_0 requiere más margen.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli para multimodal), y cualquier runtime GGUF que soporte explícitamente Qwen3.5; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo endpoint.
- Latencia y throughput estimados: no disponibles; la card no documenta ninguna prueba de inferencia ni requisito de memoria específico por hardware.

## Comparativa con modelos similares

No se dispone de datos verificados de rendimiento para este modelo, por lo que la comparativa se limita a características estructurales. Los modelos comparables de la misma categoría (4B, orientados a código, con distribución GGUF) serían releases de Qwen2.5-Coder en tamaños 3B-7B o variantes GGUF de modelos de código de 4B de otros autores.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3.5-4B-Code-GGUF (este) | 4,33B | no disponible | no disponible | GGUF | Vision-language, proyector mmproj incluido |
| Qwen2.5-Coder 3B (referencia) | ~3B | no disponible en esta ficha | no disponible en esta ficha | GGUF disponible en el Hub | Modelo de código de la familia Qwen |
| Alternativas GGUF de código 4B | variable | variable | variable | GGUF | No se identifican alternativas concretas verificadas en la información disponible |

La comparativa de rendimiento entre estos modelos no está disponible porque no se han publicado benchmarks para el modelo de esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: ni la metadata GGUF ni la card especifican licencia o modelo base. Antes de redistribuir o usar comercialmente, hay que confirmar los términos del checkpoint fuente.
- Sin benchmarks: no hay evidencia publicada de que la cuantización o el nombre "Code" impliquen mejor rendimiento en programación.
- Sin evaluación multimodal: no se ha documentado el rendimiento del proyector de visión ni pruebas de inferencia con imágenes.
- Calidad de cuantización no auditada: la card no incluye comparativa entre Q4_0, Q4_K_M y Q8_0; la cuantización puede alterar las salidas, por lo que hay que evaluar el fichero exacto que se vaya a usar.
- Riesgo de código erróneo o vulnerable: el código generado puede contener errores o vulnerabilidades; debe revisarse y probarse antes de ejecutarlo.
- No exponer secretos ni sistemas de producción a código generado sin revisión.
- Contexto e idiomas desconocidos: no se documenta la longitud de contexto ni los idiomas soportados, lo que limita la planificación de casos de uso multilingües o de contexto largo.
- Procedencia incompleta: no se identifica la revisión exacta del checkpoint fuente ni la herramienta de cuantización, lo que dificulta la trazabilidad.
- Uso previsto por el autor: experimentación local y evaluación, no despliegue en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Repositorio relacionado en Transformers: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth (herramienta de conversión citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Documentación multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
