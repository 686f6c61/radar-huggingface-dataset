# Wolkyen/Pluto-Decide-Safetensors

## Resumen

Pluto Decide es un modelo de clasificación y decisión estructurada desarrollado por Wolkyen, obtenido mediante fine-tuning de LiquidAI/LFM3-1.7B. Su propósito no es la generación libre de texto, sino la selección determinista entre un conjunto acotado de opciones (entre 2 y 5 alternativas etiquetadas de A a E), la estimación de probabilidades booleanas y la asignación de puntuaciones en escalas ordenadas. Se distribuye como checkpoint BF16 en safetensors con la clase Lfm3ForCausalLM y un conjunto de artefactos GGUF complementarios.

El modelo implementa el protocolo pplx-decider, que define un formato de prompt estructurado con secciones State, Question y Options, y permite leer probabilidades calibradas directamente de los logits del siguiente token sobre los códigos de opción activos en una única pasada forward. Esta aproximación evita la generación autoregresiva completa y reduce la latencia a un solo paso de decodificación.

Con 1.728.801.536 parámetros y un footprint de aproximadamente 4 GB en BF16, está pensado para entornos con recursos limitados donde se necesita una capa de decisión rápida y reproducible, por ejemplo en pipelines de enrutamiento, clasificación de temas o resolución de preguntas de opción múltiple. La licencia lfm1.0 y el soporte exclusivo de inglés condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM3, clase Lfm3ForCausalLM) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M, Q4_0, NVFP4, IQ3_M, IQ3_XS, IQ2_XS, IQ1_M |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16); GGUF en repositorios complementarios |
| Pipeline | text-classification |
| Tamano del repositorio | 3.5 GB |
| Tamano del archivo de pesos | 3.457.635.840 bytes (3,22 GiB) |
| Tarea | choice (2-5 opciones), noul (probabilidad booleana), score (2-5 niveles ordenados) |
| Codigos de respuesta | A-E en token IDs 41-45 |
| Temperatura de calibracion | 2,27 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de la familia LFM3 de Liquid AI, y se ha ajustado mediante fine-tuning supervisado para la tarea de decisión estructurada. No se especifica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no reside en la arquitectura sino en el protocolo de inferencia: el modelo incorpora una configuración de decisión embebida (decision_config.json) con los códigos de respuesta mapeados a tokens concretos y una temperatura de calibración de 2,27, junto con una plantilla ChatML (chat_template.jinja) que desactiva el modo thinking por defecto mediante etiquetas think y un system prompt específico para decisiones.

El mecanismo de lectura es de una sola pasada: en lugar de generar texto, se leen los logits del siguiente token restringidos a los códigos de opción activos, lo que permite obtener probabilidades calibradas o una letra determinista con max_new_tokens=1 y do_sample=False. El repositorio incluye además generation_config.json con valores deterministas por defecto. Esta combinación de plantilla, system prompt y configuración de decisión hace que el modelo sea autocontenido: no requiere ingeniería de prompt externa para funcionar según el protocolo pplx-decider.

## Capacidades

- Clasificación de opción múltiple entre 2 y 5 alternativas (tarea choice), con etiquetas A-E.
- Estimación de probabilidad booleana (tarea noul) para decisiones sí/no.
- Asignación de puntuaciones en escalas ordenadas de 2 a 5 niveles (tarea score).
- Lectura de probabilidades calibradas en una única pasada forward sobre los logits de los códigos de opción.
- Generación determinista de una letra de respuesta (max_new_tokens=1, do_sample=False).
- Cumplimiento de formato del vocabulario completo del 100 % en modo greedy sin enmascaramiento de logits.
- Invariancia al orden de las opciones (simetría del 94,80 %), lo que reduce el sesgo posicional.
- Compatibilidad con el protocolo pplx-decider mediante prompts estructurados State / Question / Options.
- Soporte de plantilla ChatML con modo thinking desactivado por defecto.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de consultas en pipelines de atención al cliente: el modelo recibe el estado de la conversación y un conjunto de intenciones posibles (por ejemplo, facturación, soporte técnico, cancelación, información) y devuelve la etiqueta más probable en una sola pasada, lo que permite clasificar cada turno con latencia mínima.
- Clasificación temática de documentos: con la tarea choice sobre categorías predefinidas, se puede etiquetar contenido en dominios como los del benchmark (commonsense, ciencia, topics de DBpedia) sin necesidad de un clasificador adicional entrenado desde cero.
- Moderación binaria de contenido: la tarea noul permite obtener una probabilidad calibrada de que un texto cumpla o no una condición (por ejemplo, si es apto para publicación), aprovechando la desviación media absoluta de 0,0069 en empates a dos opciones.
- Puntuación de calidad o relevancia: la tarea score con 2 a 5 niveles ordenados sirve para asignar grados de relevancia en motores de búsqueda o de calidad en reseñas, con la ventaja de que la calibración permite umbralizar de forma estable.
- Preguntas de opción múltiple en evaluación automática: dado un enunciado y varias respuestas candidatas, el modelo selecciona la correcta en un solo paso, adecuado para sistemas de verificación o generación de exámenes.
- Decisión de siguiente acción en agentes ligeros: integrado como capa de decisión entre un conjunto acotado de herramientas o rutas, devuelve la opción elegida y su probabilidad para que el orquestador aplique lógica de fallback si la confianza es baja.
- Filtrado previo en pipelines de datos: clasificación rápida de grandes volúmenes de texto en categorías fijas antes de un procesamiento más costoso, gracias a su reducido footprint (desde 0,49 GB en GGUF Flash).

## Benchmarks y rendimiento

Evaluación de decisión en BF16 Safetensors (2-5 opciones):

| Metrica | Resultado |
|---|---|
| Precisión global 2-5 opciones | 87,65 % |
| Invariancia al orden de opciones (simetría) | 94,80 % |
| Desviación media absoluta en empate a 2 opciones (\|P(A) - 0,50\|) | 0,0069 (máx. 0,0412) |
| Cumplimiento de formato con vocabulario completo (greedy) | 100,00 % |

Benchmark multi-tema de 120 preguntas (3 temas × 4 recuentos de opciones × 10 preguntas, seed=42):

| Variante | Global (120) | Commonsense (40) | Science QA (40) | Topic Class. (40) | 2/3/4/5 opciones (%) | pp512 RTX 3060 (tok/s) | tg128 RTX 3060 (tok/s) |
|---|---|---|---|---|---|---|---|
| BF16 Safetensors | 85,00 % | 80,00 % | 80,00 % | 95,00 % | 80,0 / 86,7 / 83,3 / 90,0 | — | — |
| BF16 GGUF | 83,33 % | 75,00 % | 80,00 % | 95,00 % | 76,7 / 86,7 / 83,3 / 86,7 | 5858,30 | 89,49 |
| F16 GGUF | 82,50 % | 75,00 % | 80,00 % | 92,50 % | 73,3 / 86,7 / 83,3 / 86,7 | 8159,21 | 90,06 |
| Q8_0 GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3 / 90,0 / 80,0 / 86,7 | 9070,97 | 153,96 |
| Q4_K_M GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3 / 93,3 / 80,0 / 83,3 | 8271,76 | 222,59 |
| Q4_0 GGUF | 87,50 % | 80,00 % | 82,50 % | 100,00 % | 96,7 / 90,0 / 80,0 / 83,3 | 8518,36 | 241,67 |
| NVFP4 GGUF | 80,00 % | 75,00 % | 72,50 % | 92,50 % | 73,3 / 83,3 / 80,0 / 83,3 | 6425,91 | 157,81 |
| IQ3_M GGUF | 87,50 % | 85,00 % | 77,50 % | 100,00 % | 93,3 / 93,3 / 86,7 / 76,7 | 7959,34 | 202,70 |
| IQ3_XS GGUF | 89,17 % | 87,50 % | 80,00 % | 100,00 % | 96,7 / 93,3 / 86,7 / 80,0 | 8093,95 | 204,35 |
| Flash IQ3_XS GGUF | 87,50 % | 87,50 % | 75,00 % | 100,00 % | 96,7 / 93,3 / 86,7 / 73,3 | 8181,23 | 212,72 |
| Flash IQ2_XS GGUF | 76,67 % | 67,50 % | 62,50 % | 100,00 % | 83,3 / 76,7 / 83,3 / 63,3 | 6961,58 | 200,67 |
| Flash IQ1_M GGUF | 59,17 % | 55,00 % | 37,50 % | 85,00 % | 66,7 / 66,7 / 56,7 / 46,7 | 6902,32 | 237,75 |

Las velocidades se midieron en una NVIDIA GeForce RTX 3060 (12 GB) con llama-bench (-p 512,128 -n 128,32 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -r 3).

## Requisitos de hardware

- VRAM mínima en BF16 Safetensors: aproximadamente 4,0 GB (pesos de 3,22 GiB más unos 0,5 GB de caché KV y buffers del runtime).
- VRAM mínima en GGUF: entre 1,2 GB y 4,0 GB según la cuantización (BF16, F16, NVFP4, Q8_0 a IQ3_XS).
- VRAM mínima en Flash GGUF: entre 0,9 GB y 1,1 GB (IQ3_XS a IQ1_M).
- Cabe en GPUs de consumo: una RTX 3060 de 12 GB ejecuta todas las variantes; las Flash GGUF caben en GPUs con 2 GB o menos de VRAM.
- Despliegue: llama.cpp y Ollama para los artefactos GGUF; transformers con custom_code (Lfm3ForCausalLM) para el checkpoint safetensors. No se menciona soporte explícito de vLLM o TGI en la información disponible.
- Throughput medido en RTX 3060 con llama-bench: prefill pp512 entre 5.858 y 9.071 tok/s; generación tg128 entre 89,49 tok/s (BF16) y 241,67 tok/s (Q4_0).
- Latencia de decisión: al emplear max_new_tokens=1 o lectura directa de logits, la latencia efectiva es la de un único paso forward más el prefill del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto Decide | 1,73 B | no disponible | Clasificación/decisión estructurada (2-5 opciones) | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Generación de texto general | lfm1.0 | Hugging Face |
| Modelos de clasificación BERT de tamano similar | no disponible | no disponible | Clasificación de texto | variable | Hugging Face |

La información disponible no incluye resultados de benchmarks de modelos alternativos comparables en la misma tarea, por lo que no es posible establecer una comparación cuantitativa directa con competidores. El modelo base LFM3-1.7B comparte arquitectura y licencia, pero no está especializado en decisión estructurada, por lo que no es un sustituto directo sin fine-tuning.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado otros idiomas.
- No está diseñado para generación libre de texto: su uso previsto es la clasificación y decisión entre opciones acotadas.
- La licencia lfm1.0 (license: other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en producción.
- Riesgo de alucinación en la selección de opciones cuando la pregunta queda fuera de la distribución de entrenamiento; la calibración mitiga pero no elimina este riesgo.
- La precisión cae de forma notable en cuantizaciones agresivas: Flash IQ2_XS baja al 76,67 % global y Flash IQ1_M al 59,17 %, con un 37,50 % en Science QA, por lo que no se recomienda su uso por debajo de IQ3_XS en tareas sensibles.
- El sesgo posicional está reducido (simetría del 94,80 %) pero no es nulo; conviene aleatorizar el orden de las opciones en producción.
- No dispone de tool calling, capacidades de agente, visión ni audio.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de prompts largos.
- El modelo depende de una configuración de decisión embebida (códigos A-E en tokens 41-45 y temperatura 2,27); alterar estos parámetros sin recalibrar puede degradar las probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wolkyen/Pluto-Decide-Safetensors
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUFs principales: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Flash GGUFs: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Sitio del autor: https://wolkyen.com
- Dataset commonsense_qa: https://huggingface.co/datasets/tau/commonsense_qa
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset DBpedia 14: https://huggingface.co/datasets/fancyzhx/dbpedia_14
