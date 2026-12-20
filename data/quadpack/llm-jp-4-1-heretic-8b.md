# QuadPack/LLM-jp-4-1-heretic-8B

## Resumen

LLM-jp-4-1-heretic-8B es un ajuste fino (finetune) del modelo japonés llm-jp/llm-jp-4.1-8b-thinking, publicado por el usuario QuadPack en Hugging Face bajo licencia Apache 2.0. Se trata de una variante "abliterada" o sin censura, generada mediante la herramienta Heretic, que elimina o atenúa los mecanismos de rechazo del modelo base para que responda a solicitudes que el modelo original podría declinar. El modelo conserva la arquitectura Llama y el modo de razonamiento del modelo original (etiquetas think), con 8.590.200.832 parámetros totales.

El modelo está orientado a generación de texto conversacional en japonés e inglés, con soporte para transformers, safetensors y text-generation-inference. Su relevancia radica en que ofrece una alternativa sin filtros de contenido sobre un modelo base japonés de última generación, útil para investigación sobre alineación, evaluación de sesgos y aplicaciones donde la censura del modelo base supone una limitación. El repositorio ocupa 17,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; compatibles con cuantizacion estándar de llama.cpp/GGUF y AWQ/GPTQ por arquitectura Llama) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama del modelo base llm-jp/llm-jp-4.1-8b-thinking, un transformer decoder-only de aproximadamente 8,6 mil millones de parámetros. El modelo base incorpora un modo de razonamiento explícito mediante etiquetas think, que el finetune conserva. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El ajuste fino se realizó con Heretic, una herramienta de "abliteration" que modifica los pesos para reducir la probabilidad de respuestas de rechazo ante solicitudes sensibles. No se documentan en la información disponible los hiperparámetros del finetune, el volumen de datos utilizado ni el método exacto de ablación aplicado.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento explícito mediante etiquetas think heredado del modelo base.
- Razonamiento multi-paso y resolución de problemas, gracias al modo thinking.
- Generación de código y matemáticas (capacidad heredada del modelo base, no verificada con benchmarks en la información disponible).
- Respuestas sin los filtros de rechazo del modelo base, lo que permite abordar temas que el original declinaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el modelo es solo de texto.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo heretic con las del modelo base llm-jp-4.1-8b-thinking para medir el efecto de la ablación sobre los mecanismos de rechazo y la calidad general.
- Evaluación de sesgos y censura en modelos japoneses: analizar qué tipos de solicitudes deja de rechazar el modelo tras el finetune y con qué calidad responde.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría.
- Asistencia conversacional en japonés: atención al cliente o chat multi-turno en japonés, aprovechando el entrenamiento del modelo base en ese idioma.
- Redacción técnica y documentación en inglés y japonés: generación de textos técnicos bilingües con el modo de razonamiento activado para tareas complejas.
- Experimentación con despliegue en producción: integración mediante text-generation-inference o transformers para probar el comportamiento del modelo en pipelines propios antes de decidir su uso.
- Análisis de jailbreaks y robustez: usar el modelo como caso de estudio de cómo la abliteración afecta a la robustez frente a prompts maliciosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 17-18 GB para los 8,59 mil millones de parámetros.
- VRAM estimada con cuantización de 8 bits: aproximadamente 9-10 GB.
- VRAM estimada con cuantización de 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con FP16; en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp, Ollama y vLLM (por compatibilidad con arquitectura Llama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| QuadPack/LLM-jp-4-1-heretic-8B | 8,59 B | no disponible | Apache 2.0 | Finetune heretic del modelo base japonés |
| llm-jp/llm-jp-4.1-8b-thinking | 8,59 B (aprox.) | no disponible | no disponible en la información | Modelo base original con filtros de rechazo |
| Modelos Llama 3.1 8B | 8,03 B | 128K | Llama Community License | Alternativa generalista en inglés, sin entrenamiento específico en japonés |

## Limitaciones y advertencias

- La ablación con Heretic puede degradar la calidad de las respuestas y aumentar la probabilidad de contenido dañino o inexacto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo thinking no garantiza respuestas correctas.
- El modelo base está entrenado principalmente en japonés e inglés; el rendimiento en otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado sin filtros.
- No hay información sobre la longitud de contexto soportada, lo que limita la planificación de aplicaciones con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su estabilidad en producción.
- No se documentan evaluaciones de seguridad posteriores al finetune; se recomienda validación propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/QuadPack/LLM-jp-4-1-heretic-8B
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
