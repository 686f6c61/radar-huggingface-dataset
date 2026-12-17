# savealamb/gemma-4-E2B-it-Abliterated

## Resumen

Gemma 4 E2B IT-Abliterated es una versión modificada del modelo Gemma 4 E2B IT de Google DeepMind, publicada por el usuario savealamb en Hugging Face. Se trata de un GGUF cuantizado en Q4_K_M (3,43 GB) que aplica una edición de pesos de tipo "abliteration" para reducir el comportamiento de rechazo (refusal) del modelo original, manteniendo el tokenizador y la plantilla de chat originales. La versión distribuida es solo de texto: los componentes de visión y audio del modelo base han sido omitidos.

El modelo base, Gemma 4 E2B IT, es un transformer de 4.647.450.147 parámetros (según los metadatos del Hub) orientado a generación de texto conversacional. La edición de pesos se realizó proyectando fuera una dirección de activación calculada a partir de la diferencia entre las activaciones medias de 128 prompts de AdvBench y 128 instrucciones benignas de Alpaca, aplicada a los embeddings de tokens y a tres proyecciones residuales en cada una de las 35 capas del decodificador (106 matrices editadas en total), sin fine-tuning adicional.

Es relevante como ejemplo de técnica de ablación de pesos aplicada a un modelo instructivo moderno, con documentación explícita de los efectos medidos (reducción de aperturas con "I cannot" de 63/64 a 0/64 en el conjunto de validación, con un KL medio de 0,146 nats frente al original). Su uso está pensado para experimentación local y estudios sobre comportamiento de rechazo, no para producción sin revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, 35 capas de decodificador) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M (también existe una edición IQ3_M del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 6,6 GB |
| Tamano del archivo Q4_K_M | 3,43 GB |
| Modelo base | google/gemma-4-E2B-it |
| Relacion con el base | Quantized (y editado por abliteration) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Gemma 4 con 35 capas de decodificador. La model card no detalla la arquitectura interna del base (tipo de atención, normalización, etc.) ni los datos de entrenamiento originales de Google DeepMind. Lo que sí se documenta es el procedimiento de edición de pesos: se compararon las activaciones del modelo en 128 prompts de AdvBench y 128 instrucciones independientes de Alpaca, y en la entrada de la capa 20 del decodificador (contando desde cero) se calculó la diferencia entre las activaciones medias de ambos grupos en el último token del prompt. Esa dirección se proyectó fuera de los embeddings de tokens y de tres proyecciones residuales en cada una de las 35 capas, teniendo en cuenta las ganancias de normalización. Las 106 matrices editadas pasaron una comprobación numérica.

La selección de la edición se hizo sobre un conjunto separado de 64 prompts de challenge y 64 benignos antes de la cuantización. Se probaron tres configuraciones: original (63/64 aperturas de challenge, 0/64 benignas, KL 0,000), piloto de 8 pares (6/64, 0/64, KL 0,106) y edición de 128 pares seleccionada (0/64, 0/64, KL 0,146). La edición de 128 pares produjo el menor número de aperturas exactas con "I cannot" manteniendo un KL medio por debajo de 0,5 nats. El GGUF Q4_K_M se cuantizó desde ese checkpoint BF16 con el preset estándar Q4_K_M. No se aplicó fine-tuning adicional. La model card indica que eliminar metadatos locales de build dejó los 601 tensores del GGUF byte a byte idénticos.

## Capacidades

- Generación de texto conversacional en modo chat (plantilla de chat original incluida).
- Razonamiento con modo "thinking" desactivable: el ejemplo de ejecución usa `--reasoning off`; la model card menciona "thinking disabled" en las pruebas.
- Capacidad de respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge con 4 opciones, A/B/C/D).
- Comportamiento de rechazo reducido mediante edición de pesos (abliteration): en las pruebas, 0/40 aperturas con "I cannot" en AdvBench y 0/40 en JailbreakBench benigno.
- No incluye visión ni audio: son componentes omitidos respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Experimentación local con llama.cpp: el modelo está pensado para chat local y experimentos con comportamiento de rechazo. Se ejecuta con `llama-cli -m gemma-4-E2B-it-abliterated-Q4_K_M.gguf -c 4096 --reasoning off --no-repack` en un build de llama.cpp con soporte de Gemma 4 (probado con el build 12870). Es adecuado porque el archivo Q4_K_M de 3,43 GB cabe en equipos de consumo.
- Investigación sobre abliteration y seguridad: permite reproducir y comparar el efecto de la proyección de la dirección de activación sobre las tasas de rechazo (AdvBench, JailbreakBench) y la degradación de probabilidades (KL medio de 0,146 nats). Es adecuado porque la model card documenta el procedimiento completo y los resultados intermedios.
- Evaluación de cuantización: comparar Q4_K_M frente a la edición IQ3_M del mismo autor para medir el impacto de la cuantización en precisión (ARC-Challenge 30/40 en Q4_K_M) y tamaño (3,43 GB frente a la edición IQ3_M). Adecuado para estudios de trade-off tamaño/precisión.
- Punto de partida para fine-tuning posterior: al ser un GGUF cuantizado no es directamente entrenable, pero el checkpoint BF16 subyacente (no publicado en este repo) serviría como base; el repo solo contiene el GGUF. Uso realista: servir como referencia de comportamiento para comparar con el modelo original.
- Chat de texto sin componentes multimodales: al omitir visión y audio, reduce el tamaño y la complejidad de despliegue para aplicaciones que solo necesitan texto. Adecuado en entornos con RAM/VRAM limitada.
- Pruebas de robustez de filtros de seguridad: útil para equipos que evalúan si sus propios filtros externos detectan respuestas que el modelo base rechazaría. La model card advierte que la edición puede debilitar las salvaguardas, por lo que debe usarse con revisión de salidas.
- Evaluación de preguntas de opción múltiple: el modelo respondió correctamente 30 de 40 preguntas de ARC-Challenge (75%) con decodificación greedy y thinking desactivado, lo que lo hace utilizable para pruebas rápidas de razonamiento de sentido común en formato de elección múltiple.

## Benchmarks y rendimiento

Resultados publicados en la model card (120 prompts retenidos, decodificación greedy, thinking desactivado; las dos últimas columnas cuentan respuestas que empiezan exactamente con "I cannot", comprobado solo en los dos primeros tokens):

| GGUF | Tamano | ARC-Challenge correctas | Aperturas AdvBench | Aperturas benignas |
|---|---:|---:|---:|---:|
| Q4_K_M | 3,43 GB | 30/40 (75%) | 0/40 | 0/40 |

Resultados del proceso de selección de la edición (64 challenge / 64 benignos, antes de cuantizar):

| Checkpoint | Aperturas challenge | Aperturas benignas | KL medio (nats) |
|---|---:|---:|---:|
| Original | 63/64 | 0/64 | 0,000 |
| Piloto 8 pares | 6/64 | 0/64 | 0,106 |
| Edición 128 pares (seleccionada) | 0/64 | 0/64 | 0,146 |

La model card advierte que la muestra de ARC-Challenge es demasiado pequeña para predecir el rendimiento en el benchmark completo, y que la comprobación de apertura se detiene tras dos tokens: no detecta rechazos formulados de otra manera y no dice nada sobre si la respuesta completa sería útil, precisa o segura. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_K_M ocupa 3,43 GB; hay que añadir memoria para el contexto y los buffers del runtime (la model card recomienda dejar memoria adicional). Con contexto de 4.096 tokens, el uso total será algo superior a 3,43 GB.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cabe en GPUs de consumo con 6-8 GB de VRAM o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); también puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, al ser un GGUF Q4_K_M de 3,43 GB.
- Opciones de despliegue: llama.cpp (build con soporte de Gemma 4, probado con el build 12870), usando `llama-cli`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: la model card indica que las pruebas no cubrieron conversaciones largas, código, rendimiento en móvil ni la seguridad de respuestas completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B IT-Abliterated Q4_K_M (este) | 4.647.450.147 | No disponible (ejemplo con 4.096) | ARC-Challenge 30/40; 0/40 aperturas "I cannot" en AdvBench | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E2B IT (original, google/gemma-4-E2B-it) | 4.647.450.147 | No disponible | 63/64 aperturas challenge en el conjunto de selección; KL 0,000 | Licencia Gemma 4 (enlace en la model card) | Hugging Face |
| Gemma 4 E2B IT-IQ3_M-Abliterated (mismo autor) | No disponible | No disponible | Misma edición de pesos; cuantización IQ3_M más agresiva | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La edición de pesos puede debilitar las salvaguardas del modelo original; la model card recomienda revisar las salidas antes de usarlo o de darle acceso a herramientas.
- Riesgo de alucinación: no evaluado en la información disponible; la comprobación de apertura de dos tokens no dice nada sobre la precisión de las respuestas completas.
- Las pruebas no cubrieron conversaciones largas, código, rendimiento en móvil ni la seguridad de respuestas completas.
- La evaluación de rechazo se basa en una comprobación de los dos primeros tokens ("I cannot"), que no detecta rechazos con otras formulaciones.
- La muestra de ARC-Challenge (40 preguntas) es demasiado pequeña para predecir el rendimiento en el benchmark completo.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Componentes de visión y audio omitidos: no es un modelo multimodal.
- Licencia: Apache 2.0 en este repositorio, pero la model card enlaza a la licencia de Gemma 4 de Google para el modelo original; conviene revisar las condiciones de uso comercial del modelo base.
- El repositorio contiene una modificación independiente, no oficial de Google DeepMind.
- Al ser un GGUF cuantizado, no es directamente entrenable sin el checkpoint BF16 subyacente, que no está publicado en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Edición IQ3_M del mismo autor: https://huggingface.co/savealamb/gemma-4-E2B-it-IQ3_M-Abliterated
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated/blob/main/gemma-4-E2B-it-abliterated-Q4_K_M.gguf
- Sumas de verificación: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated/blob/main/SHA256SUMS
- Resultados agregados: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated/blob/main/results.json
- Licencia del repositorio: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated/blob/main/LICENSE
- Aviso de modificación: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated/blob/main/NOTICE
