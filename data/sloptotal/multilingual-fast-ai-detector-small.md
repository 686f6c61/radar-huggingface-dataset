# sloptotal/multilingual-fast-ai-detector-small

## Resumen

`sloptotal/multilingual-fast-ai-detector-small` es un clasificador de texto multilingüe diseñado para detectar texto generado por IA ("slop"), desarrollado por SlopTotal (Pablo Carrasco Egea y colaboradores). Se construye sobre el encoder `jhu-clsp/mmBERT-small` de 140 millones de parámetros y se distribuye con licencia MIT, lo que lo hace utilizable en producción sin restricciones comerciales.

El modelo aborda un problema práctico: la necesidad de un detector de IA rápido, ligero y multilingüe que pueda ejecutarse en CPU sin depender de GPUs ni de APIs de terceros. Con una ventana de contexto de 2.048 tokens y 15 idiomas soportados, está pensado para integrarse en pipelines de moderación de contenido, control de calidad editorial o verificación de originalidad.

Su relevancia actual radica en la combinación de tres factores: licencia permisiva (MIT), inferencia en CPU con latencias medidas de 113-251 ms, y evaluación declarada como estrictamente zero-shot fuera de dominio, con 0% de solapamiento frente a los principales benchmarks de detección (RAID, MAGE, HC3 y SlopBench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT multilingüe, `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX FP32 incluido; INT8 dinámico descartado por el autor (degrada AUC a 0,60) |
| Idiomas soportados | 15: en, es, zh, fr, de, ru, pt, it, nl, ja, ko, ar, hi, pl, tr |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`, 537 MB FP32) y PyTorch (`pytorch_model.pt`) |
| Tarea | Clasificación de texto (detección de texto generado por IA) |
| Modelo base | `jhu-clsp/mmBERT-small` |
| Dataset de evaluación | `sloptotal/slopbench` |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo emplea como backbone `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe de 140M de parámetros con contexto máximo de 2.048 tokens y licencia MIT. ModernBERT introduce mejoras sobre el transformer encoder clásico (atención con rotatory positional embeddings, capas de atención alternando local/global y normalización mejorada), lo que permite un rendimiento competitivo con menor coste computacional.

El entrenamiento se realizó por destilación desde el ensamblado multi-motor en producción de SlopTotal, combinado con `abacusai/Smaug-AI-Text-Detector-E4B` (Apache-2.0) y `classifier_zh` v1.4, sobre aproximadamente 30.000 documentos reales multilingües (web y usuario) más 2.000 documentos sintéticos empalmados de múltiples párrafos para supervisión a nivel de párrafo mediante una cabeza `block_head`. El autor declara deduplicación exacta y 0% de solapamiento con SlopBench, RAID, MAGE y HC3, lo que permite evaluar el modelo en condiciones de generalización fuera de dominio. No se reporta uso de RLHF ni DPO, algo esperable en un clasificador encoder.

## Capacidades

- Clasificación binaria/continua de texto como generado por IA o humano, con salida de probabilidad (`raw_ai_prob`), logit, veredicto y puntuación 0-100.
- Detección multilingüe en 15 idiomas (inglés, español, chino, francés, alemán, ruso, portugués, italiano, neerlandés, japonés, coreano, árabe, hindi, polaco y turco).
- Supervisión a nivel de párrafo mediante la cabeza `block_head`, útil para documentos con partes humanas y partes generadas por IA.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Robustez declarada frente a ataques adversariales moderados (espacios, erratas, sinónimos, paráfrasis); requiere normalización de homoglifos Unicode para ataques de confusables.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Moderación de contenido en plataformas: clasificar en tiempo real envíos de usuarios en varios idiomas para señalar contenido generado automáticamente, aprovechando la inferencia en CPU y la latencia de 113-251 ms.
- Control de calidad editorial: filtrar artículos o propuestas recibidas en medios y editoriales para detectar textos generados por IA antes de revisión humana, con la ventaja de la licencia MIT para uso comercial.
- Verificación de originalidad en educación: marcar trabajos académicos sospechosos de generación automática en 15 idiomas, usando la puntuación 0-100 como señal orientativa y no como prueba forense.
- Detección de "slop" en foros y redes: identificar publicaciones de baja calidad generadas masivamente en comunidades técnicas o de discusión.
- Análisis de documentos mixtos: detectar párrafos concretos generados por IA dentro de textos mayoritariamente humanos gracias a la cabeza `block_head`.
- Pipelines de curación de datasets: filtrar corpus de entrenamiento para eliminar texto sintético antes de entrenar otros modelos, integrándolo como paso previo al tokenizado.
- Auditoría de contenido en plataformas de freelance o crowdsourcing: señalar entregas generadas por IA en tareas de redacción.

## Benchmarks y rendimiento

Resultados declarados por el autor, todos en evaluación zero-shot fuera de dominio (0% de solapamiento con los benchmarks):

| Benchmark | Split (n) | ROC-AUC | TPR @ 2% FPR | TPR @ 5% FPR | Notas |
|---|---|---:|---:|---:|---|
| SlopBench 2026 | `en_paired` (3.252, 14 dominios) | 0,9848 | 90,5% | 94,2% | F1 94,1%; 0/87 FP en clásicos; 0,0% FP en TOEFL ESL |
| SlopBench 2026 | `en_hard` humanizado (536) | 0,9954 | 96,1% | — | IA humanizada adversarial vs humano |
| SlopBench 2026 | `en_hard` mixto (251) | 0,8915 | — | — | Documentos empalmados humano + IA |
| SlopBench 2026 | `multilingual_14` (1.831, 14 idiomas) | 0,9436 | — | — | es 0,997; zh 0,996; fr 0,986; hi 0,985; ru 0,984; pt 0,982; ja 0,976; nl 0,970 |
| HC3 | 5 dominios (6.000) | 0,9574 | — | 75,9% | Medicina, ELI5, finanzas, wiki, OpenQA |
| MAGE | `test_ood_gpt` (1.562) | 0,8835 | — | — | Parafraseado OOD (2.362): 0,6621 AUC |
| RAID | No adversarial (14.200) | 0,8874 | — | 56,8% | ChatGPT 0,986 (92,3%); Llama-chat 0,974 (86,4%); Mistral-chat 0,963 (78,3%); GPT-4 0,962 (77,7%) |
| RAID | Adversarial (11.990, 11 ataques) | 0,8433 | — | 52,2% | Robusto en espacios, erratas, sinónimos y paráfrasis; requiere normalización de confusables |

Latencia en CPU medida por el autor: 251 ms p50 en AMD Ryzen 5 3600 (4 núcleos), 175 ms para 109 tokens y 113 ms en AMD EPYC de 4 núcleos.

## Requisitos de hardware

- VRAM: no requiere GPU; el ONNX FP32 ocupa 537 MB en disco y se ejecuta en RAM.
- GPU recomendadas: no aplica para el flujo principal (CPU-first); puede ejecutarse en cualquier GPU si se desea, pero no se reportan ganancias.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y servidores sin GPU.
- Opciones de despliegue: ONNX Runtime (flujo oficial, con el wrapper `SlopTotalOnnxDetector`), PyTorch para el checkpoint completo con `block_head`, y cualquier runtime compatible con ONNX.
- Latencia y throughput: 113-251 ms por documento de ~100-380 palabras en CPU de 4 núcleos; el throughput escala linealmente con el número de núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SlopBench EN AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sloptotal/multilingual-fast-ai-detector-small` | 140M | 2.048 | 0,9848 | MIT | Hugging Face + ONNX CPU |
| `sloptotal/multilingual-fast-ai-detector` (hermano) | 307M | no disponible | 0,9918 (ML-14: 0,9527) | MIT | Hugging Face |
| Detectores basados en GPT-2/roBERTa (p. ej. OpenAI detector, RoBERTa-base) | ~125M-355M | 512-1.024 | no disponible | variable | Hugging Face |
| Detectores comerciales (GPTZero, Originality.ai) | no disponible | no disponible | no disponible | propietaria | API de pago |

El modelo hermano de 307M ofrece mayor precisión (0,9918 frente a 0,9848 en SlopBench EN) a cambio de mayor coste computacional. Frente a detectores clásicos basados en RoBERTa o GPT-2, este modelo aporta contexto cuatro veces mayor, soporte multilingüe de 15 idiomas y licencia MIT. Los detectores comerciales no publican arquitectura ni resultados reproducibles, por lo que no son comparables en términos abiertos.

## Limitaciones y advertencias

- Las puntuaciones son probabilísticas y no constituyen prueba forense de autoría; no deben usarse como evidencia concluyente.
- Menor fiabilidad en textos muy cortos (menos de 80 palabras).
- Menor fiabilidad en borradores híbridos humano-IA muy editados.
- Menor fiabilidad frente a modelos base no-chat antiguos (2019-2022, como GPT-2 u OPT).
- Los ataques de homoglifos Unicode requieren normalización de confusables antes del tokenizado; sin ella, el rendimiento cae.
- La cuantización INT8 dinámica degrada la AUC hasta 0,60 según el autor, por lo que no se recomienda.
- No se reportan sesgos específicos, pero como todo clasificador entrenado con datos web y sintéticos puede heredar sesgos de idioma, dominio y estilo de escritura.
- El modelo se entrenó con destilación desde un ensamblado propietario de SlopTotal; no se detalla la composición exacta de ese ensamblado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sloptotal/multilingual-fast-ai-detector-small
- Modelo hermano (307M): https://huggingface.co/sloptotal/multilingual-fast-ai-detector
- Dataset SlopBench: https://huggingface.co/datasets/sloptotal/slopbench
- Repositorio GitHub: https://github.com/pablocaeg/sloptotal
- Aplicación web: https://sloptotal.com
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
