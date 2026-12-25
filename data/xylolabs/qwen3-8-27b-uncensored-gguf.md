# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-Uncensored-GGUF es una recopilacion de diez builds en formato GGUF del modelo Qwen3.8-27B de Qwen, redistribuido por Xylolabs junto con el autor hletrd. El modelo de base es un modelo de lenguaje denso de 27.320.697.856 parametros, nativo de vision-lenguaje, pensado para tareas de codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte.

La particularidad de esta distribucion es que las negativas (refusals) se han eliminado del modelo de lenguaje mediante una proyeccion sin entrenamiento (abliteration), mientras que el codificador visual se mantiene sin cambios y se distribuye como un projector aparte, mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf, de 0,629 GB. Los pesos completos en BF16 residen en hletrd/Qwen3.8-27B-Uncensored.

Es relevante ahora porque permite ejecutar un modelo multimodal de 27B en llama.cpp con cuantizaciones que van desde 10,8 GB (Q2_K) hasta 29,0 GB (Q8_0), lo que hace viable su despliegue en GPUs de consumo de 24 GB con contexto holgado en la variante Q4_K_M (17,5 GB incluyendo el projector). La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision (modelo de lenguaje y vision-lenguaje) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (generadas con importance matrix) |
| Idiomas soportados | Ingles y coreano (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repositorio base hletrd/Qwen3.8-27B-Uncensored) |

Otros datos disponibles: dimension oculta de 5120, tamano de token embedding de 24 (el dato se interrumpe en la informacion proporcionada), tamano del repositorio de 170,6 GB, pipeline image-text-to-text, biblioteca gguf, 23.244 descargas y creado el 23 de noviembre de 2026.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal denso de 27B con codificador de vision acoplado, construido sobre la base arquitectonica de Qwen3.5. La informacion disponible indica que se ha entrenado en dos etapas, preentrenamiento y postentrenamiento, y que incluye control flexible del modo de razonamiento: el modo thinking esta activado por defecto, puede desactivarse por peticion, y la profundidad de razonamiento se ajusta mediante el parametro reasoning_effort, con retencion del contexto de razonamiento historico mediante preserve_thinking. El numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no se detallan en la informacion proporcionada.

La modificacion de esta distribucion es una eliminacion de negativas sin entrenamiento (training-free projection), aplicada solo al modelo de lenguaje; el codificador visual es identico al de upstream. El autor documenta una reclaboracion completa el 22 de diciembre de 2026 de las diez cuantizaciones, el projector Q8_0 y la importance matrix, con un nuevo pase de eliminacion de negativas que se mantiene mas cerca de upstream. Las cuantizaciones se han generado con importance matrix (imatrix) y evaluadas con llama-perplexity frente al modelo BF16 uncensored sobre WikiText-2 (80 fragmentos), chat (40 fragmentos) y texto reservado (40 fragmentos), a 512 tokens por fragmento.

## Capacidades

- Generacion de texto y razonamiento en modo thinking controlable por peticion (thinking activado por defecto, desactivable, con reasoning_effort y preserve_thinking).
- Codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte, con planificacion autonoma y manejo de retroalimentacion del entorno.
- Comprension nativa de imagen y video (vision-lenguaje): diagramas STEM, documentos y videos de hasta una hora de duracion.
- Soporte de tool calling y ejecucion de agentes multi-paso: la model card cita compatibilidad con harnesses y herramientas de desarrollo populares.
- Multilinguee limitado a ingles y coreano segun los metadatos.
- Salida sin negativas en el modelo de lenguaje, orientada a contenido no restringido.
- Compatibilidad con el ecosistema llama.cpp mediante servidor con plantilla de chat Jinja (--jinja).
- El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque esta distribucion concreta solo se empaqueta en GGUF.

## Casos de uso

- Analisis de documentos y diagramas tecnicos: el modelo procesa imagenes junto con texto, de modo que se le puede alimentar un diagrama de arquitectura o una figura de paper y pedirle una explicacion o un plan de implementacion en la misma conversacion.
- Revision de codigo en pipelines de integracion continua: con soporte de tool calling y ejecucion de tareas multi-paso, puede integrarse en un flujo que lea un diff, ejecute herramientas de lint o test y proponga parches.
- Agentes autonomos de desarrollo: el modelo base esta optimizado para planificacion autonoma y respuesta a la retroalimentacion del entorno, lo que permite bucles de ejecucion largos con reintentos.
- Asistencia a investigacion con vision: extraccion de informacion de figuras, tablas e imagenes de publicaciones y sintesis posterior en texto.
- Atencion al cliente y conversacion multi-turno: el modo thinking desactivable reduce latencia en respuestas simples, mientras que thinking activado sirve para consultas complejas.
- Procesamiento de video de larga duracion: la vision nativa admite videos de hasta una hora, util para resumenes de reuniones o analisis de grabaciones.
- Despliegue en entornos sin censura para investigacion de seguridad y evaluacion de modelos: permite estudiar el comportamiento del modelo sin filtros de negativa para analizar sesgos y riesgos.
- Ejecucion local en estacion de trabajo: con Q4_K_M y el projector (17,5 GB) cabe en una GPU de 24 GB con margen para contexto, adecuado para prototipado sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados del modelo base medidos en BF16, antes de cuantizar, con thinking desactivado (segun la model card):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

Fidelidad de las cuantizaciones respecto al BF16 uncensored (WikiText-2, chat y texto reservado, 512 tokens por fragmento; KL medio y acuerdo top-1):

| Build | Pesos (GB) | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Q2_K | 10,803 | 0,133633 | 86,45% | 6/7 |
| IQ3_S | 12,598 | 0,063002 | 91,32% | 7/7 |
| IQ3_M | 13,117 | 0,051235 | 92,19% | 7/7 |
| Q3_K_M | 13,355 | 0,048001 | 92,33% | 7/7 |
| Q4_K_S | 15,428 | 0,022991 | 94,91% | 7/7 |
| IQ4_XS | 15,545 | 0,023005 | 94,68% | 7/7 |
| Q4_K_M | 16,876 | 0,015501 | 95,95% | 7/7 |
| Q5_K_M | 19,866 | 0,005761 | 97,49% | 7/7 |
| Q6_K | 22,431 | 0,002642 | 98,06% | 7/7 |
| Q8_0 | 29,047 | 0,001366 | 98,92% | 7/7 |

Las variantes marcadas con asterisco en la model card (Q2_K, IQ3_S, IQ3_M, Q3_K_M) estan por debajo de 4,5 bits por peso y estan pensadas para equipos con memoria limitada. No se han publicado resultados de benchmarks frente a modelos de la competencia en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU con Q4_K_M mas el projector de vision: 17,5 GB segun el autor, lo que cabe en una GPU de 24 GB con margen para contexto.
- VRAM estimada segun cuantizacion (solo pesos): 10,8 GB para Q2_K, 15,4 GB para Q4_K_S, 16,9 GB para Q4_K_M, 22,4 GB para Q6_K y 29,0 GB para Q8_0; a ello se suma el projector de 0,629 GB y la memoria de contexto.
- GPU de consumo: viable en RTX 4090 o tarjetas de 24 GB con Q4_K_M; las variantes Q6_K y Q8_0 requieren mas de 24 GB o descompresion parcial a CPU.
- GPU de datacenter: Q8_0 cabe holgadamente en A100 80 GB, H100 y similares.
- Opciones de despliegue: llama.cpp (recomendado b12343 o posterior), con llama-server y plantilla Jinja (--jinja, -fa on, -ngl 99); el flag -hf descarga tambien el projector de vision. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, aunque no en este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (original) | 27B denso | No disponible | MMLU 82,63%, GSM8K 88,63%, IFEval 80,41% | Apache-2.0 | Hugging Face, Transformers, vLLM, SGLang |
| Qwen3.8-27B-Uncensored (BF16) | 27B denso | No disponible | MMLU 82,92%, GSM8K 87,95%, IFEval 82,62% | Apache-2.0 | Hugging Face (hletrd/Qwen3.8-27B-Uncensored) |
| Qwen3.8-27B-Uncensored-GGUF (esta ficha) | 27B denso | No disponible | Igual que el BF16 uncensored; cuantizaciones con KL entre 0,001366 y 0,133633 | Apache-2.0 | Hugging Face (GGUF para llama.cpp) |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros no se puede elaborar con la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar negativas: no aplica rechazos de seguridad y puede producir contenido inapropiado, peligroso o sesgado; debe restringirse su uso a entornos controlados o con filtros externos.
- La eliminacion de negativas es una modificacion de pesos sin entrenamiento; los benchmarks del modelo uncensored apenas varian respecto al original, pero pueden aparecer degradaciones en casos de borde no medidos por estas pruebas.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; el castellano no figura como idioma soportado.
- Riesgo de alucinacion propio de un modelo de 27B en tareas abiertas, agravado por el modo thinking desactivado por defecto en los benchmarks; la model card no publica metricas de fidelidad factual.
- La cuantizacion Q2_K y las variantes IQ3 reducen la calidad (KL medio 0,133633 en Q2_K frente a 0,001366 en Q8_0); el autor las destina a equipos con memoria limitada.
- La longitud de contexto no se especifica en la informacion proporcionada; el contexto alojado en Qwen Cloud (1M) es una caracteristica del servicio gestionado, no una garantia del modelo local.
- El repositorio ocupa 170,6 GB en el Hub por incluir las diez cuantizaciones y el projector; la descarga individual se hace por variante.
- Es necesario usar llama.cpp b12343 o posterior y la plantilla Jinja (--jinja) para el formato de chat correcto.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- La model card no documenta el dataset de entrenamiento ni el proceso de alineamiento, por lo que no se puede auditar la composicion de los datos.
- Los metadatos del Hub indican 0 likes y el modelo se ha actualizado el 24 de diciembre de 2026; el autor declara una reclaboracion reciente (22 de diciembre de 2026) que conviene verificar frente a los checksums del MANIFEST.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos BF16 uncensored: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- GGUF del autor original: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Projector de vision: mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf (en el repositorio)
- Documentacion de benchmarks: BENCHMARKS.md (en el repositorio)
- Datos brutos de precision: accuracy-by-size.csv (en el repositorio)
- Importance matrix: Qwen3.8-27B-Uncensored.imatrix (en el repositorio)
- Checksums: MANIFEST (en el repositorio)
- Release de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
