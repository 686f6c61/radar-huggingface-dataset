# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba). Lo publica Xylolabs, que convierte los pesos originales a 6 bits para el ecosistema Apple Silicon (MLX), reduciendo el peso en disco a 3,3 GB frente a los 4,27 GB de su variante de 8 bits y los 2,32 GB de la de 4 bits, con una divergencia KL de 0,003970 frente a la referencia BF16 en WikiText-2.

El modelo base es un transformer causal denso de 4,0B parametros (3,6B sin embeddings), 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave/valor. Su rasgo principal es que opera exclusivamente en modo thinking: la plantilla de chat inyecta la etiqueta de apertura de razonamiento, de modo que la salida suele mostrar solo la etiqueta de cierre. La ventana de contexto nativa es de 262.144 tokens.

Es relevante porque permite ejecutar un modelo de razonamiento con ventana de 256K en un Mac con Apple Silicon sin conexion a la nube, manteniendo un 96,81 % de coincidencia top-1 con el modelo BF16, lo que lo hace viable para tareas de agentes y razonamiento complejo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien 4 y 8 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-lm) |
| Capas | 36 |
| Tamano del repositorio | 3,3 GB |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), 4,0B parametros totales y 3,6B sin contar embeddings. Se entreno en dos fases, preentrenamiento y post-entrenamiento, y la version 2507 es una iteracion que incrementa la capacidad y profundidad de razonamiento respecto a Qwen3-4B Thinking original, alargando la longitud de las cadenas de pensamiento. Incluye mejoras en comprension de contexto largo de 256K.

La version aqui descrita no es un modelo nuevo, sino una conversion de pesos a MLX cuantizados a 6 bits realizada por Xylolabs a partir del checkpoint 768f209d9ea8. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas concretas de RLHF o DPO, por lo que esos datos figuran como no disponibles. La innovation del release es la cuantizacion a 6 bits con evaluacion sistematica de divergencia KL frente a BF16.

## Capacidades

- Razonamiento logico, matematico y cientifico que requiere experiencia humana, con cadenas de pensamiento largas (modo thinking obligatorio).
- Generacion de codigo y resolucion de problemas de programacion en niveles avanzados (LiveCodeBench, CFEval, OJBench).
- Uso de herramientas y function calling (BFCL-v3, TAU1 y TAU2 en dominios retail, airline y telecom).
- Flujos de agentes multi-paso y razonamiento multi-turno.
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues mejoradas respecto a la version anterior (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Seguimiento de instrucciones y alineacion con preferencias humanas (IFEval 87,4).
- Generacion de texto creativo y redaccion (Creative Writing v3, WritingBench).
- Modo thinking exclusivo: no soporta modo no-thinking; la etiqueta de apertura de razonamiento se inyecta por plantilla.

## Casos de uso

- Razonamiento matematico asistido en local: con 262K de contexto, el modelo puede recibir enunciados largos y problemas de competicion y mostrar cadenas de pensamiento detalladas, util para investigacion o educacion sin enviar datos a la nube.
- Agente de automatizacion de tareas de retail o atencion al cliente: las puntuaciones en TAU1 y TAU2 (53,5 en TAU2-Retail, 58,0 en TAU2-Airline) junto al soporte de function calling lo hacen apto para flujos de reserva, devoluciones y gestion de pedidos con herramientas.
- Analisis de repositorios y documentacion extensa: la ventana de 256K permite cargar multiples ficheros de codigo y documentacion en una sola peticion para revision tecnica o generacion de tests.
- Generacion de codigo en entornos de desarrollo sobre Mac: ejecutandose via mlx-lm, se integra en scripts y pipelines locales de asistencia al programador, reduciendo dependencias de servicios externos.
- Resolucion de problemas cientificos y academicos: GPQA 65,8 y SuperGPQA 47,8 lo acercan al nivel de modelos mas grandes para preguntas de nivel experto que exigen razonamiento profundo.
- Procesamiento de documentos legales o tecnicos largos: examinar contratos, informes o expedientes completos dentro de la ventana de 256K con razonamiento trazable sobre pasajes concretos.
- Investigacion reproducible sobre cuantizacion: al publicarse tablas de divergencia KL y acuerdo top-1 frente a BF16, sirve como referencia para comparar variantes de 4, 6 y 8 bits en Apple Silicon.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 (sobre el que se construye esta cuantizacion) comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking:

| Tarea | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas de fidelidad de la cuantizacion 6 bits frente a la referencia BF16 del modelo base:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6 bits (este) | 3,27 GB | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % |
| MLX 8 bits | 4,27 GB | 0,001442 | 98,28 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % |
| MLX 4 bits | 2,32 GB | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % |

## Requisitos de hardware

- Despliegue pensado para Apple Silicon mediante la libreria mlx-lm; no es un formato para GPU CUDA directa.
- Peso en disco de 3,27 GB en 6 bits; la memoria unificada necesita al menos ese espacio mas la sobrecarga de activaciones y KV cache, que crece con la longitud de contexto (importante con ventanas de 262K).
- Encaja en Mac con memoria unificada de 8 GB o superior; para contexto largo conviene 16 GB o mas.
- La variante de 4 bits (2,32 GB) permite entornos mas ajustados de memoria; la de 8 bits (4,27 GB) ofrece mayor fidelidad.
- Despliegue: mlx-lm (comando mlx_lm.generate), integrable en scripts de Python; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Referencia; MMLU-Pro 74,0, GPQA 65,8 | Apache-2.0 | Hugging Face (Qwen) |
| Xylolabs MLX 8 bits | 4,0B | 262.144 | KL 0,001442; top-1 98,28 % | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs MLX 6 bits (este) | 4,0B | 262.144 | KL 0,003970; top-1 96,81 % | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs MLX 4 bits | 4,0B | 262.144 | KL 0,055407; top-1 88,86 % | Apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de comparativas con otras cuantizaciones MLX de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modo thinking obligatorio: no se puede desactivar; esto incrementa la longitud de las respuestas y los costes de computo y tokens.
- La plantilla inyecta la etiqueta de apertura de razonamiento, por lo que la salida puede mostrar solo la etiqueta de cierre; hay que tenerlo en cuenta al parsear respuestas.
- Al ser una cuantizacion 6 bits, introduce una divergencia leve (KL 0,004) frente a BF16; tareas muy sensibles pueden preferir la variante de 8 bits.
- Riesgo de alucinacion propio de los modelos generativos; la cadena de pensamiento no garantiza correccion factual.
- Formato MLX: no se ejecuta en GPUs NVIDIA/AMD ni con frameworks CUDA.
- Idiomas soportados no detallados en la model card; el modelo base obtiene buenos resultados multilingues, pero la cobertura exacta por idioma no esta documentada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y el aviso de licencia del modelo base.
- Es una conversion de terceros (Xylolabs) del modelo de Qwen; el soporte y las garantias dependen del publicador de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Benchmark completo de cuantizaciones: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit/blob/main/BENCHMARKS.md
- Paper referenciado en los tags: https://arxiv.org/abs/2505.09388
