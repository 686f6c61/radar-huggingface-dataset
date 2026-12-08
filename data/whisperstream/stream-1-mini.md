# whisperstream/stream-1-mini

## Resumen

Stream-1 Mini es un modelo de lenguaje especializado en la limpieza de transcripciones de dictado en inglés, desarrollado por Whisperstream. Su función no es conversacional general, sino transformar el texto crudo que produce un reconocedor de voz (con muletillas, repeticiones accidentales, correcciones habladas y ausencia de puntuación) en texto limpio con formato de chat o de correo electrónico. Deriva por ajuste fino del modelo base Qwen/Qwen3-0.6B-Base.

El modelo tiene 751.632.384 parámetros y se distribuye en varios formatos: Safetensors FP32, GGUF F16 y GGUF Q4_K_M. El artefacto de inferencia recomendado es el Q4_K_M, de unos 484 MB, pensado para ejecutarse en CPU mediante llama.cpp. La longitud de contexto probada es de 4.096 tokens de entrada con hasta 512 tokens de salida.

Su relevancia actual radica en que aborda una tarea muy concreta de posprocesado de voz en local, con licencia que permite uso comercial con atribución. Esta revisión añade sugerencias de vocabulario personalizado (hints de ortografía, no sustituciones forzadas) manteniendo el soporte de comandos estructurales de dictado y listas numeradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 751.632.384 (con embeddings de entrada y pesos de salida separados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens probados, con hasta 512 tokens de salida |
| Tipos de cuantizacion | FP32 (Safetensors), F16 GGUF, Q4_K_M GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | stream-1-mini-license (uso comercial con atribucion) |
| Formato de pesos | Safetensors (FP32, 4 shards), GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado del modelo base Qwen/Qwen3-0.6B-Base mediante ajuste fino. La model card especifica que mantiene embeddings de entrada y pesos de salida separados, lo que explica que su recuento de parámetros (751.632.384) supere ligeramente el del base de 0,6B. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura, sino en el contrato de uso: el modelo se acompaña de prompts de sistema exactos para los modos chat y email (fichero `prompts.json`), una plantilla de chat (`chat_template.jinja`) y un módulo `vocabulary_contract.py` que renderiza el contrato de mensajes. La entrada debe ir delimitada por las etiquetas `<TRANSCRIPT>` y `</TRANSCRIPT>`, con un bloque opcional `<VOCABULARY>` en JSON para sugerencias de ortografía. La inferencia está pensada con decodificación determinista (temperature 0, top_k 1, top_p 1) y con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

## Capacidades

- Limpieza de dictado en inglés: eliminación de muletillas y repeticiones accidentales, resolución de correcciones habladas y adición de puntuación.
- Dos modos de salida: chat y email, con formateo de saludos, párrafos y despedidas en el modo email.
- Comandos estructurales de dictado: "new line" produce un salto de línea y "new paragraph" un salto de párrafo; "exclamation mark" o "exclamation point" generan `!`.
- Listas: soporte de viñetas ("bullet point") y de listas numeradas a partir de indicaciones habladas ("First... Second... Third...").
- Sugerencias de vocabulario personalizado: candidatos de ortografía pasados como bloque JSON, que no fuerzan sustituciones.
- Preservación del significado y del estilo del hablante, manteniendo como texto literal frases como "a new line of products".
- Endpoint compatible con la API de chat completions (`endpoints_compatible`), servible con llama.cpp.
- No cubre la conversión hablada de "period", "full stop", "comma" ni "question mark" en esta versión.

## Casos de uso

- Dictado de correos en local: el modo email del modelo formatea saludos, párrafos y despedidas a partir de una transcripción, por lo que encaja en clientes de correo que quieran ofrecer dictado sin enviar audio ni texto a la nube.
- Limpieza de notas de reunión: se le pasa la transcripción del reconocedor de voz y devuelve texto punteado y con puntuación, adecuado para actas rápidas procesadas en el propio dispositivo.
- Integración en aplicaciones de escritorio de dictado: al ejecutarse en CPU con el GGUF Q4_K_M de 484 MB, puede empaquetarse dentro de una aplicación de escritorio sin depender de GPU.
- Posprocesado en pipelines de ASR: actúa como etapa posterior al reconocedor de voz, tomando la salida cruda y devolviendo texto limpio antes de almacenarlo o indexarlo.
- Normalización de listas de tareas: convierte dictados como "Packing list. Bullet point socks. Bullet point charger." en una introducción con dos elementos de viñeta, útil en gestores de tareas por voz.
- Corrección de borradores dictados con autocorrecciones: resuelve construcciones del tipo "el martes, no, el miércoles" y conserva la intención final del hablante, apropiado para herramientas de escritura asistida.
- Personalización de nombres propios: con el bloque de vocabulario, un usuario puede pasar grafías canónicas de nombres o marcas para que el modelo las prefiera al limpiar la transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación descrita aplica específicamente al cuantizado Q4_K_M con la configuración de servicio indicada, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto Q4_K_M (484 MB) está pensado para ejecución en CPU con llama.cpp.
- GPU recomendadas: no disponibles; el modelo no está orientado a aceleración por GPU.
- Cabe en cualquier equipo de consumo: el GGUF Q4_K_M ocupa unos 484 MB y el F16 unos 1,51 GB; los Safetensors FP32 completos ocupan 14,4 GB en el repositorio.
- Opciones de despliegue: llama.cpp (versión b10537 indicada en la model card) mediante `llama-server`, con plantilla de chat propia y API compatible con chat completions.
- Configuración de servicio sugerida: contexto de 4096 (`-c 4096`), batch de 256 (`-b 256`), 6 hilos (`-t 6`), una sola ranura (`-np 1`) y sin capas en GPU (`-ngl 0`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stream-1 Mini | 751.632.384 | 4.096 tokens probados | Limpieza de dictado en inglés | stream-1-mini-license (comercial con atribución) | Hugging Face, GGUF y Safetensors |
| Qwen/Qwen3-0.6B-Base | no disponible en la información | no disponible en la información | Modelo base generalista | no disponible en la información | Hugging Face |
| Alternativas especializadas en limpieza de dictado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Está especializado en limpieza de dictado: no es un modelo conversacional general ni un asistente de razonamiento.
- La model card reconoce errores conocidos de limpieza y de entidades, y advierte de que esta revisión no garantiza ausencia de regresiones.
- Las sugerencias de vocabulario son candidatos de ortografía, no sustituciones forzadas, por lo que pueden no aplicarse.
- No convierte comandos hablados de "period", "full stop", "comma" ni "question mark" en esta versión.
- Debe usarse con los prompts de sistema y la plantilla de chat exactos; un uso distinto puede degradar la calidad.
- La inferencia recomendada es determinista (temperature 0, top_k 1); desviarse de esa configuración no está evaluado.
- El contexto probado es limitado (4.096 tokens de entrada y 512 de salida), lo que restringe transcripciones largas.
- La licencia permite uso comercial con atribución, pero exige respetar los términos de `LICENSE`, `LICENSE-APACHE-2.0` y `NOTICE`.
- No se han publicado benchmarks que permitan estimar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperstream/stream-1-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base/tree/da87bfb608c14b7cf20ba1ce41287e8de496c0cd
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- llama.cpp b10537: https://github.com/ggml-org/llama.cpp/releases/tag/b10537
