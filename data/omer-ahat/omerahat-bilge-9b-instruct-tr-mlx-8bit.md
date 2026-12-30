# omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit

## Resumen

omerahat-Bilge-9B-Instruct-TR-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo omerahat-Bilge-9B-Instruct-TR, un modelo de chat orientado al turco derivado de Bilge-9B-base, desarrollado por TUBITAK BILGEM. El trabajo de ajuste instruccional (SFT y DPO) es independiente y no cuenta con el respaldo ni la aprobacion de TUBITAK BILGEM. El modelo resuelve el problema de disponer de un asistente conversacional en turco con buen seguimiento de instrucciones, partiendo de una base preentrenada que no estaba optimizada para chat.

El paquete ocupa 8,9 GB y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm. La model card reporta una mejora sustancial frente al modelo base en pruebas en turco: la media de cuatro tests pasa de 49,4 a 75,6, e IFEval-TR sube de 29,4 a 65,7. Es relevante ahora porque ofrece una alternativa local, sin dependencia de API, para tareas de generacion de texto en turco en equipos Mac.

La informacion disponible no especifica la arquitectura interna ni la longitud de contexto del modelo base; la model card solo indica que los ejemplos de entrenamiento tenian como maximo 2.048 tokens y que el contexto largo no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3 en Hugging Face) |
| Parametros totales | no disponible (el nombre indica 9B; recuento de parametros sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ejemplos de entrenamiento de hasta 2.048 tokens) |
| Tipos de cuantizacion | 8 bits MLX (existen versiones 4 bits MLX y GGUF, incluida Q8_0 y Q4_K_M) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License 1.0) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-base; las etiquetas de Hugging Face incluyen qwen3, pero la model card no confirma la arquitectura. El proceso de ajuste consta de cuatro fases: una SFT inicial sobre 59.994 conversaciones seguida de una ronda adicional de 9.405 conversaciones con LoRA de rango 64; una fase de DPO contra respuestas repetitivas del propio modelo (800 pares); una fase de DPO para cumplimiento de reglas de formato con respuestas verificadas por codigo (1.069 pares, mas 120 pares de repeticion); y una fase de DPO de identidad (421 pares, mas 280 pares de proteccion).

Los datos de entrenamiento combinan ejemplos seleccionados de los conjuntos abiertos Marul-SFT-TR, turkish-instruct-50k y turkish-chat-max-25k (Apache-2.0), junto con conversaciones sinteticas en turco generadas por un LLM grande, cuyos temas se extrajeron de la seccion turca de FineWeb-2 (ODC-BY). El conjunto de entrenamiento se sometio a un filtrado de coincidencias de 13 palabras contra los conjuntos de test. Todo el entrenamiento se realizo en Google Colab con una unica NVIDIA L4 de 24 GB; la ronda principal de SFT duro aproximadamente 5 horas y 50 minutos.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con soporte secundario de ingles.
- Seguimiento de instrucciones y reglas de formato: 45 de 62 respuestas cumplieron todas las reglas impuestas, frente a 6 de 62 del modelo base.
- Redaccion de texto cotidiano, como mensajes de cumpleanos y ajustes de tono para hacerlos mas cercanos.
- Razonamiento aritmetico basico en turco (GSM8K-TR con 75,9 puntos).
- Conocimiento general en turco evaluado mediante preguntas de opcion multiple (TurkishMMLU con 47,0 mas o menos 1,7 sobre una muestra de 900 preguntas).
- Identificacion correcta de si mismo como modelo, aunque puede inventar detalles sobre su desarrollador.
- No se ha entrenado ni probado para llamadas a herramientas (tool calling), agentes o razonamiento en varios pasos (multi-step reasoning).
- Capacidad multimodal no disponible: solo procesa texto, no abre archivos ni accede a internet.

## Casos de uso

- Asistente conversacional local en turco para usuarios de Mac: el modelo se ejecuta con mlx-lm en Apple Silicon y genera respuestas conversacionales en turco sin depender de servicios externos.
- Redaccion de mensajes personalizados: la model card muestra ejemplos de generacion de mensajes de cumpleanos y de reescritura para un tono mas cercano, tareas en las que el ajuste DPO mejora la naturalidad.
- Educacion y tutoria en turco: puede resolver problemas aritmeticos elementales (75,9 en GSM8K-TR) y responder preguntas de conocimiento general (47,0 en TurkishMMLU), aunque con precision limitada en este ultimo caso.
- Generacion de contenido con reglas de formato simples: el modelo cumple instrucciones de estructura en la mayoria de los casos (45 de 62), por lo que sirve para plantillas de texto con requisitos basicos de formato.
- Prototipado de chatbots en turco para desarrolladores: las versiones MLX de 4 y 8 bits permiten probar el comportamiento conversacional y comparar con el modelo base antes de pasar a despliegues mayores.
- Evaluacion de modelos en investigacion: el repositorio documenta metodologia de evaluacion reproducible (0-shot, greedy, sin penalizacion de repeticion) con puntuaciones por test en turco, util como referencia en estudios comparativos de modelos para turco.
- Redaccion de respuestas en centros de contacto con personal que trabaja en turco, siempre que se limiten a consultas de conocimiento general y no a campos regulados como salud, derecho o finanzas.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en 0-shot con plantilla de chat, decodificacion greedy, sin penalizacion de repeticion, pesos BF16 y vLLM (el evaluador es propio del autor y no es directamente comparable con puntuaciones de otras model cards):

| Test | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| ARC-Challenge-TR | 53,0 | 72,5 |
| GSM8K-TR | 55,2 | 75,9 |
| HellaSwag-TR | 39,2 | 79,2 |
| PIQA-TR | 50,2 | 75,0 |
| Media de los cuatro tests | 49,4 | 75,6 |
| IFEval-TR | 29,4 | 65,7 |
| TurkishMMLU (muestra de 900) | no medido | 47,0 ± 1,7 |

Comparacion de uso cotidiano (mismas 92 preguntas, ambos en GGUF Q8_0, greedy):

| Metrica | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| Respuestas que cumplen todas las reglas (de 62) | 6 | 45 |
| Respuestas que repiten el mismo texto (de 92) | 36 | 2 |

Notas de medicion: el resultado de GSM8K-TR depende de la instruccion (con la instruccion del test, 76,0; con una instruccion diferente no vista en entrenamiento, 72,0, sobre las mismas 300 preguntas). En un experimento de adaptacion con 62 preguntas de reglas, 48 cumplieron todas las reglas, y en 30 preguntas diarias no se produjo ninguna repeticion. En 200 preguntas diarias no vistas y en otras 178 preguntas adicionales no hubo respuestas con repeticion. Las puntuaciones mostradas corresponden a los pesos BF16 del modelo completo, no a esta cuantizacion de 8 bits.

## Requisitos de hardware

- El repositorio ocupa 9,6 GB; la model card indica un tamano de 8,9 GB para la version MLX de 8 bits.
- La model card recomienda la version 4 bits MLX o GGUF Q4_K_M para Mac de 16 GB de memoria; la version de 8 bits puede no caber en memoria con varias solicitudes simultaneas.
- GPU recomendadas para este formato: sistemas Apple Silicon con memoria unificada; no se indica soporte de GPU NVIDIA para el formato MLX.
- Si cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (la model card apunta a 16 GB para 4 bits).
- Opciones de despliegue: mlx-lm con `mlx_lm.chat --model omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit`; las versiones GGUF permiten alternativas como llama.cpp u Ollama, aunque la model card no detalla esos comandos.
- Latencia y throughput: no disponibles.
- Recomendacion de inferencia: usar decodificacion greedy (`temperature=0\)) y no aplicar `repetition_penalty`, porque el modelo no lo necesita y puede degradar las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omerahat-Bilge-9B-Instruct-TR-MLX-8bit | 9B (no verificado) | no disponible | Media de 75,6 en cuatro tests; IFEval-TR 65,7 | Bilge Community 1.0 | MLX 8 bits (y 4 bits, GGUF, completo) |
| Bilge-9B-base (TUBITAK BILGEM) | 9B (no verificado) | no disponible | Media de 49,4; IFEval-TR 29,4 | Bilge Community 1.0 | Modelo base en Hugging Face |
| omerahat-Bilge-9B-Instruct-TR-GGUF | 9B (no verificado) | no disponible | Mismos resultados reportados que la version completa | Bilge Community 1.0 | GGUF (Q8_0, Q4_K_M) |
| omerahat-Bilge-9B-Instruct-TR (completo) | 9B (no verificado) | no disponible | Puntuaciones de referencia de la model card (BF16) | Bilge Community 1.0 | Pesos completos |

No se dispone de datos de otros modelos de la misma categoria (chat en turco, 9B) en la informacion proporcionada.

## Limitaciones y advertencias

- Puede generar informacion incorrecta o inventada; no sustituye el consejo profesional en salud, derecho ni finanzas.
- Es debil en instrucciones que requieren contar elementos, como escribir en negrita un numero concreto de expresiones o repetir una letra un numero exacto de veces.
- Las respuestas de explicacion y recomendacion largas son menos solidas que en otras areas.
- No se han probado el uso de herramientas (tool calling) ni el contexto muy largo; los ejemplos de entrenamiento tenian como maximo 2.048 tokens.
- Puede inventar detalles sobre su desarrollador y afirmar que puede abrir archivos; el modelo es solo de texto, no accede a archivos ni a internet.
- No se realizo un entrenamiento de seguridad especifico.
- Requiere usar sin penalizacion de repeticion; aplicarla puede empeorar las respuestas.
- Restricciones de licencia: TUBITAK Bilge Community License 1.0, con los terminos adicionales en los archivos LICENSE, NOTICE y TRADEMARK.md; el modelo deriva de Bilge-9B-base y debe indicar "Built with Bilge — https://bilge.gov.tr/license".
- Las puntuaciones publicadas se midieron con pesos BF16 y un evaluador propio del autor, no son directamente comparables con las de otras model cards.
- En Mac de 16 GB se recomienda la version de 4 bits; la de 8 bits puede no soportar varias solicitudes concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit
- Modelo completo: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR
- Version GGUF: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF
- Version MLX 4 bits: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Conjunto de datos MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Conjunto de datos zonay/turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Conjunto de datos cisimcik/turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
