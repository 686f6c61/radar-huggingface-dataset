# raihan-js/oblik

## Resumen

Oblik es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) entrenado desde cero por el usuario raihan-js y publicado en Hugging Face el 22 de diciembre de 2026. Su propuesta principal es bilingüe bengalí-inglés: combina 1.081 millones de parámetros totales con 417 millones activos por token gracias a un enrutado top-2 sobre 8 expertos más uno compartido, con 16 capas, dimensión de modelo 2048 y atención GQA de 16 cabezas de consulta y 4 de clave/valor.

El modelo se presenta como una base (no instruct) pensada para fine-tuning posterior, con especial interés en el ecosistema bengalí, donde los modelos abiertos con cobertura decente son escasos. El tokenizador BPE de 65.536 entradas se diseñó con objetivos explícitos de eficiencia por token (≤2,2 tokens por palabra en bengalí y ≤1,5 en inglés), lo que reduce el coste de inferencia en bengalí frente a tokenizadores sesgados al inglés. La ventana de contexto es de 4.096 tokens.

Es relevante ahora porque demuestra que es posible entrenar un MoE bilingüe de escala pequeña con presupuesto reducido (0,603 mil millones de tokens) y publicarlo bajo Apache 2.0, lo que facilita experimentación académica y derivaciones industriales. No obstante, el propio autor reconoce que la evaluación sigue pendiente y que el modelo es un borrador de versión v1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (top-2 de 8 expertos enrutados + 1 experto compartido), 16 capas, d_model 2048, GQA 16q/4kv |
| Parámetros totales | 1.081.378.816 (verificado por el autor) |
| Parámetros activos | 417M (excluyendo embeddings y cabeza de salida) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en bf16, por lo que son convertibles a formatos estándar (no confirmado por el autor) |
| Idiomas soportados | Bengalí e inglés |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Oblik es un transformer causal con bloques de mezcla de expertos (MoE). Cada bloque enruta cada token a los dos mejores de ocho expertos más un experto compartido siempre activo, lo que reduce el coste de cómputo por token a aproximadamente el 38,6 % del de un modelo denso equivalente (417M activos sobre 1.081M totales). Usa atención con query grouping (GQA) de 16 cabezas de consulta y 4 de clave/valor, 16 capas y dimensión de modelo 2048. El tokenizador es BPE con vocabulario de 65.536 entradas, calibrado para no penalizar el bengalí.

El entrenamiento se realizó desde cero con 2.300 pasos de 262.144 tokens por paso, totalizando 0,603 mil millones de tokens. La mezcla de datos fue 40 % bengalí, 50 % inglés y 10 % código y matemáticas, con un suelo del 25 % de bengalí. Las fuentes incluyen Common Crawl WET (bengalí e inglés), Wikipedia en bengalí, corpus públicos de noticias bengalíes de Hugging Face y una porción de código y matemáticas de licencias permisivas. El autor declara explícitamente que no incluyó datos de PII ni de NID (documento nacional de identidad de Bangladés) y que una eventual edición gubernamental sería un derivado separado con RAG, sin datos crudos de NID en los pesos. La model card no menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base.

## Capacidades

- Generación de texto en bengalí e inglés en modo base (continuación de texto sin formato conversacional).
- Razonamiento básico y generación de código y matemáticas, limitado por la porción del 10 % en el corpus de entrenamiento.
- Tokenizador eficiente en bengalí: ≤2,2 tokens por palabra según la comprobación declarada por el autor.
- Base para fine-tuning con LoRA, según la guía `finetune/LORA_GUIDE.md` mencionada en la model card.
- No dispone de modo conversacional, tool calling, agentes, visión, audio ni modo thinking en la versión publicada.
- No se ha aplicado ajuste de seguridad (safety tuning) en v1.

## Casos de uso

- Fine-tuning para atención al cliente en bengalí: el modelo puede adaptarse con LoRA a dominios de soporte y gestionar conversaciones de hasta 4.096 tokens, útil en mercados donde los modelos abiertos con bengalí decente son escasos.
- Generación de resúmenes de noticias bengalíes: dado que el corpus incluye noticias y Wikipedia en bengalí, el modelo puede ajustarse para resumir artículos con una ventana suficiente para piezas periodísticas típicas.
- Clasificación y etiquetado de texto bilingüe: puede emplearse como extractor de representaciones o ajustarse para tareas de moderación y clasificación en bengalí e inglés.
- Educación y traducción asistida: como base para fine-tuning en tareas de traducción inglés-bengalí o generación de explicaciones didácticas, aprovechando el vocabulario BPE equilibrado.
- Prototipado académico de arquitecturas MoE: con 1.081M parámetros y un script de verificación (`model/oblik_model.py`), es un caso de estudio manejable para investigar enrutado de expertos en modelos multilingües pequeños.
- Base para derivados gubernamentales o sectoriales: el autor propone una edición derivada con RAG para Administración pública en Bangladés, siempre que los datos sensibles se gestionen fuera de los pesos.
- Generación de código y expresiones matemáticas en contextos bilingües: la porción de código y matemáticas permite ajustar el modelo para asistentes de programación sencillos, aunque con expectativas moderadas dado el tamaño.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con los campos sin rellenar (marcados con guiones). No se han publicado resultados de benchmarks en la información disponible. Los objetivos declarados por el autor son superar a SmolLM2-360M en bengalí y quedar dentro del 10 % relativo de Qwen3-0.6B en agregado, pero son objetivos, no mediciones.

| Benchmark | Oblik | SmolLM2-360M | Qwen3-0.6B |
|---|---|---|---|
| Held-out val loss (bengalí) | — | — | — |
| Held-out val loss (inglés) | — | — | — |
| Belebele-Bangla (few-shot) | — | — | — |
| FLORES-200 bn (chrF) | — | — | — |
| Custom Bengali QA (~200 preguntas) | — | — | — |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,2 GB de pesos más overhead de activaciones y KV cache para 4.096 tokens (estimación orientativa; no publicada por el autor).
- En cuantización de 4 bits (si se convierte a GGUF, no confirmado por el autor): el modelo cabría en torno a 0,6-0,8 GB, apto para GPUs consumer de gama media.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 (RTX 3060, RTX 4060, RTX 4090) o incluso CPU con llama.cpp si se convierte a GGUF. Para entrenamiento o fine-tuning con LoRA, se recomienda al menos 12-16 GB de VRAM.
- Opciones de despliegue: el repositorio no especifica soporte para vLLM, llama.cpp, Ollama ni TGI; al publicarse en safetensors y con arquitectura MoE personalizada, la integración requeriría adaptar el código del modelo (`model/oblik_model.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oblik (raihan-js) | 1.081M totales / 417M activos (MoE) | 4.096 | Apache 2.0 | Hugging Face, autor individual |
| SmolLM2-360M | 360M densos | 8.192 (según su model card pública) | Apache 2.0 | Hugging Face, Hugging Face |
| Qwen3-0.6B | 0,6B densos | 32.768 (según su model card pública) | Apache 2.0 | Hugging Face, Alibaba |
| BanglaLM / modelos bengalíes abiertos | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

Los datos de SmolLM2-360M y Qwen3-0.6B provienen de sus fichas públicas y se incluyen solo como referencia de categoría; no hay mediciones comparativas con Oblik publicadas. La ventaja diferencial de Oblik es la combinación de arquitectura MoE con foco explícito en bengalí y tokenizador calibrado, frente a modelos densos generalistas.

## Limitaciones y advertencias

- Modelo base: no está ajustado para conversación ni instrucciones; el comportamiento de chat requiere fine-tuning.
- Entrenado con solo 0,603 mil millones de tokens, muy por debajo de lo habitual en modelos de 1B, lo que limita cobertura factual y fluidez.
- Ventana de contexto de 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Calidad en bengalí limitada por la escasez de datos web de calidad en ese idioma.
- Sin ajuste de seguridad: riesgos de sesgos y salidas inapropiadas; los responsables del despliegue deben aplicar filtros y fine-tuning de alineación.
- Riesgo de alucinación elevado por tamaño y presupuesto de entrenamiento reducidos.
- La evaluación no se ha completado; no hay evidencia publicada de rendimiento frente a los modelos de referencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio declara un tamaño de 2,2 GB frente a pesos en bf16 de ~2,16 GB (1.081M × 2 bytes), consistente, pero conviene verificar que no haya ficheros adicionales no documentados.
- La model card está marcada como borrador (draft) y varios apartados quedan por completar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raihan-js/oblik
- Referencia a la guía de fine-tuning: `finetune/LORA_GUIDE.md` (dentro del repositorio)
- Referencia a la procedencia de datos: `data/mixed/provenance.jsonl` (dentro del repositorio)
- Referencia al script de verificación: `model/oblik_model.py` (dentro del repositorio)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
