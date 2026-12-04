# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra

## Resumen

Inkling 2 Mini LLVQ Tetra es una cuantización de 2 bits del modelo Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) de 26.400 millones de parámetros. La publica Pier-Jean bajo licencia Apache 2.0 y utiliza LLVQ (Leech Lattice Vector Quantization), un método de cuantización vectorial que codifica los pesos de los expertos como códigos de retículo de Leech: 48 bits para un bloque de 24 pesos. El resultado es un checkpoint de 8,15 GB que se sirve con 8,4 GB de memoria de tarjeta gráfica, a 2,47 bits por parámetro efectivos.

El modelo resuelve un problema concreto: ejecutar un MoE de gran tamaño en hardware modesto sin escribir nunca los pesos descomprimidos en memoria. Un único kernel CUDA decodifica y multiplica los pesos comprimidos en el mismo paso. Según las mediciones del autor, decodifica a 72,2 tokens por segundo en una NVIDIA L40S y a 36,9 tokens por segundo en una L4, con 8,39 GB y 8,13 GB de memoria ocupada tras la carga, respectivamente.

Es relevante ahora porque demuestra que la cuantización vectorial de muy bajo bit puede llevar modelos MoE de decenas de miles de millones de parámetros a tarjetas de consumo, manteniendo tool calling y una API compatible con OpenAI y Ollama. Se trata de una preview: solo texto, sin la torre de visión ni la cabeza de predicción multi-token, y no se ha entrenado nada; los códigos provienen de una búsqueda ponderada por la matriz hessiana sobre texto de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 3.072 expertos; pesos de expertos comprimidos con cuantización vectorial de retículo de Leech (LLVQ) |
| Parametros totales | 26.400 millones (26,4B); 682.885.632 parámetros fuera de los expertos en safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se han medido y evaluado prompts de hasta 9.000 tokens |
| Tipos de cuantizacion | 2 bits (2,47 bits por parámetro efectivos); tablas de entrada y salida en 4 bits con grupos de 64 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fuera de expertos) más formatos propios del motor: `layers/L00.tar` en adelante y `tables/`; índice `llvq-files.json` con tamaños y SHA-256 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 3.072 expertos y 26.400 millones de parámetros totales. Esta versión no reentrena el modelo: aplica una cuantización vectorial sobre los pesos de los expertos. Cada bloque de 24 pesos se codifica como un código del retículo de Leech de 48 bits, y los códigos se obtienen mediante una búsqueda ponderada por la matriz hessiana sobre texto de calibración, lo que minimiza el error de cuantización en la salida del modelo en lugar de en el espacio de pesos.

La innovación técnica principal es el motor de inferencia: los pesos permanecen comprimidos en memoria y un único kernel CUDA fusionado los decodifica y multiplica, sin materializar nunca la versión descomprimida. Las tablas de entrada y salida se guardan en 4 bits con grupos de 64, y los prompts largos se procesan en fragmentos de 512 tokens. El motor está escrito en Rust con kernels CUDA y también soporta Metal en Apple M-series. No se ha publicado información sobre la composición del dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con un bloque de razonamiento previo a la respuesta, incluso con el esfuerzo de razonamiento más bajo.
- Tool calling y function calling, verificado en las 13 comprobaciones del servidor.
- Razonamiento multi-paso y uso como agente, con API compatible con OpenAI y con Ollama.
- Razonamiento matemático: 191 de 200 problemas de GSM8K por la ruta densa de referencia.
- Conversaciones multi-turno con reutilización de caché: 20 tokens nuevos tras 8.791 en caché se leen en 0,36 s en una L40S.
- Sin visión en esta versión: la torre de visión no está incluida en el repositorio.
- Sin cabeza de predicción multi-token.
- Solo texto e inglés; no se documentan capacidades multilingües.

## Casos de uso

- Asistentes de código en estación de trabajo: con 8,4 GB de memoria en tarjeta, el modelo cabe en GPUs de consumo de 16 GB y permite autocompletado y generación de código con tool calling en local, sin depender de la nube.
- Atención al cliente automatizada: la API compatible con OpenAI y Ollama facilita integrarlo en backends existentes, y la caché de conversación permite reanudar turnos largos con latencia baja (0,36 s para 20 tokens nuevos tras 8.791 en caché).
- Agentes autónomos con herramientas: el soporte de function calling y razonamiento multi-paso permite encadenar llamadas a APIs externas, consultas a bases de datos y ejecución de comandos en pipelines controlados.
- Procesamiento de documentos largos: con prompts de hasta 9.000 tokens medidos, sirve para resumir informes, extraer datos estructurados o responder preguntas sobre contratos y manuales, a costa de un primer token lento (23,9 s en L40S para 9.000 tokens).
- Despliegue en el borde o en portátiles: en un Mac con Metal alcanza 27,7 tokens por segundo, lo que permite prototipos y demos sin GPU dedicada.
- Evaluación e investigación de cuantización de bajo bit: el checkpoint y el motor permiten reproducir los números de divergencia KL (0,0880 nats frente al modelo nativo en WikiText-2) y estudiar el impacto de la cuantización vectorial en MoE.
- Servicio interno de bajo coste: una sola L4 a 36,9 tokens por segundo puede atender un servicio de generación de texto para un equipo pequeño con una única tarjeta de gama de entrada profesional.

## Benchmarks y rendimiento

Datos medidos por el autor, una tarjeta, batch 1, según la model card.

| Metrica | Resultado |
|---|---|
| Divergencia KL frente al modelo nativo, WikiText-2 test, 8 ventanas de 2.048 tokens | 0,0880 nats |
| GSM8K, primeros 200 problemas, ruta densa de referencia | 191 de 200 |
| GSM8K, mismos 200 problemas, pila de kernels fusionados | 186 de 200 (p = 0,18 frente a la ruta densa) |
| Perplejidad de la tabla de salida en 4 bits frente a la ruta que sustituye | +0,413 % |
| Perplejidad de los fragmentos de 512 tokens frente a la ruta que sustituyen | -0,042 % [-0,127, +0,044], textos de hasta 4.096 tokens |

Rendimiento medido el 23 y 24 de noviembre de 2026:

| Metrica | NVIDIA L40S | NVIDIA L4 |
|---|---|---|
| Decodificación tras prompt de 32 tokens | 72,2 tok/s | 36,9 tok/s |
| Decodificación tras prompt de 9.000 tokens | 62,1 tok/s | 31,2 tok/s |
| Memoria de tarjeta tras carga | 8,39 GB | 8,13 GB |
| Memoria pico leyendo un prompt de 9.000 tokens | 12,0 GB | 11,5 GB |
| Tiempo de lectura de un prompt de 9.000 tokens | 23,9 s | 77,1 s |
| Primer token tras prompt de 32 tokens | 0,76 s | no medido |

En Apple M-series con Metal: 27,7 tok/s tras un prompt corto, medido el 23 de noviembre de 2026. El autor advierte que las cifras de las dos tarjetas no son comparables entre sí ni con las de otros motores en otras tarjetas.

## Requisitos de hardware

- VRAM estimada: 8,4 GB tras la carga; pico de 12,0 GB al leer un prompt de 9.000 tokens en L40S y 11,5 GB en L4.
- GPU recomendadas: NVIDIA L40S (72,2 tok/s) y NVIDIA L4 (36,9 tok/s) como referencias medidas; se requiere Linux con tarjeta NVIDIA de generación RTX 40 o superior y driver 550 o superior.
- GPU de consumo: el autor indica que las cifras de pico sugieren que cabe en una tarjeta de 16 GB, pero no se ha ejecutado en ninguna; no hay dato medido.
- Apple Silicon: soporte Metal con 27,7 tok/s en M-series.
- Despliegue: motor propio `llvq` (instalación con `install.sh` y `llvq run inkling2:mini`); `llvq serve` expone una ruta compatible con OpenAI y otra compatible con Ollama, con tool calling. No se documenta soporte de vLLM, llama.cpp ni TGI.
- No requiere compilador ni CUDA toolkit instalados; el binario se distribuye precompilado.
- Latencia: primer token de 0,76 s tras prompt de 32 tokens en L40S; reanudación de conversación con 20 tokens nuevos tras 8.791 en caché en 0,36 s en L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini LLVQ Tetra | 26,4B (MoE) | no disponible; prompts de hasta 9.000 tokens medidos | 2 bits, 2,47 bits/param | Apache 2.0 | Hugging Face, motor llvq |
| Inkling 2 Mini (nativo) | 26,4B (MoE) | no disponible | 16 bits, 19,53 GB | Apache 2.0 | Hugging Face (thinkingmachines) |
| Qwen3 4B LLVQ Tetra | 4B | no disponible | LLVQ Tetra | Apache 2.0 | Colección LLVQ Tetra - Qwen |
| Qwen3 8B LLVQ Tetra | 8B | no disponible | LLVQ Tetra | Apache 2.0 | Colección LLVQ Tetra - Qwen |
| Qwen3 14B LLVQ Tetra | 14B | no disponible | LLVQ Tetra | Apache 2.0 | Colección LLVQ Tetra - Qwen |

No se ha ejecutado ninguna comparación frente a otros archivos de 2 bits de este mismo modelo a través de este motor, según la model card.

## Limitaciones y advertencias

- Es una preview: faltan la torre de visión y la cabeza de predicción multi-token.
- Solo inglés; no hay soporte multilingüe documentado.
- El modelo escribe un bloque de razonamiento antes de responder incluso con el esfuerzo más bajo, por lo que una respuesta limitada a unas pocas decenas de tokens puede contener solo razonamiento.
- La primera lectura de un prompt largo es lenta: 23,9 s para 9.000 tokens en L40S y 77,1 s en L4.
- La pila fusionada no es bit a bit idéntica a la ruta densa: lee la tabla de salida en 4 bits y los prompts largos en fragmentos de 512 tokens, con un aumento de perplejidad del 0,413 % por la tabla de 4 bits.
- Los recuentos de GSM8K no se han comparado con el modelo nativo en el mismo harness, por lo que no indican la pérdida frente a él; solo la divergencia KL lo hace.
- No se ha probado en ninguna tarjeta de consumo de 16 GB; el ajuste es una inferencia a partir de las cifras de pico.
- La primera subida del repositorio (10,0 GB) incluía una copia en 16 bits de las tablas de entrada y salida que el motor nunca lee; la release v0.1.0 del runtime sigue descargando esa primera revisión por su revisión fijada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones del modelo base de Thinking Machines.

## Enlaces

- Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor: https://github.com/pjmalandrino/llvq-tetra
- Colección LLVQ Tetra - Qwen: https://huggingface.co/collections/Pier-Jean/llvq-tetra-qwen
- Paper citado: arxiv:2603.11021
- Paper citado: arxiv:2609.35465
