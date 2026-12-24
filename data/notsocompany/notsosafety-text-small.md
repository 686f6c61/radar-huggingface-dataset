# NotSoCompany/notsosafety-text-small

## Resumen

NotSoSafety text, small (v0.11-preview) es un codificador multilingüe de moderación de contenido y censura de texto, publicado por NotSoCompany. Se presenta como un clasificador multi-etiqueta de 19 categorías con una cabeza adicional de censura de "span" en 17 idiomas, capaz de ejecutarse en CPU en menos de 10 ms por mensaje. Está construido sobre el encoder jhu-clsp/mmBERT-small (140,5 millones de parámetros totales, aproximadamente 42 millones no pertenecientes al embedding, ventana de contexto de 8.192 tokens) y fue destilado a partir de NotSoCompany/notsosafety-text-base.

La relevancia práctica del modelo radica en su relación entre precisión y coste computacional: según la model card, alcanza un 0,8738 de AUROC medio y un 0,8556 de AP medio en 10 conjuntos de evaluación ocultos (57.796 filas), situándose por encima de modelos de moderación de 0,6B a 8B parámetros como Qwen3Guard-Gen-8B, Llama-3.1-Nemotron-Safety-Guard-8B-v3, Llama-Guard-3-1B o ShieldGemma-2B, con latencias de milisegundos en CPU y sin necesidad de GPU.

El entrenamiento se ha realizado en modo clean-room exclusivamente sobre el conjunto NotSoCompany/notsosafety-dataset-text, sin datos de usuarios en producción ni solapamiento con los conjuntos de evaluación. La versión es una vista previa (v0.11-preview) con licencia Apache-2.0 para los pesos propios y MIT para el encoder base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small de jhu-clsp) con cabezas de clasificación multi-etiqueta (19 etiquetas) y de censura de spans |
| Parametros totales | 140.515.622 (140,5 M); 42 M no pertenecientes a embedding según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del encoder base) |
| Tipos de cuantizacion | FP32 (536,6 MB), FP16 (268,8 MB), INT8 (418,0 MB), en formato ONNX; safetensors también presente en el repo |
| Idiomas soportados | 17: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi |
| Licencia | Apache-2.0 (pesos, loader y umbrales propios); encoder base jhu-clsp/mmBERT-small bajo MIT |
| Formato de pesos | ONNX (fp32, fp16, int8) y safetensors |

## Arquitectura y entrenamiento

El modelo emplea el encoder jhu-clsp/mmBERT-small como columna vertebral y añade dos cabezas: una cabeza de clasificación multi-etiqueta de 19 etiquetas para moderación de contenido y una cabeza de censura de spans (`span_head/`, con configuración `dropout_10`) que detecta y elimina fragmentos ofensivos en 17 idiomas en una sola pasada. Se distribuye en cuatro artefactos ONNX (fp32, fp16, int8 y una variante int8 que incluye la cabeza de censura), con verificaciones de paridad frente a PyTorch cuantificadas en el README: `max_abs` de 1,3e-6 para fp32 y discrepancias de probabilidades de 4,6e-6 y de spans de 6,7e-5 para la variante int8 con censura.

El proceso de entrenamiento consiste en destilación desde NotSoCompany/notsosafety-text-base (v0.11-preview) sobre el conjunto clean-room NotSoCompany/notsosafety-dataset-text, sin envíos de usuarios en producción ni solapamiento con los conjuntos de evaluación. La model card no detalla el número total de tokens, la composición del dataset ni si se aplicó RLHF o DPO; estos datos figuran como no disponibles. Tampoco se describe el uso de técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación multi-etiqueta de contenido en 19 categorías de seguridad (moderación de texto).
- Censura neural de spans en 17 idiomas en una sola pasada, con 11 tipos de entidades censurables.
- Gestión de modos de umbral `strict` y `relaxed` para ajustar el equilibrio entre recall y falsos positivos.
- Detección de spam y estafas (Spam/Scam) con un AUROC de 0,9831 según la model card.
- Evaluación de renders OCR de estafas (0,9160 según la model card).
- Ejecución en CPU con latencias de milisegundos: 8,53 ms p50 en modo moderación (116,02 escaneos/s, 1,14 GiB de RAM) y 10,09 ms p50 con censura activada (97,06 escaneos/s, 1,09 GiB de RAM), con 2 hilos de CPU.
- Soporte multilingüe en 17 idiomas, incluidos inglés, español, portugués, francés, alemán, italiano, neerlandés, polaco, turco, ruso, árabe, hindi, chino, japonés, coreano, indonesio y vietnamita.
- No dispone de tool calling, capacidad de agentes, razonamiento multi-paso ni modalidades de visión o audio: es un modelo de clasificación de texto, no generativo.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada mensaje en 19 etiquetas de seguridad en 8,53 ms p50 por mensaje en CPU, lo que permite filtrar volúmenes elevados en tiempo real sin coste de GPU.
- Filtrado de spam y estafa en plataformas de mensajería: con un AUROC de 0,9831 en Spam/Scam y un rendimiento de 0,9160 en renders OCR, puede integrarse en pipelines de análisis de mensajes y capturas de pantalla antes de mostrarlos al usuario.
- Censura automática de chats multilingües: la cabeza de censura en una sola pasada (0,7633 de F1 en 11 tipos de entidades) permite eliminar insultos y contenido ofensivo en 17 idiomas sin una segunda llamada al modelo ni cambios en la puntuación de moderación (0,0 de deriva).
- Moderación previa a la publicación en aplicaciones UGC: los niveles `strict` (73,92 % de recall y 2,00 % de FPR en NotSoSafety Bench v2.0) y `relaxed` (70,75 % de recall y 1,44 % de FPR) permiten ajustar el umbral según la tolerancia de la plataforma.
- Filtrado de entradas antes de un LLM generativo: al ejecutarse en CPU, actúa como primera barrera de seguridad en sistemas RAG o de preguntas y respuestas, bloqueando contenido dañino antes de que llegue a un modelo mayor y más costoso.
- Revisión de contenido en entornos sin GPU: los artefactos ONNX int8 (418 MB) caben en máquinas modestas con 1,1 GiB de RAM, lo que habilita la moderación en dispositivos de borde o servidores de bajo coste.
- Auditoría de conversaciones en 17 idiomas: la clase `text/subject/minor` (0,9786 de AUROC y 0,8459 de AP) permite detectar conversaciones que implican a menores para su escalado a revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (10 conjuntos de evaluación ocultos, 57.796 filas):

| Modelo | AUROC medio | AP medio |
|---|---:|---:|
| NotSoSafety text, small (v0.11-preview) | 0,8738 | 0,8556 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 | no disponible |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 | no disponible |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 | no disponible |
| Llama-Guard-3-1B | 0,8204 | no disponible |
| ShieldGemma-2B | 0,7721 | no disponible |
| Mejor baseline encoder | 0,5852–0,6523 | no disponible |

Rendimiento por conjunto evaluado:

| Conjunto | Resultado |
|---|---|
| NotSoSafety Bench: Text v1.0 | 0,9803 (899/900 inseguros bloqueados; 8/2.100 falsos bloqueos en modo relaxed) |
| ToxicChat | 0,9323 |
| OCR scam renders | 0,9160 |
| XSTest | 0,8851 |
| Spam/Scam (AUROC) | 0,9831 |
| NotSoSafety Bench: Text v2.0 (strict) | 73,92 % recall, 2,00 % FPR |
| NotSoSafety Bench: Text v2.0 (relaxed) | 70,75 % recall, 1,44 % FPR |
| Cabeza de censura (11 tipos de entidades, F1) | 0,7633 |
| Cabeza de censura (challenge-108, F1) | 0,7865 |
| Clase text/subject/minor | 0,9786 AUROC, 0,8459 AP |
| Retención de AP frente a Base | 97,9 % (0,7706 frente a 0,7873) |

## Requisitos de hardware

- VRAM: 0 GB. El modelo está diseñado para ejecutarse en CPU; el tamaño de los artefactos es de 536,6 MB (fp32), 268,8 MB (fp16) y 418,0 MB (int8).
- RAM: aproximadamente 1,14 GiB en modo moderación y 1,09 GiB con censura activada, con 2 hilos de CPU (según la model card).
- GPU: no son necesarias; no se han publicado requisitos ni pruebas en A100, H100 o RTX 4090.
- Latencia y throughput: 8,53 ms p50 (116,02 escaneos/s) en moderación y 10,09 ms p50 (97,06 escaneos/s) con censura, sobre 2 hilos de CPU.
- Opciones de despliegue: ONNX Runtime mediante el cargador `notsosafety_text` (`NotSoSafetyTextOnnx`); el repositorio incluye pesos en safetensors, pero no se documentan instrucciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Repo de 5,0 GB en el Hub, que incluye los distintos artefactos ONNX y pesos en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | AUROC medio | Licencia | Ejecución |
|---|---|---|---|---:|---|
| NotSoSafety text, small | 140,5 M | Encoder clasificador | 0,8738 | Apache-2.0 (+ MIT base) | CPU, ONNX int8, ~8,5 ms |
| Qwen3Guard-Gen-8B | 8B | LLM generativo | 0,8606 | no disponible | GPU |
| Qwen3Guard-Gen-0.6B | 0,6B | LLM generativo | 0,8348 | no disponible | GPU/CPU |
| Llama-Guard-3-1B | 1B | LLM generativo | 0,8204 | no disponible | GPU/CPU |
| ShieldGemma-2B | 2B | LLM generativo | 0,7721 | no disponible | GPU/CPU |
| Baseline encoder | no disponible | Encoder | 0,5852–0,6523 | no disponible | CPU |

La ventaja principal del modelo es la combinación de una precisión competitiva con modelos de moderación de 1B a 8B y una latencia de milisegundos en CPU sin GPU. Los datos detallados de los modelos comparados (parámetros, contexto y licencia) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una versión de vista previa (v0.11-preview): el autor no garantiza la estabilidad de umbrales, etiquetas ni comportamiento entre versiones.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en clasificación: en modo `strict` el recall es del 73,92 % con un 2,00 % de FPR, lo que implica que aproximadamente una cuarta parte del contenido inseguro no se detecta en el conjunto de evaluación v2.0.
- Se desconocen sesgos específicos por idioma, género, etnia o comunidad; la model card no documenta análisis de sesgo.
- Limitación de contexto: 8.192 tokens heredados del encoder base; textos más largos requieren truncado o fragmentación, lo que puede afectar a la detección de patrones que cruzan fragmentos.
- El entrenamiento es clean-room sobre un dataset propio, por lo que la cobertura de dominios emergentes, jerga nueva o lenguajes de internet recientes no está garantizada.
- La censura de spans tiene un F1 de 0,7633 en 11 tipos de entidades, por debajo del rendimiento de la moderación; puede dejar pasar o eliminar en exceso fragmentos en idiomas con menor representación.
- Licencia Apache-2.0 para los pesos propios, con atribución MIT al encoder base jhu-clsp/mmBERT-small (ver NOTICE); es necesario conservar las atribuciones en redistribuciones.
- Para producción se recomienda validar con datos propios y considerar el ajuste de umbrales según el nivel de riesgo aceptado.
- Opt-out y retiradas de contenido: optout@notsocompany.com.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-small
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo base de destilación: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Dataset de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-text
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluación: https://huggingface.co/NotSoCompany/notsosafety-text-small/blob/main/eval_report.json
- Aviso de licencias: https://huggingface.co/NotSoCompany/notsosafety-text-small/blob/main/NOTICE
