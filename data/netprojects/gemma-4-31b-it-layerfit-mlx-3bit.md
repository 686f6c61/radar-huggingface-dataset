# netprojects/gemma-4-31B-it-LayerFit-MLX-3bit

## Resumen

Gemma 4 31B it LayerFit MLX 3bit es una cuantizacion de precision mixta del modelo multimodal google/gemma-4-31B-it de Google, publicada por NetProjects (Paris Michalas) para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm. El modelo base es un transformer denso de 31.000 millones de parametros con entrada de texto e imagen, orientado a conversacion e instrucciones.

La particularidad de esta build es LayerFit, un procedimiento de busqueda por capa que asigna presupuestos de bits distintos a atencion, MLP, embeddings y torre de vision en funcion de cuanto sufre cada componente al cuantizar. El resultado ocupa 14,6 GB en disco (13,4 GB de pesos del modelo de lenguaje, mas torre de vision y embeddings en bf16) y esta pensado para Mac con 24 GB de memoria unificada.

Es relevante porque permite ejecutar un modelo de 31B con vision en portatiles Apple sin renunciar por completo a la calidad del bf16: segun la model card, la build mantiene un 88,8 % de acuerdo top-1 con el bf16 original frente al 84,9 % de una cuantizacion 3-bit estandar del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), modelo base google/gemma-4-31B-it |
| Parametros totales | 31B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit con precision mixta por capa (LayerFit); builds alternativas 4-bit, 2.5-bit y TCQ 2.5-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B con capacidad de entrada de imagen (pipeline image-text-to-text) y modo conversacional con etiquetas think, segun remite la model card original. Esta build no reentrena el modelo: es una conversion cuantizada del checkpoint google/gemma-4-31B-it realizada con MLX.

La innovacion tecnica es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, se mide la degradacion de cada componente (atencion, expertos y MLP de cada capa, embeddings) a baja precision y se distribuye un presupuesto fijo de bits donde mas ayuda. La receta exacta se publica en layerfit-recipe.json. Los pesos del modelo de lenguaje se cuantizan a 3 bits efectivos (13,4 GB), mientras que la torre de vision y los embeddings se conservan en bf16, lo que explica que la descarga total (14,6 GB) sea mayor que el peso del modelo de lenguaje.

## Capacidades

- Generacion de texto conversacional con plantilla de chat e instrucciones.
- Entrada de imagen: el pipeline es image-text-to-text y mlx_vlm.generate admite el parametro --image.
- Modo de razonamiento con etiquetas think (heredado del modelo base; la model card remite a la original para su configuracion).
- Razonamiento matematico: la model card reporta 47/50 en GSM8K con thinking desactivado sobre el conjunto held-out (items 20-69).
- Generacion de codigo: el ejemplo de uso de la model card es la escritura de una funcion Python.
- Servidor compatible con OpenAI mediante python -m mlx_vlm.server.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 14,6 GB en disco y 24 GB de memoria unificada recomendados, el modelo puede ejecutarse integramente en un MacBook Pro con Apple Silicon sin conexion a la nube, usando mlx_vlm.generate o el servidor compatible con OpenAI.
- Analisis de imagenes en local: al conservar la torre de vision en bf16 y aceptar --image, es adecuado para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin enviar datos a terceros.
- Generacion de codigo en el editor: el modelo puede servirse en el puerto 8080 con mlx_vlm.server y conectarse a clientes compatibles con la API de OpenAI para autocompletar o explicar funciones Python.
- Resolucion de problemas matematicos paso a paso: el modo think del modelo base y el 47/50 en GSM8K held-out lo hacen util para tutoria o verificacion de ejercicios aritmeticos en local.
- Prototipado de aplicaciones multimodales: investigadores que quieran validar pipelines image-text-to-text en Apple Silicon antes de desplegar en GPU pueden usar esta build como sustituto cercano al bf16 con un 88,7 % de acuerdo top-1.
- Evaluacion de tecnicas de cuantizacion: al publicar la receta LayerFit y comparativas frente a builds estandar y de unsloth, sirve como referencia reproducible para estudiar el impacto de la precision mixta por capa.
- Despliegue en entornos con requisitos de privacidad: al ser Apache-2.0 y ejecutarse en local, encaja en escenarios donde no se permite el envio de texto o imagenes a APIs externas.

## Benchmarks y rendimiento

Datos de la model card (arnes propio del autor, pesos del modelo de lenguaje frente a su conversion bf16 en MLX, plantilla de chat, acuerdo top-1 y KL sobre tokens de respuesta, GSM8K con thinking desactivado, medido en MacBook Pro M5 Max el 29 de noviembre de 2026):

| Build (mismo test: respuestas de chat) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,8 % | 0,2640 | 20/20 |
| 3-bit estandar (mismos bits en todas las capas) | 13,4 GB | 84,9 % | 0,4465 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6 % | 0,1851 | 20/20 |

| Test held-out (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 13,4 GB | 88,7 % | 0,1433 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5 % | 0,0801 | 47/50 |
| bf16 original (referencia) | No disponible | 100 % | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta build; la model card remite a la del modelo original para las puntuaciones publicadas.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada en Mac (la model card sugiere 24 GB para esta build; la 4-bit necesita 24 GB justos o 32 GB).
- Tamano en disco: 14,6 GB totales; 13,4 GB corresponden a los pesos del modelo de lenguaje.
- GPU compatibles: exclusivamente Apple Silicon (tags apple-silicon, mlx, mlx-vlm). No hay soporte indicado para CUDA, A100, H100 ni RTX.
- Cabe en GPU de consumo: si, en Mac con chip de la serie M y 24 GB o mas de memoria unificada; no esta soportado en GPUs consumer NVIDIA.
- Hardware de referencia: MacBook Pro M5 Max con mlx-vlm 0.7.11.
- Opciones de despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), con instalacion previa via pip install -U mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 vs bf16 (held-out) | KL (held-out) | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| netprojects/gemma-4-31B-it-LayerFit-MLX-3bit | 31B (base) | No disponible | 88,7 % | 0,1433 | Apache-2.0 | Apple Silicon (MLX) |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 31B (base) | No disponible | 91,5 % | 0,0801 | No disponible en la informacion | Apple Silicon (MLX) |
| netprojects/gemma-4-31B-it-LayerFit-MLX-4bit | 31B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit | 31B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| google/gemma-4-31B-it (bf16) | 31B | No disponible | 100 % (referencia) | 0 | Apache-2.0 | Multiplataforma |

La build de unsloth obtiene mejor fidelidad al bf16 pero ocupa 19,5 GB de pesos de texto frente a 13,4 GB de LayerFit 3-bit. La 4-bit de LayerFit ocupa 18,4 GB y la 2.5-bit 14,1 GB.

## Limitaciones y advertencias

- La cuantizacion a 3 bits implica perdida de fidelidad: 88,7 % de acuerdo top-1 y KL de 0,1433 en held-out frente al bf16, por debajo de la build de unsloth (91,5 % y 0,0801).
- Los benchmarks reportados son del arnes propio del autor con un conjunto limitado (GSM8K items 20-69 y chats de ultrachat test_sft); no sustituyen a evaluaciones estandar.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Exclusividad de plataforma: la build es MLX y esta pensada para Apple Silicon; no es desplegable directamente en CUDA ni en frameworks como vLLM o llama.cpp.
- La model card declara Apache-2.0 igual que el modelo base, pero recomienda consultar la del modelo original para condiciones y detalles de uso; conviene verificar la licencia del modelo base antes de uso comercial.
- El modelo base tiene modo de razonamiento con etiquetas think; el comportamiento y los ajustes de muestreo deben consultarse en la model card original.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La torre de vision y los embeddings se mantienen en bf16, por lo que el consumo de memoria no se reduce proporcionalmente en tareas con imagen.
- Herramienta y marcas: LayerFit es una marca registrada de NetProjects; la build no esta afiliada a Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build TCQ 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Build comparable de unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Autor: https://netprojects.com
