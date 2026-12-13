# sneakybeaky/Qwen3-1.7B-Russian-NLI-Critic-GGUF

## Resumen

Qwen3 1.7B Russian NLI Critic es un sistema de inferencia de lenguaje natural (NLI) en ruso empaquetado como un conjunto de dos modelos que trabajan en tándem: un Qwen3-1.7B afinado con LoRA y cuantizado en Q8_0 (GGUF) y un clasificador RuBERT-tiny2 en ONNX. Lo desarrolla el usuario independiente sneakybeaky y su función es evaluar si una afirmación (claim) se deduce, contradice o carece de evidencia respecto a un pasaje fuente. No es un modelo generativo de propósito general: es un crítico de verificación diseñado para revisión manual de respuestas de LLM.

La relevancia del proyecto está en su enfoque híbrido y ligero: combina un decoder pequeño (1.720.574.976 parámetros reales) con un encoder compacto, y aplica una política de decisión calibrada sobre las probabilidades de ambos checkpoints. El contexto de entrada está limitado a 2.048 tokens (incluyendo tokens especiales) según el tokenizador emparejado del encoder. Está pensado para ejecutarse en CPU con llama.cpp y ofrece integración con Open WebUI.

El modelo no genera texto libre ni usa una plantilla de chat genérica: el runner fija un prompt, restringe la salida a un token A/B/C y combina las puntuaciones de los dos modelos mediante pooling logarítmico. La licencia es mixta (términos upstream de Qwen y RuBERT), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: decoder transformer (Qwen3-1.7B con LoRA fusionado) + encoder transformer (RuBERT-tiny2) con clasificador |
| Parámetros totales | 1.720.574.976 (checkpoint Qwen3-1.7B); RuBERT-tiny2 no disponible en la información |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluyendo tokens especiales, según el tokenizador emparejado del encoder) |
| Tipos de cuantización | Q8_0 (GGUF); FP32 (ONNX del encoder) |
| Idiomas soportados | ruso (ru) |
| Licencia | mixta (mixed-upstream-terms): términos de Qwen y de RuBERT |
| Formato de pesos | GGUF (Qwen3), ONNX (RuBERT), tokenizer.json |
| Tamaño del repo | 2,0 GB |
| Pipeline | no disponible |
| Dataset de entrenamiento | cointegrated/nli-rus-translated-v2021 (traducido) y pares sintéticos |
| Modelos base | Qwen/Qwen3-1.7B, cointegrated/rubert-tiny2 |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos componentes con pesos fijos en la decisión: el Critic-1.7B (Qwen3-1.7B con un adaptador LoRA fusionado, cuantizado a Q8_0) aporta el 65 % del peso logarítmico, y el encoder RuBERT-tiny2 (clasificador FP32 en ONNX) aporta el 35 %. La etapa final de LoRA sobre Qwen3 continuó un adaptador NLI ruso previo durante una época sobre 5.400 pares traducidos y 6.480 pares sintéticos. El encoder se entrenó con 500.001 pares por época, y la selección de época se hizo por pérdida de validación (época uno de dos). Se usó un conjunto de calibración de 900 pares para ajustar la política de decisión.

La innovación técnica no está en la arquitectura del transformer, sino en el pipeline de inferencia: el runner aplica un prompt fijo, restringe la generación a un único token A/B/C, hace pooling logarítmico de las puntuaciones de ambos checkpoints y aplica temperatura 1.25. La política exige una puntuación líder de 0,85 para aprobar una afirmación y una suma B + C ≥ 0,912 para emitir advertencia. El orden de clases es A (respaldada), B (contradicha) y C (evidencia insuficiente). No hay RLHF ni DPO documentados; el ajuste es supervisado sobre datos NLI.

## Capacidades

- Clasificación NLI en ruso: determina si una afirmación se deduce del texto fuente, lo contradice o no tiene evidencia suficiente.
- Verificación de afirmaciones (claim verification) contra un pasaje de contexto, orientada a revisión manual.
- Salida restringida a tres clases (A/B/C) mediante un único token, sin generación libre.
- Emisión de advertencias cuando la evidencia es insuficiente o contradictoria, con umbrales calibrados.
- Ejecución en CPU mediante llama.cpp (llama-server) y soporte de integración con Open WebUI.
- Funcionamiento como ensemble de dos modelos con pesos de decisión fijos, no configurable por el usuario final.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en el flujo documentado.

## Casos de uso

- Revisión manual de respuestas de LLM en ruso: dado un pasaje fuente y una afirmación generada, el sistema marca si está respaldada, contradicha o sin evidencia, ayudando a un revisor humano a priorizar qué comprobar.
- Control de calidad en pipelines de generación aumentada por recuperación (RAG): se puede insertar el crítico tras la generación para señalar afirmaciones que no se apoyan en los documentos recuperados, con la cautela de que no debe usarse como puerta automática de aprobación.
- Moderación de contenido factual en foros o comentarios: comparar una afirmación de un usuario contra un texto de referencia y generar una advertencia cuando la evidencia es insuficiente.
- Anotación asistida de datasets NLI en ruso: el sistema puede preetiquetar pares contexto-afirmación para que anotadores humanos revisen y corrijan, aprovechando su entrenamiento sobre datos traducidos y sintéticos.
- Integración en Open WebUI como acción local: el runner y la acción de Open WebUI permiten invocar el crítico desde la interfaz para verificar respuestas del asistente contra el contexto de la conversación.
- Evaluación de resúmenes y respuestas extractivas: comprobar si cada frase de un resumen se deduce del documento original, marcando las que requieren revisión.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con llama.cpp y ocupar unos 2 GB de repo, es viable en estaciones de trabajo sin GPU dedicada para tareas de verificación por lotes.

## Benchmarks y rendimiento

| Evaluación local | Etiqueta superior correcta | Advertencias en no respaldadas | Falsas alarmas en respaldadas | Aprobaciones incorrectas |
|---|---:|---:|---:|---:|
| Mixta | 6.565 / 10.000 | 1.465 / 6.664 | 72 / 3.336 | 2 |
| Nuevos tipos de problema | 526 / 1.200 | 0 / 800 | 0 / 400 | 90 |

En el test mixto, 9.000 pares son sintéticos y una línea base que solo mira la fuente acertó 6.493 de esas etiquetas. En los otros 1.000 pares NLI traducidos, V4 etiquetó correctamente 706. En la prueba de transferencia, solo 12 de 400 grupos de tres afirmaciones fueron completamente correctos. Los resultados son agregados de una sola ejecución y la precisión incluye abstenciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente Qwen3-1.7B en Q8_0 ocupa aproximadamente 1,8-2 GB; el encoder ONNX en FP32 añade un consumo adicional no especificado. El repo completo son 2,0 GB.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU. Cualquier GPU con al menos 4 GB de VRAM podría alojar el componente GGUF, aunque no está documentado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más, aunque el proyecto prioriza ejecución en CPU.
- Opciones de despliegue: llama.cpp (llama-server, build de referencia b13101), ONNX Runtime para el encoder, runner Python propio y acción de Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada. El runner requiere Python 3.10+ y unos 4 GB de disco para caché de descarga y copia de trabajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3 1.7B Russian NLI Critic (este) | 1.720.574.976 (Qwen3) + RuBERT-tiny2 | 2.048 tokens | Ensemble NLI ruso con salida restringida A/B/C | Mixta (Qwen + RuBERT) | Hugging Face, repo propio |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible en la información | LLM generativo multilingüe de propósito general | Apache 2.0 (según el modelo base, no confirmado en la información) | Hugging Face |
| cointegrated/rubert-tiny2 | no disponible | no disponible | Encoder ruso compacto para clasificación y similitud | Términos de RuBERT | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas NLI rusas en la información proporcionada.

## Limitaciones y advertencias

- El crítico no busca hechos en internet: solo evalúa la relación entre la afirmación y el texto fuente proporcionado.
- En tipos de problema nuevos, el modelo omitió advertencias incluso con alta confianza: 0 advertencias en 800 casos no respaldados y 90 aprobaciones incorrectas en la evaluación de transferencia.
- Las puntuaciones pueden estar sobreconfiadas; el propio autor advierte de ello.
- No debe usarse como puerta automática de aprobación: una advertencia ausente es evidencia débil.
- La precisión incluye abstenciones, lo que puede inflar la métrica de etiqueta superior correcta.
- Los artefactos de traducción y de plantillas pueden afectar tanto al entrenamiento como a la evaluación.
- El contexto está limitado a 2.048 tokens, insuficiente para documentos largos sin troceado previo.
- Solo soporta ruso; no hay capacidades multilingües documentadas.
- La licencia es mixta (términos upstream de Qwen y RuBERT): es necesario revisar NOTICE.md, LICENSE-QWEN y LICENSE-RUBERT antes de un uso comercial.
- El GGUF por sí solo no reproduce los resultados V4: se requiere el runner con ambos checkpoints y la política de decisión.
- Resultados de una sola ejecución y agregados; no hay validación independiente publicada.
- No se incluyen datos crudos de entrenamiento ni de evaluación en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sneakybeaky/Qwen3-1.7B-Russian-NLI-Critic-GGUF
- Repositorio del runner y acción de Open WebUI: https://github.com/segfltt/qwen3-russian-nli-critic
- Evaluación interactiva: https://segfltt.github.io/qwen3-russian-nli-critic/
- Métricas y modelos de comparación: https://github.com/segfltt/qwen3-russian-nli-critic/blob/main/docs/metrics.json
- Avisos de componentes: https://huggingface.co/sneakybeaky/Qwen3-1.7B-Russian-NLI-Critic-GGUF/blob/main/NOTICE.md
- Licencia Qwen: LICENSE-QWEN (en el repositorio de Hugging Face)
- Términos de RuBERT: LICENSE-RUBERT (en el repositorio de Hugging Face)
- Sumas de verificación: checksums.json (en el repositorio de Hugging Face)
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Dataset NLI ruso traducido: https://huggingface.co/datasets/cointegrated/nli-rus-translated-v2021
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base RuBERT-tiny2: https://huggingface.co/cointegrated/rubert-tiny2
