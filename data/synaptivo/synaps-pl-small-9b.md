# Synaptivo/Synaps-PL-Small-9B

## Resumen

Synaps-PL-Small-9B es un ajuste fino completo (full-weight fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por Synaptivo sp. z o.o., orientado a polaco y a tareas empresariales. El modelo parte de una arquitectura multimodal image-text-to-text de la familia Qwen3.5 y se entrena mediante SFT sobre unos 210 000 ejemplos, con un proceso de fusión con el modelo base (0,7 / 0,3) seguido de 70 pasos adicionales de entrenamiento. Se distribuye bajo licencia Apache 2.0 y esta pensado para caber en una sola GPU.

El modelo incorpora dos modos de operacion: uno rapido sin razonamiento (thinking OFF) y otro con razonamiento explicito (thinking ON), controlados mediante el parametro `enable_thinking` de la plantilla de chat. Segun la evaluacion del autor, supera a Bielik 11B v3.2 en 10 de 11 benchmarks en polaco y obtiene 0,700 en un conjunto de pruebas cerrado de tareas empresariales y linguisticas (frente a 0,423 del modelo base y 0,564 de Bielik). Es relevante por cubrir el hueco de modelos polacos de ~9B con licencia permisiva, contexto largo (262 144 tokens en la base) y soporte multimodal heredado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5, con codificador de imagen y cabeza MTP) |
| Parametros totales | No disponible de forma verificada (el nombre indica 9B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (heredada de Qwen/Qwen3.5-9B; en vLLM se recomienda `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos originales, 17,7 GiB); GGUF Q8_0 disponible en el repo Synaps-PL-Small-9B-GGUF |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pesos completos sobre Qwen/Qwen3.5-9B (revision `c2022362`), un modelo multimodal de la familia Qwen3.5. El proceso de entrenamiento consistio en SFT completo de las capas de texto, con fusion posterior con el modelo base en proporcion 0,7 / 0,3 y 70 pasos adicionales de ajuste. La perdida se calculo unicamente sobre las respuestas. El codificador de imagen, la cabeza MTP y el tokenizador permanecen sin cambios respecto al modelo base.

Los datos de entrenamiento provienen de aproximadamente 210 000 filas, con HuggingFaceFW/fineweb-2 y wikimedia/wikipedia como datasets de referencia declarados. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El entrenamiento se realizo en el superordenador LUMI. No se menciona RLHF ni DPO. El modelo soporta dos modos de inferencia (thinking ON/OFF); en modo ON el parser `qwen3` de vLLM es necesario para gestionar las etiquetas think.

## Capacidades

- Generacion de texto en polaco e ingles, con enfasis en calidad linguistica en polaco.
- Razonamiento en modo thinking ON, adecuado para problemas de razonamiento y preguntas de opcion multiple.
- Generacion de codigo, salida en JSON y llamadas a herramientas (recomendado en modo ON).
- Soporte multimodal image-text-to-text heredado del modelo base (codificador de imagen sin cambios).
- Dos modos operativos: OFF (respuestas rapidas, tareas empresariales, extraccion de datos, analisis de sentimiento) y ON (razonamiento, codigo, JSON, tool calling).
- Capacidades de agentes y razonamiento multi-paso en modo thinking ON.
- Traduccion EN→PL (chrF 44,43 en wmt24pp segun el autor).
- Reconocimiento de entidades nombradas (kpwr-ner), analisis de sentimiento (polemo2), respuesta a preguntas (poquad).

## Casos de uso

- Atencion al cliente automatizada en polaco: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 262 144 tokens en la base, 32 768 recomendados en vLLM) y responde en modo OFF con baja latencia para consultas frecuentes.
- Extraccion de datos estructurados y salida JSON: en modo thinking ON, el modelo genera JSON y llamadas a herramientas, adecuado para pipelines de extraccion de informacion de documentos empresariales en polaco.
- Analisis de sentimiento y clasificacion de texto: obtiene 90,13 de MCC en polemo2, por lo que es apto para monitorizacion de opiniones y feedback de clientes en polaco.
- Reconocimiento de entidades nombradas: con 58,48 de F1 en kpwr-ner, puede usarse para anonimizacion, indexado y extraccion de entidades en documentos legales o administrativos.
- Generacion de codigo en produccion: en modo ON soporta tool calling y puede integrarse en pipelines de CI/CD para asistencia de codigo y generacion de scripts.
- Traduccion automatica EN→PL: con chrF 44,43 en wmt24pp, util para localizacion de contenido y traduccion de documentacion tecnica.
- Razonamiento y respuesta a preguntas: en modo ON obtiene 64,98 en llmzszl (EuroEval) y 0,845 en LLMzSzŁ, adecuado para asistentes de conocimiento y sistemas de QA en polaco.
- Despliegue en una sola GPU: al caber en una tarjeta de 24 GB en BF16 (o en GGUF Q8_0 para tarjetas menores), es viable para entornos on-premise con requisitos de soberania de datos.

## Benchmarks y rendimiento

Resultados en benchmarks polacos (escala 0-100 para EuroEval; 0-1 para Belebele, LLMzSzŁ e INCLUDE):

| Benchmark (modo Synaps) | Qwen3.5-9B (base) | Bielik 11B v3.2 | PLLuM 12B (2512) | Synaps-PL-Small-9B | vs base |
|---|---:|---:|---:|---:|---:|
| poquad, F1 (OFF) | 48,40 | 52,02 | 42,83 | 62,77 | +14,4 |
| polemo2, MCC (OFF) | 82,30 | 87,08 | 77,73 | 90,13 | +7,8 |
| kpwr-ner, F1 (ON) | 53,38 | 50,83 | 34,94 | 58,48 | +5,1 |
| llmzszl, EuroEval (ON) | 63,50 | 62,54 | 35,35 | 64,98 | +1,5 |
| scala-pl, MCC (ON) | 54,99 | 54,76 | 37,70 | 55,98 | +1,0 |
| winogrande-pl, MCC (ON) | 67,22 | 60,45 | 13,74 | 67,52 | +0,3 |
| Belebele-pl (ON) | 0,934 | 0,920 | 0,857 | 0,933 | -0,001 |
| LLMzSzŁ (ON) | 0,848 | 0,818 | 0,451 | 0,845 | -0,003 |
| psc, chrF (OFF) | 25,07 | 24,43 | 23,24 | 25,00 | -0,07 |
| INCLUDE-pl (ON) | 0,779 | 0,804 | 0,557 | 0,765 | -0,014 |
| multi-ifeval-pl (OFF) | 83,45 | 78,16 | 45,41 | 79,40 | -4,1 |

Traduccion EN→PL (wmt24pp, chrF): Synaps 44,43; Bielik 46,15; base 42,82; PLLuM 38,90.

Synaps-Bench-PL (conjunto cerrado propio, 410 tareas, 3 semillas, pass@1):

| Modelo | Total | Negocio | Polaco | Olvido |
|---|---:|---:|---:|---:|
| Synaps-PL-Small-9B (OFF) | 0,700 | 0,712 | 0,727 | 0,606 |
| Bielik 11B v3.2 (thinking, low) | 0,564 | 0,586 | 0,337 | 0,872 |
| Qwen3.5-9B (OFF) | 0,423 | 0,416 | 0,352 | 0,572 |
| PLLuM-12B-chat-2512 | 0,380 | 0,337 | 0,394 | 0,528 |

Ventaja sobre la base: +0,277 ± 0,020; sobre Bielik: +0,136 ± 0,026. Bielik es mejor en 6 de 16 familias de tareas, especialmente energia (0,72 frente a 0,08) y codigo (0,72 frente a 0,18). Sin tareas de contexto largo, la ventaja de Synaps sobre Bielik es +0,117.

## Requisitos de hardware

- VRAM estimada: 17,7 GiB en BF16 para los pesos, por lo que se recomienda una GPU con al menos 24 GB.
- GPU recomendadas: A100, H100, RTX 4090, L40S o cualquier GPU con 24 GB o mas para BF16.
- Para GPUs de menor memoria, usar la version GGUF Q8_0 del repo Synaps-PL-Small-9B-GGUF.
- Opciones de despliegue: vLLM (probado en vLLM 0.29, con `--reasoning-parser qwen3` para el modo thinking ON), llama.cpp (via GGUF) y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Synaps-Bench-PL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaps-PL-Small-9B | ~9B (no verificado) | 262 144 tokens (base) | 0,700 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Bielik 11B v3.2 | 11B | no disponible | 0,564 | no disponible | no disponible |
| PLLuM-12B-chat-2512 | 12B | no disponible | 0,380 | no disponible | no disponible |
| Qwen3.5-9B (base) | ~9B (no verificado) | 262 144 tokens | 0,423 | no disponible | Hugging Face |

En benchmarks polacos, Synaps-PL-Small-9B supera a Bielik 11B v3.2 en 10 de 11 y a PLLuM 12B en los 11. Frente al modelo base, mejora en poquad, polemo2, kpwr-ner, llmzszl, scala-pl y winogrande-pl, con ligeras regresiones en multi-ifeval-pl (-4,1) e INCLUDE-pl (-0,014).

## Limitaciones y advertencias

- Regresiones conocidas frente al modelo base: seguimiento de instrucciones formales (multi-ifeval-pl, -4,1) y conocimiento tipo examen (INCLUDE-pl, -0,014).
- Riesgo de alucinacion no cuantificado; el autor no publica tasas de alucinacion.
- En modo thinking ON, algunas respuestas se cortan durante el razonamiento y devuelven una respuesta vacia; es necesario manejar ese caso y fijar un limite de longitud alto.
- El benchmark Synaps-Bench-PL es propio del autor y sus tareas provienen de la misma familia de generadores que parte de los datos de entrenamiento, por lo que la ventaja puede estar parcialmente inflada.
- Los resultados en benchmarks polacos se usaron para seleccionar versiones del modelo, por lo que puede haber sobreajuste a esos tests.
- Bielik es mejor en tareas de energia y codigo; considerar Bielik si el caso de uso es intensivo en esas areas.
- El recuento de parametros no esta verificado; no inferir VRAM a partir del nombre del modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Soporte linguistico limitado a polaco e ingles; no se garantiza calidad en otros idiomas.
- El pipeline declarado es image-text-to-text, pero el autor no documenta evaluaciones de capacidades de vision tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptivo/Synaps-PL-Small-9B
- Version GGUF: https://huggingface.co/Synaptivo/Synaps-PL-Small-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
