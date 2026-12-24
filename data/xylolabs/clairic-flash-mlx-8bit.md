# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una conversion al formato MLX de `Cloudflare/clairic-flash`, una familia de modelos etiquetada como `qwen3_5` en el repositorio. La publica Xylolabs en su espacio de Hugging Face y esta pensada para ejecutarse localmente con `mlx-lm` en hardware Apple Silicon. El modelo original es multimodal (pipeline `image-text-to-text`), pero esta version solo incluye los pesos del modelo de lenguaje: no incorpora la torre de vision ni la cabeza de scoring.

La relevancia de esta version es practica: permite desplegar un modelo de contexto muy largo (256K tokens segun la tabla de requisitos de la model card) en memoria unificada de Mac, con una cuantizacion de 8 bits que ocupa 9,51 GB y mantiene una alta fidelidad respecto al BF16 original (KL de 0,001655 en WikiText-2 y 98,848 % de acuerdo top-1). Es, por tanto, una opcion para desarrolladores que quieran inferencia de texto privada y local bulliciosa sin depender de GPU NVIDIA.

El dato de parametros totales no aparece en la informacion disponible; el tamano del repositorio (9,5 GB) y la ventana declarada son los unicos indicadores de escala y capacidad de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen3_5` (segun tag del repositorio); unicamente submodelo de texto |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K segun la tabla de hardware |
| Tipos de cuantizacion | 8 bits (MLX quantized); el repo completo de 8-bit ocupa 9,5 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx` como libreria; `safetensors`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `qwen3_5` segun las etiquetas del repositorio. Cualquier detalle de capas, dimension de atencion o tipo exacto de atencion (estandar, lineal, hibrida, decodificacion especulativa) no esta documentado en la informacion disponible. El modelo original `Cloudflare/clairic-flash` es multimodal (`image-text-to-text`, con torre de vision y cabeza de scoring), pero esta conversion conserva solo el submodelo de texto, expresamente sin esos componentes.

La conversion cuantiza los pesos BF16 a 8 bits usando el ecosistema MLX. Los datos de entrenamiento, composicion del dataset, numero de tokens y metodo de alineacion (RLHF, DPO u otros) no estan disponibles en la model card ni en los metadatos publicados. Lo unico acreditado numericamente es la fidelidad de la cuantizacion respecto al BF16 recogida en la tabla de accuracy: KL media de 0,001655 en WikiText-2, 0,004075 en datos de chat y 0,000569 en holdout, con acuerdos top-1 superiores al 98,4 %.

## Capacidades

- Generacion de texto en modo conversacional (`mlx_lm.chat`).
- Resumen y procesamiento de documentos largos, incluido el ejemplo de facturas de la propia model card.
- Ventana de contexto de 256K tokens, apta para documentos extensos y conversaciones de larga duracion.
- No incluye vision: la conversion elimina la torre de vision aunque el pipeline del repo siga etiquetado como `image-text-to-text`.
- No se documenta soporte de tool calling, function calling ni capacidad de agente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente automatizada en local: con 256K tokens de contexto, el modelo puede mantener conversaciones multi-turno muy prolongadas o arrastrar el historial completo de un cliente sin truncar, ejecutandose integramente en un Mac sin salida a la nube.
- Resumen y extraccion de informacion de documentos extensos: informes, contratos o expedientes que superen los 100 000 tokens pueden pasar integros en una sola ventana, reduciendo la perdida de informacion que sufre el chunking.
- Procesamiento de facturas y documentos administrativos (texto): el ejemplo oficial (`Summarize the invoice: ...`) muestra un uso directo para extraer campos de documentos contables en pipelines de back office.
- Desarrollo asistido en local: gracias al chat en `mlx-lm`, se puede usar como asistente de codigo y redaccion tecnica en estaciones Mac con 36-64 GB de memoria unificada.
- Prototipado y evaluacion de prompts sin coste de API: al ser ejecutable con `mlx_lm.generate`/`mlx_lm.chat`, permite iterar prompts de forma offline, replicable y con privacidad de datos.
- Investigacion sobre cuantizacion y sus efectos en modelos de contexto largo: los datos KL/top-1 publicados (WikiText-2, chat y holdout) sirven como referencia para estudios comparativos de cuantizacion en 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16.

| Metrica (frente a BF16) | Valor | Detalle |
|---|---:|---|
| Tamano en disco | 9,51 GB | 8-bit |
| WikiText-2 KL | 0,001655 | media de divergencia KL |
| WikiText-2 top-1 | 98,848 % | acuerdo top-1 |
| Chat KL | 0,004075 | media de divergencia KL |
| Chat top-1 | 98,461 % | acuerdo top-1 |
| Held-out KL | 0,000569 | media de divergencia KL |
| Held-out top-1 | 99,039 % | acuerdo top-1 |

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con `mlx-lm==0.32.2`; no esta pensado para CUDA.
- Memoria unificada segun la model card: Mac Studio M5 Max de 32-core GPU con 36 GB, 40-core con 48/64 GB y Mac Studio M5 Ultra desde 96 GB hasta 512 GB, siempre con contexto de 256K.
- El peso en disco de la cuantizacion de 8 bits es de 9,5 GB, por lo que cualquier Apple Silicon con 16 GB o mas de memoria unificada podria cargarlo en principio; la model card solo documenta configuraciones desde 36 GB para uso con 256K de contexto, y el "no disponible" aplica a configuraciones menores.
- No cabe en GPUs consumer NVIDIA dentro del flujo MLX; para esas tarjetas habria que buscar una conversion GGUF o usar otro formato.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`). No hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa fiable. La unica alternativa verificable es el modelo base sin cuantizar.

| Modelo | Cuantizacion | Tamano | Contexto | Fidelidad / rendimiento | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs/clairic-flash-MLX-8bit | 8-bit MLX | 9,51 GB | 256K | KL 0,001655 en WikiText-2; 98,848 % top-1 | Apache 2.0 |
| Cloudflare/clairic-flash (base) | BF16 (multimodal) | no disponible | no disponible | referencia de fidelidad | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo solo-texto: no conserva torre de vision ni cabeza de scoring, pese a que el pipeline del repo figure como `image-text-to-text`. No se deben pasar imagenes.
- La model card no documenta datos de entrenamiento ni el idioma de los datos; no se puede afirmar el rendimiento multilingue.
- Riesgo de alucinacion: sin resultados de benchmarks publicados en la informacion disponible, no hay evidencia de robustez en tareas factuales o de razonamiento.
- Sesgos: no hay documentacion de sesgos en la informacion disponible.
- La cuantizacion en 8 bits introduce divergencia (hasta 0,004075 KL en chat); para tareas sensibles conviene validar con prompts del dominio.
- Requiere Apple Silicon y `mlx-lm==0.32.2`: no es portable a CUDA/CPU sin otra conversion.
- El modelo original contiene una cabeza de scoring no incluida aqui; cualquier flujo que la usara (por ejemplo, re-ranking o puntuacion de respuestas) no es replicable con estos pesos.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero las condiciones del base (`Cloudflare/clairic-flash`) y los avisos de `LICENSE` del repo deben revisarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-mlx-8bit/
- Repositorio `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Graficas de accuracy (KL): https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Graficas de accuracy (top-1): https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-top1-dark.png
