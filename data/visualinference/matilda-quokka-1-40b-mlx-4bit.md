# VisualInference/Matilda-Quokka-1-40B-MLX-4bit

## Resumen

Matilda-Quokka-1-40B-MLX-4bit es una cuantizacion en 4 bits del modelo base Maincode/Matilda-Quokka-1-40B, publicada por VisualInference para su ejecucion en Apple Silicon mediante la libreria MLX. No se trata de un modelo nuevo: es un port independiente con pesos cuantizados, plantilla de chat y cargador personalizado (quokka.py) que permite ejecutar el modelo en Macs con memoria unificada. El repositorio ocupa 22,2 GB y los pesos cuantizados suman 20,62 GiB.

El modelo base es un transformer de 40B de parametros con arquitectura hibrida que combina 24 capas de atencion con 72 estados DeltaNet, y que expone un mecanismo de razonamiento configurable (reasoning_effort: low, xhigh) y soporte de tool calling estructurado. La cuantizacion MLX emplea grupos afines de 64, dejando sin cuantizar el Relay FP32 tras la capa 43, las proyecciones a/b de DeltaNet, las convoluciones y las normalizaciones.

Su relevancia radica en que permite ejecutar un modelo de 40B con tool calling y razonamiento en hardware de consumo de Apple (se mencionan pruebas en un Mac de 36 GiB y un M5 Max), algo inviable con pesos BF16, a cambio de una perdida de fidelidad medida mediante KL frente al modelo original (0,015411 nats/token en respuestas cortas y 0,001755 en tool calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 24 capas de atencion y 72 estados DeltaNet; Relay FP32 tras la capa 43 |
| Parametros totales | 40B (segun el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; el modelo card documenta una sesion de 19.343 tokens con KV en BF16 y 16.522 tokens en pruebas de tool calling |
| Tipos de cuantizacion | 4-bit (MLX affine, grupos de 64); existen variantes 3-bit Mixed, Agent Mixed, 5-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina atencion clasica con capas DeltaNet (una familia de modelos de estado recurrente lineal), con 24 capas de atencion y 72 estados DeltaNet segun los calculos de memoria del model card. Incluye un modulo denominado Relay en FP32 colocado despues de la capa 43 que permanece sin cuantizar. La cuantizacion aplicada por VisualInference usa grupos afines de 64 bits de MLX, manteniendo en precision original el Relay, las proyecciones a/b de DeltaNet, las convoluciones y las normalizaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base fue entrenado con RLHF o DPO. La model card menciona que la plantilla de chat soporta un parametro reasoning_effort (por defecto xhigh) y etiquetas think para activar el modo de razonamiento, pero no detalla el proceso de entrenamiento. La conversion se valido con pruebas de humo en H200 MLX (aritmetica, traduccion, fusion de intervalos y tres llamadas a herramientas simuladas).

## Capacidades

- Generacion de texto conversacional en ingles (el ejemplo de la model card esta en ingles; no se declaran otros idiomas).
- Razonamiento configurable mediante reasoning_effort (low, xhigh) y etiquetas think; el ejemplo de Python muestra enable_thinking=False.
- Tool calling estructurado con argumentos en forma de diccionario y resultados devueltos con rol tool.
- Uso en agentes multi-paso: el model card documenta una prueba con Hermes Agent 0.19.0 de 22 peticiones y hasta 18-22 llamadas a herramientas.
- Capacidad de ejecutar tareas de programacion: en la prueba de agente genero una CLI en Python offline y un README, y paso 16-17 tests.
- Matematicas basicas y traduccion verificadas en las pruebas de humo.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente local en Mac para desarrollo: ejecutar el modelo con mlx_lm en un Mac de 36 GiB o superior para tareas de generacion de codigo y explicaciones tecnicas, aprovechando que los pesos ocupan 20,62 GiB y el KV en BF16 anade 1,5 GiB por cada 16.384 tokens.
- Agentes con tool calling en local: usar el modo de tool calling estructurado para construir agentes que consulten APIs (por ejemplo, registros HTTP) y ejecuten scripts, como en la prueba con Hermes Agent que genero una CLI en Python.
- Razonamiento con esfuerzo configurable: activar reasoning_effort=xhigh para problemas de logica o matematicas y bajarlo a low para respuestas rapidas, ajustando el coste computacional segun la tarea.
- Prototipado de pipelines de agentes antes de desplegar en servidor: validar prompts, plantillas de chat y flujos de herramientas en Apple Silicon antes de mover el modelo a GPUs H200 o similares.
- Generacion de documentacion tecnica y READMEs: el modelo demostro capacidad de escribir un README tras construir una CLI, adecuado para tareas de documentacion asistida.
- Evaluacion comparativa de cuantizaciones: usar este build junto a las variantes 3-bit, 5-bit, 6-bit y 8-bit para medir el equilibrio entre memoria y fidelidad (KL) en un flujo de trabajo concreto.
- Experimentacion academica con arquitecturas hibridas atencion/DeltaNet: el codigo quokka.py y la estructura de capas permiten estudiar el comportamiento de los estados recurrentes en inferencia cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Build MLX | Pesos (GiB) | Bits por peso | KL corto (nats/token) | KL tool (nats/token) | Acuerdo top-1 en tool |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit (este) | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

Las metricas KL se calcularon sobre 136 posiciones en respuestas cortas y 384 posiciones de asistente en una sesion de tool calling de 16.522 tokens. El acuerdo top-1 mide coincidencia del siguiente token, no tareas completadas.

Resultados de la prueba con Hermes Agent en un Mac de 36 GiB (M5 Max), con thinking desactivado y KV en BF16:

| Build | Resultado | Tiempo | Llamadas a herramientas | Tokens/s decodificacion | Pico MLX |
|---|---|---:|---:|---:|---:|
| 3-bit Mixed | Completo, 4/4 archivos | 13m 32s | 18 | 15,6 | 25,33 GiB |
| Agent Mixed | Limite alcanzado, 3/4 archivos | 10m 12s | 22 | 14,4 | 26,15 GiB |

El build de 4 bits no fue probado en Hermes. En la simulacion de Agent Mixed, con KV en BF16 el pico fue de 22,11 GiB y 15,8 tokens/s; con KV en 8 bits, 21,31 GiB y 13,7 tokens/s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,62 GiB solo para pesos. Con KV en BF16 se anaden 1,5 GiB por cada 16.384 tokens en las 24 capas de atencion, mas aproximadamente 216 MiB para los 72 estados DeltaNet y buffers de convolucion. En la prueba real con contexto de 19.343 tokens el pico de MLX fue de 22,11 GiB (excluyendo sistema operativo y aplicaciones).
- Hardware recomendado: Apple Silicon con al menos 36 GiB de memoria unificada (se menciona un Mac de 36 GiB y un M5 Max). Para GPUs NVIDIA solo se documentan pruebas de humo en H200 con MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 36 GiB o mas; no hay datos para GPUs NVIDIA de consumo con este formato MLX.
- Opciones de despliegue: mlx-lm 0.32.2, mlx 0.32.5 y transformers 5.27.1, con --trust-remote-code obligatorio por el cargador quokka.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: 15,6-15,8 tokens/s de decodificacion en M5 Max con KV en BF16 y contexto de ~19.000 tokens; 13,7 tokens/s con KV en 8 bits. No se reportan tasas de procesamiento de prompt.
- Advertencia de memoria: con otras aplicaciones abiertas, macOS emitio avisos de memoria en aproximadamente el 66% de las muestras durante las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-4bit (este) | 40B | No disponible (probado hasta 19.343 tokens) | MLX 4-bit | Apache 2.0 | 15,8 tok/s en M5 Max; KL 0,015411 vs BF16 |
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B | No disponible (probado hasta 19.343 tokens) | MLX 3-bit mixto | Apache 2.0 | 15,6 tok/s; KL 0,054597; completo la tarea Hermes |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B | No disponible (probado hasta 19.343 tokens) | MLX mixto | Apache 2.0 | 14,4 tok/s; KL 0,026180; 100% acuerdo top-1 en tool |
| Maincode/Matilda-Quokka-1-40B (base) | 40B | No disponible | BF16 Transformers | Apache 2.0 | Referencia de fidelidad; no se dan resultados de tareas |

No se dispone de datos de modelos de otros fabricantes para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce divergencia frente al modelo BF16 (KL de 0,015411 en respuestas cortas y 0,001755 en tool calling); no es equivalente al modelo original.
- Con thinking desactivado, este build fusiono incorrectamente intervalos disjuntos en las pruebas de humo.
- El build de 4 bits no fue probado en Hermes Agent; los resultados de agente corresponden a los builds 3-bit Mixed y Agent Mixed.
- Requiere ejecutar codigo remoto (--trust-remote-code) por el cargador quokka.py; el propio autor recomienda revisarlo antes de habilitarlo.
- El consumo de memoria provoca avisos de macOS en un Mac de 36 GiB cuando hay otras aplicaciones abiertas; se recomienda margen adicional para contexto, buffers temporales y apps.
- No se declaran idiomas soportados; los ejemplos y pruebas estan en ingles.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones estandar de calidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Maincode/Matilda-Quokka-1-40B.
- El modelo esta orientado exclusivamente a Apple Silicon (MLX); no hay soporte documentado para CUDA, vLLM o llama.cpp en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revision del modelo base citada: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador personalizado quokka.py: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit/blob/main/quokka.py
- Coleccion con los seis builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Variante 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Variante Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Variante 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Variante 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Variante 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Registro HTTP de IANA usado en la prueba de agente: https://www.iana.org/assignments/http-status-codes/
