# sixstringzen/Hemmingway-1-oQ4e-mtp

## Resumen

Hemmingway-1-oQ4e-mtp es una cuantización de 4 bits del modelo Hemmingway-1, desarrollado originalmente por Altworld y convertido por sixstringzen para su uso con MLX y oMLX en Apple Silicon. El modelo base es un transformer de tipo qwen3_5_text orientado a generación de texto y escritura creativa, con capacidad de predicción multi-token (MTP), y esta cuantización preserva explícitamente los tensores MTP del original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.320 millones de parámetros en hardware Apple Silicon con un peso de 15,21 GiB, manteniendo un esquema de cuantización mixta que asigna mayor precisión a tensores sensibles (115 tensores a 5 bits y la cabeza de lenguaje a 8 bits). Está pensada para desarrolladores que quieran desplegar generación de texto conversacional y creativa localmente en Macs con memoria unificada, sin depender de GPUs dedicadas.

El modelo se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y se publicó en septiembre de 2026. No incluye pesos en formato GGUF y su compatibilidad se limita a oMLX 0.7.0.dev2, lo que restringe su portabilidad frente a otras herramientas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (identificada como `qwen3_5_text` en el modelo fuente; el artefacto convertido usa `qwen3_5`), con predicción multi-token (MTP) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización afín mixta oQ4e: base 4 bits, grupo de 64, 115 tensores a 5 bits, `language_model.lm_head` a 8 bits, dtype no cuantizado bfloat16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (4 shards, 1.876 tensores indexados, 29 tensores MTP); no es GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer identificado como `qwen3_5_text` por el autor original, lo que sugiere una variante de la familia Qwen 3.5 adaptada a generación de texto. Incluye capacidad de predicción multi-token (MTP), un mecanismo que permite predecir varios tokens por paso y que en esta conversión se conserva íntegramente mediante 29 tensores MTP preservados. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica principal de esta publicación no está en el entrenamiento sino en el proceso de cuantización. Se utilizó oMLX 0.7.0.dev2 con un método de cuantización afín mixta guiada por importancia de activaciones (imatrix), calibrada con el dataset `oqe_code_multilingual` (128 muestras de 512 tokens, 504 entradas de imatrix). El informe de cuantización registra ausencia de desajustes de forma matricial y de shards faltantes, y documenta un fallback explícito para `language_model.lm_head`, que se almacena a 8 bits al no disponer de entrada imatrix coincidente.

## Capacidades

- Generación de texto conversacional y creativo en inglés, con orientación explícita a escritura creativa según las etiquetas del modelo.
- Modo de razonamiento opcional controlable mediante el parámetro `enable_thinking`; con `false` se obtiene prosa directa sin planificación visible.
- Predicción multi-token (MTP) preservada, que puede aprovecharse para decodificación acelerada en runtimes compatibles.
- Generación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de streaming de respuestas (`stream`).
- Capacidad de razonamiento multi-paso y tool calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Escritura creativa asistida en local: el modelo está etiquetado para creative-writing y permite generar prosa, relatos y borradores directamente en un Mac con Apple Silicon, sin enviar texto a servicios externos.
- Generación de texto conversacional en prototipos: mediante el endpoint local compatible con OpenAI de oMLX se puede integrar en aplicaciones de chat multi-turno con temperatura ajustable y control de modo thinking.
- Asistente de redacción offline: al ejecutarse sobre memoria unificada de Apple Silicon, encaja en flujos de trabajo con requisitos de privacidad donde el contenido no debe salir del dispositivo.
- Evaluación de cuantizaciones: sirve como artefacto de referencia para comparar la calidad de oQ4e frente a BF16 y otras variantes (oQ2e, oQ3e, oQ3.5e, oQ6e, oQ8e) dentro del mismo conjunto de cuantizaciones.
- Generación de variantes de texto controladas: el parámetro `enable_thinking` permite alternar entre respuestas directas y respuestas con planificación, útil para experimentar con estilos de salida.
- Integración en pipelines de generación por lotes: la API local permite automatizar la producción de textos con `max_tokens` y `temperature` definidos, adecuada para tareas de aumento de datos o generación de borradores a escala moderada.
- Desarrollo y pruebas en Apple Silicon: útil para equipos que desarrollan sobre macOS y necesitan un modelo de 27B cuantizado sin acceso a GPUs NVIDIA.

## Benchmarks y rendimiento

La model card incluye una evaluación de calidad comparativa frente a la referencia BF16 local, realizada sobre 15 prompts con tres líneas de evaluación y ambos órdenes de respuesta (90 valoraciones por cuantización), más una comparación alojada con 11 prompts (66 valoraciones). Los evaluadores puntuaron adherencia a instrucciones, ajuste a la tarea, claridad y control. Sin embargo, la información proporcionada no incluye los valores numéricos de esas puntuaciones ni resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Evaluación A/B frente a BF16 (15 prompts, 90 valoraciones) | puntuaciones no disponibles en la información proporcionada |

El smoke test local del 20 de septiembre de 2026 confirma que oMLX carga el modelo, devuelve una respuesta completa con `finish_reason: stop` y lo descarga sin errores, pero no establece paridad de calidad con el modelo BF16 original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,21 GiB de pesos en disco; se recomienda al menos 18-20 GiB de memoria unificada disponible para margen de contexto y overhead del runtime.
- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); no está verificado para GPUs NVIDIA ni AMD.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma verificada, ya que los pesos son safetensors MLX.
- Cabe en Macs con memoria unificada de 24 GiB o superior; en configuraciones de 16 GiB el margen es insuficiente para uso práctico con contexto.
- Despliegue: oMLX 0.7.0.dev2 exclusivamente verificado; no compatible con vLLM, llama.cpp, Ollama ni TGI al no distribuirse en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1-oQ4e-mtp | 27,32B | no disponible | 4 bits mixta (oQ4e) | Apache 2.0 | MLX safetensors, oMLX |
| Hemmingway-1-oQ8e-mtp | 27,32B | no disponible | 8 bits | Apache 2.0 | MLX safetensors, oMLX (27,10 GiB) |
| Hemmingway-1-oQ2e-mtp | 27,32B | no disponible | 2 bits | Apache 2.0 | MLX safetensors, oMLX (10,14 GiB) |
| Hemmingway-1 (BF16) | 27,32B | no disponible | bfloat16 | Apache 2.0 | Pesos originales de Altworld |

Las alternativas más directas son las otras cuantizaciones del mismo conjunto, que comparten revisión fuente, grupo de cuantización, calibración y política de preservación MTP. No se dispone de información sobre modelos de otros autores comparables en tamaño y tarea.

## Limitaciones y advertencias

- Solo soporta inglés; no se han documentado capacidades multilingües.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar cargas de contexto largo.
- La cuantización a 4 bits puede degradar la calidad frente al modelo BF16; el propio autor advierte que el smoke test no establece paridad de calidad.
- Compatibilidad limitada a oMLX 0.7.0.dev2; no se ha verificado con otras versiones de oMLX ni con otros runtimes MLX.
- No se distribuye en GGUF, por lo que no puede usarse con llama.cpp, Ollama ni otras herramientas estándar de inferencia local.
- El fallback de `language_model.lm_head` a 8 bits se debe a la ausencia de entrada imatrix coincidente; la cobertura estricta de imatrix se desactivó para ese tensor.
- La evaluación de calidad publicada no reporta intervalos de confianza ni significación estadística, y cada condición se basa en una única generación congelada por prompt, por lo que las conclusiones deben tomarse con cautela.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero inherentes a modelos generativos de este tipo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Colección de cuantizaciones oMLX oQe: https://huggingface.co/collections/sixstringzen/hemmingway-1-omlx-oqe-quantizations-apple-silicon-evidence-6ab06103552bc3c7e9ad8afa
- Variante oQ2e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp
- Variante oQ3e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp
- Variante oQ3.5e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp
- Variante oQ6e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ6e-mtp
- Variante oQ8e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp
- Informe de cuantización: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp/blob/main/oq_imatrix_report.json
- Repositorio del cuantizador oMLX: https://github.com/jundot/omlx
- Dataset de benchmark de cuantización: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1
- Registro de corrección del benchmark: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1/blob/main/CORRECTION.md
