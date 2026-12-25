# Tamarillo/ai-text-forensics-guard-small

## Resumen

Tamarillo/ai-text-forensics-guard-small es un clasificador de texto especializado en la deteccion forense de contenido generado por IA y de texto humanizado ("humanizer defense"). Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. Se basa en el modelo jhu-clsp/mmBERT-small, un transformer encoder moderno de 140.642.306 parametros, y resuelve el problema de distinguir prosa humana de prosa sintetica en entornos multilingues, incluyendo textos que han pasado por parafraseadores o humanizadores que intentan evadir detectores.

Su relevancia actual radica en que cubre 10 idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh) con una ventana de entrenamiento de 2.048 tokens (hasta 8K nativos), un coste computacional muy bajo (25,19 ms en CPU con 64 tokens en INT8) y un peso de 255,9 MB en ONNX cuantizado, lo que permite ejecutarlo en servidor, sidecar CPU o incluso en navegador via Transformers.js/WASM. No requiere `trust_remote_code` y esta publicado como text-classification en el Hub.

La ficha se apoya en los datos declarados por el autor en la model card y en el model-index; no se han encontrado resultados de benchmarks independientes ni cobertura externa en la busqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: jhu-clsp/mmBERT-small), clasificacion de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; hasta 8K nativos del backbone |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); pesos safetensors en precision original |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incl. `onnx/model_quantized.onnx`), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de secuencias construido sobre jhu-clsp/mmBERT-small, un backbone encoder multilingue de la familia ModernBERT (140,6M de parametros). El pipeline es `text-classification` y la salida es una probabilidad `p(ai_generated)` con umbral por defecto 0,5; la model card muestra tambien una salida auxiliar `temperature` en el SDK `tamarillo-guardrails`. El autor indica que la inferencia en PyTorch con `attn_implementation="eager"` reproduce los logits de la version ONNX, lo que facilita la paridad entre entornos.

El entrenamiento se apoya en una mezcla de datasets propios y publicos: `Tamarillo/multilingual-ai-text-forensics-2026`, `Tamarillo/ai-text-forensics-2026`, `yaful/MAGE`, `liamdugan/raid`, `ChristophSchuhmann/essays-with-instructions`, `allenai/c4` y `wikimedia/wikipedia`. La model card destaca objetivos de "humanizer-defense" (deteccion de texto pasado por parafraseadores) y evaluacion out-of-distribution (OOD) sobre modelos, dominios y ataques no vistos. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplico RLHF/DPO (no aplica en un encoder de clasificacion). Como rasgo tecnico destacable, el modelo se distribuye con un checkpoint ONNX cuantizado a INT8 (Gather-INT8) de 255,9 MB que rinde en CPU en 25,19 ms para 64 tokens.

## Capacidades

- Clasificacion binaria de texto: `ai_generated` frente a `human`, con probabilidad continua y umbral configurable.
- Deteccion multilingue en 10 idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Defensa frente a "humanizers" y parafraseadores que reescriben texto sintetico para evadir detectores.
- Manejo de contextos largos: 2.048 tokens entrenados y hasta 8K nativos del backbone.
- Evaluacion OOD (out-of-distribution) frente a modelos, dominios y ataques no vistos durante el entrenamiento.
- Inferencia en CPU, servidor, sidecar ONNX y navegador via Transformers.js/WASM.
- Integracion con el SDK `tamarillo-guardrails` (backend ONNX) y con `transformers` (`AutoModelForSequenceClassification`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Moderacion de contenido en plataformas educativas y editoriales: clasificar envios de usuarios para marcar posibles textos generados por IA antes de revision humana, aprovechando la cobertura de 10 idiomas y la baja latencia en CPU (25,19 ms para 64 tokens en INT8).
- Deteccion de fraude academico en ensayos y trabajos: el modelo ha sido evaluado especificamente contra textos de hablantes no nativos (IELTS ESL) con una tasa de falsos positivos del 10 % a umbral 0,50, lo que permite calibrar el umbral segun el riesgo de acusacion erronea.
- Filtrado de resenas y opiniones generadas automaticamente en comercio electronico: ejecutado como sidecar ONNX en CPU junto al servicio de ingesta, con un peso de 255,9 MB y sin necesidad de GPU.
- Deteccion en el navegador de texto pegado en formularios: mediante Transformers.js/WASM (demo publica en el Space `Tamarillo/ai-text-forensics-guard-demo`) se puede avisar al usuario antes de enviar un texto sospechoso sin enviar el contenido a un servidor.
- Analisis forense de documentos en investigacion periodistica: clasificar lotes de articulos o comunicados en varios idiomas y priorizar los casos con mayor probabilidad de sinteticidad para revision manual.
- Defensa frente a "humanizers" en pipelines de confianza y seguridad: el modelo esta entrenado explicitamente contra ataques de humanizacion (incluida la suite "Phi-4 EN Humanizer" en la evaluacion OOD-6), por lo que sirve como capa adicional en sistemas de deteccion de abuso.
- Enrutado de contenido en pipelines de datos: usar la probabilidad como señal para etiquetar o descartar documentos sinteticos antes de alimentar un corpus de entrenamiento o un indice de busqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea / suite | Metrica | Valor |
|---|---|---|
| External Multilingual OOD Pair (SemEval-2024 Task 8 ML Test + Human_vs_AI_Portuguese, n=3.400) | ROC-AUC medio | 0,9178 |
| External Multilingual OOD Pair | F1@0,50 medio | 0,7885 |
| English OOD-6 Mean (RAID unseen models/domains/attacks/long + dmitva + Phi-4 EN Humanizer) | ROC-AUC medio | 0,9752 |
| IELTS ESL Non-Native Human FPR@0,50 | FPR (menor es mejor) | 0,1000 |

La model card cita ademas un AUC de 0,980 en SemEval-2024 ML y 0,975 en English OOD-6. No se han publicado en la informacion disponible resultados de benchmarks independientes ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ONNX INT8 pesa 255,9 MB, por lo que el consumo de memoria en CPU o GPU es del orden de cientos de MB mas las activaciones.
- GPU recomendadas: no se especifican; al ser un encoder de 140,6M de parametros, cualquier GPU consumer (por ejemplo RTX 3060 o superior) es sobrada, y el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU y en navegador via WASM.
- Opciones de despliegue: `tamarillo-guardrails[onnx]` (backend ONNX), `transformers>=4.48.0` con PyTorch (`attn_implementation="eager"`), ONNX Runtime directo, Transformers.js/WASM y text-embeddings-inference segun los tags del Hub.
- Latencia y throughput: 25,19 ms en CPU con 64 tokens en INT8 (dato del autor); no se ha publicado throughput para lotes grandes ni para GPU.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables con datos verificables para esta categoria (detectores multilingues de texto IA con defensa frente a humanizers). Los tags del Hub mencionan `mmbert`, `modernbert` y `transformers.js`, pero no se aportan resultados de terceros. Por tanto, la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de falsos positivos en textos humanos de hablantes no nativos: la propia model card reporta un FPR del 10 % en IELTS ESL a umbral 0,50, lo que desaconseja usar el umbral por defecto para acusaciones de fraude sin revision humana.
- La ventana de entrenamiento es de 2.048 tokens; aunque el backbone soporta hasta 8K nativos, el comportamiento mas alla de 2.048 tokens no esta garantizado.
- Cobertura limitada a 10 idiomas; el rendimiento en otros idiomas no esta documentado.
- Riesgo de evasion: los humanizadores y parafraseadores evolucionan, y el modelo puede degradarse frente a ataques no representados en el entrenamiento.
- Sesgos potenciales derivados de los corpus de entrenamiento (C4, Wikipedia, RAID, MAGE, essays-with-instructions); no se detalla un analisis de sesgos por dominio o variedad dialectal.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (RAID, MAGE, C4, Wikipedia) si se redistribuye el modelo o se usa en productos regulados.
- No es un modelo generativo y no debe usarse para tareas distintas de la clasificacion binaria de texto.
- La ficha se basa en metadatos y model card; no se ha encontrado documentacion externa ni evaluaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- SDK Python en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados: https://huggingface.co/datasets/Tamarillo/multilingual-ai-text-forensics-2026, https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026, https://huggingface.co/datasets/yaful/MAGE, https://huggingface.co/datasets/liamdugan/raid, https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions, https://huggingface.co/datasets/allenai/c4, https://huggingface.co/datasets/wikimedia/wikipedia
