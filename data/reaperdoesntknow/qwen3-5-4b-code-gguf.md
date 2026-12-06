# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

reaperdoesntknow/qwen3.5-4B-Code-GGUF es una publicacion de pesos en formato GGUF derivada de un release orientado a codigo de la familia Qwen3.5, con 4.326.350.848 parametros totales (aproximadamente 4,3 mil millones). El repositorio lo mantiene el usuario reaperdoesntknow y contiene tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) mas un proyector multimodal BF16 (mmproj) que habilita entradas de imagen cuando se combina con un runtime compatible. La model card indica que la conversion se realizo con Unsloth y que el config.json interno declara la clase Qwen3_5ForConditionalGeneration con componentes de texto y vision.

El modelo se presenta como una variante "Code", es decir, presuntamente ajustada para tareas de programacion, aunque la card no documenta el proceso de ajuste, los datos de entrenamiento ni ningun benchmark que respalde una mejora en codigo frente al modelo base. Su relevancia practica es la de ofrecer una via de ejecucion local de un modelo Qwen3.5 de 4B con capacidades multimodales, en un tamano que cabe en GPUs de consumo y que puede desplegarse con llama.cpp.

Conviene subrayar que la informacion disponible es escasa: no se declara licencia, no se identifican los idiomas soportados, no se especifica la revision exacta del checkpoint de origen ni la version de la herramienta de cuantizacion, y no hay evaluaciones publicadas. Todo lo que sigue se limita a lo que la card y los metadatos del repositorio permiten afirmar, marcando como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, componentes de texto y vision) |
| Parametros totales | 4.326.350.848 (aprox. 4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los metadatos GGUF no la declaran) |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF BF16 |
| Precisión declarada en config.json | bfloat16 (solo para el texto del checkpoint de origen, no para los GGUF) |
| Tamano del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

El config.json incluido identifica la clase Qwen3_5ForConditionalGeneration, con una torre de texto y un componente de vision, lo que confirma que se trata de un modelo vision-lenguaje y no de un LLM puramente textual. La configuracion de texto declara bfloat16 como precision del checkpoint de origen; esa precision no describe el almacenamiento de los ficheros GGUF cuantizados, que reducen el peso a 4 u 8 bits por peso segun el fichero elegido. No se documenta el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo de atencion concreto.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre la naturaleza del ajuste "Code" (si es un fine-tuning supervisado, una destilacion o simplemente un nombre comercial). La card indica explicitamente que no se incluye documentacion de datos de entrenamiento, benchmark de codigo, comparacion entre cuantizaciones ni evaluacion de seguridad, y que no se afirma una relacion de conversion exacta con el checkpoint fuente porque este no se identifica. Tampoco se especifica la revision de la herramienta de cuantizacion empleada, aunque se menciona Unsloth como herramienta de conversion.

## Capacidades

- Generacion de texto conversacional y finalizacion de codigo, segun la orientacion "Code" del nombre del repositorio (no verificada con benchmarks).
- Procesamiento de imagenes cuando se combina el modelo de lenguaje con el proyector Qwen3.5-4B.BF16-mmproj.gguf en un runtime multimodal (llama-mtmd-cli u otros compatibles con mtmd).
- Conversacion multi-turno mediante el formato de chat que el runtime aplique con la opcion --jinja.
- Ejecucion local en CPU o GPU a traves de llama.cpp y runtimes basados en GGUF.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Modo de razonamiento extendido o thinking mode: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (no se declara el conjunto de idiomas).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de programacion en local: cargar el fichero Q4_K_M en llama.cpp o en un cliente compatible para autocompletar funciones, explicar fragmentos de codigo y proponer refactorizaciones, aprovechando que el modelo cabe en memoria de GPU de consumo. Requiere revision humana del codigo generado.
- Prototipado de pipelines de CI/CD con revision de codigo asistida: integrar el modelo como paso opcional de sugerencias en pull requests, siempre que se ejecute en infraestructura controlada y se filtren los resultados antes de publicarlos.
- Experimentacion con modelos vision-lenguaje en local: combinar el fichero de lenguaje con el proyector mmproj para tareas de descripcion de imagenes, lectura de capturas de pantalla o extraccion de texto de diagramas, en un entorno de evaluacion sin datos sensibles.
- Educacion y aprendizaje: desplegar el modelo en un portatil con GPU para que estudiantes practiquen tecnicas de cuantizacion, comparacion de ficheros Q4_0 frente a Q8_0 y analisis de diferencias de salida entre precisiones.
- Evaluacion comparativa de cuantizaciones: usar los tres ficheros disponibles para medir, con un conjunto de prompts fijo, la degradacion de calidad entre Q4_0, Q4_K_M y Q8_0 en tareas de codigo, documentando la perdida de exactitud.
- Generacion de documentacion tecnica a partir de capturas o diagramas: con el proyector multimodal, convertir imagenes de arquitectura en borradores de texto descriptivo que luego se revisan manualmente.
- Entornos con requisitos de privacidad: procesar codigo propietario sin enviar datos a APIs externas, ya que la inferencia ocurre integramente en la maquina local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que los ficheros revisados no incluyen benchmark de codigo, comparacion entre cuantizaciones ni evaluacion de seguridad, y que un nombre orientado a codigo y una conversion correcta no demuestran una mejora en capacidad de programacion ni un rendimiento multimodal probado.

## Requisitos de hardware

- VRAM estimada: no documentada por el autor. Como referencia orientativa a partir del numero de parametros, un modelo de 4,3 B en Q4_K_M ocupa del orden de 2,5 a 3 GB de pesos, en Q4_0 un valor similar y en Q8_0 alrededor de 4,5 GB; a ello hay que sumar el proyector BF16 y la memoria para el contexto KV, cuyo tamano depende de la longitud de contexto configurada, dato no disponible.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU con 6 GB o mas de VRAM deberia poder cargar las cuantizaciones de 4 bits; para Q8_0 conviene disponer de 8 GB o mas.
- GPU de consumo: si, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con las cuantizaciones de 4 bits, y en GPUs integradas o CPU mediante offload parcial.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli para multimodal, con --jinja), y cualquier runtime que soporte explicitamente Qwen3.5 en GGUF. La card no menciona vLLM, TGI ni Ollama; su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles. No se ha publicado ninguna prueba de inferencia ni requisito de memoria especifico por hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas (contexto, licencia, idiomas) que permitan una comparacion rigurosa con alternativas de la misma categoria. Como referencia estructural, el repositorio se relaciona con Qwen3.5-4B-Coder del mismo autor, pero no se aportan metricas comparativas entre ambos.

## Limitaciones y advertencias

- Licencia no declarada: los metadatos GGUF no incluyen licencia ni modelo base, por lo que debe confirmarse los terminos del modelo fuente antes de redistribuir o usar comercialmente.
- Ausencia de evaluacion: no hay benchmarks de codigo, comparaciones entre cuantizaciones ni evaluacion de seguridad; el calificativo "Code" no esta respaldado por datos.
- Riesgo de alucinacion y de codigo defectuoso: la card advierte que el codigo generado puede contener errores o vulnerabilidades y debe revisarse y probarse antes de ejecutarse.
- Prohibicion practica de exponer secretos o sistemas de produccion a codigo generado sin revision.
- La cuantizacion altera las salidas: hay que evaluar el fichero y la revision de runtime concretos que se vayan a usar, no una version generica del modelo.
- Contexto e idiomas no documentados: no puede garantizarse un comportamiento adecuado en ventanas largas ni en castellano.
- El proyector multimodal no es un modelo autonomo: sin el fichero de lenguaje no funciona, y su soporte depende de la revision del runtime mtmd instalada.
- Origen incierto: no se identifica la revision exacta del checkpoint fuente ni la version de la herramienta de cuantizacion, lo que dificulta la reproducibilidad.
- Uso previsto segun el autor: experimentacion y evaluacion local, no produccion sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Pestana de ficheros: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio Transformers relacionado (Qwen3.5-4B-Coder): https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp (documentacion oficial): https://github.com/ggml-org/llama.cpp
- llama.cpp, herramientas multimodales (mtmd): https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
