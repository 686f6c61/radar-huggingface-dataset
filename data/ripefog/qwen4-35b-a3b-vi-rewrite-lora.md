# Ripefog/qwen4-35b-a3b-vi-rewrite-lora

## Resumen

El modelo `Ripefog/qwen4-35b-a3b-vi-rewrite-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Ripefog sobre el checkpoint base `Qwen/Qwen4-35B-A3B-FP8` de Qwen. Su propósito es muy concreto: reescribir y corregir texto en vietnamita que llega con ruido (erratas, falta de diacríticos, jerga de internet o teencode, fugas de telex y confusiones ortográficas) y devolver una versión limpia que preserve el contenido, las cifras, los nombres propios y la terminología de dominio. No es un modelo generalista, sino un adaptador de tarea.

El adaptador se ha entrenado con Unsloth sobre las proyecciones de atención del modelo base, manteniendo congelados los expertos, el router y los embeddings, lo que resulta en solo 14,25 millones de parámetros entrenables. El entrenamiento se hizo en dos fases (Stage A y Stage B) con un total de 250K pares SFT en la fase final, sobre una única GPU RTX PRO 6000 de 96 GB y con `max_seq_length` de 1024.

Es relevante para equipos que trabajen con datos en vietnamita procedentes de canales ruidosos (ASR, chats de atención al cliente, CRM, formularios) y necesiten un paso de normalización previo a otros procesos. La licencia Apache 2.0 y su naturaleza de adaptador PEFT facilitan su integración sobre el modelo base sin redistribuir pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido con capas de atención completa y capas Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 14,25 M entrenables en el adaptador (r=16, alpha=32); el modelo base no se redistribuye |
| Parametros activos | no disponible (el modelo base es A3B, pero el adaptador no especifica el desglose de activos) |
| Longitud de contexto | 1024 tokens (`max_seq_length` de entrenamiento); el contexto del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el base referenciado es FP8 |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente sobre las proyecciones de atención: `q/k/v/o` en las capas de atención completa y `in_proj_qkv`, `in_proj_z` y `out_proj` en las capas Gated DeltaNet del modelo base. Los expertos, el router y los embeddings permanecen congelados, lo que limita la huella del adaptador a 14,25 M de parámetros y a un repositorio de 0,1 GB. El cómputo se realizó en bf16 sobre el checkpoint FP8 del modelo base.

El entrenamiento se estructuró en dos etapas. La Stage A usó 145K pares (corrección general más pares de identidad) durante una época con learning rate 1e-4 y scheduler coseno. La Stage B se inicializó desde la Stage A y empleó la mezcla SFT completa de 250K pares (general, dominio sintético e identidad) durante una época con learning rate 5e-5 y scheduler coseno. Se usó packing y `max_seq_length` de 1024, todo sobre una única RTX PRO 6000 de 96 GB. No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Corrección ortográfica y normalización de texto en vietnamita: corrige erratas, restaura diacríticos ausentes y resuelve confusiones entre caracteres.
- Normalización de teencode, telex y jerga de internet a vietnamita estándar.
- Preservación de contenido: mantiene cifras, nombres propios y términos de dominio según los conjuntos de evaluación (preservación de números del 100% en la mayoría de tests).
- Reescritura de dominio en áreas concretas: noticias generales, ventas/atención al cliente, telecomunicaciones, economía, finanzas, salud y legal.
- Comportamiento de identidad: no sobrecorrige texto ya correcto (0,0% de sobrecorrección en el conjunto de identidad).
- Salida controlada: devuelve únicamente el texto corregido, sin explicaciones, si se usa el mensaje de sistema de entrenamiento y se desactiva el modo thinking.
- No soporta tool calling, agentes ni multimodalidad según la información disponible; es un adaptador de tarea única.

## Casos de uso

- Normalización de transcripciones ASR en vietnamita: antes de indexar o analizar audio transcrito, el adaptador limpia erratas y confusiones; no obstante, el propio autor indica que el conjunto ASR está fuera de alcance, por lo que su uso aquí debe validarse empíricamente.
- Preprocesado de tickets de atención al cliente: los mensajes de chat con teencode y faltas de diacríticos se normalizan antes de pasarlos a un clasificador o a un sistema de respuesta, mejorando la calidad de las siguientes etapas.
- Limpieza de datos de CRM y formularios: campos de texto libre introducidos por usuarios se reescriben a vietnamita estándar para facilitar la deduplicación y el análisis.
- Normalización de corpus para entrenamiento: textos de noticias, foros o redes sociales se corrigen antes de usarse como datos de entrenamiento de otros modelos en vietnamita.
- Procesado de documentos legales y financieros: el adaptador mantiene terminología y cifras (term accuracy de 0,989 en legal y 0,993 en finanzas), lo que lo hace apto para pipelines de extracción sobre documentos sensibles a números.
- Estandarización de textos de salud y telecomunicaciones: normalización de notas o comunicaciones con terminología específica, con precisión de términos de 0,995 y 1,000 respectivamente en los conjuntos de evaluación.
- Integración en pipelines de CI/CD de datos: servir con vLLM `--enable-lora` para procesar lotes de texto como paso previo a tareas de NLP posteriores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los primeros 200 elementos de cada conjunto de test (test_v2 auditado por etiquetas):

| Test | F0.5 | Precisión | Recall | Preservación de números | Precisión de términos |
|---|---|---|---|---|---|
| asr | 0,082 | 0,272 | 0,022 | 0,707 | - |
| chung | 0,928 | 0,931 | 0,917 | 1,000 | - |
| identity | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| kinh_te | 0,948 | 0,949 | 0,944 | 1,000 | 1,000 |
| owennn | 0,947 | 0,948 | 0,945 | 1,000 | - |
| phap_ly | 0,936 | 0,938 | 0,928 | 1,000 | 0,989 |
| sales | 0,968 | 0,974 | 0,948 | 1,000 | 1,000 |
| tai_chinh | 0,975 | 0,976 | 0,974 | 1,000 | 0,993 |
| vsec | 0,877 | 0,890 | 0,827 | 1,000 | - |
| y_te | 0,947 | 0,949 | 0,940 | 1,000 | 0,995 |

Sobrecorrección sobre texto ya correcto (conjunto identity): 0,0%. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el requisito real viene del modelo base `Qwen4-35B-A3B-FP8`, que debe cargarse completo.
- Al ser un modelo base de 35B con mezcla de expertos, la inferencia en FP8 requiere del orden de decenas de GB de VRAM; no se dispone de cifras exactas en la información proporcionada.
- El entrenamiento se realizó en una RTX PRO 6000 de 96 GB; para inferencia en consumer GPU no se dispone de datos de viabilidad.
- Despliegue recomendado por el autor: PEFT sobre el modelo base o vLLM con `--enable-lora`.
- No se dispone de datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un adaptador LoRA de tarea específica para vietnamita y no de un modelo generalista, por lo que la comparación directa con otros adaptadores requeriría datos que no están disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ripefog/qwen4-35b-a3b-vi-rewrite-lora | 14,25 M (adaptador) | 1024 (entrenamiento) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto ASR está explícitamente fuera de alcance: F0.5 de 0,082 y recall de 0,022 indican que el adaptador no corrige bien transcripciones con errores de reconocimiento de voz.
- El contexto de entrenamiento es de solo 1024 tokens; textos más largos deben trocearse, lo que puede afectar a la coherencia entre fragmentos.
- Solo soporta vietnamita; no se ha entrenado para otros idiomas.
- Depende del mensaje de sistema exacto de entrenamiento y del modo thinking desactivado; usar otro formato puede degradar la salida.
- Riesgo de alucinación inherente al modelo base; aunque el adaptador preserva números y términos en los tests publicados, no hay garantía en dominios no cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen4-35B-A3B-FP8` tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- No se han publicado sesgos conocidos ni evaluaciones de robustez más allá de los conjuntos de test del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Ripefog/qwen4-35b-a3b-vi-rewrite-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (librería): https://github.com/huggingface/peft
- vLLM (servido con LoRA): https://github.com/vllm-project/vllm
