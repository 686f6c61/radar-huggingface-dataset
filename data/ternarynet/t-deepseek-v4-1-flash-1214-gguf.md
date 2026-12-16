# TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

T-DeepSeek-V4.1-Flash-1214 es una cuantizacion ternaria del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por TernaryNet en formato GGUF para su fork de llama.cpp. El modelo comprime los pesos del original a 1,90 bits por peso: 131,3 GB de pesos nucleares, de los cuales el 89,5 % son ternarios, mas una tabla de consulta de 110,6 GB que puede residir en una SSD y leerse bajo demanda. Segun la model card, el modelo base tiene 748.644.156.528 parametros totales, lo que lo situa en la categoria de modelos MoE de gran escala.

La relevancia de esta ficha radica en que demuestra una compresion agresiva con perdida practicamente nula de precision: en seis benchmarks de razonamiento, codigo y conocimiento obtiene una media de 93,43 frente a 93,18 del original, y en dos GPU RTX PRO 6000 decodifica 85 tokens/s por peticion frente a 66 tokens/s del original en cuatro GPU con vLLM. El modelo esta pensado para despliegue local en hardware de gama alta o en configuraciones con expertos en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, cuantizada en formato ternario y de nueve niveles |
| Parametros totales | 748.644.156.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 131.072 tokens de salida por respuesta) |
| Tipos de cuantizacion | Ternaria (89,5 % de los pesos nucleares) y de nueve niveles, en formatos empaquetados exactos; 1,90 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cinco archivos, 241,9 GB en total) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del DeepSeek-V4.1-Flash-1214 original, no un entrenamiento desde cero. La arquitectura subyacente es un MoE transformer de DeepSeek; TernaryNet comprime los expertos enrutados a pesos ternarios y de nueve niveles en formatos empaquetados exactos, ejecutados mediante kernels especificos de su fork de llama.cpp. Los pesos nucleares ocupan 131,3 GB (1,90 bits por peso) y la tabla de consulta (lookup table) ocupa 110,6 GB, que puede mantenerse en una SSD y leerse por filas bajo demanda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card indica que las respuestas de esta version son mas largas que las del original (1,24 veces mas tokens en los seis benchmarks), lo que favorece su rendimiento en HMMT. El modelo requiere el fork de llama.cpp de TernaryNet (release `t-ds4.1-v1-f2be5ff`); el llama.cpp estandar no puede cargarlo.

## Capacidades

- Generacion de texto y razonamiento de nivel alto: puntua 99,17 en AIME 2025 y 95,64 en HMMT February 2026.
- Codigo: 91,29 en LiveCodeBench v6.
- Conocimiento y preguntas de opcion multiple: 91,04 en GPQA Diamond y 88,28 en un subconjunto fijo de 1.203 preguntas de MMLU-Pro.
- Seguimiento de instrucciones: 95,19 en IFEval (prompt-level strict).
- Modo de razonamiento (thinking) activado por defecto, con esfuerzo de razonamiento 75 segun la plantilla de chat.
- Generacion de hasta 131.072 tokens de salida por respuesta.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico de alta dificultad: el modelo obtiene 99,17 en AIME 2025 y 95,64 en HMMT, por lo que es adecuado para resolver problemas de competicion con cadenas de razonamiento largas (hasta 131.072 tokens de salida) en entornos de investigacion o educacion avanzada.
- Generacion y revision de codigo: con 91,29 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para generar tests, revisar pull requests o completar funciones en repositorios grandes, siempre que se despliegue con el fork de llama.cpp y suficiente VRAM.
- Evaluacion de modelos y benchmarking: al estar al nivel del original (93,43 frente a 93,18 de media), sirve como referencia para comparar tecnicas de cuantizacion extrema en entornos con recursos limitados.
- Despliegue local en estaciones de trabajo con dos GPU de 96 GB: la configuracion de dos RTX PRO 6000 con la tabla de consulta en SSD decodifica 85 tokens/s por peticion, adecuada para asistentes interactivos de un solo usuario.
- Servicio de baja concurrencia: con 16 peticiones simultaneas mantiene 379 tokens/s totales (24 tokens/s por peticion) en dos GPU, suficiente para equipos pequenos que no necesitan el throughput de vLLM.
- Escenarios con RAM del sistema como respaldo: con los expertos enrutados en RAM y una sola GPU, el modelo decodifica entre 4,0 y 14,1 tokens/s segun el numero de nucleos de CPU (8 a 32), util para prototipado o entornos sin multiples GPU.
- Investigacion sobre cuantizacion ternaria: el modelo y su fork de llama.cpp permiten estudiar el impacto de pesos ternarios y de nueve niveles en modelos MoE de gran escala.

## Benchmarks y rendimiento

Resultados de la model card (thinking activado, temperatura 1,0, top-p 1,0, esfuerzo de razonamiento 75):

| Benchmark | Muestras | T-DeepSeek | Original | Diferencia |
|---|---|---|---|---|
| AIME 2025 | 16 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT February 2026 | 16 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 4 | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 4 | 91,29 | 89,86 | +1,43 (0,97) |
| IFEval (prompt-level strict) | 1 | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | | 93,43 | 93,18 | +0,26 (0,40) |

Con limite de salida de 64k tokens (respuestas de mas de 65.536 tokens cuentan como incorrectas):

| Benchmark | T-DeepSeek | Original | Diferencia |
|---|---|---|---|
| AIME 2025 | 99,17 | 99,79 | -0,62 (0,46) |
| HMMT February 2026 | 95,64 | 93,37 | +2,27 (1,67) |
| GPQA Diamond | 91,04 | 91,79 | -0,76 (0,80) |
| LiveCodeBench v6 | 90,00 | 88,86 | +1,14 (0,95) |
| IFEval (prompt-level strict) | 95,19 | 95,38 | -0,18 (0,89) |
| MMLU-Pro (1.203 preguntas) | 88,28 | 88,86 | -0,58 (0,59) |
| Media de los 6 | 93,22 | 93,01 | +0,21 (0,40) |

Rendimiento de decodificacion (prompt de 512 tokens, 256 generados):

| Peticiones simultaneas | 1 | 4 | 16 | 32 |
|---|---|---|---|---|
| T-DeepSeek, llama-server, 2 x RTX PRO 6000 | 85 | 56 (224) | 24 (379) | 16 (514) |
| Original, vLLM 0.35, 4 x RTX PRO 6000 | 66 | 61 (243) | 44 (710) | 37 (1.172) |

Procesamiento de prompt de esta version con `llama-batched-bench`: 1.500 tokens/s para un prompt y 2.270 tokens/s para 16 simultaneos.

## Requisitos de hardware

- VRAM para inferencia: 131,3 GB de pesos nucleares mas contexto, aproximadamente 2 x 96 GB en configuracion de dos GPU; con expertos enrutados en RAM del sistema, unos 6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) en configuracion de dos tarjetas; el original se ejecuta en cuatro RTX PRO 6000 con vLLM.
- RAM del sistema: 40 GB suficientes con la tabla de consulta en SSD; 160 GB suficientes con los expertos enrutados en RAM.
- Almacenamiento: 242 GB para los cinco archivos, idealmente en una unidad NVMe local.
- Cabe en GPU de consumo: no disponible; los requisitos de VRAM (2 x 96 GB o expertos en RAM) superan las GPU de consumo convencionales.
- Opciones de despliegue: llama-server del fork de TernaryNet (`t-ds4.1-v1-f2be5ff`); el llama.cpp estandar no puede cargarlo. El original usa vLLM 0.35.
- Latencia y throughput: 85 tokens/s por peticion con dos GPU y tabla en SSD; 83 tokens/s con un solo usuario y 336 tokens/s con 16 peticiones una vez caliente. Con expertos en RAM y una GPU, 4,0 tokens/s en 8 nucleos, 8,5 en 16 y 14,1 en 32 nucleos de CPU (AMD Zen 5). El primer prompt tras arranque en frio procesa a unos 700 tokens/s en lugar de 1.500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media de 6 benchmarks) | Licencia | Formato |
|---|---|---|---|---|---|
| T-DeepSeek-V4.1-Flash-1214 (esta ficha) | 748.644.156.528 | no disponible | 93,43 | MIT | GGUF ternario (1,90 bits/peso) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible en la informacion | no disponible | 93,18 | no disponible en la informacion | Pesos originales (unos 307 GB) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara esta cuantizacion con el modelo original de DeepSeek; no se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion ternaria introduce una dependencia critica del fork de llama.cpp de TernaryNet; el llama.cpp estandar no carga estos pesos.
- El rendimiento con alta concurrencia es inferior al del original: 514 tokens/s frente a 1.172 tokens/s con 32 peticiones simultaneas, por lo que no es adecuado para servicios de alto throughput con vLLM.
- Las respuestas son mas largas que las del original (1,24 veces mas tokens), lo que puede penalizar en escenarios con limites de salida ajustados; con limite de 32k la media cae a -0,38 (error estandar 0,45).
- La tabla de consulta de 110,6 GB requiere almacenamiento local rapido (NVMe); el arranque en frio degrada el procesamiento de prompt a unos 700 tokens/s.
- Con expertos enrutados en RAM, la velocidad depende del numero de nucleos de CPU (4,0 a 14,1 tokens/s entre 8 y 32 nucleos); dos de los cuatro formatos de peso usan kernels C planos en CPU, por lo que el rendimiento en CPU tiene margen de mejora.
- La licencia MIT se aplica a esta cuantizacion; no se ha proporcionado informacion sobre la licencia del modelo base ni sobre restricciones de uso comercial del original.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling o agentes.
- Los benchmarks se realizaron con thinking activado y parametros concretos de muestreo; los resultados pueden variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (release `t-ds4.1-v1-f2be5ff`)
