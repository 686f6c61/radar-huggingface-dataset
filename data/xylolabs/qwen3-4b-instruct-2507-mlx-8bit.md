# Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, empaquetada en formato MLX y safetensors para su ejecucion en Apple silicon mediante la libreria ml-explore/mlx-lm. El modelo base es un transformer denso de 4.000 millones de parametros, ajustado para instrucciones y conversacion, con una ventana de contexto de 32.000 tokens segun la tabla de hardware de la model card. La cuantizacion la publica Xylolabs, un tercero independiente, no el autor original del modelo.

El interes practico de esta ficha es que ofrece pesos de 4,27 GB con una fidelidad muy alta frente a la referencia BF16: la model card reporta KL de 0,000614 en WikiText-2 con un 98,63 % de acuerdo top-1, y KL de 0,000567 con un 98,96 % en un conjunto held-out. Es, por tanto, una alternativa de cuantizacion orientada a preservar calidad mas que a minimizar tamano, pensada para equipos con memoria unificada amplia en macOS.

La relevancia actual es acotada: el modelo solo es ejecutable en el ecosistema MLX (Apple), su licencia Apache 2.0 permite uso comercial, y conviene tener en cuenta que la model card del cuantizador no documenta datos de entrenamiento, idiomas ni benchmarks de tareas estandar. Para conocer esas cifras habria que consultar la ficha del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507), cuantizado en 8 bits para MLX |
| Parametros totales | 4B segun la nomenclatura del modelo base (recuento no verificado en esta ficha) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits MLX; la familia Xylolabs tambien publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria mlx); tamano de repo 4,3 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente corresponde a Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3, ajustado para instrucciones (sufijo Instruct) en la revision 2507. Xylolabs convierte los pesos a 8 bits manteniendo el esquema nativo de MLX, de modo que mlx-lm puede cargarlos directamente. La model card no detalla el metodo exacto de cuantizacion (por ejemplo, si usa calibracion GPTQ o cuantizacion simple grupo a grupo); el repositorio enlazado del autor se llama tensix-bfp-gptq, pero no se documenta en la propia ficha.

No hay informacion en la model card sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base uso RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa. Todo lo que aporta esta publicacion es la evaluacion de fidelidad de la cuantizacion: KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), con una degradacion inferior a 0,001 de KL en 8 bits.

## Capacidades

- Generacion de texto en modo conversacional, segun los tags `text-generation` y `conversational` del modelo base.
- Respuesta a instrucciones: se trata de una variante Instruct, orientada a seguir prompts y formatos de chat.
- Contexto de hasta 32.000 tokens segun la tabla de hardware de la model card, adecuado para conversaciones multi-turno y documentos medianos.
- Capacidades de razonamiento, codigo y matematicas: heredadas del modelo base, pero no verificadas ni evaluadas en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada para esta variante Instruct.
- Vision o audio: no soportado; es un modelo de texto exclusivamente.

## Casos de uso

- Asistente local en un Mac con Apple silicon: cargar los pesos con mlx-lm y atender un chatbot privado en local, sin enviar datos a la nube, aprovechando los 32K de contexto para conversaciones largas.
- Prototipado rapido de aplicaciones conversacionales en macOS: el comando `mlx_lm.generate` permite probar prompts y formatos de chat en segundos antes de integrar el modelo en una aplicacion mayor.
- Generacion de texto de produccion offline: el tamano de 4,3 GB cabe en memoria unificada y permite ejecutar un servidor de generacion con `mlx_lm.server` para tareas batch de redaccion, resumen o clasificacion sin dependencia de API externa.
- Analisis de documentos medianos: gracias a la ventana de 32K tokens, puede procesar informes, articulos o expedientes completos en una sola pasada, con fidelidad de cuantizacion practicamente identica a BF16 (KL 0,000567 en held-out).
- Evaluacion de calidad de cuantizaciones: los datos de KL y acuerdo top-1 frente a BF16 lo convierten en un caso de referencia para quien compara tecnicas de cuantizacion en el ecosistema MLX con tamano de archivo y fidelidad como metricas.
- Educacion e investigacion en local: un modelo de 4B con contexto de 32K ejecutable en un portatil es util para practicas de prompt engineering, fine-tuning ligero con mlx-lm y estudios de degradacion por cuantizacion sin acceso a GPUs dedicadas.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas. Si aporta una tabla de fidelidad de cuantizacion frente a la referencia BF16, que se reproduce a continuacion.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,000614 | 98,63 % | 0,000708 | 98,69 % | 0,000567 | 98,96 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,002537 | 97,09 % | 0,002420 | 97,57 % | 0,002365 | 97,41 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,061853 | 87,951 % | 0,051801 | 88,941 % | 0,055271 | 88,922 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,115213 | 85,83 % | 0,116386 | 85,57 % | 0,104573 | 86,02 % |

Lectura: el salto de 4 a 6 bits reduce el KL en un factor de aproximadamente 20, y el de 6 a 8 lo reduce otro orden de magnitud, a costa de pasar de 3,4 a 4,3 GB. La variante de 4 bits es claramente la peor en relacion calidad/tamano del conjunto.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos ocupan 4,27 GB; con el estado KV de un contexto de 32K conviene reservar del orden de 6 a 8 GB en total, aunque este dato no viene cuantificado en la model card.
- Plataforma: Apple silicon exclusivamente, mediante MLX y mlx-lm; en GPUs NVIDIA o AMD el formato safetensors de MLX no es directamente compatible con vLLM, TGI ni llama.cpp.
- Equipos recomendados por el autor: Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- ¿Cabe en GPU de consumo? Si, en Mac con memoria unificada desde aproximadamente 8-16 GB; no en el caso de las GPUs CUDA habituales sin reconversion de pesos.
- Despliegue: `mlx_lm.generate` para inferencia puntual y `mlx_lm.server` (libreria mlx-lm 0.32.2, segun la model card) para servir la API. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4B | 32K | safetensors MLX (Apple) | Apache 2.0 | 4,27 GB; KL 0,000614 en WikiText-2 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4B | 32K | safetensors MLX (Apple) | Apache 2.0 | 3,366 GB; KL 0,002537 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4B | 32K | safetensors MLX (Apple) | Apache 2.0 | 2,318 GB; KL 0,061853 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 32K | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |

Comparacion con modelos de la misma categoria (4B instruidos, como Llama 3.2 3B Instruct o Gemma 3 4B): no disponible en la informacion proporcionada, ya que la model card no incluye comparativas de rendimiento frente a terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3, que no se documentan aqui.
- Riesgo de alucinacion: no se reportan evaluaciones de veracidad ni de seguridad; en cuantizaciones de baja precision la degradacion aumenta (KL de 0,06 en 4 bits frente a 0,0006 en 8 bits).
- Limitaciones de contexto o idioma: la ventana de 32K es la de la tabla de hardware del autor; no hay datos de idiomas soportados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene revisar los archivos LICENSE y NOTICE del repositorio, ya que el cuantizador indica que existen.
- Caveat de plataforma: los pesos MLX solo son funcionales en Apple silicon; para CUDA o CPU hay que recurrir a otra cuantizacion (por ejemplo, las publicadas en GGUF por el autor del modelo base).
- El recuento de parametros no esta verificado en esta ficha; todas las cifras de tamano provienen de la model card.
- Repositorio con 362 descargas y 0 likes en el momento de la consulta; no es una cuantizacion respaldada oficialmente por Qwen.
- La actualizacion del repositorio es reciente (23 de diciembre de 2026) y la model card incluye graficos y CSV de evaluacion; conviene reproducir esas metricas antes de tomarlas como definitivas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante de 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit/blob/main/BENCHMARKS.md
- Grafico de KL media por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1 por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit/resolve/main/accuracy-top1-dark.png
