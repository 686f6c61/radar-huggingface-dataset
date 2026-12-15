# SentienIO/decider-medium

## Resumen

Decider Medium es un modelo de clasificación de texto en inglés desarrollado por SentienIO, especializado en inferencia de lenguaje natural (NLI), verificación de hechos y detección de alucinaciones. Se construye sobre ModernBERT-base NLI de tasksource y se afina para comprobar si una afirmación está respaldada por un texto de referencia que el usuario proporciona, devolviendo una puntuación de "entailment" (soporte) frente a contradicción o evidencia ausente.

El modelo resuelve un problema concreto en producción: validar automáticamente respuestas de chatbots y agentes frente a políticas, documentación o bases de conocimiento, detectando tanto contradicciones como detalles añadidos que la fuente no menciona. Con 149,6 millones de parámetros y una ventana de 512 tokens compartida entre ambas entradas, está pensado para ejecutarse en CPU y en pipelines de baja latencia.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para guardrails de veracidad, sin necesidad de un LLM generativo en el bucle de comprobación. El modelo se publica con umbrales calibrados (0,3919 global) y artefactos de evaluación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite compartido entre las dos entradas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Decider Medium es un fine-tuning de tasksource/ModernBERT-base-nli, un encoder tipo ModernBERT orientado a inferencia de lenguaje natural. La tarea es de clasificación de secuencias con etiquetas de entailment, contradicción y evidencia neutra/ausente; la salida relevante para el usuario es la probabilidad de entailment, comparada contra un umbral calibrado.

El ajuste se realizó sobre 114.455 pares más datos de replay, según la model card. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye con un archivo `thresholds.json` que contiene el umbral global (0,3919) y un notebook público de evaluación.

## Capacidades

- Clasificación de pares (texto de referencia, afirmación) en entailment, contradicción y evidencia ausente.
- Verificación de hechos: comprobar si una afirmación está respaldada por un pasaje dado.
- Detección de alucinaciones: marcar afirmaciones que contradicen una política o añaden detalles no presentes en la fuente.
- Inferencia de lenguaje natural (NLI) en inglés.
- Ejecución en CPU con latencia baja, adecuada para guardrails en línea.
- Compatible con `text-embeddings-inference` y con endpoints compatibles según los tags del Hub.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Guardrail de atención al cliente: antes de enviar una respuesta generada por un chatbot, se compara cada afirmación contra la política de la empresa (por ejemplo, condiciones de devolución) y se bloquea o reescribe si la puntuación de soporte cae por debajo del umbral.
- Verificación de respuestas RAG: tras recuperar pasajes de una base documental, se valida que la respuesta generada esté respaldada por los fragmentos recuperados, detectando contradicciones y detalles inventados.
- Auditoría de contenidos regulatorios: comprobar que comunicados o fichas de producto no contradicen la normativa o la documentación oficial de referencia.
- Detección de alucinaciones en pipelines de agentes: insertar el modelo como paso de validación entre la generación del LLM y la ejecución de acciones, con coste computacional muy inferior al de un LLM verificador.
- Clasificación de reclamaciones frente a condiciones contractuales: determinar si una afirmación del usuario está respaldada por el contrato o cláusula aportada.
- Filtrado de resúmenes automáticos: validar que cada frase de un resumen está soportada por el documento original antes de publicarlo.
- Moderación de afirmaciones factuales en foros o comentarios: marcar intervenciones que contradicen una fuente oficial adjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza un documento `evaluation.md` con benchmarks, tiempos en CPU y limitaciones, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos (149,6 M de parámetros); en fp16/bf16 alrededor de 0,3 GB, más overhead de activaciones.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- La model card incluye un ejemplo explícito de ejecución en CPU con `torch>=2.6,<3` y `transformers>=5.24.1,<6`.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles con el Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card remite a `evaluation.md` para tiempos en CPU, pero los valores no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider Medium | 149,6 M | 512 tokens | NLI / verificación / detección de alucinaciones (inglés) | Apache 2.0 | Hugging Face (SentienIO/decider-medium) |
| tasksource/ModernBERT-base-nli (modelo base) | ~149 M | 8192 tokens (ModernBERT) | NLI general | no disponible en la información | Hugging Face |
| Decider Small | no disponible | no disponible | NLI / verificación (inglés) | Apache 2.0 | Hugging Face (SentienIO/decider-small) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Límite de 512 tokens compartido entre referencia y afirmación: pasajes largos pueden perder la evidencia relevante.
- El umbral de decisión (0,3919 global) está calibrado para el caso de uso previsto; usarlo fuera de ese dominio puede degradar la precisión.
- Riesgo de falsos positivos y negativos en afirmaciones ambiguas o con evidencia parcial; la salida es una puntuación, no una garantía.
- No es un modelo generativo: no produce explicaciones ni citas de la evidencia.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base (tasksource/ModernBERT-base-nli) antes de uso comercial.
- El modelo tiene muy pocas descargas (50) y ningún like en el momento de la consulta; no hay evidencia de adopción en producción.
- La fecha de creación indicada en el Hub (2026-12-12) debe verificarse antes de citarla.

## Enlaces

- Hugging Face: https://huggingface.co/SentienIO/decider-medium
- Evaluación: https://huggingface.co/SentienIO/decider-medium/blob/main/evaluation.md
- Notebook público: https://huggingface.co/SentienIO/decider-medium/resolve/main/decider.ipynb?download=true
- Colab: https://colab.research.google.com/github/sentien-io/decider/blob/main/examples/decider.ipynb
- Demo: https://www.sentien.io/decider
- Colección Hugging Face: https://huggingface.co/collections/SentienIO/decider-6b1ccad65b9fb3c9ec415ce5
- GitHub: https://github.com/sentien-io/decider
- Licencia: https://github.com/sentien-io/decider/blob/main/LICENSE
- Modelo base: https://huggingface.co/tasksource/ModernBERT-base-nli
- Decider Small: https://huggingface.co/SentienIO/decider-small
