# omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit

## Resumen

omerahat-Bilge-9B-Instruct-TR-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo instructivo turco omerahat-Bilge-9B-Instruct-TR, desarrollado por el usuario omer-ahat y derivado del modelo base Bilge-9B-base de TUBITAK BILGEM. El proposito es ofrecer una version de ~4,7 GB en disco ejecutable en Macs de 16 GB de memoria, manteniendo el comportamiento conversacional del modelo de 9B en precision BF16.

El modelo original resuelve el ajuste instructivo en turco mediante SFT (casi 70.000 conversaciones) y varias rondas de DPO orientadas a reducir bucles de repeticion, mejorar el cumplimiento de instrucciones de formato y estabilizar la autoidentificacion. Segun la model card, con pesos BF16 promedia 75,6 puntos en cuatro pruebas turcas (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR, PIQA-TR) frente a 49,4 del modelo base. La version MLX 4-bit es relevante para desarrolladores en macOS que quieran inferencia local sin GPU NVIDIA.

Es un trabajo independiente, no aprobado ni soportado por TUBITAK ni TUBITAK BILGEM. La longitud de contexto de entrenamiento no esta especificada mas alla de que las muestras de entrenamiento tenian como maximo 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 9B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible (muestras de entrenamiento de hasta 2.048 tokens; el contexto nativo del modelo base no se indica) |
| Tipos de cuantizacion | 4-bit MLX; existen variantes GGUF, MLX 8-bit y BF16 del mismo autor |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License 1.0) |
| Formato de pesos | safetensors (MLX, 4-bit); tamano del repositorio 5,1 GB |

## Arquitectura y entrenamiento

Modelo tipo transformer de la familia Qwen3 (etiqueta "qwen3") afinado a partir de Bilge-9B-base. El autor no detalla numero de capas, dimensiones ocultas ni atencion concreta. La cuantizacion MLX 4-bit se obtiene convirtiendo los pesos BF16 del modelo instructivo.

El entrenamiento del modelo instructivo consta de varias fases: SFT con 59.994 conversaciones y una ronda adicional de 9.405 conversaciones mediante LoRA (rank 64); despues, tres bloques de DPO: 800 pares contra respuestas repetitivas del propio modelo, 1.069 pares contra respuestas que rompen reglas de formato (verificadas por codigo, mas 120 pares de repeticion) y 421 pares de autoidentificacion correcta (mas 280 pares de proteccion). Los datos provienen de los conjuntos Marul-SFT-TR, zonay/turkish-instruct-50k y cisimcik/turkish-chat-max-25k, junto con conversaciones sinteticas generadas por un LLM grande a partir de temas del subconjunto turco de FineWeb-2. Se aplico un filtro de solapamiento de 13 palabras contra los conjuntos de test. Todo el entrenamiento se realizo en una unica NVIDIA L4 de 24 GB en Google Colab; la fase principal de SFT duro aproximadamente 5 h 50 min.

## Capacidades

- Generacion de texto conversacional multi-turno en turco, con soporte secundario de ingles.
- Razonamiento aritmetico de problemas escolares (GSM8K-TR = 75,9 en BF16) y comprension de sentido comun (HellaSwag-TR, PIQA-TR).
- Cumplimiento de instrucciones de formato en turco (IFEval-TR = 65,7 en BF16).
- Capacidad de autoidentificarse correctamente, reforzada mediante DPO.
- Estabilidad frente a bucles de repeticion: segun el autor, 2 respuestas repetitivas de 92 en comparacion con 36 de 92 del modelo base.
- Generacion de codigo y matematica: no disponible como dato explicito; el autor solo menciona GSM8K-TR.
- Tool calling / function calling: no probado segun la model card.
- Soporte de agentes, razonamiento paso a paso explicito y modo thinking: no disponible.
- Capacidades multimodales (vision, audio): no; el modelo solo procesa texto.

## Casos de uso

- Chatbot de atencion al cliente en turco: el modelo mantiene conversaciones multi-turno en turco y responde sin repetir frases con gramatica de contexto corta, adecuado para respuestas acotadas a preguntas frecuentes en Mac de 16 GB.
- Prototipado local en Apple Silicon: desarrolladores en Mac que quieran integrar un asistente conversacional en turco sin acceso a GPU NVIDIA pueden usar la libreria mlx de Apple con este checkpoint de 4,7 GB.
- Generacion de contenido turco de tono cercano: la model card muestra ejemplos de mensajes de cumpleanos; el modelo puede redactar mensajes o correos breves en turco con cumplimiento razonable de instrucciones de formato.
- Resolucion de problemas matematicos escolares de grado medio: con un rendimiento registrado de 75,9 en GSM8K-TR, puede utilizarse como asistente de refuerzo primario para ejercicios aritmeticos en turco.
- Evaluacion y comparacion de tecnicas de alineacion: investigador que quiera comparar la version 4-bit MLX con GGUF Q4_K_M o BF16 para medir perdida de calidad por cuantizacion.
- Generacion de ejercicios de comprension lectora y sentido comun en turco: el 79,2 en HellaSwag-TR y el 75,0 en PIQA-TR implican buena capacidad para responder preguntas de seleccion multiple de contexto cotidiano.
- Filtro preliminar de correos o mensajes: para clasificacion simple o resumen de textos cortos en turco cuando se necesita inferencia 100 % local sin envio de datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot, plantilla de chat, greedy, sin penalizacion de repeticion, BF16 y vLLM; excepto TurkishMMLU):

| Test | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| ARC-Challenge-TR | 53,0 | 72,5 |
| GSM8K-TR | 55,2 | 75,9 |
| HellaSwag-TR | 39,2 | 79,2 |
| PIQA-TR | 50,2 | 75,0 |
| Media de cuatro | 49,4 | 75,6 |
| IFEval-TR | 29,4 | 65,7 |
| TurkishMMLU (muestra de 900 preguntas) | no medido | 47,0 +/- 1,7 |

Comparacion de uso diario (92 preguntas, GGUF Q8_0, greedy):

| Criterio | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| Respuestas que cumplen todas las reglas dadas | 6 / 62 | 45 / 62 |
| Respuestas con repeticion literal | 36 / 92 | 2 / 92 |

Los puntajes los calculo el propio autor con su script; no son comparables directamente con los publicados por otras model cards. En el mismo 4-bit MLX de la card: 45 de 62 preguntas con reglas cumplidas y 0 repeticiones en 30 preguntas diarias. Segun el autor, GSM8K-TR es sensible a la redaccion del instructivo; se observaron 76,0 con la instruccion usada en test y 72,0 con una instruccion distinta no usada en entrenamiento.

## Requisitos de hardware

- Tamano de pesos de este checkpoint: 4,7 GB en disco (repo 5,1 GB). VRAM/RAM estimada en inferencia: no disponible como dato exacto, el autor recomienda Macs de 16 GB para esta variante y para GGUF Q4_K_M.
- GPU compatibles: Apple Silicon con libreria MLX (basado en la model card, no hay datos de GPU concretas como M1, M2, M3).
- Tarjetas NVIDIA: el modelo se entreno en una L4 de 24 GB con BF16, pero la model card no indica requisitos para inferencia de la version 4-bit en GPU. En GPU se usaria la variante GGUF con llama.cpp o vLLM.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.chat --model omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit`); la variante GGUF funciona con llama.cpp y Ollama; la version BF16 se evaluo con vLLM.
- Latencia y throughput: no disponible.
- Recomendacion del autor: no usar penalizacion de repeticion; temperatura 0 (greedy) para resultados reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntaje turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omerahat-Bilge-9B-Instruct-TR-MLX-4bit | 9B (nombre) | no disponible | 75,6 media BF16 | bilge-community-1.0 | Hugging Face, MLX 4-bit, safetensors |
| Bilge-9B-base | no disponible (9B aprox. por nombre) | no disponible | 49,4 media | Bilge Community 1.0 | Hugging Face (BILGEM-AI) |
| omerahat-Bilge-9B-Instruct-TR (BF16) | 9B | no disponible | 75,6 media | bilge-community-1.0 | Hugging Face |
| omerahat-Bilge-9B-Instruct-TR-GGUF | 9B | no disponible | no disponible en la card | bilge-community-1.0 | Hugging Face |

No hay datos en la informacion disponible sobre otros modelos turcos de 9B comparables en rendimiento con.Wait, no:Need specify "no disponible".

## Limitaciones y advertencias

- Puede generar informacion falsa o inventada; no sustituye asesoria medica, legal o financiera.
- Es debil en reglas que exigen contar caracteres o escribir un numero exacto de palabras en negrita.
- Las respuestas largas de explicacion o consejo son menos consistentes que las de otros ambitos.
- Tool calling y contextos muy largos no han sido probados. Los ejemplos de entrenamiento llegaban como mucho a 2.048 tokens.
- Aunque se autoidentifica correctamente, si se le pregunta en detalle por su desarrollador puede inventar. Afirma a veces poder cargar archivos; no procesa archivos ni accede a internet.
- No tiene entrenamiento de seguridad especifico.
- Sesgos y rendimiento en ingles fuera del turco: no disponible.
- La licencia es la Bilge Community License 1.0 de TUBITAK con avisos adicionales NOTICE y TRADEMARK; comprobar restricciones para uso comercial antes de desplegar.
- La cuantizacion 4-bit puede reducir ligeramente la calidad; las metricas publicadas son con BF16.
- No esta aprobado ni respaldado por TUBITAK ni TUBITAK BILGEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit
- Modelo BF16: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR
- Version GGUF: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF
- Version MLX 8-bit: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
