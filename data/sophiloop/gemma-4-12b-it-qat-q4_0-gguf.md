# sophiloop/gemma-4-12B-it-qat-q4_0-gguf

## Resumen

`sophiloop/gemma-4-12B-it-qat-q4_0-gguf` es un espejo (mirror) byte a byte de los ficheros publicados en el repositorio upstream `google/gemma-4-12B-it-qat-q4_0-gguf`, mantenido por el usuario `sophiloop` para que su aplicacion SoPhi Companion pueda descargar los pesos desde una fuente bajo su control. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia de los pesos oficiales de Google en formato GGUF cuantizado a `q4_0` mediante QAT (quantization-aware training).

El modelo subyacente es Gemma 4 12B en su variante instruct (`-it`), con 11.907.350.576 parametros segun los metadatos del Hub y un tamano de repositorio de 7,0 GB, coherente con una cuantizacion de 4 bits del modelo de 12B. La licencia declarada en el repositorio es Apache 2.0, aunque la model card remite a la pagina upstream para la licencia y la documentacion completas.

Su relevancia practica es acotada: al ser un mirror sin model card propia, no anade informacion tecnica sobre el modelo y su valor depende enteramente de la fidelidad de la copia respecto al repositorio de Google. Es util para despliegues que necesiten una fuente estable y controlada de los pesos GGUF QAT de Gemma 4 12B instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente: Gemma 4 12B instruct, segun el nombre del repositorio) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `q4_0` (cuantizacion de 4 bits, generada con QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (declarada en el repositorio; la model card remite a la pagina upstream) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: la model card del mirror se limita a indicar que se trata de una copia byte a byte de los ficheros del repositorio `google/gemma-4-12B-it-qat-q4_0-gguf` en el commit `29d097773436b69ff9feafd636ab4cf873786537`. Por el nombre del repositorio upstream se deduce que el modelo base es Gemma 4 de 12B en variante instruct, y que la cuantizacion `q4_0` se ha obtenido mediante QAT (quantization-aware training), una tecnica en la que el modelo se entrena o ajusta simulando la cuantizacion para reducir la perdida de calidad respecto a una cuantizacion post-entrenamiento naive.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, arquitectura MoE o hibrida). Toda esa informacion deberia consultarse en la pagina upstream de Google, que la model card de este mirror referencia explicitamente.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational`, lo que indica un ajuste orientado a dialogo multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que los ficheros pueden servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada. Al ser un mirror sin model card propia, no se documenta ninguna capacidad adicional.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub aparece vacio.

## Casos de uso

- Despliegue local de un asistente conversacional: al estar en formato GGUF `q4_0`, los pesos pueden cargarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que permite ejecutar un modelo de 12B en aproximadamente 7 GB de pesos sin depender de servicios en la nube.
- Integracion en la aplicacion SoPhi Companion: el proposito declarado del mirror es servir los pesos desde una fuente controlada por el autor, de modo que la aplicacion pueda descargar el modelo de forma reproducible y sin depender de la disponibilidad del repositorio de Google.
- Pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` permite servir el modelo a traves de infraestructura de endpoints de Hugging Face o de servidores compatibles (por ejemplo, vLLM con soporte GGUF o llama.cpp server) para exponer una API de chat.
- Evaluacion comparativa de cuantizaciones QAT: al disponer de los pesos `q4_0` generados con QAT, es posible medir la degradacion respecto al modelo en precision completa en tareas de generacion y dialogo, un caso habitual en equipos que calibran el coste/calidad de despliegues cuantizados.
- Prototipado de aplicaciones de chat en estaciones de trabajo: con 7 GB de pesos, el modelo cabe en GPUs consumer de 8-12 GB de VRAM, lo que facilita iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Archivado y reproducibilidad de pesos: al ser una copia byte a byte identificada por commit, el repositorio sirve como referencia reproducible para auditorias o para garantizar que una version concreta del modelo sigue disponible aunque el upstream cambie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB solo para los pesos en `q4_0`; con overhead de contexto KV cache y runtime, se recomienda un minimo de 8-10 GB de VRAM para contextos moderados.
- GPU recomendadas: no hay datos especificos del autor; por tamano, el modelo es adecuado para GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, y para GPUs de datacenter como A100 o H100 si se busca mayor throughput o contextos largos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion `q4_0`, siempre que se ajuste el tamano de contexto.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y, potencialmente, endpoints de Hugging Face dada la etiqueta `endpoints_compatible`. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sophiloop/gemma-4-12B-it-qat-q4_0-gguf (este mirror) | 11.907.350.576 | no disponible | GGUF `q4_0` | Apache 2.0 (segun repo) | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-12B-it-qat-q4_0-gguf (upstream) | no disponible en esta ficha | no disponible | GGUF `q4_0` | no disponible en esta ficha (remitir a la pagina upstream) | Hugging Face, repositorio oficial de Google |
| Otras cuantizaciones GGUF de Gemma 4 12B instruct | no disponible | no disponible | GGUF (distintos niveles) | no disponible | no disponible |

La unica comparativa directa posible con la informacion proporcionada es frente al repositorio upstream del que se copia; no se dispone de datos de benchmarks ni de especificaciones de alternativas para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Es un mirror sin model card propia: no documenta arquitectura, contexto, idiomas ni capacidades; cualquier decision tecnica debe basarse en la pagina upstream de Google.
- La licencia Apache 2.0 aparece en el frontmatter de la model card del mirror, pero la propia model card indica que la licencia debe consultarse en la pagina upstream; conviene verificar las condiciones reales antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-20), lo que indica un uso muy limitado y sin validacion comunitaria.
- Al ser una copia byte a byte de un commit concreto, no recibira actualizaciones ni correcciones del upstream; si Google publica una revision, este mirror quedara desactualizado.
- La cuantizacion `q4_0` introduce perdida de precision respecto al modelo en precision completa; aunque QAT mitiga parte de esa degradacion, no se han publicado mediciones en esta ficha.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo subyacente en la informacion disponible.
- El campo de idiomas del Hub esta vacio, por lo que no se puede confirmar el soporte multilingue desde los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sophiloop/gemma-4-12B-it-qat-q4_0-gguf
- Repositorio upstream (Google): https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Commit exacto copiado: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/29d097773436b69ff9feafd636ab4cf873786537
