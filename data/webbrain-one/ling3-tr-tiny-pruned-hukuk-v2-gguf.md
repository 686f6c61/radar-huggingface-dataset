# webbrain-one/ling3-tr-tiny-pruned-hukuk-v2-GGUF

## Resumen

Ling3-TR-Tiny-Pruned-Hukuk v2 (GGUF) es un modelo de lenguaje especializado en derecho turco, publicado por webbrain-one como parte de la aplicacion de escritorio PekBilen. Se trata de un ajuste fino del modelo base webbrain-one/ling3-turkish-tiny-pruned, que a su vez deriva de inclusionAI/Ling-3.0-tiny mediante poda y adaptacion al turco. El modelo tiene 5.287.033.168 parametros totales y una arquitectura hibrida de tipo bailing_hybrid con 80 expertos por capa, de modo que activa aproximadamente 1.300 millones de parametros por token.

La version v2 se entrena sobre el mismo conjunto de datos que el modelo Qwen 3.5 9B v2 de la misma familia (webbrain-one/hukuk-dataset-v2, con 6.013 ejemplos), empleando LoRA por experto (rango 32, alfa 32) sobre todas las capas lineales, con perdida calculada unicamente en los tokens del asistente, learning rate 1e-4, una epoca y una longitud maxima de 12.288 tokens. El objetivo es ofrecer respuestas juridicas con citas y tareas de aplicacion en un modelo pequeno que quepa en equipos de baja memoria.

La relevancia actual del modelo radica en su enfoque de eficiencia: con solo 2,90 GB en cuantizacion IQ4_XS, alcanza en las tareas propias de la aplicacion (99 de 139) un rendimiento comparable al de Qwen 3.5 9B v2.1 con el modo de razonamiento desactivado (97 de 139), a costa de perder parte del conocimiento memorizado en preguntas de tipo cloze y en TRLawBench. La licencia es propietaria y privada, lo que condiciona fuertemente su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (mezcla de expertos, 80 expertos por capa) |
| Parametros totales | 5.287.033.168 |
| Parametros activos | ~1.300 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (2,90 GB), IQ4_NL (3,05 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | propietaria y privada (license: other, proprietary-private, todos los derechos reservados) |
| Formato de pesos | GGUF, mas matriz de importancia imatrix_ling_v2.dat (28 MB) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny, una arquitectura hibrida con mezcla de expertos de 80 expertos por capa, que fue podada y adaptada al turco (proceso de "heal" turco) para dar lugar a webbrain-one/ling3-turkish-tiny-pruned. Sobre esa base, la version Hukuk v2 aplica un ajuste fino con LoRA por experto de rango 32 y alfa 32 en todas las capas lineales. El entrenamiento usa el conjunto webbrain-one/hukuk-dataset-v2, compuesto por 6.013 ejemplos en el formato de prompt propio de la aplicacion PekBilen, con cada objetivo validado por los supervisores de la aplicacion.

Un detalle tecnico relevante es que la aplicacion ejecuta Ling sin modo de razonamiento, por lo que las lineas de plan se eliminaron del conjunto de entrenamiento. La perdida se calcula solo en los tokens del asistente, con learning rate 1e-4, una epoca y truncamiento a 12.288 tokens. La cuantizacion se calibro con una matriz de importancia generada a partir de prompts en el formato de la aplicacion, lo que explica que los GGUF publicados esten optimizados para ese caso de uso concreto.

## Capacidades

- Generacion de texto en turco orientada a tareas juridicas y de la aplicacion PekBilen.
- Respuestas con citas y cumplimiento de tareas verificadas por los supervisores de la aplicacion.
- Razonamiento sin modo de pensamiento: el modelo responde de forma directa, sin lineas de plan.
- Manejo de preguntas de legislacion (mevzuat) y de decisiones judiciales actuales.
- Capacidad multilingue limitada al turco; no se declaran otros idiomas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistencia juridica en escritorio: integrado en la aplicacion PekBilen, el modelo responde consultas de derecho turco en equipos de baja memoria gracias a sus 2,90 GB en IQ4_XS y a su reducido numero de parametros activos.
- Consulta de legislacion: responde preguntas sobre normativa turca (33 de 40 en la evaluacion del autor) con citas, adecuado para busquedas rapidas que luego se contrastan con la fuente primaria.
- Resumen y explicacion de decisiones judiciales: el modelo se entreno con 20 decisiones recientes no vistas durante el entrenamiento, por lo que puede emplearse para sintetizar resoluciones y extraer los puntos clave.
- Tareas guiadas de la aplicacion: las 139 tareas de un solo turno de PekBilen (99 resueltas) muestran su idoneidad para flujos de trabajo estructurados con un formato de prompt fijo.
- Despliegue local sin conexion: al ser un GGUF de menos de 3 GB, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada, lo que encaja en entornos con requisitos de privacidad.
- Prototipado de asistentes juridicos en turco: sirve como base para experimentar con recuperacion aumentada (RAG) sobre corpus legales, aunque la licencia propietaria limita su redistribucion.
- Filtrado y clasificacion de consultas legales: su tamano reducido permite procesar volumenes altos de consultas en turco con baja latencia antes de derivar los casos complejos a un modelo mayor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre 20 decisiones recientes no vistas en entrenamiento, 139 tareas de un solo turno de la aplicacion y 40 preguntas de legislacion. La inferencia se realizo con llama.cpp b11724, cuantizacion IQ4_XS y modo de pensamiento desactivado.

| Prueba | Ling v1 | Ling v2 | Qwen 3.5 9B v2.1 (sin pensamiento) |
|---|---:|---:|---:|
| Tareas de la aplicacion | 67 / 139 | 99 | 97 |
| Preguntas de legislacion | 36 / 40 | 33 | 38 |
| TRLawBench (97 preguntas OSYM) | 30 | 23 | 47 |
| HukukBERT cloze (acc / acc_norm / MCQ conversacional) | 50,8 / 49,3 / 62,7 | 40,8 / 42,5 / 56,3 | 73,6 / 71,1 / no disponible |

El autor senala que v2 supera ampliamente a v1 en las tareas de la aplicacion y se situa al nivel de Qwen 3.5 9B v2.1 sin pensamiento, pero pierde parte del conocimiento memorizado de v1 en pruebas de tipo cloze y en TRLawBench.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en IQ4_XS y 3,7-4,2 GB en IQ4_NL, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para no requerir aceleradores de gama alta.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o superiores; tambien puede ejecutarse en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (version b11724 o superior, usada en la evaluacion), Ollama y otros runners compatibles con GGUF; no se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles de forma oficial; el reducido numero de parametros activos (~1.300 millones) sugiere una latencia baja en hardware de consumo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en tareas de la aplicacion |
|---|---|---|---|---|
| Ling3-TR-Tiny-Pruned-Hukuk v2 | 5,29 mil millones (~1,3 mil millones activos) | no disponible | propietaria y privada | 99 / 139 |
| Qwen 3.5 9B v2.1 (sin pensamiento) | 9 mil millones (estimado) | no disponible | no disponible en la informacion | 97 / 139 |
| Ling3-TR-Tiny-Pruned-Hukuk v1 | 5,29 mil millones (~1,3 mil millones activos) | no disponible | propietaria y privada | 67 / 139 |

La comparativa se limita a los modelos evaluados por el autor en la misma bateria; no se dispone de datos de otros modelos juridicos en turco para una comparacion independiente.

## Limitaciones y advertencias

- Calidad: con aproximadamente 1.300 millones de parametros activos, es un modelo pequeno; el propio autor advierte que sus salidas no constituyen asesoramiento juridico y deben verificarse con la fuente primaria.
- Perdida de conocimiento memorizado: v2 empeora respecto a v1 en HukukBERT cloze (40,8 frente a 50,8 en exactitud) y en TRLawBench (23 frente a 30), por lo que no es adecuado para preguntas cerradas de memoria.
- Idioma: solo se declara turco; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia: propietaria y privada con todos los derechos reservados; se prohibe copiar, distribuir, compartir con terceros o republicar el modelo o sus derivados sin permiso escrito de webbrain-one, lo que impide su uso comercial o en entornos de codigo abierto.
- Contexto: no se publica la longitud de contexto soportada, lo que dificulta planificar su uso en documentos largos.
- Alucinacion: como todo modelo de lenguaje, puede generar citas o referencias normativas inexactas; la evaluacion del autor ya muestra un descenso en preguntas de legislacion respecto a v1 (33 frente a 36 sobre 40).
- Despliegue: los GGUF estan calibrados con una matriz de importancia especifica de la aplicacion, por lo que el rendimiento fuera de ese formato de prompt puede diferir del reportado.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/ling3-tr-tiny-pruned-hukuk-v2-GGUF
- Modelo base: https://huggingface.co/webbrain-one/ling3-turkish-tiny-pruned
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/webbrain-one/hukuk-dataset-v2
- Sitio del autor: https://webbrain.one/
- Repositorio del agente de navegador: https://github.com/webbrain-one/webbrain
