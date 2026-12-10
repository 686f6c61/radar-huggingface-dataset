# qualcomm-ai-hub-community/Qwen3.8-27B-fraQtl

## Resumen

Qwen3.8-27B-fraQtl es una cuantización GGUF Q4_0 del modelo base Qwen/Qwen3.8-27B, publicada por el colectivo qualcomm-ai-hub-community con la conversión a cargo del contribuidor fraQtl. El modelo original es un transformer denso de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por el equipo Qwen, orientado a generación de texto conversacional y uso de herramientas. Esta ficha describe la variante cuantizada, no el modelo base en precisión completa.

La relevancia de esta publicación no reside en el modelo subyacente, sino en el método de cuantización empleado: en lugar del redondeo al vecino más cercano (round-to-nearest) habitual en las conversiones Q4_0, se aplica un redondeo GPTQ ponderado por Hessiana (Frantar et al., 2022) con una matriz de importancia derivada de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat propia de Qwen. El autor reporta que este enfoque preserva mejor el comportamiento del modelo original que la conversión Q4_0 de referencia de unsloth, con métricas de divergencia KL y de cambio de respuestas en MMLU-Pro y BFCL v4 live.

El resultado es un fichero GGUF de 16.056.478.528 bytes (unos 16,1 GB) que cabe en GPUs de consumo con 24 GB de VRAM y que, según las mediciones del autor, rompe menos respuestas correctas del modelo original que la alternativa Q4_0 de unsloth, manteniendo un nivel equivalente en tool calling. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); incluye un bloque MTP (multi-token prediction) que no se usa en la puntuación de siguiente token |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); mapa de tipos de tensor fijado al de unsloth Q4_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.8-27B-fraQtl-Q4_0.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 27,3 mil millones de parámetros. La model card de esta variante no detalla la composición del dataset de preentrenamiento, el número de tokens, ni las etapas de alineación (RLHF/DPO) del modelo original; esa información correspondería a la model card de Qwen/Qwen3.8-27B, que no forma parte de la información proporcionada. La model card sí menciona la presencia de un bloque MTP (multi-token prediction) con 15 tensores, byte-idéntico entre este fichero y el de unsloth, que se elimina antes de la puntuación de siguiente token porque no interviene en ella.

La innovación técnica de esta publicación es el procedimiento de cuantización. En lugar del redondeo al vecino más cercano, se emplea redondeo GPTQ ponderado por Hessiana con una matriz de importancia construida a partir de una mezcla de calibración de conversaciones de chat y de uso de herramientas, renderizadas con la plantilla de chat de Qwen. Todos los tensores se fijan al mapa de tipos Q4_0 de unsloth, de modo que el fichero resultante ocupa los mismos bytes (de hecho, 160 bytes menos: 16.056.478.528 frente a 16.056.478.688). El autor reporta que el bloque MTP se eliminó de los tres ficheros comparados (este, unsloth Q4_0 y bf16) antes de puntuar.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Razonamiento y conocimiento general, evaluados mediante MMLU-Pro (12.032 preguntas) con el modo thinking desactivado.
- Tool calling / function calling, evaluado con BFCL v4 live (2.251 prompts en vivo, decodificación greedy, thinking off).
- Modo thinking: la model card indica explícitamente que las evaluaciones se realizaron con "thinking off", lo que implica que el modelo base dispone de un modo de razonamiento activable; esta variante cuantizada conserva la arquitectura, aunque el autor no mide el rendimiento con thinking activado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles; la model card declara explícitamente "Text model only".

## Casos de uso

- Despliegue local de un asistente conversacional de 27B en una GPU de consumo: el fichero Q4_0 de 16,1 GB cabe en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) y permite ejecutar un modelo de esta escala en estación de trabajo sin GPU de datacenter, usando llama.cpp.
- Automatización de tool calling en producción: la model card reporta un resultado de nivel equivalente a unsloth Q4_0 en BFCL v4 live (1.756 puntos frente a 1.743, dentro del margen preestablecido del 2 %), lo que lo hace apto para pipelines de agentes que invocan APIs externas mediante function calling.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye métricas reproducibles (KL de siguiente token sobre 144 ventanas congeladas, MMLU-Pro completo, BFCL v4 live) que permiten a un investigador contrastar GPTQ ponderado por Hessiana frente a round-to-nearest en un modelo de 27B.
- Sustitución de un modelo en bf16 por una versión cuantizada en entornos con restricciones de memoria: el autor mide que esta variante cambia 1.213 respuestas de 12.032 en MMLU-Pro frente a 1.555 de unsloth Q4_0, lo que reduce el impacto de la cuantización en tareas de conocimiento.
- Prototipado de asistentes con razonamiento desactivado: al estar evaluado con thinking off, es adecuado para aplicaciones de baja latencia donde no se requiere cadena de razonamiento explícita.
- Investigación sobre fidelidad de cuantizaciones: las ventanas de evaluación separadas en "task" (instrucciones y tool calling) y "general" (conocimiento y razonamiento) permiten estudiar cómo afecta la cuantización a distintos tipos de tarea de forma desagregada.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan este fichero con la cuantización Q4_0 de unsloth y con el modelo original en bf16. No se han incluido cifras no publicadas en la información disponible.

MMLU-Pro (12.032 preguntas, thinking off, respuesta de primera letra, todos los ficheros verificados por sha256 y puntuados en la misma ejecución):

| Fichero | Bytes | Respuestas cambiadas vs original (mitad par, sellada) | Cambiadas (todas, 12.032) | Respuestas correctas rotas (todas) | Correctas (todas) |
|---|---|---|---|---|---|
| Original bf16 | — | — | — | — | 7.590 |
| unsloth Q4_0 | 16.056.478.688 | 789 | 1.555 | 473 | 7.475 |
| fraQtl Q4_0 (este repo) | 16.056.478.528 | 605 | 1.213 | 380 | 7.483 |

Comparación pareada frente a unsloth Q4_0 (McNemar exacto, bilateral): mitad par 227 solo-nuestros frente a 411 solo-suyos, p = 3 × 10⁻¹³; todas las preguntas 477 frente a 819, p = 1,6 × 10⁻²¹. En respuestas correctas no hay diferencia significativa.

BFCL v4 live (bfcl-eval, 2.251 prompts en vivo, greedy, thinking off):

| Fichero | Total | Rotas vs original |
|---|---|---|
| Original bf16 | 1.776 | — |
| unsloth Q4_0 | 1.743 | 85 |
| fraQtl Q4_0 (este repo) | 1.756 | 64 |

Comparación pareada frente a unsloth Q4_0 (cota inferior unilateral al 95 %): total +13 [−7,1]; llamadas a herramientas con cota inferior −21,6 frente a un margen permitido de −22,2 (nivel, dentro del margen); rechazos +22 [+6,6]. El autor califica el resultado como de nivel en tool calling, no como una mejora.

Divergencia KL de siguiente token frente al original bf16 sobre 144 ventanas de texto congeladas (task = instrucciones + tool calling; general = conocimiento + razonamiento), bootstrap pareado, intervalos al 95 %:

| Fichero | Comparado con | Cambio KL task [IC 95 %] | KL task (este vs comparado) | Cambio KL general [IC 95 %] | KL general (este vs comparado) | Ventanas con menor KL (task / general) |
|---|---|---|---|---|---|---|
| Q4_0 c19ade13, 16.056.478.528 B | unsloth Q4_0 ede16c7b, 16.056.478.688 B | −35,6 % [−39,4; −31,8] | 0,131 vs 0,204 | −9,9 % [−14,0; −5,5] | 0,0151 vs 0,0168 | 74/80 · 42/64 |

El autor advierte que la KL task es alta en ambos ficheros para este modelo y que debe leerse el cambio, no el nivel absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 16.056.478.528 bytes (unos 16,1 GB); con overhead de contexto y caché KV, se recomienda un margen de 2 a 4 GB adicionales según la longitud de contexto configurada.
- GPU recomendadas: el fichero cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) y en GPUs de datacenter (A100 40/80 GB, H100). En GPUs con 16 GB de VRAM no cabe en su totalidad y requeriría offloading parcial a CPU.
- Cabe en consumer GPU: sí, en tarjetas con 24 GB o más. En tarjetas de 12 GB o 16 GB solo mediante descarga parcial de capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, etiqueta q4_0 y llama.cpp en el repositorio); otros runners compatibles con GGUF no están confirmados en la información proporcionada. La model card no menciona vLLM, TGI, Ollama ni motores específicos más allá de llama.cpp.
- Latencia y throughput: no disponibles. El autor indica explícitamente que el modelo no se ha medido en dispositivo ("Not measured on device").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU-Pro (correctas / 12.032) | BFCL v4 live (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fraQtl Q4_0 (este repo) | 27,3 B | No disponible | Q4_0 GPTQ-Hessiana, 16,06 GB | 7.483 | 1.756 | Apache 2.0 | Hugging Face, GGUF |
| unsloth Q4_0 | 27,3 B | No disponible | Q4_0 round-to-nearest, 16,06 GB | 7.475 | 1.743 | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B bf16 (original) | 27,3 B | No disponible | bf16 | 7.590 | 1.776 | Apache 2.0 | Hugging Face |

La comparativa se limita a las tres variantes medidas por el autor en la misma ejecución. No se dispone en la información proporcionada de datos de otros modelos de tamaño similar (por ejemplo, de otras familias de 27B) que permitan una comparación cruzada fiable.

## Limitaciones y advertencias

- Solo se ha publicado un único fichero Q4_0; no hay variantes Q5, Q6, Q8 ni bf16 en este repositorio, lo que limita el ajuste fino entre calidad y tamaño.
- El autor advierte que la KL de tarea es alta en ambos ficheros Q4_0 para este modelo; debe interpretarse la mejora relativa, no el valor absoluto.
- Las mediciones se realizaron con thinking desactivado; no hay datos sobre el comportamiento con el modo de razonamiento activado.
- El modelo no se ha medido en dispositivo ("Not measured on device"): no hay cifras de latencia, throughput ni consumo energético.
- Es un modelo solo de texto ("Text model only"); no soporta visión ni audio.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo base en esta model card.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización Q4_0 puede incrementarlo ligeramente, aunque el autor reporta menor tasa de respuestas alteradas que la alternativa de unsloth.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen/Qwen3.8-27B, que no se detallan en esta model card.
- El bloque MTP se elimina antes de la puntuación y no interviene en la generación de siguiente token; no debe esperarse decodificación especulativa basada en MTP con este fichero.
- El repositorio tiene 0 likes y 939 descargas en el momento de la consulta; es una publicación reciente (creada el 30 de noviembre de 2026) sin validación independiente más allá de las métricas del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.8-27B-fraQtl
- Repositorio canónico del conversor y receipts completos: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF
- Imagen del repositorio canónico: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF/resolve/main/Qwen3.8-27B-GGUF.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
