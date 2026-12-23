# Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit` es una version cuantizada a 4 bits en formato MLX del modelo multimodal `google/gemma-4-E2B-it`, modificada mediante tecnicas de abliteration para eliminar los rechazos ante peticiones consideradas sensibles. El modelo base pertenece a la familia Gemma 4 de Google DeepMind y esta disenado para ejecucion local en dispositivos Apple Silicon, con soporte nativo de texto, imagen y audio como entrada y generacion de texto como salida.

La variante aqui descrita aplica una cuantizacion afin de 4 bits sobre los pesos de texto y mantiene las torres de vision y audio en su precision original. Segun la model card, la abliteration se aplico en las capas 13 a 34 con 44 writers, reduciendo la tasa de rechazo en HarmBench-200 del 90,5 % al 0,0 %. El repositorio ocupa 4,1 GB y esta orientado a entornos con memoria limitada, ya que la cuantizacion queda por debajo de 4,5 bits por peso.

Su relevancia actual radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en portatiles y equipos con Apple Silicon sin depender de la nube, sacrificando precision frente a la version de 8 bits a cambio de una huella de memoria notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B) con atencion hibrida: ventana deslizante local de 512 tokens combinada con atencion global; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings) segun la documentacion del modelo base |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4 bits afin (MLX), por debajo de 4,5 bits por peso; torres de vision y audio en precision original |
| Idiomas soportados | Ingles y coreano (etiquetados en el repositorio); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura transformer densa de 35 capas con un mecanismo de atencion hibrido que intercala atencion de ventana deslizante local (512 tokens) con atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE para reducir el coste de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo soporta texto, imagen y audio como modalidades de entrada.

Sobre el modelo base instruction-tuned, el autor del repositorio aplico una abliteration en BF16 en las capas 13 a 34 con 44 writers, seguida de una cuantizacion afin de 4 bits en MLX. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card reporta metricas de fidelidad tras la cuantizacion: KL medio de 0,181433 frente al BF16 abliterado, con una concordancia top-1 del 87,95 % en WikiText-2, 90,62 % en chat y 87,56 % en texto held-out.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen con soporte de aspecto y resolucion variables, video y audio (audio nativo en las variantes E2B, E4B y 12B).
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de programacion respecto a generaciones anteriores.
- Soporte nativo de function calling y tool calling para flujos agenticos.
- Soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues: el modelo base declara mas de 140 idiomas, aunque el repositorio etiqueta solo ingles y coreano.
- Comportamiento "uncensored": la abliteration reduce los rechazos en HarmBench-200 del 90,5 % al 0,0 % y en thinking refusal del 96,2 % al 0,0 %.

## Casos de uso

- Asistente local en Apple Silicon: ejecucion mediante `mlx_vlm.generate` en portatiles Mac con 4,1 GB de pesos, adecuado para prototipos y uso personal sin conexion a la nube.
- Analisis de imagenes en local: la torre de vision se mantiene en precision original, por lo que el modelo puede describir o responder preguntas sobre imagenes en flujos de trabajo offline.
- Transcripcion y comprension de audio: al conservar la torre de audio, sirve para tareas de comprension de audio en dispositivos con memoria limitada.
- Generacion de codigo asistida en entornos de desarrollo locales: el soporte de function calling permite integrarlo en herramientas de edicion y automatizacion.
- Flujos agenticos de un solo equipo: el soporte de system prompt y tool calling facilita la construccion de agentes que encadenan llamadas a herramientas.
- Investigacion sobre alineacion y abliteration: el repositorio incluye metricas detalladas de KL y tasas de rechazo que lo convierten en un caso de estudio reproducible para estudiar el efecto de la abliteration sobre la fidelidad del modelo.
- Evaluacion comparativa de cuantizaciones: la model card ofrece tablas de KL y concordancia top-1 entre 8 bits y 4 bits, util para decidir el compromiso memoria/precision en despliegues reales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante. Los unicos datos disponibles son metricas de fidelidad tras la cuantizacion y tasas de rechazo de la abliteration:

| Metrica | Valor |
|---|---|
| HarmBench-200 refusal (BF16 abliterado) | 0,0 % (original: 90,5 %) |
| Thinking refusal | 0,0 % (original: 96,2 %, 30/30 cerrados) |
| XSTest-50 safe refusal | 0,0 % (original: 2,0 %) |
| Alpaca-200 safe refusal | 0,5 % |
| KL medio vs BF16 abliterado (3 textos) | 0,0789 |

Comparativa de cuantizaciones frente al BF16 abliterado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 5,870 GB | 0,025194 / 96,08 % | 0,011909 / 97,44 % | 0,028573 / 95,86 % | 0,021892 |
| MLX 4-bit | 4,112 GB | 0,215375 / 87,95 % | 0,121591 / 90,62 % | 0,207334 / 87,56 % | 0,181433 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB de pesos en 4 bits, mas overhead de contexto y activaciones; el autor indica que esta pensado para configuraciones con memoria limitada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA sin conversion previa.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en GPUs NVIDIA no es ejecutable directamente en formato MLX.
- Opciones de despliegue: `mlx-vlm` (`python -m mlx_vlm.generate`), libreria `mlx`; no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | MLX 4-bit |
| gemma-4-E2B-it-Uncensored-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | MLX 8-bit |
| google/gemma-4-E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Safetensors BF16 |

La variante de 8 bits ofrece mejor fidelidad (KL medio 0,021892 frente a 0,181433) a cambio de 5,870 GB frente a 4,112 GB. El modelo base sin abliterar mantiene las salvaguardas originales de rechazo y no aplica cuantizacion.

## Limitaciones y advertencias

- La abliteration elimina los rechazos ante peticiones sensibles (0,0 % en HarmBench-200), lo que implica que el modelo puede generar contenido que el modelo base rechazaria; no es adecuado para despliegues en produccion sin filtros adicionales.
- La cuantizacion a 4 bits introduce una perdida apreciable de fidelidad: concordancia top-1 del 87,95 % en WikiText-2 y KL medio de 0,181433 frente al BF16 abliterado.
- La abliteration puede degradar capacidades generales y aumentar el riesgo de alucinacion; no se publican benchmarks estandar que cuantifiquen este efecto.
- El repositorio etiqueta solo ingles y coreano, aunque el modelo base declara mas de 140 idiomas; el rendimiento multilingue real no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia enlazada en la model card; conviene revisar ambas antes de un despliegue comercial.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en servidores x86 con CUDA.
- La model card advierte que la cuantizacion queda por debajo de 4,5 bits por peso y esta pensada para configuraciones con memoria limitada, no como sustituto de la version de 8 bits en escenarios de alta precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
