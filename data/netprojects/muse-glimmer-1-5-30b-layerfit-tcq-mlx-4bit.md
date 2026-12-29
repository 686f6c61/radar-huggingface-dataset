# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit es una cuantizacion de 4 bits del modelo denso Muse-Glimmer-1.5-30B de Meta, preparada por netprojects para ejecutarse en Macs con Apple Silicon mediante MLX. El modelo base esta orientado a programacion y trabajo de agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1M de tokens. La cuantizacion emplea LayerFit con TCQ (trellis-coded quantization), una tecnica que codifica los pesos de forma conjunta en lugar de uno a uno para reducir la perdida de fidelidad respecto al modelo en BF16.

La relevancia de esta publicacion radica en que comprime un modelo de 30B parametros a un repositorio de 16,2 GB, con un pico de memoria medido de 18,2 GB en las pruebas del autor, manteniendo el 96,0 % de coincidencia en el siguiente token frente al original en respuestas propias y el 91,3 % en documentos. Incluye soporte de entrada de imagen (image-text-to-text) y de tool calling, y se distribuye bajo licencia Apache-2.0. Esta pensada exclusivamente para el ecosistema MLX (MLX-VLM y oMLX) y no funciona en GPU NVIDIA o AMD ni en LM Studio, Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); cuantizacion MLX con codificador TCQ incluido en el repositorio |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 1M de tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits LayerFit TCQ (esta build); el autor publica tambien variantes de 8, 6, 5, 4, 3,5, 3, 2,5 y 2 bits |
| Idiomas soportados | No disponible (los tests de documentos incluyen prosa, codigo, matematicas y otros idiomas, sin listado oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`, requiere `--trust-remote-code`) |

Otros datos del repositorio: ID `netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit`, tamano de 16,2 GB, pipeline `image-text-to-text`, 302 descargas y 13 likes en el momento de la consulta. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros disenado para programacion y flujos de agentes, con razonamiento de esfuerzo ajustable y contexto de 1M de tokens. Sobre ese modelo, esta build aplica cuantizacion de 4 bits mediante LayerFit con TCQ (trellis-coded quantization), que agrupa los pesos en una estructura de trellis para codificarlos conjuntamente y preservar mejor la distribucion original que una cuantizacion escalar independiente. El repositorio incluye el decodificador en codigo personalizado, por lo que es necesario activar `trust_remote_code` tanto en MLX-VLM como en oMLX.

El autor documenta la evaluacion de fidelidad frente a la version BF16 de Meta ejecutada en MLX, medida el 21 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB. Las metricas se calculan sobre 5.142 tokens generados por el modelo BF16 en 32 prompts de chat ("respuestas propias") y sobre 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para construir la cuantizacion ("documentos"). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens de preentrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable.
- Generacion y asistencia de codigo, tarea principal declarada del modelo base.
- Entrada de imagen (image-text-to-text): esta build es multimodal e incluye vision.
- Tool calling y function calling, segun los tags del repositorio y las pruebas mencionadas por el autor.
- Flujos de agente y razonamiento multi-paso, orientado explicitamente a "agent work".
- Texto en multiples idiomas: el conjunto de evaluacion del autor incluye "otras lenguas", aunque no se publica la lista de idiomas soportados.
- Modo de razonamiento privado en el modelo base; en la evaluacion GSM8K el autor lo desactivo y pidio la respuesta directamente.

## Casos de uso

- Asistente de programacion en local para desarrolladores en macOS: con 30B parametros densos y soporte de tool calling, puede integrarse en un flujo de edicion de codigo sobre proyectos grandes aprovechando el contexto de 1M de tokens para cargar varios ficheros completos.
- Agente autonomo de edicion de repositorios en un portatil Apple Silicon: el modelo cabe en 18,2 GB de memoria pico, por lo que un Mac de 32 GB o mas puede ejecutar bucles multi-paso de lectura de ficheros, llamadas a herramientas y edicion sin depender de la nube.
- Revision de documentos largos con imagenes: al ser image-text-to-text, permite analizar capturas de informes, diagramas o paginas escaneadas junto a texto extenso en una sola ventana.
- Automatizacion de analisis de codigo y matematica en lote: el autor reporta 194/200 en GSM8K (200 preguntas, decodificacion voraz, sin razonamiento privado), lo que respalda tareas aritmeticas y logicas acotadas.
- Asistente conversacional con contexto extenso para atencion interna: la ventana de 1M de tokens permite mantener historiales muy largos o adjuntar manuales tecnicos completos, aunque la cuantizacion a 4 bits introduce deriva acumulada (KL 0,061 en documentos).
- Prototipado offline de aplicaciones VLM: investigadores que necesiten probar pipelines de vision y lenguaje sin GPU NVIDIA pueden usar MLX-VLM u oMLX en Apple Silicon con un consumo de memoria inferior a 20 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio y las builds hermanas permiten medir en local el compromiso entre tamano (de 16,2 GB a 7,5 GB) y fidelidad (de 96,0 % a 83,5 % de coincidencia en siguiente token).

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al BF16 de Meta ejecutado en MLX, ademas de GSM8K y memoria pico:

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguientes token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| **4-bit LayerFit TCQ (esta build)** | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 4-bit con pesos INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,053 | 0,133 | 194/200 | 17,9 GB |
| 3,5-bit LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Condiciones de medicion: MacBook Pro M5 Max (128 GB), 21 de diciembre de 2026, frente a la version BF16 de Meta en MLX. Las respuestas propias son 5.142 tokens generados por el BF16 en 32 prompts de chat; los documentos son 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para construir la cuantizacion. GSM8K se ejecuto con decodificacion voraz y respuesta directa sin razonamiento privado. Se comprobaron ademas prompts de texto, codigo, imagen y llamadas a herramientas.

En QuantMark, benchmark publico de builds de Muse Glimmer, el autor reporta KL 0,013 con 13,5 GiB de pesos de lenguaje para esta build (medicion de 28 de diciembre de 2026, marcada como Community), señalando que sus metricas no son comparables con las de la tabla anterior por usar textos distintos.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Macs con Apple Silicon. No funciona en NVIDIA ni AMD, ni en LM Studio, Ollama o llama.cpp.
- Memoria unificada recomendada: el autor indica un Mac con 32 GB o mas. El pico medido en las pruebas del autor es de 18,2 GB, por lo que 32 GB deja margen para el sistema, el contexto y el procesador de vision.
- Cabe en GPU de consumo: si, en los chips Apple M-series integrados; no en GPUs de consumo de NVIDIA o AMD con este formato.
- Opciones de despliegue: MLX-VLM (version >= 0.8.6) y oMLX, ambos con `trust_remote_code` activado. Para text-only con menor memoria existe la build de texto; para entornos fuera de MLX, el autor recomienda sus ficheros GGUF.
- Instalacion: `pip install -U "mlx-vlm>=0.8.6"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Fidelidad frente al base |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit (esta build) | 30B denso (4 bits) | 1M | MLX, Apple Silicon | Apache-2.0 | 96,0 % / 91,3 % (siguiente token) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso (4 bits) | 1M | MLX, Apple Silicon | Apache-2.0 | 94,0 % / 88,4 % |
| Muse-Glimmer-1.5-30B-MLX-4bit (INT4 de Meta) | 30B denso (4 bits) | 1M | MLX, Apple Silicon | Apache-2.0 | 93,3 % / 84,4 % |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso (cuantizacion GGUF) | 1M | GGUF, llama.cpp | Apache-2.0 | No disponible en la informacion |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso (8 bits) | 1M | MLX, Apple Silicon | Apache-2.0 | 99,1 % / 97,1 % |

Las alternativas son builds de cuantizacion del mismo modelo base; no se dispone de datos de rendimiento frente a otros modelos de 30B de otros autores.

## Limitaciones y advertencias

- Cuantizacion de 4 bits: existe deriva frente al BF16 original (96,0 % de coincidencia en el siguiente token y KL 0,019 en respuestas propias; 91,3 % y KL 0,061 en documentos), que se acumula en contextos muy largos.
- Cierre de plataforma: no funciona en NVIDIA, AMD, Ollama, llama.cpp ni LM Studio; requiere MLX en Apple Silicon.
- Requiere cargar codigo remoto (`trust_remote_code`) por el decodificador TCQ incluido en el repositorio, lo que implica revisar y confiar en el codigo del autor antes de usarlo en produccion.
- La ventana de 1M de tokens no ha sido validada independientemente en esta cuantizacion; el comportamiento con contextos extremos a 4 bits puede degradarse por el error acumulado.
- No se publica la lista de idiomas soportados ni datos de sesgos del modelo base.
- Riesgo de alucinacion presente como en cualquier LLM; el esfuerzo de razonamiento ajustable modifica el coste y la calidad, sin datos publicados de su efecto.
- El autor declara que, para nuevas descargas de 4 bits, recomienda sus builds LayerFit por estar mas cerca del modelo original; esta build se mantiene por compatibilidad.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero no se han revisado terminos adicionales de la licencia del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark (benchmark de builds de Muse Glimmer): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Build GGUF para entornos no MLX: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build hermanas 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build hermana 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build hermana 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build hermana 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build hermana 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build hermana 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build hermana 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build hermana 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build hermana 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Add-on de vision para builds de texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
