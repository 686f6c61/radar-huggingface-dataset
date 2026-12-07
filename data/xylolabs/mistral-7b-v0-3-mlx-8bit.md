# Xylolabs/Mistral-7B-v0.3-MLX-8bit

## Resumen

Mistral-7B-v0.3-MLX-8bit es una cuantizacion a 8 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion sobre Apple Silicon. El modelo original de Mistral AI es un transformer decoder-only denso de 7.248 millones de parametros con una ventana de contexto de 32K tokens, y esta version preserva esa arquitectura y esa longitud de contexto mientras reduce el peso de los pesos a 7,70 GB.

El objetivo de esta publicacion es ofrecer una ruta de inferencia eficiente en hardware de Apple mediante la libreria mlx-lm, sin renunciar practicamente a la fidelidad respecto al modelo en BF16. Segun los datos del autor, la cuantizacion a 8 bits mantiene una divergencia KL de 0,000401 sobre WikiText-2 y un acuerdo top-1 del 98,68 % frente a la referencia BF16, lo que la situa muy cerca de la distribucion original.

Es relevante ahora porque permite desplegar un modelo de 7B con contexto largo en equipos con memoria unificada de Apple, un nicho donde las alternativas basadas en CUDA no estan disponibles. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, aunque conviene tener en cuenta que se trata de una cuantizacion de terceros y no de una publicacion oficial de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only denso con atencion por ventana deslizante y atencion completa combinadas, disenado para manejar contextos de hasta 32K tokens. Esta publicacion no reentrena ni modifica la arquitectura: aplica una cuantizacion de 8 bits sobre los pesos originales y los serializa en el formato que consume mlx-lm. El autor no documenta en la informacion disponible el proceso exacto de cuantizacion mas alla de la referencia a su tooling Tensix/BFP-GPTQ en el repositorio de assets.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base en esta ficha, ya que la model card se limita a describir la cuantizacion. La innovacion tecnica destacable es la propia cuantizacion a 8 bits con perdida minima de fidelidad, medida mediante divergencia KL y acuerdo top-1 frente a BF16.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, aunque la lista de idiomas no esta documentada.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Mistral-7B-v0.3.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 7B.
- Ventana de contexto de 32K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se documenta soporte explicito de tool calling ni de function calling en la model card.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Generacion de texto local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada de Apple, lo que permite prototipar sin GPU dedicada.
- Procesamiento de documentos largos: con 32K tokens de contexto se pueden resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Asistentes de escritorio offline: al correr en local, es apto para herramientas de productividad que requieren privacidad y no pueden enviar datos a la nube.
- Generacion de codigo asistida en el editor: integrable en flujos de desarrollo sobre macOS para autocompletado y explicacion de fragmentos, aunque con menor calidad que modelos mayores.
- Chat multi-turno con historial extenso: la ventana de 32K permite mantener conversaciones largas sin truncar el contexto.
- Filtrado y clasificacion de texto por lotes: util para etiquetar grandes volumenes de documentos en pipelines locales donde el coste por token en la nube es un factor limitante.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 8-bit frente a BF16 en tareas de generacion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 7,70 GB | 4,20 GB |
| WikiText-2 KL | 0,000401 | 0,017051 |
| WikiText-2 top-1 | 98,68 % | 93,00 % |
| Held-out KL | 0,000544 | 0,016665 |
| Held-out top-1 | 98,59 % | 92,97 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: 7,70 GB de pesos en 8 bits, mas overhead de activaciones y cache KV para contexto largo.
- Hardware objetivo: Apple Silicon con memoria unificada; la model card menciona configuraciones de 128 GB, 256 GB y 512 GB.
- No esta pensado para GPU NVIDIA ni CUDA; el formato MLX no es compatible con vLLM, TGI ni llama.cpp de forma nativa.
- Opciones de despliegue: mlx-lm sobre MLX; no se documentan otras rutas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,25B | 32K | 8-bit MLX | Apache-2.0 | Apple Silicon |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,25B | 32K | 4-bit MLX | Apache-2.0 | Apple Silicon |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,25B | 32K | sin cuantizar | Apache-2.0 | GPU/CPU generico |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no una publicacion oficial de Mistral AI; la responsabilidad de validacion recae en el usuario.
- La cuantizacion a 8 bits introduce una pequena perdida de fidelidad (KL de 0,0004), aceptable en la mayoria de casos pero no identica al modelo BF16.
- Riesgo de alucinacion inherente a un modelo de 7B, mayor en tareas de conocimiento factual y razonamiento complejo.
- La lista de idiomas soportados no esta documentada; el modelo base esta orientado principalmente al ingles.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversion.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos respecto al modelo base.
- El numero de descargas (133) y la ausencia de likes sugieren una adopcion muy limitada; no hay validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
