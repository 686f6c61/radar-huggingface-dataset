# vultr/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Combina un decodificador de lenguaje con arquitectura MoE y un codificador de vision, y esta disenado para tareas de razonamiento de largo horizonte, trabajo agentico, generacion de codigo y tareas intensivas en conocimiento. Su rasgo diferencial es la eficiencia: aunque el modelo declara 35B parametros totales, solo activa aproximadamente 3B por token, lo que reduce drasticamente el coste computacional por inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor.

La version aqui descrita es la cuantizacion GGUF publicada por Vultr, que emplea una estrategia de cuantizacion hibrida: en lugar de aplicar una precision uniforme a toda la red, asigna a cada capa una precision elegida a partir de una puntuacion de importancia medida, de modo que los bits se concentran donde mas afectan a la salida. Esto permite obtener ficheros mas pequenos y rapidos en llama.cpp sin degradar en exceso la calidad.

Es relevante ahora porque combina tres factores poco frecuentes en un mismo artefacto: contexto nativo de 1.048.576 tokens, capacidades de vision (pipeline image-text-to-text) y un regimen de activacion MoE muy disperso (8 expertos enrutados + 1 compartido de 256). Todo ello bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue en hardware de consumo mediante cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp, Mixture-of-Experts (transformer decoder + vision encoder) |
| Parametros totales | 35B declarados por el autor; 55.518.065.792 en safetensors del modelo base |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF hibrida por capa (precisiones mixtas segun importancia medida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 40 (decodificador) + 27 (codificador de vision) |
| Hidden size | 2.048 |
| Cabezas de atencion | 16 |
| Cabezas key-value | 2 (GQA) |
| Vocabulario | 248.320 tokens |
| Tamano del repo | 145,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas en el decodificador, hidden size de 2.048 y 16 cabezas de atencion con solo 2 cabezas key-value (atencion con query grouping, GQA), lo que reduce el coste del cache KV en contextos largos. La capa MoE cuenta con 256 expertos activados con SiLU, de los cuales se enrutan 8 por token mas 1 experto compartido, dando lugar a los ~3B parametros activos. El codificador de vision anade 27 capas para el procesamiento de imagenes, integrado en el pipeline image-text-to-text.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. Lo que si se explicita es el diseno para inferencia eficiente en secuencias largas, coherente con el contexto nativo de 1M de tokens y con la reduccion de cabezas KV.

La cuantizacion de Vultr merece mencion aparte: es una cuantizacion hibrida que, por capa, selecciona la precision en funcion de una puntuacion de importancia medida, en lugar de aplicar un esquema uniforme. El autor no publica la tabla de precisiones por capa ni los criterios exactos de la puntuacion.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas agenticas y multi-step.
- Generacion y comprension de codigo, con soporte para tareas de ingenieria de software.
- Procesamiento de imagenes (image-text-to-text) mediante el codificador de vision de 27 capas.
- Razonamiento matematico y tareas intensivas en conocimiento.
- Manejo de contexto extremadamente largo (hasta 1.048.576 tokens) para documentos, repositorios o historiales extensos.
- Conversacion multi-turno (tag conversational).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas sobre dependencias, refactorizaciones o bugs sin trocear el contenido, lo que evita perder coherencia entre ficheros.
- Agentes autonomos de larga duracion: el diseno para trabajo de largo horizonte y su bajo coste por token (3B activos) lo hacen adecuado para bucles agenticos con muchas iteraciones donde el coste acumulado importa.
- Asistencia en ingenieria de software: generacion y revision de codigo en pipelines de CI/CD, aprovechando la capacidad de codigo y el contexto largo para revisar diffs junto con el resto del repositorio.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre informacion de facturas, informes escaneados o capturas combinadas con texto, en un unico flujo.
- Analisis de historiales extensos: resumen y consulta sobre transcripciones, logs o expedientes de cientos de miles de tokens sin truncamiento.
- Despliegue en hardware de consumo: gracias a la cuantizacion GGUF y a los 3B activos, puede ejecutarse en estaciones de trabajo con GPU consumer mediante llama.cpp u Ollama para prototipado y uso local.
- Atencion al cliente tecnica: conversaciones multi-turno con acceso a documentacion larga inyectada en contexto, manteniendo coherencia a lo largo de sesiones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion GGUF elegida. El repo completo ocupa 145,9 GB, pero una cuantizacion de ~4 bits de un modelo de 35B totales rondaria los 20-25 GB; una de ~8 bits, los 35-40 GB. Los valores exactos por fichero no estan disponibles en la informacion proporcionada.
- GPU recomendadas: para cuantizaciones altas, A100 80 GB o H100; para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podria ser suficiente, aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: probablemente si en cuantizaciones bajas (4 bits) en GPUs de 24 GB, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos; no disponible confirmacion.
- Latencia y throughput: no disponibles. El regimen de 3B activos sugiere un throughput alto por token generado en comparacion con un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (generacion anterior) | 30B / 3B | 262.144 (tipico) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B / 12,9B | 32.768 | Apache 2.0 | safetensors, GGUF |
| Modelos densos de ~30-35B | 30-35B / 30-35B | variable | variable | variable |

Los datos de la generacion anterior y de Mixtral se incluyen como referencia de categoria; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos habituales de los corpus web a gran escala.
- Riesgo de alucinacion: no cuantificado por el autor; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Idiomas soportados: no disponibles; no se puede confirmar la cobertura multilingue ni el rendimiento por idioma.
- Contexto: aunque el contexto nativo es de 1M de tokens, el rendimiento real en ventanas extremas puede degradarse y el coste de memoria del cache KV crece con la longitud, aunque las 2 cabezas KV lo mitigan.
- Cuantizacion: al ser una cuantizacion hibrida por capa, la calidad puede diferir de la del modelo base en tareas sensibles; el autor no publica evaluaciones de degradacion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si anaden restricciones adicionales.
- Produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en el mismo dia; no hay evidencia de uso en produccion ni validacion externa de la cuantizacion.
- Tool calling y modo thinking: no confirmados en la informacion disponible, lo que limita su uso en pipelines agenticos que dependan de function calling estructurado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vultr/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
