# redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF

## Resumen

Qwen4-35B-A3B-last8-MTP-GGUF es una cuantizacion GGUF de la comunidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario redstone-ui. Se trata de una mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, derivada de pesos GGUF generados con Unsloth y optimizada para su uso en llama.cpp. El repositorio combina 881 tensores retenidos procedentes de tres cuantizaciones distintas (UD-IQ3_XXS, UD-IQ4_XS y UD-Q5_K_M), con una politica de cuantizacion diferenciada por capas: los tensores de gate, up y down de los ocho ultimos bloques transformer en Q5_K_M, el bloque 40 restaurado desde IQ4_XS y la cabeza de salida en Q6_K con escalas de bloque multiplicadas por beta = 0,912.

El valor anadido de esta ficha no es el modelo base en si, sino la cuantizacion y la evaluacion empirica que la acompanan. El autor documenta una comparativa sistematica de perplexidad y de tasa de acierto en un conjunto de 80 tareas con distinto numero de expertos activos (8, 10, 12, 13 y 14), asi como el rendimiento del decodificador MTP (multi-token prediction) en CPU. La configuracion operativa recomendada es de 12 expertos activos, un compromiso entre velocidad y calidad que el propio autor advierte que no equivale a los 14 expertos.

Es relevante ahora porque demuestra un flujo de trabajo reproducible para cuantizar modelos MoE grandes en GGUF manteniendo tensores MTP, y porque cuantifica el impacto real de reducir el numero de expertos activos en inferencia, un parametro que en MoE se puede ajustar en tiempo de ejecucion y que afecta directamente al coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, con tensores MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (segun el identificador del modelo base) |
| Parametros activos | 3.000 millones (segun el identificador del modelo base; configurable entre 8 y 14 expertos activos) |
| Longitud de contexto | 65.536 tokens en la configuracion de servidor recomendada; 4.096 tokens en el benchmark de chat del autor |
| Tipos de cuantizacion | Mezcla de UD-IQ3_XXS, UD-IQ4_XS, UD-Q5_K_M y Q6_K (cabeza de salida); tabla de busqueda IQ4_NL |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: 21.818.351.712 bytes + tabla IQ4_NL de 11.520.258.240 bytes) |

Datos adicionales: el repositorio ocupa 33,3 GB, tiene 674 descargas y 1 like, y fue creado el 13 de diciembre de 2026. El manifiesto de compilacion registra URL de origen fijada, rango de bytes, numero de tensores y hashes; las sumas SHA-256 estan en `SHA256SUMS`.

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de tipo transformer con 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador del repositorio. Esta cuantizacion conserva los tensores MTP del modelo original, lo que permite aplicar decodificacion especulativa con prediccion multi-token. La cuantizacion se ha realizado por capas y por tipo de tensor: los expertos de las ocho ultimas capas usan un formato de mayor precision (Q5_K_M) que el resto, el bloque 40 se restaura desde IQ4_XS y la cabeza de salida emplea Q6_K con un factor de escala beta = 0,912. Se trata, por tanto, de una cuantizacion mixta de 881 tensores, no de un esquema uniforme.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el ajuste en tiempo de ejecucion del numero de expertos activos mediante `--override-kv qwen4exp.expert_used_count`, que el autor evalua de forma empirica. El benchmark de perplexidad usa ventanas de 512 tokens con 257 tokens de contexto y 255 objetivos, sobre 32 ventanas de CMRC en chino (8.160 objetivos) y 16 de WikiText en ingles (4.080 objetivos), sin correccion de continuacion v3 ni prefijos de idioma.

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun los metadatos del modelo.
- Razonamiento y resolucion de tareas de extraccion, transformacion, aritmetica, flujos de trabajo y SQLite, segun el conjunto de evaluacion de 80 tareas del autor.
- Decodificacion especulativa con MTP (multi-token prediction) para acelerar la generacion en CPU.
- Ajuste en tiempo de ejecucion del numero de expertos activos (8, 10, 12, 13 o 14), lo que permite intercambiar calidad por velocidad.
- Compatibilidad con llama.cpp y con el formato de endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en CPU: el autor valida el modelo en un Ryzen 7 H 260 con 32 GB de RAM en Windows, con `--gpu-layers 0` y `--no-op-offload`. Es adecuado para entornos sin GPU donde se prioriza la privacidad de los datos y se acepta una tasa de 10-22 tokens/s.
- Servidor de chat con contexto largo: la configuracion recomendada de `llama-server` usa `--ctx-size 65536`, lo que permite conversaciones multi-turno con documentos extensos en chino o ingles.
- Generacion de codigo y consultas SQLite: el conjunto de evaluacion del autor incluye tareas de SQLite y transformacion, lo que indica que el modelo puede utilizarse en asistentes de consulta a bases de datos locales.
- Procesamiento de tareas estructuradas: las 80 tareas evaluadas cubren extraccion y transformacion de datos, escenarios habituales en pipelines de limpieza y normalizacion de informacion.
- Experimentacion con cuantizacion MoE: el repositorio sirve como referencia reproducible para estudiar el impacto del numero de expertos activos en perplexidad y velocidad, con manifiesto, hashes y scripts de evaluacion incluidos.
- Despliegue en entornos con memoria limitada: la cuantizacion mixta reduce el peso a 33,3 GB totales (dos archivos), lo que permite cargar el modelo en equipos con 32 GB de RAM mediante `mmap` y `--lazy-mode on`.
- Evaluacion de decodificacion especulativa: los tensores MTP retenidos permiten medir el rendimiento de tecnicas de drafting y verificacion en CPU, con el runner instrumentado que el autor publica en el directorio `evaluation`.

## Benchmarks y rendimiento

Perplexidad (PPL) con GGUF sin correccion de continuacion v3 ni prefijos de idioma, sobre 32 ventanas de CMRC en chino (8.160 objetivos) y 16 de WikiText en ingles (4.080 objetivos). Menor es mejor. El autor advierte que es un holdout local pequeno, no un benchmark general de calidad.

| Expertos activos | PPL chino | PPL ingles | Idiomas con igual peso | Todos los tokens objetivo |
|---:|---:|---:|---:|---:|
| 8 | 14,985 | 5,627 | 9,183 | 10,811 |
| 10 | 14,237 | 5,537 | 8,878 | 10,392 |
| 12 | 13,928 | 5,491 | 8,746 | 10,213 |
| 13 | 13,896 | 5,497 | 8,740 | 10,201 |
| 14 | 13,853 | 5,509 | 8,736 | 10,187 |

Evaluacion unificada de 80 tareas de chat, con runner MTP de vocabulario completo, contexto de 4.096 tokens, hasta 256 tokens generados, politica de drafting congelada a profundidad 5 y 8 hilos de CPU. Dos procesos frescos por configuracion, con orden de expertos invertido en la segunda ronda.

| Expertos activos | Aciertos brutos sobre 80 (A / B) | Decode tok/s agrupado | Incluyendo prefill tok/s |
|---:|---:|---:|---:|
| 8 | 34 / 34 | 22,536 | 12,725 |
| 10 | 33 / 33 | 21,399 | 11,725 |
| 12 | 30 / 30 | 20,616 | 10,402 |
| 14 | 34 / 34 | 19,392 | 9,977 |

Notas del autor: la suite v3 corrige cuatro respuestas de referencia erroneas de un borrador anterior (items 60, 61, 68 y 73) y sustituye los recuentos previos. Los pares de plantillas se mantienen juntos al remuestrear. La no significacion estadistica no prueba equivalencia. Resultados historicos con 14 expertos y una proyeccion de shortlist distinta dieron 20/40 aciertos brutos y unos 20,23 decode tok/s agrupados; no son comparables con la ejecucion unificada.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el autor solo documenta ejecucion en CPU. El tamano total de pesos es de 33,3 GB en dos archivos, por lo que se necesita al menos esa cantidad de RAM mas margen para el contexto (65.536 tokens en la configuracion recomendada).
- GPU recomendadas: no disponible. El autor no publica resultados con GPU.
- Cabe en GPU de consumo: no disponible. Con 33,3 GB de pesos, no cabe en GPUs de 24 GB sin cuantizacion adicional.
- Configuracion validada: Ryzen 7 H 260 con 32 GB de RAM en Windows, `--gpu-layers 0 --no-op-offload --threads 8 --threads-batch 12 --load-mode mmap --lazy-mode on`.
- Opciones de despliegue: llama.cpp (`llama-server`) con la build fijada al commit `78ab1ed222410777bc1431254de47f2fae04428f`; el runner MTP instrumentado en Python que acompana al directorio `evaluation`.
- Latencia y throughput: 22,5 decode tok/s con 8 expertos activos y 19,4 con 14, medidos en el equipo de referencia; incluyendo prefill, 12,7 y 9,98 tok/s respectivamente. El benchmark de chat usa 4.096 tokens de contexto, no los 65.536 de la configuracion de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-last8-MTP-GGUF (este) | 35B totales / 3B activos | 65.536 (servidor) / 4.096 (benchmark) | PPL chino 13,928 con 12 expertos; 30/80 aciertos; 20,6 decode tok/s en CPU | Apache 2.0 | GGUF en Hugging Face, 674 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | pesos originales en Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda, por tanto, limitada al modelo base y a la ausencia de mediciones publicadas para el resto.

## Limitaciones y advertencias

- El numero de expertos activos cambia el modelo objetivo: el autor advierte explicitamente que 12 y 14 expertos no son equivalentes en calidad, aunque la PPL sea cercana.
- El encabezado GGUF especifica por defecto 8 expertos activos; es obligatorio pasar `--override-kv qwen4exp.expert_used_count=int:12` para usar la configuracion recomendada.
- Los benchmarks de perplexidad y de chat son conjuntos locales pequenos (32 y 16 ventanas; 80 tareas de 40 pares de plantillas) y no constituyen una evaluacion general de calidad.
- La configuracion de servidor recomendada no habilita el controlador MTP instrumentado en Python, por lo que no se debe asumir que reproduce el throughput medido.
- El benchmark de chat usa 4.096 tokens de contexto, mientras que el servidor recomendado usa 65.536; el rendimiento a contexto largo no esta medido.
- Solo se documentan chino e ingles; no hay informacion sobre otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la derivada se distribuyen bajo esa misma licencia con las obligaciones de atribucion correspondientes.
- La cuantizacion mixta con cabeza de salida escalada por beta = 0,912 es una decision del autor no validada por un tercero; conviene verificar la coherencia de salidas en produccion.
- La build de llama.cpp validada esta fijada a un commit concreto; otras versiones pueden no soportar `qwen4exp.expert_used_count` ni los tensores MTP.
- El repositorio tiene solo 1 like y 674 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Directorio de evaluacion: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF/tree/main/evaluation
- Informe de evaluacion unificada: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF/blob/main/evaluation/UNIFIED-V3.md
- Instrucciones de reproduccion: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF/blob/main/evaluation/README.md
- Datos de perplexidad: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-last8-MTP-GGUF/blob/main/evaluation/bare-ppl.json
