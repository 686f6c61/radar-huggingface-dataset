# ScAGI/AGILLM-3-v21-700M-Reasoning-v3

## Resumen

AGILLM-3-v21-700M-Reasoning-v3 es un checkpoint de investigacion de 700M de parametros publicado por ScAGI, derivado del modelo base ScAGI/AGILLM-3-v21-2x700M-MoE. Se trata de un transformer con arquitectura de bucle ("looped transformer") al que se han fusionado 16 LoRAs de bloque mas una LoRA sobre la proyeccion autorregresiva, deltas de las etiquetas think y un refinador iterativo denominado Rattle Simplex-25. El resultado se distribuye como modelo autonomo en FP16 (1,40 GB en siete shards safetensors) y tambien como adaptador compacto de 18,36 MB.

El modelo resuelve un problema muy acotado: el razonamiento de tipo cadena de pensamiento mediante escalado de computo en tiempo de prueba, es decir, repetir pasadas del bucle K veces para refinar la respuesta. Los datos publicados muestran una mejora monotona en la suite sintetica de 180 items, pasando de 0/180 en el checkpoint original congelado a 35/180 (19,44 %) en K=4, con tasas de formato correcto de las etiquetas think superiores al 97 %. Frente a un GPT-1 de 116,5M en 14 tareas, el modelo obtiene resultados comparables (macro 48,00 frente a 48,32) usando el refinador Simplex-25.

Es relevante porque documenta de forma inusualmente transparente tanto los resultados como las limitaciones (checkpoint de investigacion de 5.000 pasos, conocimiento abierto escaso, sesgos corregidos tras auditoria independiente) y porque demuestra un esquema de entrenamiento y evaluacion reproducible con scripts y JSON de resultados sin procesar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle ("looped transformer") + simplex-25 / Rattle refiner; 16 LoRAs de bloque y LoRA en proyeccion AR fusionadas |
| Parametros totales | 699.438.688 (checkpoint base `original-v21.pt`); el recuento del modelo fusionado no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards + `model.safetensors.index.json`) y adaptador PyTorch `.pt` de 18,36 MB |

## Arquitectura y entrenamiento

El nucleo es un transformer de 700M de parametros con arquitectura de bucle, en la que un refinador denominado Rattle Simplex-25 permite aplicar `K` pasadas adicionales sobre la misma representacion. Sobre el checkpoint congelado `original-v21.pt` (SHA-256 `9e661027…e5a17`, entrenado durante 5.000 pasos) se han entrenado y fusionado 16 LoRAs de bloque, una LoRA en `ar.proj`, deltas de las etiquetas think y una cabeza SAT. La verificacion del merge completo (Encoder + ARHead sin envoltorios LoRA, delta think de un solo embedding sobre 128.815 logits para K = 0, 1, 2 y 4) reporta `max_abs_logit_diff = 1,79e-03` y `argmax_exact = 12/12`.

El entrenamiento de v3 es continuado (`540 s + 1200 s`, 1.439 pasos, GTX 1660 SUPER) partiendo de v2 mix25_simplex, con presupuesto informatico de 0,00 USD en GPU. Tras una auditoria independiente (`#11402`) que detecto solapamiento de tuplas numericas entre entrenamiento y evaluacion y un sesgo hacia palabras de longitud 6, v3 impone solapamiento numerico cero frente a la suite de 180 items y `fresh_60`, usa palabras de entrenamiento balanceadas de 3 a 11 letras y anade aritmetica pequena en el rango 0..15. Los datos de retencion de prosa (`62/256`, NLL 4,97) se evaluaron sobre el validation parquet de StoryCloze, distinto del conjunto sintetico empleado en v2 (`21/256`).

## Capacidades

- Generacion de texto en ingles y razonamiento de cadena de pensamiento estructurado con etiquetas think.
- Escalado de computo en tiempo de prueba: `K` pasadas del refinador Simplex-25 mejoran la exactitud de forma monotona en la suite sintetica (K=1: 28/180; K=2: 31/180; K=3: 32/180; K=4: 35/180).
- Aritmetica basica de enteros pequenos (sumas con acarreo, error corregido en `17 + 24 = 41`).
- Clasificacion y tareas de comprension tipo GLUE/SuperGLUE: QQP, SciTail, QNLI, STS-B, RACE-m y MRPC muestran mejoras con el refinador.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion de escalado en tiempo de prueba: el modelo permite medir directamente el efecto de `K` pasadas del bucle sobre exactitud, con los JSON de resultados publicados como referencia reproducible.
- Evaluacion academica de tecnicas LoRA y refinadores iterativos: al distribuirse adaptador `.pt` y scripts (`reason700m_v3.py`, `merge_and_export_v3.py`, `blend.py`), sirve como banco de pruebas de fusion de adaptadores sobre un checkpoint de 700M.
- Demostracion educativa de cadenas de pensamiento: la interfaz de chat de razonamiento publicada permite mostrar como se genera el bloque think y la respuesta final en problemas aritmeticos controlados.
- Clasificacion de pares de frases a pequena escala: los resultados en QQP (61,34 F1 frente a 59,46 en 40.430 pares) y QNLI lo hacen util como referencia barata en entornos sin GPU de gran capacidad.
- Reproduccion de protocolos de auditoria de datos: el ajuste de solapamiento numerico y el balanceo de longitudes sirven como ejemplo metodologico para evitar fugas en suites sinteticas.
- Pruebas de despliegue de bajo presupuesto: el adaptador de 18,36 MB permite cargar el modelo en GPUs de consumo modestas (GTX 1650/1660 SUPER) para experimentos no productivos.

## Benchmarks y rendimiento

Resultados publicados en la model card (suite sintetica de 180 items, 80 items `audit.json`, `fresh_60_cot` y comparativa de 14 tareas tipo GPT-1):

| Variante / Profundidad | Sintetico 180 items | Etiquetas think correctas | `audit.json` (80) |
|---|---|---|---|
| `original-v21.pt` congelado | 0/180 (0,0 %) | 0,0 % | 2/80 directo, 0/80 CoT |
| v1 ar.proj congelado + Mix25-Simplex | 16/180 (8,9 %) | 0,0 % | 7/80 directo, 0/80 CoT |
| v2 LoRA 1-Pass | 24/180 (13,3 %) | 95,0 % | 5/80 directo, 2/80 CoT |
| v2 LoRA + Mix25-Simplex | 25/180 (13,9 %) | 96,1–98,9 % | 6/80 directo, 1/80 CoT |
| v3 K=0 (base fusionado sin refinador) | 0/180 (0,0 %) | 3,9 % | — |
| v3 K=1 | 28/180 (15,6 %) | 98,3 % | — |
| v3 K=2 | 31/180 (17,2 %) | 97,2 % | 5/80 directo, 10/80 CoT (92,5 % formato) |
| v3 K=3 | 32/180 (17,8 %) | 98,3 % | — |
| v3 K=4 (extrapolado) | 35/180 (19,44 %) | 97,8 % | — |

En `fresh_60_cot` (solapamiento cero), v3 K=2 obtiene 11/60 con 100 % de formato correcto. En la comparativa de 14 tareas tipo GPT-1, AGILLM-3 700M con Mix25-Simplex gana en QQP (+1,88 F1), SciTail (+1,51), QNLI (+0,88), STS-B (+0,63), RACE-m (+0,21) y MRPC (+0,10), con macro 48,00 frente a 48,32 (6-1-7). El GPT-1 de 116,5M con la misma tecnica obtiene macro 63,96 frente a 64,21 (4-0-10), con mejora en RTE (61,37 frente a 57,76, por encima del 56,0 del articulo de 2018).

## Requisitos de hardware

- VRAM estimada: el checkpoint FP16 ocupa 1,40 GB en disco; no se publica una medicion de VRAM en tiempo de ejecucion.
- GPU empleadas en el entrenamiento y evaluacion publicados: GTX 1660 SUPER (modelo de 700M) y GTX 1650 (GPT-1 de 116,5M), con presupuesto declarado de 0,00 USD.
- Cabe en GPU de consumo: si, segun los propios experimentos del autor en GPUs de la serie GTX 16.
- Opciones de despliegue: los pesos estan en safetensors estandar (compatibles con cargadores de Hugging Face) y adaptador `.pt`; no se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de entrenamiento documentado es de 540 s + 1200 s (1.439 pasos) en GTX 1660 SUPER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado comparativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGILLM-3-v21-700M-Reasoning-v3 | 699.438.688 | no disponible | 35/180 K=4; macro 48,00 en 14 tareas | Apache 2.0 | Hugging Face |
| AGILLM-3-v21-700M-Reasoning-v2 | 699.438.688 (base) | no disponible | 25/180; macro 48,32 en 14 tareas | Apache 2.0 | Hugging Face |
| OpenAI GPT-1 (116,5M) | 116,5M | 512 (original) | macro 64,21 con la misma tecnica | no disponible | Checkpoint historico |
| AGILLM-3-v21-2x700M-MoE (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con modelos de razonamiento 700M de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- v3 es entrenamiento continuado (`540 s + 1200 s`) iniciado desde v2 mix25_simplex; no es una comparacion con presupuesto de reloj igualado frente a v2.
- Una auditoria independiente (`#11402`) detecto en v2 16/180 rompecabezas sinteticos con tuplas numericas compartidas con el entrenamiento y un sesgo hacia palabras de longitud 6; v3 lo corrige, pero el checkpoint original `original-v21.pt` solo tiene 5.000 pasos de entrenamiento.
- Conocimiento abierto y chat libre multiturno muy limitados: en `chat_12_probe` obtiene 10/12 en prosa no numerica (directo y CoT) con fallos en trivia cientifica general.
- Idiomas: solo ingles.
- Riesgo alto de alucinacion fuera de tareas aritmeticas o de clasificacion; el resultado K=4 es extrapolado, no medido.
- Las metricas de retencion de prosa no son directamente comparables entre v2 (parrafos sinteticos, 21/256) y v3 (StoryCloze, 62/256).
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigacion sin garantias de calidad para produccion.
- El recuento declarado de parametros (699.438.688) es el del checkpoint base y no esta verificado para el modelo fusionado; tamano de repo de 1,4 GB.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v3
- Modelo base: https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE
- Version v2: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v2
- Demo de chat de razonamiento: https://scagi.v6.army/reason-700m/
- Informe de 12 benchmarks GPT-1 y razonamiento: https://scagi.v6.army/training/gpt1-reasoning/
