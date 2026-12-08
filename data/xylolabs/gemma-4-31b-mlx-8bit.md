# Xylolabs/gemma-4-31B-MLX-8bit

## Resumen

Gemma 4 31B MLX 8-bit es una cuantizacion de 8 bits de los pesos de texto del modelo google/gemma-4-31B, publicada por Xylolabs y empaquetada en formato MLX para su uso con la libreria `mlx-lm` sobre hardware Apple Silicon. El modelo conserva la torre de texto del Gemma 4 original pero omite deliberadamente la torre de vision, de modo que el artefacto resultante es un modelo exclusivamente de generacion de texto optimizado para ejecucion local en Macs con memoria unificada.

La relevancia de esta ficha no reside en un modelo nuevo, sino en la disponibilidad de pesos cuantizados de alta fidelidad para un modelo de aproximadamente 30.700 millones de parametros que, segun los datos del autor, mantiene una concordancia top-1 del 97,85% con los pesos BF16 de referencia en WikiText-2. Esto permite ejecutar un modelo de clase 31B en equipos de consumo profesional (Mac Studio con 64 GB o mas de memoria unificada) sin renunciar practicamente a calidad respecto al original.

El repositorio ocupa 32,6 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks estandar es limitada: el autor solo publica metricas de fidelidad de cuantizacion (KL y top-1) frente a los pesos BF16, no resultados en tareas como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-31B; detalles internos no disponibles) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit (esta publicacion); el autor ofrece tambien una variante 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |
| Tamano del repositorio | 32,6 GB |
| Modalidad | solo texto (torre de vision omitida) |

## Arquitectura y entrenamiento

La publicacion no documenta la arquitectura interna del modelo base mas alla de su identificador (google/gemma-4-31B). Se trata de una cuantizacion de pesos, no de un reentrenamiento: Xylolabs toma los pesos de la torre de texto del Gemma 4 31B original, los convierte a 8 bits y los empaqueta en el formato nativo de MLX para su carga con `mlx-lm`. La torre de vision se elimina explicitamente, por lo que el modelo resultante es unimodal de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento del original. La innovacion tecnica destacable de esta publicacion es la metodologia de cuantizacion de Xylolabs, que segun sus propias metricas preserva la distribucion de salida del modelo BF16 con una divergencia KL de 0,001769 en WikiText-2 y una concordancia top-1 del 97,853%, valores sustancialmente mejores que los de su propia variante de 4 bits.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (lista de idiomas no disponible).
- Razonamiento y respuesta conversacional multi-turno, heredados del modelo base.
- Generacion de codigo y matematicas (capacidades del Gemma 4 base; sin benchmarks publicados en esta ficha).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No incluye vision: la torre de imagen fue omitida en esta conversion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Mac Studio de 64 GB puede cargar el modelo de 8 bits y probar prompts de hasta 32K tokens sin depender de la nube, gracias a la integracion nativa con `mlx-lm`.
- Generacion de texto de alta fidelidad offline: al conservar el 97,85% de concordancia top-1 con BF16, es adecuado para tareas de redaccion, resumen y reescritura donde se busca calidad cercana al modelo completo sin coste de API.
- Asistencia de codigo en local: el modelo base es capaz de generar codigo; ejecutarlo en local evita enviar fragmentos de codigo propietario a servicios externos.
- Investigacion sobre cuantizacion: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantizacion de 8 bits en modelos de ~31B.
- Procesamiento de documentos largos: con 32K de contexto puede ingerir informes, contratos o articulos extensos y responder preguntas sobre ellos en un solo paso.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: al no requerir GPU dedicada, permite montar un servicio interno de generacion de texto sobre hardware Mac ya existente.
- Evaluacion comparativa de variantes 4-bit y 8-bit: el autor publica ambas, lo que facilita elegir el equilibrio entre memoria (17,7 GB frente a 32,6 GB) y fidelidad.

## Benchmarks y rendimiento

El autor solo publica metricas de fidelidad de cuantizacion frente a los pesos MLX BF16 del mismo modelo, no resultados en tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Metrica | 8-bit (32,6 GB) | 4-bit (17,7 GB) |
|---|---|---|
| WikiText-2 KL | 0,001769 | 0,031330 |
| WikiText-2 top-1 | 97,853% | 93,275% |
| Raw chat KL | 0,002050 | 0,026509 |
| Raw chat top-1 | 98,275% | 93,784% |
| Held-out KL | 0,002043 | 0,032655 |
| Held-out top-1 | 98,000% | 93,255% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,6 GB solo para los pesos; se recomienda al menos 64 GB de memoria unificada para dejar margen a la cache KV y al contexto de 32K.
- Hardware recomendado por el autor: Mac Studio M5 Max de 40 nucleos GPU con 64 GB, Mac Studio M5 Ultra con 96 GB o mas.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) ni en Macs de 32 GB; para esos equipos el autor remite a la variante de 4 bits (17,7 GB).
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, mediante `mlx_lm.generate` o la API de generacion de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual, ya que los pesos estan en formato MLX y no en GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-8bit | ~30,7B | 32K | MLX safetensors | Apache 2.0 | 97,85% top-1 vs BF16 |
| Xylolabs/gemma-4-31B-MLX-4bit | ~30,7B | 32K | MLX safetensors | Apache 2.0 | 17,7 GB, 93,28% top-1 |
| google/gemma-4-31B (BF16) | ~30,7B | no disponible | safetensors | Apache 2.0 | Referencia de calidad; mayor huella de memoria |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos de tamano similar; la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision fue omitida, por lo que no puede procesar imagenes.
- La cuantizacion de 8 bits introduce una pequena degradacion respecto a BF16 (KL de 0,001769 en WikiText-2), aceptable pero no nula.
- No se han publicado evaluaciones en tareas estandar, por lo que el rendimiento real en razonamiento, codigo o matematicas no esta verificado de forma independiente.
- Riesgo de alucinacion inherente al modelo base; no hay datos especificos sobre su magnitud en esta publicacion.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Dependencia de hardware Apple Silicon y de `mlx-lm`: no es portable a ecosistemas CUDA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE con las modificaciones.
- El modelo base subyacente (google/gemma-4-31B) puede tener sus propias condiciones; conviene revisar la model card original antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
