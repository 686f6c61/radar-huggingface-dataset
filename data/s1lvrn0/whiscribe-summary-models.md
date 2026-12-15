# s1lvrn0/whiscribe-summary-models

## Resumen

`s1lvrn0/whiscribe-summary-models` es un repositorio de Hugging Face que redistribuye una copia sin modificar del archivo `gemma-4-E2B-it-Q4_0.gguf`, la cuantizacion Q4_0 en formato GGUF que el proyecto ggml-org genero a partir de `google/gemma-4-E2B-it`. El autor del repositorio, s1lvrn0, lo mantiene como direccion fija de descarga para Whiscribe, una aplicacion que resume reuniones en un Mac (puntos clave, decisiones y acciones) ejecutando el modelo en local mediante llama.cpp, de modo que ningun contenido de la reunion sale del equipo.

El modelo subyacente es Gemma 4 E2B-it, un modelo instructivo de Google con 4.628.569.635 parametros segun los metadatos del Hub y un tamano de repositorio de 2,8 GB. La ficha es relevante para desarrolladores que necesitan un modelo de resumen local, con licencia Apache 2.0 y compatible con endpoints, que quepa en un portatil y se pueda integrar en flujos de transcripcion y postprocesado sin depender de la nube.

Conviene subrayar que este repositorio no aporta entrenamiento, ajuste fino ni cambios en los pesos: es un espejo de un artefacto de terceros. Cualquier evaluacion tecnica debe remitirse al modelo base de Google y a la conversion de ggml-org.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `gemma-4-E2B-it-Q4_0.gguf`, 2.841.481.184 bytes) |

Datos adicionales del repositorio: SHA-256 del archivo `8e30dff3ac4c8434c49a7036fa15564bdbb6044e42bf04550bf1a096ad7e6a52`; revision de origen en ggml-org `2a8538c2e2d4687953a86c422c7c623cfd022880`; etiquetas `gguf`, `quantized`, `whiscribe`, `endpoints_compatible`, `conversational`, `region:us`; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Gemma 4 E2B-it en la documentacion proporcionada: no se detalla si emplea transformer denso, mezcla de expertos, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del corpus, fases de instruccion, RLHF o DPO).

Lo unico verificable es el proceso de postprocesado: ggml-org convirtio los pesos originales de Google a GGUF y aplico una cuantizacion Q4_0, que almacena los pesos en bloques de 4 bits con una escala por bloque. El repositorio de s1lvrn0 copia ese archivo byte a byte, sin re-cuantizar ni modificar metadatos del modelo. El identificador "E2B" sugiere una variante eficiente de 2B parametros efectivos, pero los metadatos del Hub informan de 4,63 mil millones de parametros totales; esta discrepancia no se aclara en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo instructivo (`-it`), orientada a resumen y extraccion de informacion estructurada.
- Resumen de transcripciones de reuniones para producir puntos clave, decisiones y acciones, que es el caso de uso declarado por Whiscribe.
- Ejecucion local con llama.cpp, sin llamadas de red, lo que permite tratar contenido confidencial.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue detras de una API compatible con OpenAI.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.

## Casos de uso

- Resumen de reuniones en local: Whiscribe descarga este GGUF y lo ejecuta con llama.cpp en un Mac para generar puntos clave, decisiones y acciones a partir de la transcripcion, manteniendo la conversacion completamente en el dispositivo.
- Actas automaticas para equipos distribuidos: el modelo recibe la transcripcion y devuelve un resumen estructurado que se guarda junto al audio; al ser GGUF Q4_0 de 2,8 GB, cabe en portatiles con 16 GB de RAM unificada.
- Postprocesado de pipelines de ASR: integrado tras un motor de reconocimiento de voz, el modelo convierte texto plano en un acta con secciones, sin necesidad de infraestructura de GPU en la nube.
- Asistente de notas para cumplimiento normativo: al no salir los datos del equipo, encaja en entornos donde las transcripciones no pueden enviarse a APIs externas.
- Prototipado de aplicaciones de escritorio: el repositorio ofrece una URL estable con SHA-256 verificable, util para fijar la version del modelo en el instalador de una app.
- Servicio interno compatible con OpenAI: desplegado con llama.cpp server o vLLM (si soporta el formato), permite que herramientas existentes apunten a un endpoint local para tareas de resumen.
- Generacion de resumenes de documentos largos en equipos sin GPU dedicada: la cuantizacion Q4_0 reduce el peso a 2,8 GB y permite inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de calidad de resumen, y la model card se limita a describir el origen del archivo y su licencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_0 ocupa 2,84 GB; con la cache KV y el contexto habitual se recomienda un minimo de 4-6 GB de memoria disponible, aunque el valor exacto depende de la longitud de contexto, que no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con 6 GB o mas de VRAM deberia poder cargarlo, pero no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB de VRAM (por ejemplo, series RTX 3060, 4060 o superiores), aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp es el runtime declarado por el autor; tambien es compatible con endpoints (etiqueta `endpoints_compatible`) y con servidores que acepten GGUF. Ollama, vLLM o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| s1lvrn0/whiscribe-summary-models (Gemma 4 E2B-it Q4_0) | 4,63 B (metadatos Hub) | no disponible | GGUF Q4_0 | Apache 2.0 | Espejo sin modificar de ggml-org/gemma-4-E2B-it-GGUF |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base original de Google |
| ggml-org/gemma-4-E2B-it-GGUF | no disponible | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Origen de la conversion y de la Q4_0 |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria; la unica diferencia verificable entre este repositorio y `ggml-org/gemma-4-E2B-it-GGUF` es que aqui solo se publica el archivo Q4_0 y se fija una revision concreta.

## Limitaciones y advertencias

- El repositorio no es un modelo propio: cualquier limitacion de Gemma 4 E2B-it (sesgos, alucinaciones, calidad de resumen) se hereda sin cambios.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado y el caso de uso declarado (Whiscribe) esta descrito en ingles.
- La cuantizacion Q4_0 introduce perdida de precision frente a los pesos originales; no se han publicado evaluaciones del impacto en calidad.
- La licencia Apache 2.0 permite uso comercial, pero Gemma es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google; conviene revisar la licencia de Gemma 4 enlazada por el autor.
- La longitud de contexto no esta documentada, lo que dificulta planificar resumenes de reuniones muy largas sin chunking.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de verificacion independiente del SHA-256 mas alla de lo declarado.
- Riesgo de alucinacion en resumenes: como cualquier modelo generativo, puede inventar decisiones o acciones no presentes en la transcripcion; en un contexto de actas conviene validacion humana.
- No se especifica el pipeline ni la tarea en los metadatos del Hub, por lo que las integraciones automaticas deben configurarse manualmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s1lvrn0/whiscribe-summary-models
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conversion y cuantizacion de origen: https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF (revision `2a8538c2e2d4687953a86c422c7c623cfd022880`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
