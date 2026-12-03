# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

`qwen3.5-4B-Code-GGUF` es una publicacion de pesos en formato GGUF derivada de un modelo de la familia Qwen3.5, orientada a tareas de codigo, distribuida por el usuario de Hugging Face `reaperdoesntknow`. El repositorio contiene tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) y un proyector multimodal en BF16 (mmproj), lo que indica que el checkpoint de origen es un modelo vision-lenguaje con arquitectura `Qwen3_5ForConditionalGeneration`, compuesta por un modulo de texto y un modulo de vision.

El modelo cuenta con 4.326.350.848 parametros totales, lo que lo situa en la categoria de 4B, un tamano adecuado para inferencia local en GPU de consumo y para despliegues con requisitos moderados de memoria. La publicacion se realizo el 31 de octubre de 2026 y se actualizo el 2 de diciembre de 2026, acumulando 3594 descargas.

La relevancia de esta ficha es doble: por un lado, ofrece una via practica para ejecutar un modelo Qwen3.5 4B con capacidades de codigo y vision en entornos llama.cpp; por otro, la model card es explicitamente cauta y no documenta licencia, modelo base exacto, datos de entrenamiento ni evaluaciones. Cualquier uso en produccion debe partir de esa ausencia de garantias y verificar los terminos del checkpoint de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con componentes de texto y vision) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje); BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la metadata GGUF no declara licencia ni modelo base) |
| Formato de pesos | GGUF (safetensors en el checkpoint de origen, segun config.json) |

## Arquitectura y entrenamiento

El `config.json` incluido identifica la clase `Qwen3_5ForConditionalGeneration`, con configuracion de texto en `bfloat16` y presencia de un componente de vision. Se trata, por tanto, de un modelo multimodal con un tronco de lenguaje y un proyector que conecta representaciones visuales con el espacio de tokens del modelo de texto. El repositorio incluye un archivo `BF16-mmproj.gguf` que materializa ese proyector para su uso en runtimes multimodales de llama.cpp (herramienta `mtmd`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del checkpoint de origen. La model card senala que la conversion se realizo con Unsloth, pero no identifica la revision exacta del checkpoint fuente, el comando de conversion ni la version de la herramienta de cuantizacion, por lo que no se puede afirmar una relacion de conversion exacta con ningun repositorio concreto. El autor mantiene un repositorio relacionado en Transformers, `Qwen3.5-4B-Coder`, pero la card no confirma que sea el origen directo de estos GGUF.

## Capacidades

- Generacion de texto y codigo: el nombre del repositorio y el repositorio relacionado `Qwen3.5-4B-Coder` sugieren un ajuste orientado a programacion, aunque no se documenta ninguna evaluacion que lo confirme.
- Procesamiento de imagenes: la presencia del proyector `BF16-mmproj.gguf` y la clase `Qwen3_5ForConditionalGeneration` indican soporte de entrada visual cuando se usa un runtime multimodal compatible.
- Conversacion multi-turno: la etiqueta `conversational` del repositorio apunta a uso en dialogos, sin especificar limites de contexto.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia de programacion en local: cargar `Qwen3.5-4B.Q4_K_M.gguf` en llama.cpp u Ollama para autocompletado y explicacion de codigo en el editor, con un consumo de memoria contenido propio de un modelo de 4B cuantizado a 4 bits.
- Revision de capturas y diagramas: usar el par `Qwen3.5-4B.Q8_0.gguf` mas `BF16-mmproj.gguf` en `llama-mtmd-cli` para describir interfaces, diagramas de arquitectura o mensajes de error capturados como imagen y generar explicaciones en texto.
- Prototipado de agentes de codigo: integrar el modelo en un pipeline que reciba fragmentos de repositorio y devuelva parches propuestos, aceptando que la ausencia de benchmarks obliga a validar la calidad con pruebas propias antes de automatizar.
- Educacion y aprendizaje: desplegar el modelo en un equipo de sobremesa con GPU de consumo para sesiones interactivas de explicacion de algoritmos y depuracion guiada, sin coste de API.
- Procesamiento por lotes de documentacion tecnica: ejecutar el modelo con vLLM o llama.cpp server para resumir y clasificar issues, READMEs o notas de version en un flujo interno, eligiendo Q4_K_M para maximizar throughput.
- Evaluacion comparativa de cuantizaciones: usar los tres archivos publicados para medir diferencias de calidad y latencia entre Q4_0, Q4_K_M y Q8_0 sobre el mismo conjunto de prompts de codigo, tal como recomienda la propia model card.
- Entornos con conectividad limitada: desplegar el GGUF en estaciones de trabajo aisladas o embarcadas donde no se permite enviar codigo a servicios en la nube, siempre que se revise la salida antes de ejecutarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye evaluacion de codigo, comparacion entre cuantizaciones ni evaluacion de seguridad, y advierte que el nombre orientado a codigo y una conversion correcta no demuestran mejor capacidad de programacion ni rendimiento multimodal verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Como referencia de orden de magnitud para un modelo de 4,3B parametros, Q4_0 y Q4_K_M ocupan aproximadamente 2,5-3 GB de pesos y Q8_0 alrededor de 4,5-5 GB, a lo que hay que sumar KV cache y overhead del runtime; estas cifras son estimaciones y no mediciones publicadas para estos archivos.
- GPU recomendadas: no disponible. Para Q8_0 se aconseja una GPU con al menos 8 GB de VRAM; para Q4_K_M basta con 6 GB en la mayoria de configuraciones.
- GPU de consumo: si, el modelo cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En GPUs de 8 GB conviene usar Q4_K_M o Q4_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para multimodal), Ollama, y cualquier runtime GGUF que declare soporte explicito de Qwen3.5. La card menciona `--jinja` en los ejemplos, con soporte dependiente de la revision del runtime instalado.
- Latencia y throughput: no disponible; no se documenta ninguna prueba de inferencia ni requisito de memoria especifico por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3.5-4B-Code-GGUF (este) | 4,33B | no disponible | no disponible | GGUF | Vision-lenguaje, cuantizaciones Q4_0/Q4_K_M/Q8_0, sin benchmarks publicados |
| Qwen3.5-4B-Coder (Transformers) | no disponible | no disponible | no disponible | safetensors | Repositorio relacionado del mismo autor; relacion de conversion no confirmada |
| Alternativas de 4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada para establecer una comparacion cuantitativa |

No es posible ofrecer una comparacion numerica fiable con modelos de la misma categoria porque la informacion disponible no incluye resultados de evaluacion ni especificaciones del checkpoint de origen mas alla del recuento de parametros.

## Limitaciones y advertencias

- Licencia no declarada: ni la metadata GGUF ni la model card indican licencia ni modelo base. Es obligatorio verificar los terminos del checkpoint de origen antes de redistribuir o usar comercialmente.
- Ausencia total de evaluacion: no hay benchmarks de codigo, pruebas de capacidad multimodal ni evaluacion de seguridad. El nombre "Code" no garantiza mejora alguna en programacion.
- Riesgo de codigo defectuoso o inseguro: la propia card advierte que el codigo generado puede contener errores o vulnerabilidades y debe revisarse y probarse antes de ejecutarse.
- Riesgo de alucinacion: no cuantificado, pero inherente a modelos de este tamano sin documentacion de alineamiento.
- Idiomas no declarados: no se puede asumir un rendimiento multilingue equilibrado; conviene validar el idioma objetivo con pruebas propias.
- Contexto desconocido: la longitud de ventana no esta documentada, lo que impide planificar tareas de contexto largo con garantias.
- Efecto de la cuantizacion: la card advierte que las cuantizaciones pueden alterar las salidas; hay que evaluar el archivo y el runtime exactos que se vayan a usar.
- Proyector no autonomo: `BF16-mmproj.gguf` no sustituye al modelo principal; requiere un archivo de lenguaje y un runtime multimodal compatible.
- Seleccion manual de archivo: se debe elegir explicitamente el GGUF deseado en lugar de confiar en la seleccion automatica entre las tres cuantizaciones.
- Sin prueba de humo documentada: no se ha publicado ninguna verificacion de inferencia para estos exports, por lo que la primera ejecucion debe validarse en el entorno destino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio relacionado en Transformers: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth (herramienta de conversion citada): https://github.com/unslothai/unsloth
- llama.cpp (documentacion oficial): https://github.com/ggml-org/llama.cpp
- Documentacion multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
