# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash para Tenstorrent Tensix es una version cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y optimizada para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un clasificador de texto orientado a la toma de decisiones estructuradas: recibe un estado (por ejemplo, un JSON con datos de negocio) y un conjunto de preguntas con opciones predefinidas, y devuelve distribuciones de probabilidad sobre cada opcion permitida en una sola pasada forward.

La contribucion principal de esta publicacion no es el modelo en si, sino el pipeline de cuantizacion: Xylolabs aplica block-floating-point de 4 bits (bfloat4_b) a las proyecciones de atencion, DeltaNet y MLP, manteniendo el resto de pesos en bf16. El resultado es un checkpoint de 9,12 GB empaquetado (frente a los 19,1 GB del repositorio) con una divergencia media de KL de 0,0085 respecto al modelo en bf16, medida sobre 44 registros de entre 152 y 16.384 tokens.

Es relevante para quienes despliegan clasificadores de decision en hardware no-GPU, ya que demuestra que es posible comprimir un modelo de este tipo a BFP4 sin degradar de forma apreciable la distribucion de probabilidades, y proporciona utilidades de empaquetado y verificacion para TT-NN. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (modelo base clef-flash); cuantizacion block-floating-point sobre proyecciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens (rango evaluado en los registros de benchmark) |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion, DeltaNet y MLP; bf16 en el resto; opcion de empaquetado en BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index de shards); empaquetado para TT-NN |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura transformer que incorpora capas DeltaNet junto con atencion y MLP convencionales. La tarea para la que fue disenado es la clasificacion de decisiones: dado un estado estructurado y una lista de preguntas con opciones y criterios, el modelo evalua todas las opciones permitidas en un unico forward pass y emite logits por pregunta, que se convierten en probabilidades mediante softmax.

Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block-floating-point (BFP4) sobre las proyecciones de atencion, DeltaNet y MLP, dejando el resto de pesos en bf16. El proceso se documenta en el repositorio tensix-bfp-gptq v0.1.0, que incluye los scripts pack_tensix.py y verify_grid.py para empaquetar los pesos en el layout [in, out] de TT-NN y verificar el round-trip en dispositivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de decisiones estructuradas: evalua opciones multiples con criterios definidos y devuelve probabilidades por opcion.
- Respuesta a preguntas de tipo eleccion (choice) y de tipo si/no (noul) sobre un estado dado.
- Procesamiento de estados en formato JSON con anidamiento (por ejemplo, facturas, estados de negocio).
- Manejo de contextos de hasta 16.384 tokens, segun el rango evaluado en los benchmarks.
- Capacidades multilingues limitadas a ingles y coreano.
- Inferencia en una sola pasada para todas las opciones permitidas, sin generacion autoregresiva.
- Ejecucion en hardware Tenstorrent Tensix mediante TT-NN, con soporte de BFP4 y BFP8.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de estados de facturas: dado un JSON con proveedor, importe, moneda y estado, el modelo responde preguntas como "cual es el estado de la factura" o "el total supera los 1000 USD", adecuado por su soporte de estados anidados y opciones con criterios.
- Triaje de tickets de soporte: clasificar la categoria y la urgencia de un ticket a partir de su texto estructurado, aprovechando la evaluacion de multiples opciones en una sola pasada.
- Validacion de reglas de negocio: comprobar condiciones sobre registros (por ejemplo, si un pago esta vencido) sin escribir logica ad hoc, usando preguntas de tipo si/no.
- Moderacion de contenido categorica: asignar etiquetas predefinidas a textos cortos en ingles o coreano, con la ventaja de que las opciones permitidas se fijan en el propio esquema.
- Enrutamiento de documentos: decidir a que cola o departamento corresponde un documento segun su estado, con contexto de hasta 16.384 tokens para documentos largos.
- Despliegue en hardware no-GPU: ejecutar el clasificador en aceleradores Tenstorrent Wormhole o Blackhole en entornos donde no hay GPU disponible, gracias al empaquetado BFP4 para TT-NN.
- Clasificacion en lote sobre registros tabulares: procesar grandes volumenes de registros con preguntas estandarizadas, ya que el modelo evalua todas las opciones en un unico forward pass.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia media de KL a BF16 | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto | 152 a 16.384 tokens |
| Tamano empaquetado (BFP4) | 9,12 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint empaquetado ocupa 9,12 GB, por lo que se requiere al menos esa cantidad de memoria en el dispositivo o GPU.
- GPU: la guia de ejecucion indica PyTorch con CUDA y Transformers 5.23.0; no se especifican modelos de GPU concretos.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole mediante TT-NN.
- Cabe en GPU consumer: no confirmado; el tamano de 9,12 GB empaquetado sugiere que podria caber en GPUs con 12 GB o mas, pero no se documenta.
- Opciones de despliegue: Transformers + PyTorch (CUDA), TT-NN con empaquetado mediante pack_tensix.py y verificacion con verify_grid.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix | no disponible | hasta 16.384 tokens | Apache 2.0 | Tenstorrent Tensix, CUDA | Cuantizado BFP4, KL 0,0085 a BF16 |
| Cloudflare/clef-flash | no disponible | no disponible | Apache 2.0 | GPU | Modelo base sin cuantizar |
| Otros clasificadores de decision cuantizados | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables documentadas en la informacion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0085 respecto a BF16; en aplicaciones sensibles a la calibracion de probabilidades conviene validar contra el modelo base.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- El modelo es un clasificador de opciones predefinidas, no un generador de texto libre; no admite tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica de la misma forma que en modelos generativos, pero las probabilidades pueden ser poco fiables fuera de la distribucion de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de NOTICE y CODE_LICENSE de Xylolabs y citar la release original de Cloudflare.
- Requiere Transformers 5.23.0 y codigo personalizado (custom-code); la integracion en pipelines existentes puede requerir adaptaciones.
- El soporte en TT-NN depende de la version de tt-metal y del layout [in, out]; cambios en la libreria pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/LICENSE
