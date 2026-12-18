# Srija9632/adaption_indian_civil_case_extraction

## Resumen

PARISIMA Limitation Reader 4B es un adaptador LoRA publicado por Srija9632 (proyecto PARISIMA) sobre el modelo base Qwen/Qwen3.5-4B. Su tarea concreta es leer la descripción en lenguaje natural de un litigio civil indio (en inglés o en una de seis lenguas indias) y extraer un fichero de caso estructurado en JSON con el procedimiento, el artículo de la Schedule de la Limitation Act de 1963 aplicable, el evento que inicia el cómputo del plazo, los eventos que lo pausan o reinician, las fechas relevantes y los hechos que faltan.

El adaptador no calcula plazos: esa parte la resuelve un motor determinista externo (PARISIMA Reckoner) que implementa 16 artículos de la Schedule, las secciones 3 a 19 y la orden COVID-19 del Tribunal Supremo de la India. Un "grounding guard" comprueba antes que las fechas y el tribunal citados aparecen realmente en las palabras del cliente. El modelo está pensado para un flujo híbrido: el LLM lee y estructura, el motor cuenta.

Es relevante porque demuestra que un adaptador pequeño (LoRA r=64 sobre un 4B, repo de 0,4 GB) entrenado con datos sintéticos generados "structure first" puede superar ampliamente a modelos hospedados mucho mayores en una tarea legal acotada: 94,3% de acierto exacto en el último día de plazo frente al 58,2% del mejor de nueve modelos grandes evaluados en el mismo conjunto de 299 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=64, alpha=128) sobre Qwen/Qwen3.5-4B (clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; existe una version GGUF de 4 bits en el repo `Srija9632/parisima-reader-4b-GGUF` |
| Idiomas soportados | Inglés, hindi, marathi, tamil, telugu, kannada y bengalí (la metadata de HF solo declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (librería `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 entrenado mediante instruction tuning con Adaption AutoScientist sobre el modelo base Qwen/Qwen3.5-4B. La tarea es de extracción de información estructurada: dada una narración libre de un cliente, producir un JSON con campos legales normalizados.

Los datos de entrenamiento son 1.390 casos sintéticos construidos con enfoque "structure first": el Reckoner determinista generó primero el fichero de caso y su etiqueta, y después Qwen3.5-397B en Adaption redactó la narración del cliente a partir de ese fichero. Cada fecha de cada narración se verificó carácter a carácter contra el fichero de caso. No hay personas reales en los datos. Las reescrituras de Adaption Adaptive Data se descartaron porque alteraban o borraban el artículo legal en el 34% de las filas (473 de 1.390). Se realizó una auditoría de descontaminación completa de las 3.317 filas publicadas frente a los 299 casos de test: 0 cuentas idénticas y ninguna con más del 20% de sus 8-gramas de palabras en el conjunto de test.

No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, ni detalles del dataset de preentrenamiento del modelo base.

## Capacidades

- Extracción de información legal estructurada: genera un fichero de caso en JSON con procedimiento, artículo de la Schedule de la Limitation Act de 1963, evento de inicio del cómputo, eventos de pausa o reinicio (reconocimientos firmados, pagos parciales, tiempo en tribunal incorrecto, tiempo de copia certificada, discapacidad legal), fecha de presentación, fecha de referencia y hechos faltantes.
- Generación de texto conversacional (pipeline `text-generation`).
- Soporte multilingüe en inglés, hindi, marathi, tamil, telugu, kannada y bengalí según la model card.
- No calcula plazos: delega el cómputo en el motor determinista PARISIMA Reckoner.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Evaluación de admisibilidad de demandas civiles: el adaptador lee la descripción del cliente y extrae el artículo de la Limitation Act y el evento que inicia el plazo; el Reckoner calcula el último día y el sistema responde si la acción está dentro de plazo.
- Asistencia a abogados en despachos pequeños: el modelo estructura la narración del cliente en un fichero JSON que el abogado revisa antes de decidir la estrategia procesal, con el grounding guard marcando fechas no verificables.
- Atención al público en lenguas indias: al cubrir inglés, hindi, marathi, tamil, telugu, kannada y bengalí, permite atender consultas de usuarios que describen su disputa en su lengua materna.
- Sistemas de triaje legal: integrado en un pipeline que clasifica consultas entrantes y las deriva a abogado o a respuesta automática según si faltan fechas o hechos.
- Detección de hechos faltantes: el campo de hechos faltantes del JSON permite al sistema pedir al usuario la información que falta en lugar de inventar una fecha.
- Auditoría de calidad de expedientes: comparar el fichero extraído por el modelo con el expediente real para detectar discrepancias en fechas o artículos.
- Investigación en extracción de información legal multilingüe: el adaptador y los datasets publicados (PARISIMA-Bench y los datos de entrenamiento) sirven como referencia reproducible para tareas de extracción estructurada en derecho civil indio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los 299 casos de PARISIMA-Bench (Kaggle T4, decodificación greedy):

| Modelo | Último día exacto | Intervalo 95% | JSON válido | Artículo correcto | Errores peligrosos | Segundos por caso |
|---|---|---|---|---|---|---|
| Qwen3.5-4B base (sin entrenar) | 0,0% | 0,0 a 1,3 | 96,7% | 1,7% | 0 | 12,53 |
| PARISIMA 4B, verified 1.390 | 94,3% | 91,1 a 96,4 | 100,0% | 93,3% | 0 | 7,15 |
| PARISIMA 4B, verified 1.927 | 99,7% | 98,1 a 99,9 | 100,0% | 99,3% | 0 | 7,11 |
| Ablación: reescrituras Adaptive Data | 50,2% | 44,5 a 55,8 | 100,0% | 50,5% | 1 | 11,03 |

Otras medidas publicadas:

| Medida | Resultado |
|---|---|
| Último día exacto, 49 cuentas (7 por idioma), GGUF de 4 bits en CPU de 4 hilos | 95,9% (mejor de 9 modelos grandes hospedados: 59,2%) |
| Artículo correcto / JSON válido (mismas 49) | 91,8% / 100% |
| Errores peligrosos (plazo posterior al que permite la ley) | 0 |
| Con grounding guard | 46 de 46 respuestas correctas, 3 retenidas para abogado (116(a) vs 116(b)) |
| Win rate de AutoScientist frente al modelo base | 68,6% (59 victorias, 13 derrotas, 52 empates en 124 filas held-out) |
| Base vs entrenado en los 299 casos, McNemar exacto | 282 casos corregidos, 0 rotos (p = 2,6e-85) |

El mejor de nueve modelos grandes hospedados en los mismos 299 casos fue DeepSeek V4 Flash con 58,2%. Con el grounding guard, el modelo de 1.927 filas dio 258 plazos y los 258 fueron correctos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B, por lo que en bf16 ronda los 8-10 GB y en 4 bits aproximadamente 2,5-3 GB.
- GPU recomendadas: no se especifican; los benchmarks se ejecutaron en Kaggle T4.
- Cabe en GPU de consumo: la model card reporta ejecución en CPU de 4 hilos con GGUF de 4 bits, por lo que cabe en GPUs de consumo con cuantización.
- Opciones de despliegue: PEFT + transformers (código de ejemplo en la model card), GGUF mediante llama.cpp u Ollama (repo `Srija9632/parisima-reader-4b-GGUF`). No se documenta vLLM ni TGI.
- Latencia y throughput: 7,15 segundos por caso en T4 con decodificación greedy; 12,53 segundos para el modelo base sin entrenar en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Último día exacto (299 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA 4B (este adaptador, 1.390 filas) | 4B base + LoRA | No disponible | 94,3% | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| PARISIMA 4B (1.927 filas, versión recomendada) | 4B base + LoRA | No disponible | 99,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base sin entrenar | 4B | No disponible | 0,0% | Apache 2.0 (según el adaptador) | Hugging Face |
| DeepSeek V4 Flash (mejor de 9 hospedados) | No disponible | No disponible | 58,2% | No disponible | Hospedado |

La model card recomienda usar la versión de 1.927 filas (`Srija9632/adaption_indian_civil_dispute_extract`), que obtiene 99,7% frente al 94,3% de este adaptador.

## Limitaciones y advertencias

- El adaptador no calcula plazos por sí mismo; requiere el motor determinista PARISIMA Reckoner para producir un último día de plazo.
- El grounding guard es una pieza externa del sistema; sin él, el modelo puede citar fechas o tribunales que no aparecen en las palabras del cliente.
- La metadata de Hugging Face declara solo `en` como idioma, aunque la model card lista siete; conviene verificar el comportamiento en las lenguas indias declaradas.
- Los datos de entrenamiento son sintéticos; no se ha evaluado con casos reales de clientes.
- Existe una versión posterior con mejor rendimiento (99,7% frente a 94,3%); este adaptador está superado por ella.
- No hay información sobre sesgos, riesgo de alucinación fuera del dominio legal, ni sobre el comportamiento con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el uso en producción legal exige revisión humana: la propia model card retiene casos para un abogado cuando el grounding guard detecta ambigüedad (por ejemplo, 116(a) frente a 116(b)).
- No se documentan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Srija9632/adaption_indian_civil_case_extraction
- Repositorio GitHub: https://github.com/SrijaMalhar/PARISIMA
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- GGUF offline: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Dataset PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Datos de entrenamiento: https://huggingface.co/datasets/Srija9632/adaption-indian-civil-case-extraction
- Versión recomendada (1.927 filas): https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Tablas de resultados: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/headtohead_summary.md
- Auditoría de descontaminación: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/decontamination_audit.md
- Notebook de benchmark: https://www.kaggle.com/code/srijamalhar/parisima-headtohead-benchmark
