# ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onwx

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-onwx es una conversión del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (30.000 millones de parámetros totales, 3.000 millones activos por token) para que se ejecute sobre la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El modelo original emplea la arquitectura Nemotron-H, un híbrido de capas Mamba-2, capas de mezcla de expertos (MoE) y capas de atención, orientado a tareas de codificación y flujos agénticos.

La conversión, publicada por el usuario ryugyosoft, redistribuye los pesos en formato int4 para los expertos y en formatos int8/Q8_0 para las matrices densas, con el objetivo de repartir el cómputo entre la NPU y la CPU del sistema. En un Ryzen AI Max+ 395 se reportan velocidades de generación de aproximadamente 31 tok/s en Windows y 34 tok/s en Ubuntu, con un consumo de memoria de unos 18 GB más 12 MB por cada 1.000 tokens de contexto.

La relevancia de esta ficha radica en que muestra una vía de despliegue de un modelo MoE de 30B en hardware de consumo con NPU integrada, sin GPU dedicada, manteniendo un contexto máximo declarado de 1.048.576 tokens y soporte de modo de razonamiento y llamada a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atención |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B por token (6 expertos de 128 más 1 compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Expertos en int4 con escala y mínimo por bloque de 128; matrices densas en int8 (empaquetado a 4 bits) y Q8_0; embeddings en BF16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | Binarios propios de onwx (`experts/E*.bin`, `npud.bin`, `dense.bin`, `embed.bin`, `small.npz`) más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Nemotron-H, que combina capas de espacio de estados Mamba-2 con capas de mezcla de expertos y un pequeño número de capas de atención completa. En concreto, el modelo tiene 23 capas Mamba-2, 23 capas MoE con 128 expertos cada una (se activan 6 expertos enrutados más 1 compartido por token) y 6 capas de atención. Esta proporción reducida de capas de atención explica que la caché de clave-valor en fp32 ocupe solo unos 12 MB por cada 1.000 tokens de contexto, mientras que el estado de Mamba no crece con la longitud del contexto.

La conversión para onwx aplica una rotación de Hadamard por bloques de 128 dimensiones antes de cuantizar los expertos a int4, con ajuste posterior mediante GPTQ. Durante la generación, cada capa MoE reparte el cómputo de los 6 expertos seleccionados entre la NPU (2 expertos) y la CPU (los 4 restantes más el experto compartido), leyendo ambos dispositivos el mismo búfer de pesos en memoria. En la fase de preprocesado del prompt, que se realiza en bloques de 1.024 tokens, la NPU calcula las matrices de expertos en precisión entera y las primeras filas de la matriz de entrada de Mamba, mientras la CPU procesa el resto de matrices, atención y enrutador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento en modo de pensamiento (etiquetas think) activado por defecto cuando se usa la API sin especificar lo contrario.
- Llamada a herramientas (tool calling / function calling) cuando se proporcionan herramientas en la API.
- Razonamiento multi-paso y flujos agénticos, orientado especialmente a tareas de codificación.
- Contexto largo de hasta 1.048.576 tokens, con coste de caché reducido gracias a las capas Mamba.
- No soporta entrada de imágenes (sin capacidad de visión).
- No se menciona soporte de audio ni otras modalidades.

## Casos de uso

- Asistente de codificación local en portátiles con Ryzen AI: el modelo puede generar y revisar código en japonés o inglés directamente en la NPU y CPU del equipo, sin GPU dedicada, con una velocidad de unos 31-34 tok/s en un Ryzen AI Max+ 395.
- Atención al cliente multilingüe japonés-inglés: su ventana de contexto de hasta 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentación adjunta, con un coste de caché de solo 12 MB por cada 1.000 tokens.
- Agentes de automatización con herramientas: mediante la API compatible con OpenAI en `http://127.0.0.1:8100/v1`, se pueden encadenar llamadas a funciones para tareas de recuperación de información, ejecución de comandos o consultas a servicios externos.
- Análisis de documentos largos en local: la combinación de contexto de 1M tokens y estado de Mamba constante permite procesar manuales, contratos o bases de código extensas sin degradación de memoria por longitud.
- Despliegue en entornos sin GPU: al ejecutarse sobre NPU XDNA2 con requisito de CPU AVX2 (AVX-512 opcional), es adecuado para estaciones de trabajo o portátiles AMD Ryzen AI 300/400 con 18 GB de memoria disponible.
- Modo de bajo consumo de memoria con lectura de expertos desde SSD: según la model card, cargando los expertos desde disco se reduce el uso a unos 8 GB totales (6 GB de expertos más el resto), a cambio de bajar a unos 11 tok/s de generación.
- Prototipado de pipelines de razonamiento con modo think: útil para tareas que requieren cadena de pensamiento antes de invocar herramientas, como planificación de tareas o depuración de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de calidad de cuantización y de rendimiento en hardware:

| Metrica | Ryzen AI Max+ 395 (Windows) | Ryzen AI Max+ 395 (Ubuntu) |
|---|---|---|
| Generacion de texto | ~31 tok/s | ~34 tok/s |
| Lectura de prompt (1.000 tokens) | ~1,3 s (~770 tok/s) | ~1,2 s (~850 tok/s) |
| Lectura de prompt (4.000 tokens) | ~5,8 s (~700 tok/s) | ~5,5 s (~740 tok/s) |
| KL frente a llama.cpp Q8_0 (ingles) | 0,029 | 0,028 |
| KL frente a llama.cpp Q8_0 (japones) | 0,030 | 0,031 |
| Memoria usada | ~18 GB + ~12 MB por 1.000 tokens de contexto | igual |
| Memoria con expertos en SSD | ~8 GB (~11 tok/s de generacion) | no disponible |

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 y 400 series (mediciones realizadas en Ryzen AI Max+ 395).
- CPU con soporte AVX2 obligatorio; se aprovecha AVX-512 (incluido VNNI) si está disponible.
- Memoria: aproximadamente 18 GB en RAM para el modelo completo en memoria, más unos 12 MB por cada 1.000 tokens de contexto en la caché de atención. Con lectura de expertos desde SSD se reduce a unos 8 GB totales.
- Almacenamiento: 18,6 GB para el repositorio de pesos.
- No requiere GPU dedicada; el despliegue es específico para la aplicación onwx 2.3.0 o superior, que expone una API compatible con OpenAI en `http://127.0.0.1:8100/v1`.
- No se dispone de información sobre despliegue en vLLM, llama.cpp, Ollama o TGI para este formato concreto; la model card menciona comparaciones con llama.cpp Q8_0 pero no indica que este repositorio sea compatible con esas herramientas.
- Latencia y throughput estimados: los indicados en la tabla de benchmarks (~31-34 tok/s de generación y ~700-850 tok/s de lectura de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-onwx (este) | 30B totales / 3B activos | 1.048.576 tokens | OpenMDW 1.1 | Hugging Face, formato onwx para NPU AMD |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible en la informacion | OpenMDW 1.1 | Hugging Face, formato original |
| Otros MoE de tamano similar (p. ej. familias de 30B con ~3B activos) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés e inglés de forma declarada; el rendimiento en castellano no está documentado.
- No tiene capacidad de visión: no puede procesar imágenes.
- La cuantización int4 de los expertos introduce una divergencia medible frente a Q8_0 (KL de 0,028-0,031), lo que puede afectar a tareas sensibles a la precisión numérica.
- El modo de pensamiento está activado por defecto en la API; sin él, el modelo puede responder sin invocar herramientas, lo que requiere ajustar la configuración en flujos agénticos.
- El despliegue está atado a la aplicación onwx 2.3.0 o superior y a hardware AMD con NPU XDNA2; no es un formato portable a otras herramientas de inferencia.
- La licencia OpenMDW 1.1 es una licencia "other" con términos propios; es necesario revisar sus condiciones antes de uso comercial.
- El modelo se distribuye como conversión de terceros (ryugyosoft) del modelo de NVIDIA; los cambios respecto al original se documentan en el archivo `NOTICE`.
- El uso de CPU AVX2 es obligatorio; equipos sin AVX2 no pueden ejecutarlo.
- No se han publicado evaluaciones de sesgos ni de robustez frente a alucinaciones en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onwx
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- README en inglés: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onwx/blob/main/README_en.md
