# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S

## Resumen

XBY DeepSeek-V4.1-Flash-1214-Uncensored GGUF UD-IQ1_S es una cuantizacion GGUF de precision mixta, extremadamente agresiva en bits (UD-IQ1_S), del modelo multimodal DeepSeek-V4.1-Flash-1214 en su variante sin censura publicada por el usuario xiaobaiyuan666. Parte de los pesos de DeepSeek (modelo oficial), de la version completa "XBY" sin censura y de la cuantizacion Unsloth UD-IQ1_S, y reempaqueta el resultado en cinco ficheros GGUF mas un proyector visual BF16, con un total de 234,32 GB (218,23 GiB) en disco.

El modelo tiene 748.494.643.824 parametros segun los metadatos del Hub y se distribuye bajo licencia MIT. Su proposito es permitir la ejecucion de un modelo de esta escala en hardware con memoria muy limitada (incluso CPU, como demuestra el benchmark incluido con llama.cpp y 16 hilos), sacrificando precision numerica a cambio de viabilidad de despliegue. La etiqueta "uncensored" indica que se ha retirado o reducido la capa de rechazo del modelo original, aunque el propio autor advierte de que siguen siendo posibles las negativas, los errores y las salidas inseguras.

La relevancia actual reside en que demuestra una receta reproducible de cuantizacion de 1 bit efectiva (UD-IQ1_S con expertos de precision mixta, tabla Engram en IQ4_NL y proyecciones selectivas en Q8_0) para modelos de casi 750.000 millones de parametros, con soporte multimodal y compatibilidad con endpoints y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta deepseek_v41); detalles de MoE y capas no disponibles |
| Parametros totales | 748.494.643.824 |
| Parametros activos | No disponible (no se indica si es MoE ni el numero de expertos activos) |
| Longitud de contexto | 16.384 configurados en el benchmark del autor; contexto maximo nominal no disponible |
| Tipos de cuantizacion | UD-IQ1_S (precision mixta); expertos IQ4_NL; proyecciones de atencion y de shared-expert down en Q8_0 (capas 10-36); tabla Engram en IQ4_NL; proyector visual en BF16 |
| Idiomas soportados | No disponible en la model card (los tags no listan idiomas); el autor menciona pruebas con chino |
| Licencia | MIT |
| Formato de pesos | GGUF (5 particiones) + proyector visual BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni el proceso de entrenamiento original en la Informacion proporcionada. Los metadatos indican arquitectura `deepseek_v41`, pipeline `image-text-to-text` (entrada imagen + texto, salida texto) y presencia de una tabla Engram (portada en la particion 5 del GGUF) y de proyecciones de atencion y de shared-expert down (54 proyecciones, 27+27 en capas 10-36), lo que apunta a un transformer con componentes MoE y una memoria o tabla Engram asociada, pero no se aportan capas, dimensiones, numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO).

En cuanto a la cuantizacion y sus innovaciones, el paquete conserva los expertos de precision mixta de Unsloth (UD-IQ1_S), la tabla Engram en IQ4_NL y el proyector visual en BF16, mientras que las 54 proyecciones XBY de las capas 10-36 se mantienen en Q8_0 tras reempaquetar las particiones 2 a 4. Frente a la variante XBY UD-IQ2_XXS, este paquete ocupa 67,27 GB menos en disco (aproximadamente un 22,3% de ahorro). El autor advierte explicitamente que el tamano de fichero no predice la memoria en tiempo de ejecucion, la velocidad ni la calidad de las respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Jinja (`--jinja` en llama.cpp).
- Entrada multimodal imagen-texto a texto: procesa imagenes mediante proyector BF16 (probado con identificacion de imagen de color solido).
- Razonamiento aritmetico y extraccion de texto en chino, segun las cinco pruebas de humo realizadas por el autor.
- Recuperacion/retrieval de texto corto y generacion de argumentos de herramientas (tool parameter), segun esas mismas pruebas de humo.
- Soporte de tool calling y function calling: no se documenta formalmente, pero un test de "tool parameters" pasa.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita.
- Multilingue: no documentado; las pruebas incluyen chino, pero no se garantizan otros idiomas.
- Modo "uncensored": la version de la que deriva elimina o relaja los filtros de rechazo, segun nomenclatura y aviso del autor.
- Compatible con endpoints (`endpoints_compatible` como tag).

## Casos de uso

- Despliegue de un modelo de 748.000 millones de parametros en servidores CPU sin GPU: el benchmark del autor muestra que corre en un AMD EPYC 9575F con 16 hilos y llama.cpp b13304, produciendo 9,49 tokens/s de extremo a extremo, lo que permite investigacion y prototipado en entornos sin acelerador.
- Evaluacion de tecnicas de cuantizacion extrema (1 bit IQ1_S): util para investigadores que comparan calidad vs. tamano frente a UD-IQ2_XXS, Q4_K_M y otras variantes, con la ventaja de disponer de SHA256SUMS, samples y manifiesto de compilacion reproducibles.
- Investigacion sobre alineacion y censura: al derivar de una version sin censura, sirve para estudiar tasas de rechazo, sesgos residuales y comportamiento en dominios sensibles, siempre en entornos controlados y con las advertencias del autor.
- Pruebas de pipeline multimodal en local: el proyector BF16 permite experimentar con entrada de imagen-texto y captions o QA sobre imagenes pequenas medianas, aunque el modelo estara muy limitado por la cuantizacion.
- Fine-tuning experimental o comparacion de prompts con `--jinja`: la plantilla de chat y el servidor `llama-server` permiten A/B test de prompts y sistemas sin reentrenar.
- Infraestructura de investigacion en universidades o laboratorios con RAM pero sin GPUs: 234 GB de pesos pueden cargarse en nodos de CPU con memoria suficiente (16.384 tokens de contexto en configuracion de una sola ranura).
- Demostraciones y prototipos privados de asistentes conversacionales con contenido no filtrado, con la advertencia de que el propio autor indica que pueden darse errores, rechazos y contenido inseguro.

## Benchmarks y rendimiento

Unica medicion publicada en la model card, realizada por el autor en CPU:

| Plataforma | Hilo / software | Contexto | Metrica | Valor |
|---|---|---|---:|---:|
| AMD EPYC 9575F, 16 hilos, Linux, llama.cpp b13304 | 1 slot | 16.384 | Tokens/s extremo a extremo (mediana de 3 tiradas, 64 tokens) | 9,49 |
| AMD EPYC 9575F, 16 hilos, Linux, llama.cpp b13304 | 1 slot | 16.384 | Primer evento no vacio | 1193,15 ms |
| AMD EPYC 9575F, 16 hilos, Linux, llama.cpp b13304 | 1 slot | 16.384 | Tokens/s estimados tras el primer evento | 11,38 |

Pruebas de humo superadas: aritmetica, extraccion en chino, retrieval de texto corto, parametros de herramienta y reconocimiento de imagen de color solido (5 de 5). El autor advierte que estas pruebas no miden calidad de codigo, precision en contexto largo, throughput concurrente ni tasa de rechazo. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 234,32 GB (218,23 GiB) para los 5 ficheros GGUF mas el proyector BF16.
- VRAM/RAM para inferencia: no se indica una cifra exacta; con 748.000 millones de parametros a IQ1_S mas anadidos en Q8_0 y BF16, se necesita un nodo con al menos 234 GB de memoria utilizable (RAM del sistema o VRAM combinada). El propio autor advierte que el tamano de fichero no predice la memoria en ejecucion.
- GPU recomendadas: no disponibles en la Informacion proporcionada. Por tamano, un modelo de esta magnitud no cabe en una GPU consumer (RTX 4090, 24 GB) ni en una sola GPU de datacenter (A100 80 GB, H100 80 GB) sin offload masivo a CPU o multiples GPUs, pero no hay recomendaciones del autor.
- Configuracion probada: CPU AMD EPYC 9575F, 16 hilos, `-ngl 0 --device none --no-mmproj-offload`, `-c 16384`, 1 slot; 9,49 tokens/s.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de la arquitectura deepseek_v41; el autor indica que se necesita una build de llama.cpp compatible; uso de mmproj BF16 para vision; no se documenta vLLM, TGI, Ollama ni launchers especificos.
- Latencia: primer evento no vacio ~1,19 s en la configuracion CPU probada. Throughput: ~9,5-11,4 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| XBY DeepSeek-V4.1-Flash-1214-Uncensored GGUF UD-IQ1_S (este) | 748.494.643.824 | 16.384 configurados en benchmark | 9,49 tokens/s CPU (EPYC 9575F, 16 hilos) | MIT | Hugging Face, GGUF |
| XBY UD-IQ2_XXS (mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face, GGUF; 67,27 GB mayor que este |
| DeepSeek-V4.1-Flash-1214 (original de DeepSeek) | No disponible | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Unsloth DeepSeek-V4.1-Flash-1214-GGUF UD-IQ1_S | No disponible | No disponible | No disponible | No disponible | Hugging Face, GGUF |

No hay datos de rendimiento comparativo ni de tarea (benchmarks de calidad) para establecer una comparativa en cifras; solo se conoce la relacion de tamano en disco con la variante IQ2_XXS y las fuentes de los pesos.

## Limitaciones y advertencias

- La cuantizacion IQ1_S es extremadamente agresiva (hasta ~1 bit en expertos); cabe esperar degradacion de calidad no medida en el material publicado.
- La etiqueta "uncensored" y el nombre son orientativos: el propio autor advierte de que siguen siendo posibles rechazos, errores y contenido inseguro.
- No hay evaluacion formal de calidad: las cinco pruebas de humo no miden codigo, contexto largo, concurrencia ni tasa de rechazo.
- Contexto configurado de 16.384 tokens en el benchmark; el maximo soportado por el modelo no esta documentado.
- Idiomas soportados no documentados; las pruebas incluyen chino, no hay garantia de espanol u otros idiomas.
- Arquitectura interna, numero de expertos activos y datos de entrenamiento no disponibles; esto dificulta razonar sobre capacidades y riesgos.
- Licencia MIT, pero hereda las limitaciones derivadas del modelo base y de la version "uncensored"; revisar terminos de uso de DeepSeek y condiciones de redistribucion antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en la informacion proporcionada, por lo que no hay evidencia externa de validacion por la comunidad.
- El tamano de fichero no predice memoria, velocidad ni calidad de respuesta en tiempo de ejecucion, segun el autor.
- El uso de llama.cpp requiere una build compatible con deepseek_v41 y el proyector visual BF16.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S
- Version completa XBY sin censura (base): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion Unsloth de referencia: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-IQ1_S
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante XBY UD-IQ2_XXS: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/tree/30c3ef084ab64f7d12f0b049a3f091026612ab43
- Sumas de verificacion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-IQ1_S/blob/main/LICENSE
- Informe de rendimiento y muestras: rutas `benchmarks/report.md`, `benchmarks/results.json` y `benchmarks/iq.built.json` dentro del repositorio
