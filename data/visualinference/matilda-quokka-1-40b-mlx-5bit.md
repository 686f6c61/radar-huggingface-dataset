# VisualInference/Matilda-Quokka-1-40B-MLX-5bit

## Resumen

Matilda-Quokka-1-40B-MLX-5bit es una cuantizacion en 5 bits (formato MLX, grupos afines de 64) del modelo Maincode/Matilda-Quokka-1-40B, publicada por el usuario VisualInference para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo original es un transformer de 40.000 millones de parametros con una arquitectura hibrida que combina 24 capas de atencion con 72 estados DeltaNet (una variante de attention lineal/SSM), segun se deduce de las notas de conversion incluidas en la model card.

El port ocupa 25,17 GiB de pesos en disco (27,0 GB de repositorio) y esta pensado como alternativa intermedia entre las builds de 4 y 6 bits para Macs con memoria libre limitada. Incluye soporte de tool calling estructurado, modo de razonamiento configurable (reasoning effort con valores como `low`, `xhigh`) y una plantilla de chat propia.

Su relevancia actual es practica: permite ejecutar localmente un modelo de 40B con capacidades de agente y llamada a herramientas en hardware Apple Silicon de gama alta (36 GiB o mas), algo que hasta hace poco requeria GPUs de datacenter. La build 5-bit no fue probada en el test de agente Hermes que el autor si ejecuto sobre las variantes mixtas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 24 capas de atencion y 72 estados DeltaNet (attention lineal/SSM); Relay en FP32 tras la capa 43 (indexacion base cero) |
| Parametros totales | 40B (segun el nombre del modelo; el recuento de parametros de HF no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas con 19.343 tokens y calculos de KV cache a 16.384 tokens |
| Tipos de cuantizacion | MLX 5-bit con grupos afines de 64 (5,53 bits por peso); Relay, proyecciones a/b de DeltaNet, convoluciones y normas sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido: 24 capas de atencion clasica conviven con 72 estados DeltaNet, un mecanismo de attention lineal recurrente que reduce el coste de contexto largo. Ademas, incorpora un modulo Relay en FP32 despues de la capa 43 (indexacion base cero), que requiere un cargador MLX personalizado (`quokka.py`) y `trust_remote_code=True`. La cuantizacion deja sin cuantizar el Relay, las proyecciones a/b de DeltaNet, las convoluciones y las normas, lo que explica que la tasa efectiva sea de 5,53 bits por peso en lugar de 5 exactos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card si documenta el proceso de conversion: cuantizacion afine en grupos de 64 con MLX, reconstruccion a BF16 para evaluar la fidelidad frente al modelo original y pruebas de humo en un H200 (aritmetica, traduccion, fusion de intervalos y tres llamadas a herramientas simuladas). El KV cache en BF16 anade 1,5 GiB por cada 16.384 tokens en las 24 capas de atencion, y los 72 estados DeltaNet suman unos 216 MiB mas buffers de convolucion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia y soporte de modo de razonamiento configurable (`reasoning_effort`: `low`, `xhigh`, entre otros; la plantilla usa `xhigh` por defecto).
- Tool calling estructurado con argumentos en forma de diccionario y resultados devueltos con rol `tool`; ambos stop IDs estan habilitados.
- Razonamiento multi-paso y uso como agente: en el test Hermes sobre las builds mixtas, el modelo completo 18-22 llamadas a herramientas en una tarea de 22 peticiones.
- Capacidades aritmeticas, de traduccion y de manipulacion de intervalos verificadas en pruebas de humo.
- Capacidad de contexto largo gracias a la combinacion de atencion y DeltaNet, con pruebas registradas a 19.343 tokens.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agente local en macOS: el modelo puede ejecutar tareas de varios pasos con llamadas a herramientas (por ejemplo, consultar APIs HTTP, generar codigo y escribir ficheros) en un Mac de 36 GiB o mas, con el limite practico de memoria marcado por los 25,17 GiB de pesos.
- Asistente de programacion offline: con tool calling estructurado y modo de razonamiento, encaja en flujos de edicion de codigo y generacion de scripts CLI sin conexion, como demuestra la tarea Hermes de construir un CLI de Python offline.
- Automatizacion de tareas con APIs: la combinacion de tool calling y contexto de ~19K tokens permite mantener sesiones largas con varias llamadas encadenadas y recordar identificadores de versiones anteriores.
- Procesamiento de documentos largos en local: la arquitectura hibrida con DeltaNet reduce el coste de contexto extendido, adecuada para resumen o extraccion sobre textos de decenas de miles de tokens.
- Traduccion y tareas linguisticas en estacion de trabajo Apple: capacidad verificada en las pruebas de humo del autor, util para pipelines internos sin envio de datos a la nube.
- Evaluacion e investigacion de cuantizacion: la build 5-bit forma parte de una coleccion de seis builds (3-bit Mixed, Agent Mixed, 4-bit, 5-bit, 6-bit, 8-bit) con metricas KL frente a BF16, lo que la hace util para estudiar el compromiso entre memoria y fidelidad.
- Prototipado de agentes con memoria limitada: para Macs de 36 GiB el autor recomienda empezar por 3-bit Mixed y subir a 5-bit solo si hay margen de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye metricas de fidelidad de cuantizacion frente a BF16 (KL en nats/token y acuerdo top-1):

| Build MLX | Pesos (GiB) | Bits por peso | KL corto ↓ | KL herramientas ↓ | Acuerdo top-1 en herramientas |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

Las metricas se calcularon sobre 136 posiciones en respuestas cortas y 384 posiciones de asistente en una sesion de herramientas guionizada de 16.522 tokens. El test de agente Hermes (22 peticiones, IANA HTTP registry, CLI offline y README) se ejecuto solo sobre las builds mixtas, no sobre esta 5-bit:

| Build | Resultado | Tiempo | Llamadas | Decode tok/s | Pico MLX |
|---|---|---:|---:|---:|---:|
| 3-bit Mixed | Completado, 4/4 ficheros | 13m 32s | 18 | 15,6 | 25,33 GiB |
| Agent Mixed | Limite alcanzado, 3/4 ficheros | 10m 12s | 22 | 14,4 | 26,15 GiB |

En la simulacion de Agent Mixed en el mismo Mac (M5 Max de 36 GiB), con KV cache BF16 y contexto final de 19.343 tokens, el pico de asignacion MLX fue de 22,11 GiB y 15,8 tokens/s de decodificacion; con KV cache de 8 bits, 21,31 GiB y 13,7 tokens/s.

## Requisitos de hardware

- VRAM/RAM para inferencia: 25,17 GiB solo de pesos; el autor recomienda dejar RAM adicional para contexto, buffers temporales y aplicaciones. En un Mac de 36 GiB con otras apps abiertas, macOS emitio avisos de memoria en aproximadamente el 66% de las muestras durante el test Hermes de las builds mixtas.
- GPU recomendadas: Apple Silicon con al menos 36 GiB de memoria unificada (el test se hizo en un M5 Max de 36 GiB). Para el modelo base en BF16 se uso un H200 en las pruebas de humo.
- Cabe en GPU consumer: si, en Macs Apple Silicon de 36 GiB o mas; no se documenta soporte para GPUs NVIDIA consumer con este formato MLX.
- Opciones de despliegue: mlx-lm 0.32.2 y mlx 0.32.5 con transformers 5.27.1, `trust_remote_code=True` y el cargador `quokka.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,8 tokens/s de decodificacion con KV cache BF16 y 13,7 tokens/s con KV cache de 8 bits en Agent Mixed sobre M5 Max (contexto de ~19K tokens, batch 1); no hay medicion directa de esta build 5-bit.
- Memoria de contexto: el KV cache BF16 anade 1,5 GiB por cada 16.384 tokens en las 24 capas de atencion; los 72 estados DeltaNet anaden unos 216 MiB mas buffers de convolucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-5bit (esta build) | 40B | No disponible (pruebas a ~19K) | KL 0,003243 vs BF16; no probada en Hermes | Apache 2.0 | Hugging Face, formato MLX 5-bit |
| Matilda-Quokka-1-40B-MLX-4bit | 40B | No disponible | KL 0,015411; 100% acuerdo top-1 en herramientas | Apache 2.0 | Hugging Face, 20,62 GiB |
| Matilda-Quokka-1-40B-MLX-6bit | 40B | No disponible | KL 0,000912; 100% acuerdo top-1 | Apache 2.0 | Hugging Face, 29,71 GiB |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B | No disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face, runtime Transformers |

No se dispone de datos de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build 5-bit no fue probada en el test de agente Hermes; el rendimiento en tareas de agente se infiere de las builds mixtas, que usan una cuantizacion distinta.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`) con el cargador `quokka.py` para el Relay en FP32 tras la capa 43; el autor recomienda revisarlo antes de habilitarlo.
- La cuantizacion a 5 bits introduce desviacion frente a BF16 (KL de 0,003243 en respuestas cortas y 0,000770 en herramientas), mayor que en las builds de 6 y 8 bits.
- En Macs de 36 GiB con otras aplicaciones abiertas se registraron avisos de memoria de macOS en cerca del 66% de las muestras; el margen de RAM es ajustado.
- El acuerdo top-1 del 99,7% en herramientas mide coincidencia del siguiente token, no tareas completadas; un unico test de agente no permite concluir calidad general.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia Apache 2.0 permite uso comercial, pero las notas de licencia y avisos originales deben conservarse segun indica la model card.
- El recuento de parametros de Hugging Face no esta verificado; el tamano de 40B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revision concreta del modelo base citada: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador MLX personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit/blob/main/quokka.py
- Coleccion con las seis builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Registro HTTP de IANA usado en el test de agente: https://www.iana.org/assignments/http-status-codes/
