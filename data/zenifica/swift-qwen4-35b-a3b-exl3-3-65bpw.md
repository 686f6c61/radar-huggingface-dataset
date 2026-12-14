# Zenifica/Swift-Qwen4-35B-A3B-exl3-3.65bpw

## Resumen

Swift-Qwen4-35B-A3B-exl3-3.65bpw es una cuantizacion EXL3 de 3,65 bits por peso del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por Zenifica para su uso con ExLlamaV3 y TabbyAPI. El modelo base es un transformer MoE (mezcla de expertos) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora torre de vision y cabecera MTP para decodificacion especulativa. La cuantizacion preserva tanto la torre de vision como la cabecera MTP, algo poco habitual en builds de baja precision.

La relevancia de esta ficha reside en que el autor documenta mediciones reproducibles en una unica GPU RTX 3090 de 24 GB, con contexto de hasta 832.000 tokens (cache de 2 bits, sin MTP) y 256.000 tokens en configuracion de produccion con vision y MTP activos. La model card incluye comparativas directas contra turboderp/Qwen4-35B-A3B-exl3 con la misma receta de cuantizacion, lo que permite evaluar el coste real de la cuantizacion en calidad y velocidad.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en hardware de consumo, manteniendo tool calling, vision y contexto largo. La licencia Apache 2.0 facilita su uso comercial, si bien el autor advierte de un problema conocido de mezcla de idiomas heredado de los pesos originales que requiere mitigacion en el motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y cabecera MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 posiciones en configuracion; maximo medido en 24 GB: 832k tokens (cache 2 bits, sin MTP); 256k en configuracion de produccion con vision y MTP |
| Tipos de cuantizacion | EXL3 3,65 bpw (head 5 bits, MTP 3 bits, vision 6 bits, codebook mul1) |
| Idiomas soportados | No disponible (la model card menciona pruebas en espanol e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Incorpora una torre de vision para entrada image-text-to-text y una cabecera MTP (multi-token prediction) que habilita decodificacion especulativa. La cuantizacion EXL3 se realizo con ExLlamaV3 1.7.1, con calibracion de 384 filas por 2048 columnas (el build base usaba 4096 columnas, que falla con los datos de calibracion incluidos en 1.7.1). La tabla de n-gramas se copio del build de turboderp al ser byte-identica, dado que comparten tokenizer y embeddings.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada. La model card del cuantizador no detalla el proceso de entrenamiento original, solo la receta de cuantizacion y las mediciones de rendimiento.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision preservada en la cuantizacion.
- Tool calling y function calling: la model card reporta 24/24 en su suite de herramientas.
- Razonamiento multi-paso y uso como agente, con soporte de MTP para decodificacion especulativa.
- Capacidades matematicas: la suite de matematicas (52 items) se completa con calidad equivalente al build base.
- Generacion de codigo: la suite de codigo (12 items) mejora el tiempo de ejecucion un 44 % respecto al base.
- Capacidades multilingues, con pruebas documentadas en espanol (16 y 48 items) e ingles.
- Contexto largo: needle in a haystack 10/10 a 200k y 256k tokens en configuracion de produccion.
- Modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de atencion al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con historiales de hasta 256k tokens en una RTX 3090, lo que permite incluir documentacion de producto y trazas previas sin truncar.
- Generacion de codigo en produccion: soporta tool calling (24/24 en la suite) y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, con tiempos de tarea un 44 % menores que el build base.
- Analisis de documentos con vision: al conservar la torre de vision, puede procesar capturas, diagramas o documentos escaneados junto a texto, util para extraccion de datos en backoffice.
- Procesamiento de contexto masivo en una sola GPU: con 832k tokens de contexto maximo (cache 2 bits, sin MTP) cabe analisis de repositorios completos o expedientes largos en hardware de consumo.
- Agentes autonomos con decodificacion especulativa: la cabecera MTP permite acelerar la generacion en bucles de agente, con 217 t/s de generacion en RTX 3090.
- Redaccion y traduccion en espanol: la suite de escritura en espanol (48 items) se completa un 27 % mas rapido que el build base, adecuado para generacion de contenido y localizacion.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 24 GB con vision y MTP, es viable en entornos de desarrollo sin clústeres multi-GPU.
- Evaluacion comparativa de cuantizaciones: al compartir receta con turboderp/Qwen4-35B-A3B-exl3, sirve como referencia para medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3090 24 GB con TabbyAPI, cache Q4, contexto 256k, MTP draft 3 y dynamic_draft 0.4, comparando contra turboderp/Qwen4-35B-A3B-exl3 3,65 bpw:

| Metrica | Base Qwen4 EXL3 3.65 | Swift EXL3 3.65 |
|---|---|---|
| Generacion | 217 t/s | 217 t/s |
| Prompt processing 4k | 4.024 t/s | 4.274 t/s (+6,3 %) |
| Prompt processing 16k | 4.417 t/s | 4.671 t/s (+5,8 %) |
| Prompt processing 100k | 4.433 t/s | 4.619 t/s (+4,2 %) |
| VRAM pico a 256k | 22,2 GB | 22,2 GB |
| Suite propia (272 items) | 96 % (IC 92-97) | 96 % (IC 93-98) |
| Needle in a haystack 200k/256k | 10/10 | 10/10 |
| Vision (32 items) | 32/32 | 32/32 |
| Tool calling (24 items) | 24/24 | 24/24 |

Tiempos de ejecucion de la suite (una peticion a la vez, media de 2 pasadas):

| Tarea (items) | Base | Swift | Cambio |
|---|---|---|---|
| Codigo (12) | 1:19 | 0:44 | -44 % |
| Seguimiento de instrucciones (20) | 1:06 | 0:44 | -32 % |
| Escritura en espanol (16) | 4:06 | 2:40 | -35 % |
| Escritura en espanol, set extra (48) | 11:17 | 8:12 | -27 % |
| Rechazos / respuestas largas (14) | 5:49 | 3:02 | -48 % |
| Matematicas (52) | 7:37 | 7:35 | ~0 % |
| Herramientas (12) / JSON (8) / Vision (16) | 0:35 | 0:33 | -7 % |
| Suite completa (150) | 20:31 | 15:18 | -25 % |

Contexto maximo medido en una RTX 3090 (con sesion de escritorio usando 0,8 GB):

| KV cache | MTP | Contexto maximo | Needle al ~90 % | VRAM ociosa / pico | Gen t/s (corta / al ~90 %) |
|---|---|---|---|---|---|
| 4,4 | on (FP16) | 448k | 10/10 a 414k | 23,5 / 24,0 GB | 220 / 255 |
| 4,4 | on (4,4) | 464k | 10/10 a 431k | 23,2 / 23,9 GB | 205 / 190 |
| 4,4 | off | 576k | 10/10 a 520k | 23,6 / 24,0 GB | 140 / 122 |
| 3,3 | on (3,3) | 544k | 10/10 a 492k | 23,2 / 23,9 GB | 215 / 251 |
| 2,2 | on (2,2) | 688k | 10/10 a 639k | 23,4 / 24,1 GB | 192 / 59 |
| 2,2 | off | 832k | 10/10 a 769k | 23,5 / 24,0 GB | 138 / 115 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica que su suite no puede confirmar las mejoras reclamadas por la model card original (Terminal-Bench, LiveCodeBench, AIME).

## Requisitos de hardware

- VRAM estimada para inferencia: 22,2 GB pico a 256k de contexto con cache Q4 y MTP activo; 23,5-24,0 GB en las configuraciones de contexto maximo medidas.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia medida por el autor; cualquier GPU con al menos 24 GB de VRAM es apta. No se han medido A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 y modelos con 24 GB o mas. No cabe en GPUs de 16 GB o menos con contexto largo.
- Opciones de despliegue: ExLlamaV3 1.7.1 y TabbyAPI (los soportados oficialmente por el formato EXL3). No compatible directamente con llama.cpp, Ollama ni TGI al usar formato EXL3.
- Latencia y throughput: 217 t/s de generacion y 4.274-4.671 t/s de prompt processing en RTX 3090 con la configuracion indicada. A contexto cercano al limite, la generacion cae a 59-255 t/s segun cache y MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-exl3-3.65bpw (este) | 35B totales / 3B activos | 256k produccion; hasta 832k medido | 217 t/s gen; suite 96 % | Apache 2.0 | Hugging Face (EXL3) |
| turboderp/Qwen4-35B-A3B-exl3 3.65 bpw | 35B totales / 3B activos | 256k produccion | 217 t/s gen; suite 96 %; prompt processing 4-6 % inferior | Apache 2.0 (segun base) | Hugging Face (EXL3) |
| ukisai/Swift-Qwen4-35B-A3B (base sin cuantizar) | 35B totales / 3B activos | 1.048.576 posiciones | No medido en la informacion disponible | Apache 2.0 | Hugging Face (safetensors) |

## Limitaciones y advertencias

- Mezcla de idiomas: como el Qwen4 base, el modelo introduce ocasionalmente caracteres chinos o cirilicos en respuestas en otros idiomas. En las pruebas en espanol, 2 de 48 respuestas de Swift y 5 de 48 del base se vieron afectadas. El problema esta en los pesos, no en la cuantizacion, y este repositorio no lo corrige.
- Mitigacion de la mezcla de idiomas: se puede eliminar prohibiendo en el motor de inferencia los tokens con caracteres CJK, kana, hangul o cirilicos; con esa prohibicion se obtuvo 0 de 48 respuestas afectadas sin caida en la puntuacion de la suite. Ajustes de muestreo (min_p, top_k) y prompts de sistema no bastan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la suite propia (272 items) no mide factualidad de forma especifica.
- Contexto maximo no reproducible cerca del limite: a 496k (Q4 + MTP Q4) la carga funciono una vez y fallo la siguiente; a 576k (3,3) cargo pero la primera peticion larga fallo. Se recomienda dejar unos 32k de margen.
- Rendimiento a contexto extremo: la generacion al ~90 % del contexto maximo es ruidosa (una sola muestra de 59 t/s con cache 2 bits y MTP).
- Compatibilidad limitada: formato EXL3 solo usable con ExLlamaV3 y TabbyAPI; no hay versiones GGUF ni soporte en otros motores en la informacion disponible.
- Idiomas soportados no declarados oficialmente en la model card del cuantizador.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B y de la familia Qwen4 original.
- Sin benchmarks estandar publicados: no hay datos de MMLU, HumanEval ni GSM8K para este build en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-exl3-3.65bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build de referencia de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
