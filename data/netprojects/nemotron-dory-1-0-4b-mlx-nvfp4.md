# netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4

## Resumen

Nemotron-Dory-1.0-4B-MLX-nvfp4 es una conversión a formato MLX nativo (nvfp4, 4 bits) del checkpoint NVFP4 publicado por NVIDIA para su modelo Dory 1.0 de 4B parámetros. Lo publica NetProjects (Internet Projects Ltd), un tercero no afiliado a NVIDIA, y está pensado exclusivamente para ejecutar el modelo en Apple Silicon mediante la librería MLX y el paquete auxiliar dory-mlx. El checkpoint original es de NVIDIA; esta build no re-cuantiza, sino que copia byte a byte los valores de 4 bits y las escalas de bloque del formato NVFP4 de NVIDIA al formato nvfp4 nativo de MLX.

Dory es un modelo de razonamiento de tipo "looped language model": un bloque compartido de capas se ejecuta entre 1 y 4 veces (2 por defecto), de modo que un único conjunto de pesos ofrece un dial entre velocidad y precisión sin cambiar de modelo. Con 3.975.229.440 parámetros totales y un repositorio de 2,6 GB, esta build está pensada para Macs de 8 GB de memoria unificada, donde la versión bf16 (8,0 GB) no cabría con holgura.

La relevancia actual es práctica: permite ejecutar un modelo de razonamiento de 4B en hardware de consumo Apple con un rendimiento declarado de 99 tokens/s a 2 loops en un M5 Max, y con una perplejidad en WikiText-2 (11,59) prácticamente idéntica a la de la build bf16 (11,62). Es una opción de despliegue local, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque de capas compartido y bucle configurable (looped language model), 1 a 4 pasadas (2 por defecto) |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE; el bucle reutiliza el mismo bloque de pesos) |
| Longitud de contexto | no disponible en la informacion proporcionada (se han validado caches de ventana deslizante y prompts de 16K tokens en las pruebas de rendimiento) |
| Tipos de cuantizacion | NVFP4 4 bits (bloques de 16 con escala E4M3 de 8 bits por bloque y una escala extra por matriz); embeddings y cabeza de salida en 8 bits; existen builds 8-bit y bf16 del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX nativo (nvfp4), disposición fusionada (query/key/value/gate en una matriz; gate/up del MLP en una matriz) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con un bloque de capas compartido que se aplica repetidamente: el número de pasadas (loops) es un hiperparámetro de inferencia entre 1 y 4, con 2 como valor recomendado por NVIDIA. Esto convierte la profundidad efectiva en un dial de coste computacional: a 1 loop el modelo genera a 149 tokens/s en un M5 Max, a 2 loops a 99 tokens/s y a 4 loops a 59 tokens/s, con mejoras marginales de perplejidad (12,01 / 11,59 / 11,52 en WikiText-2). El modelo incorpora un modo de razonamiento que emite una cadena de pensamiento delimitada por etiquetas think antes de la respuesta final.

Sobre el entrenamiento no se proporcionan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de NVIDIA, que no se incluye aquí. La innovación técnica destacable de esta build concreta es la conversión de formato: NVIDIA almacena floats de 4 bits en bloques de 16 con escala E4M3 por bloque y una escala adicional por matriz; MLX usa la misma estructura, por lo que los valores y escalas de bloque se copian sin cambios. Dory normaliza la salida de casi todas las matrices, lo que cancela la escala por matriz; en las dos matrices donde importa (la puerta de salida de atención y la puerta del MLP) la escala se pliega en las escalas por canal ya existentes del modelo. El resultado declarado es un error relativo de 0,08 frente a los pesos bf16 de NVIDIA (un layout incorrecto daría 1,4) y la mitad de deriva (KL 0,07 frente a 0,13) que una re-cuantización propia desde bf16.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito: produce una cadena de pensamiento (etiquetas think) antes de la respuesta, por lo que las salidas son más largas que las de un modelo de chat convencional.
- Razonamiento multi-paso y resolución de problemas aritméticos sencillos (la model card verifica 17 × 23 = 391).
- Conversación multi-turno (pipeline text-generation, tag conversational).
- Control de esfuerzo mediante el parámetro de loops (1 a 4), que ajusta latencia y calidad sin recargar pesos.
- Inferencia local en Apple Silicon mediante MLX y el paquete dory-mlx, con soporte de cachés de ventana deslizante (prefill por trozos y decodificación token a token verificados).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con dory-mlx en un Mac de 8 GB para resolver problemas de lógica o aritmética paso a paso, aprovechando que la build NVFP4 ocupa 2,6 GB y deja margen para macOS y prompts largos.
- Prototipado rápido sin GPU dedicada: un desarrollador puede validar prompts y flujos de razonamiento en su portátil Apple antes de mover la carga a un servidor, con la misma familia de pesos en 8-bit o bf16 si necesita más fidelidad.
- Análisis de documentos largos en local: las pruebas del autor cubren prompts de 16K tokens con 82 tokens/s de generación a 2 loops y 7,3 GB de memoria pico, adecuado para resumir o razonar sobre contratos o informes sin enviar datos a la nube.
- Educación y tutoría técnica: el modo de razonamiento explícito hace visible el proceso de resolución, útil para generar explicaciones paso a paso de problemas de matemáticas o lógica en inglés.
- Evaluación comparativa de cuantizaciones: investigadores que estudian el impacto de NVFP4 frente a 8-bit y bf16 disponen de tres builds medidos en el mismo entorno, con perplejidad y acuerdo top-1 publicados (89% de acuerdo top-1 con bf16 a 2 loops).
- Generación de texto por lotes en estaciones de trabajo Apple: a 1 loop y 149 tokens/s con prompt corto, la build sirve para tareas de generación masiva donde la latencia importa más que la profundidad de razonamiento.
- Integración en herramientas de línea de comandos: el paquete dory-mlx expone una CLI (`python -m dory_mlx`) que permite incorporar el modelo a scripts de automatización locales.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (M5 Max de 128 GB, MLX 0.32, mismas condiciones de ejecución):

| Metrica | NVFP4 (esta build) | 8-bit | bf16 |
|---|---|---|---|
| Tamano | 2,6 GB | 4,2 GB | 8,0 GB |
| Generacion, 2 loops | 99 tokens/s | 69 tokens/s | 39 tokens/s |
| Perplejidad WikiText-2, 2 loops | 11,59 | 11,64 | 11,62 |
| Coincidencia top-1 con bf16, 2 loops | 89% | 97% | referencia |

| Loops | Generacion, prompt corto | Generacion tras prompt de 16K | Lectura de prompt de 16K | Memoria pico, prompt de 16K |
|---|---|---|---|---|
| 1 | 149 tokens/s | 124 tokens/s | 4.130 tokens/s | 6,1 GB |
| 2 | 99 tokens/s | 82 tokens/s | 2.600 tokens/s | 7,3 GB |
| 4 | 59 tokens/s | 49 tokens/s | 1.500 tokens/s | 9,8 GB |

Perplejidad WikiText-2 (primeros 64K tokens, ventanas de 1.024) a 1 / 2 / 4 loops: NVFP4 12,01 / 11,59 / 11,52; 8-bit 12,05 / 11,64 / 11,58; bf16 12,04 / 11,62 / 11,56. Acuerdo top-1 con bf16 a 1 / 2 / 4 loops: 88,5% / 88,9% / 89,0%, con KL de 0,064 / 0,061 / 0,063. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible; para las cifras de precisión de NVIDIA hay que remitirse a la model card original.

## Requisitos de hardware

- VRAM/memoria unificada: 2,6 GB de pesos; memoria pico medida de 6,1 GB (1 loop), 7,3 GB (2 loops) y 9,8 GB (4 loops) con prompt de 16K tokens en un M5 Max.
- Hardware objetivo: Apple Silicon exclusivamente, al estar en formato MLX. Probado en un MacBook Pro M5 Max de 128 GB.
- Cabe en Macs de 8 GB según la guía del autor, que recomienda esta build NVFP4 como opción ligera para 8 GB; la build bf16 (8,0 GB) se recomienda para 16 GB o más.
- GPU NVIDIA (A100, H100, RTX 4090) no soportadas por esta build: requiere MLX, no vLLM, TGI ni llama.cpp.
- Despliegue: paquete dory-mlx (instalable desde GitHub), MLX 0.32.4 y mlx-lm 0.32.2 según la verificación publicada; CLI y API de Python disponibles.
- Rendimiento: 99 tokens/s de generación a 2 loops con prompt corto y 2.600 tokens/s de lectura de prompt de 16K en M5 Max; cifras no disponibles para otros chips Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Dory-1.0-4B-MLX-nvfp4 (esta build) | ~4B | no disponible | MLX nvfp4, Apple Silicon | openmdw-1.1 | 2,6 GB, 99 tokens/s a 2 loops, 89% top-1 vs bf16 |
| Nemotron-Dory-1.0-4B-MLX-8bit (mismo autor) | ~4B | no disponible | MLX 8-bit, Apple Silicon | openmdw-1.1 | 4,2 GB, 69 tokens/s, 97% top-1 vs bf16 |
| Nemotron-Dory-1.0-4B-MLX-bf16 (mismo autor) | ~4B | no disponible | MLX bf16, Apple Silicon | openmdw-1.1 | 8,0 GB, 39 tokens/s, referencia de fidelidad |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4 (original) | ~4B | no disponible | NVFP4, ecosistema NVIDIA | no disponible en la informacion proporcionada | Checkpoint de origen de esta conversión |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes del mismo tamaño; no disponible.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en; no hay soporte multilingüe documentado.
- Solo Apple Silicon: el formato MLX nvfp4 no es portable a CUDA ni a CPU convencional; no se puede servir con vLLM, TGI o llama.cpp.
- Fidelidad reducida frente a bf16: el acuerdo top-1 con bf16 es del 89% a 2 loops, inferior al 97% de la build 8-bit; para tareas sensibles a la fidelidad exacta conviene la build 8-bit.
- Las respuestas incluyen la cadena de razonamiento, lo que incrementa la longitud de salida y el coste por consulta.
- Riesgo de alucinación inherente a un modelo de 4B con razonamiento generativo; no se documentan evaluaciones de veracidad en la información disponible.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información proporcionada.
- Licencia openmdw-1.1: es necesario revisar el texto de la licencia antes de uso comercial; la model card la etiqueta como "other" y no se detallan aquí sus términos.
- Build de terceros no afiliada a NVIDIA: el soporte y las garantías dependen de NetProjects, no del fabricante original del modelo.
- Longitud de contexto no confirmada: las pruebas cubren 16K tokens, pero la ventana máxima oficial no se indica en la información disponible.
- Repositorio con 578 descargas y 0 likes en el momento de la consulta: comunidad pequeña y poca validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Modelo base (NVIDIA, NVFP4): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
- Model card original bf16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Repositorio dory-mlx: https://github.com/internet-projects/dory-mlx
- MLX: https://github.com/ml-explore/mlx
- Organización NetProjects en Hugging Face: https://huggingface.co/netprojects
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Sitio del autor: https://netprojects.com
