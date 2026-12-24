# nxtlvltech/Qwen4-35B-A3B-B-Line-int4

## Resumen
Qwen4-35B-A3B-B-Line-int4 es una cuantizacion a 4 bits (grupo de 128) del modelo multimodal Qwen4-35B-A3B de Qwen, realizada por el usuario nxtlvltech con AutoRound. Emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, y esta especializada para ejecutarse en tarjetas Intel Arc Pro B70 y B65 (Battlemage, gama B-Line) mediante el motor B-Line.

Su relevancia radica en que permite desplegar un modelo de 35B con capacidad de vision y contexto de hasta 1 millon de tokens en hardware consumer de Intel, con velocidades que alcanzan 443 tok/s por usuario en dos tarjetas y funcionamiento en modos de 16 GB y 12 GB. Los pesos no son compatibles con transformers, vLLM, SGLang ni llama.cpp; requieren B-Line.

Existe una copia en formato estandar (AutoRound/GPTQ) para vLLM bajo el nombre nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std. Los expertos enrutados se recalibraron con calibracion GPU en diciembre de 2026, reduciendo la divergencia KL un 11,5 % frente a la cuantizacion por redondeo simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), capa de engram, capa MTP |
| Parametros totales | 35.000 millones (según nombre del modelo) |
| Parametros activos | 3.000 millones (según nombre del modelo) |
| Longitud de contexto | 1M tokens (2 tarjetas); 192K (1 tarjeta); 131K en modo 16 GB; 65K en modo 12 GB |
| Tipos de cuantizacion | int4, grupo de 128 (AutoRound, 200 iteraciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors pre-empaquetado en formato propietario de B-Line (expertos como experts-L00..L39.safetensors) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. La cuantizacion de este repositorio afecta a los expertos enrutados, re-quantizados con AutoRound (200 iteraciones) con calibracion en GPU en lugar de redondeo al vecino mas cercano. Tambien se mencionan en la ficha capas denominadas engram y MTP.

Los datos de calibracion consisten en 296 muestras de 2.048 tokens procedentes de cuatro conjuntos publicos (incluido cosmopedia-v2 de smollm-corpus, Apache-2.0) mas un conjunto propio. Para evaluar la calidad se usaron 81.880 posiciones puntuadas en fragmentos de 2.047 tokens, incluyendo transcripciones reales de function calling y agentes (hermes-function-calling-v1, SWE-smith). No se indica el numero de tokens de entrenamiento del modelo base ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y respuestas conversacionales en chat.
- Generacion de codigo y resolucion de casos matematicos.
- Vision: tarea image-text-to-text con vision activada.
- Function calling y tool calling, con 18 de 18 ejecuciones correctas en seis tareas de agente segun la ficha.
- Razonamiento de varios pasos y agentes; las llamadas a herramientas escritas en el bloque de razonamiento se devuelven cuando la peticion incluye herramientas.
- Capacidad de thinking, con ajuste propio distinto del modelo upstream.
- Modo de contexto largo hasta 1M tokens con dos tarjetas.
- Escritura de prosa (capacidad citada en las pruebas comparativas).

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con contexto extenso (hasta 1M tokens en dos tarjetas) y soporte de `tool_choice`, adecuado para integraciones en bucles de agentes.
- Generacion de codigo en produccion: soporta tool calling y se evalua en tareas de SWE-smith; puede integrarse en agentes que invocan herramientas de desarrollo.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas y documentos escaneados.
- Agentes de automatizacion con multiples pasos: el modelo devuelvelas llamadas a herramientas generadas incluso dentro del bloque de razonamiento, util en orquestadores.
- Razonamiento matematico y resolucion de problemas: el dominio de matematicas presenta la segunda mejor calidad relativa (KL 0.108), adecuado para asistencia tecnica.
- Despliegue en hardware Intel de gama media: los modos de 12 GB y 16 GB permiten ejecutar el modelo en una sola tarjeta con velocidades de 101-270 tok/s (chat/codigo/mates).
- Procesamiento de contexto muy largo en bola de un escritorio: 192K en una tarjeta de 32 GB, util para resumen de repositorios o analisis de logs extensos.

## Benchmarks y rendimiento

Calidad respecto a BF16 (KL mas bajo es mejor; misma top token, mayor es mejor):

| Dominio | KL redondeo simple | KL esta build | Misma top token antes | Misma top token ahora |
|---|---:|---:|---:|---:|
| Codigo | 0.2030 | 0.1941 | 88.83 % | 89.89 % |
| Matematicas | 0.1336 | 0.1080 | 91.44 % | 92.26 % |
| Chat | 0.0886 | 0.0626 | 93.42 % | 94.91 % |
| Prosa | 0.0496 | 0.0386 | 90.43 % | 91.90 % |
| Tool use real | 0.2738 | 0.2594 | 87.91 % | 89.37 % |
| Todos | 0.1497 | 0.1325 (11,5 % menor) | 90.41 % | 91.67 % |

Velocidad en Intel Arc Pro B70 (compute-runtime 26.44, 16 slots, contexto 1M, vision activada, cache KV int8/int4, drafter DFlash2; medido el 4 de diciembre de 2026):

| Metrica | 2 tarjetas | 1 tarjeta |
|---|---:|---:|
| 1 usuario | 439-443 tok/s | 334 tok/s |
| 16 usuarios simultaneos (total) | 1.122 tok/s | 773 tok/s |
| Prompt mas largo probado | 1M tokens | 192K tokens |

Sin drafter: 186 tok/s (1 usuario, 2 tarjetas) y 141 tok/s (1 tarjeta).

Modos de tarjeta pequena (1 usuario, con drafter DFlash2, en B70 capada):

| Tarea | Tarjeta completa (32 GB) | Modo 16 GB | Modo 12 GB |
|---|---:|---:|---:|
| Chat | 245 tok/s | 152 tok/s | 101 tok/s |
| Codigo | 324 tok/s | 215 tok/s | 140 tok/s |
| Matematicas | 482 tok/s | 270 tok/s | 159 tok/s |

Comparacion con upstream (8 de diciembre de 2026, 4x Arc Pro B70): escritura pura empatada; respuestas normales entre un 3 y un 8 % por debajo de upstream a 4-16 usuarios (5,9 % por debajo a 4 usuarios, empate a 8, 3,6 % por debajo a 16). Velocidad de prefill: unos 9.850 tok/s a 6K y 10.300 a 32K.

## Requisitos de hardware
- VRAM estimada: no disponible la cifra exacta de VRAM; el repo ocupa 61,8 GB en disco. El modelo funciona con 32 GB (tarjeta completa), 16 GB y 12 GB con B-Line.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) y B65. Se probó en una maquina de 12 tarjetas con PCIe x8 Gen4.
- Cabe en GPU consumer: si, con B-Line en modos de 16 GB y 12 GB; requiere B-Line rc4 o posterior y unos 45 GiB de RAM de host libre.
- Opciones de despliegue: unicamente B-Line (Apache-2.0, github.com/nxtlvlyt/b-line); no carga en transformers, vLLM, SGLang ni llama.cpp. Para vLLM usar la copia estandar nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std.
- Latencia y throughput: segun las tablas anteriores (334-443 tok/s por usuario segun tarjetas; 1.122 tok/s totales con 16 usuarios en 2 tarjetas).
- Instalacion: `scripts/install.sh --small-cards` o manualmente `SMALL=16 CARD=0 scripts/b70/serve-smallcard.sh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 | 35B totales / 3B activos | 1M (2 tarjetas), 192K (1) | Apache-2.0 | Solo B-Line | Calibrado para Arc Pro B70/B65, vision |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std | 35B totales / 3B activos | no disponible en esta ficha | Apache-2.0 | vLLM | Mismos expertos int4 en formato AutoRound/GPTQ |
| Qwen/Qwen4-35B-A3B (upstream BF16) | 35B totales / 3B activos | 1M en pruebas propias | no disponible en esta ficha | motores estandar | Referencia de calidad; 3-8 % mas rapido en respuestas normales a 4-16 usuarios |

No se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Los pesos solo son cargables con B-Line; cualquier otro motor fallara.
- Es una cuantizacion int4: la tasa de misma top token frente a BF16 es del 91,67 % global y del 89,37 % en tool use, por lo que hay perdida de calidad medible.
- La comparacion de respuestas normales con upstream no es homogenea (cada lado usa su propio ajuste de thinking).
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la ficha; inherente a modelos cuantizados.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0 del modelo; B-Line tambien Apache-2.0. El conjunto de calibracion combina licencias publicas y un conjunto propio; el texto de la ficha esta truncado y no detalla todas.
- Los modos de tarjeta pequena se han medido capando memoria en una B70; tarjetas reales de 12/16 GB tendran menos ancho de banda y nucleos y seran mas lentas.
- El modo de tarjeta pequena ejecuta un chat a la vez.
- El drafter DFlash2 de RadixArk es requerido para obtener las velocidades y la calidad del 97,1 % en el banco de preguntas B-Line.
- Dispositivo experimental marcado como tal (docs/SMALLCARD.md).
- El uso de thinking puede diferir del modelo base, lo que afecta a la comparabilidad.

## Enlaces
- Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Copia estandar para vLLM: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4-std
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Licencia: LICENSE en el repositorio de Hugging Face
