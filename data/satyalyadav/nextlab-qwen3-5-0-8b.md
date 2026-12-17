# satyalyadav/nextlab-qwen3.5-0.8b

## Resumen

Next Lab Qwen3.5-0.8B es un ajuste fino completo en BF16 del modelo base Qwen/Qwen3.5-0.8B, desarrollado por satyalyadav en el marco del proyecto ASU Next Lab. Está especializado en respuesta a preguntas con fundamento documental (grounded question answering) y RAG conversacional sobre el corpus privado de Next Lab, con un enfoque explícito en la generación de citas válidas y en la negativa honesta cuando la respuesta no está respaldada por el contexto recuperado.

El modelo tiene 752.393.024 parámetros y se distribuye en dos formatos: pesos BF16 en safetensors para uso con Transformers y un GGUF cuantizado en Q8_0 de 775 MB pensado para inferencia local con llama.cpp en GPUs de portátil con 4 GB de VRAM. La licencia es Apache 2.0 y el único idioma declarado es inglés.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede superar ampliamente a su base en tareas de QA con recuperación (72,9% de precisión estricta frente al 54,3% del base con RAG), manteniendo una tasa alta de negativas honestas (9/11) y citas válidas (54/54), lo que lo hace útil para asistentes documentales con requisitos de trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF, 775 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y se ha sometido a un ajuste fino completo en BF16 sobre el clúster Sol de ASU Research Computing. No se trata de un LoRA, sino de un fine-tune de todos los pesos del modelo base.

El entrenamiento incorpora varias técnicas específicas orientadas a la fiabilidad en RAG: pérdida de media de tokens por ventana de acumulación, ponderación calibrada del primer token, ejemplos de negativa con negativos duros no conflictivos y ejemplos de atribución con dos entidades. Los pesos publicados resultan de la fusión lineal en el espacio de pesos de tres checkpoints de la misma ola de entrenamiento (identificador `w4-r2b1-tri-hnaw40-attr30-hn70-30-lin`). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, más allá de que proviene del corpus privado de Next Lab.

## Capacidades

- Generación de texto y respuesta a preguntas con fundamento documental (grounded QA).
- RAG conversacional multi-turno sobre pasajes recuperados.
- Generación de citas y verificación de validez de las mismas.
- Negativa honesta: el modelo declina responder preguntas factuales que no puede contestar con el contexto suministrado.
- Atribución de entidades (ejemplos de atribución con dos entidades durante el entrenamiento).
- Modo conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingüe: no disponible; solo inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente documental interno sobre el corpus de Next Lab: el modelo responde preguntas factuales usando los 5 pasajes recuperados por búsqueda híbrida BM25 + densa, y cita las fuentes; su entrenamiento específico en atribución y citas válidas (54/54 en el benchmark) lo hace adecuado para este escenario.
- Atención al cliente con base de conocimiento: puede gestionar conversaciones multi-turno apoyadas en recuperación, declinando responder cuando la información no está en el contexto, lo que reduce el riesgo de respuestas inventadas.
- Verificación de afirmaciones y control de alucinaciones: la tasa de negativas honestas (9/11 en el benchmark) permite usarlo como filtro en pipelines donde una respuesta incorrecta es más costosa que una negativa.
- Despliegue en portátiles y equipos de borde: el GGUF Q8_0 de 775 MB cabe en 4 GB de VRAM y se ejecuta con llama.cpp y `llama-server`, lo que permite asistentes locales sin conexión.
- Integración en pipelines de CI/CD de documentación: puede validar que las respuestas generadas citan pasajes existentes del índice, usando la comprobación de validez de citas como criterio de aceptación.
- Demo interactiva con Gradio: el repositorio incluye `demo/run.sh` con configuración `configs/demo.toml` para levantar una interfaz en `http://127.0.0.1:7860`, útil para evaluación cualitativa por parte de equipos no técnicos.
- Chat por terminal: el script `scripts/serve-local-gguf.sh` junto con `nextlab rag chat --base-url http://127.0.0.1:8081/v1` permite un asistente de línea de comandos sobre el índice local.

## Benchmarks y rendimiento

El benchmark de desarrollo fijo consta de 70 preguntas, con los mismos 5 pasajes superiores recuperados mediante búsqueda híbrida BM25 + densa, decodificación greedy y evaluación de hechos requeridos, validez de citas y negativas apropiadas.

| Modelo | Precision estricta dev | Respondibles | Negativas honestas | Citas validas | Respondibles a libro cerrado |
|---|---:|---:|---:|---:|---:|
| Base Qwen3.5-0.8B (sin RAG) | 3/70 (4,3%) | 1/59 | 2/11 | N/A | 1/59 |
| Base Qwen3.5-0.8B + RAG | 38/70 (54,3%) | 30/59 | 8/11 | 54/54 (100%) | 1/59 |
| Baseline LoRA inicial (media) | 42,1/70 (60,2%) | 35,0/59 | 7,1/11 | 100% | 0-2/59 |
| Modelo publicado | 51/70 (72,9%) | 42/59 | 9/11 | 54/54 (100%) | 0/59 |

El modelo publicado supera al base con RAG en 18,6 puntos porcentuales, con un intervalo de confianza bootstrap pareado del 95% de +8,6 a +28,6 puntos. Tres semillas con `ftok=3.0` y negativos duros no conflictivos obtuvieron 50, 49 y 47 sobre 70 (media 48,7/70, 69,5%), con una media de 10,0/11 negativas honestas y reproducibilidad bit a bit. A libro cerrado, el modelo publicado obtuvo 2/70, con 0/59 en preguntas respondibles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con el GGUF Q8_0 de 775 MB según la model card; el BF16 en safetensors requiere del orden de 1,5 GB de pesos más overhead de activaciones y KV cache (estimación no confirmada en la información disponible).
- GPU recomendadas: el autor menciona explícitamente GPU de portátil con 4 GB de VRAM para el GGUF; no se indican GPUs de datacenter concretas.
- Cabe en GPU de consumo: sí, en GPUs de portátil con 4 GB de VRAM usando Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), Transformers con `AutoModelForCausalLM` (requiere una versión de Transformers compatible con Qwen3.5), endpoints de Hugging Face y el stack `nextlab rag` del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next Lab Qwen3.5-0.8B | 752 M | No disponible | 51/70 (72,9%) con RAG | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-0.8B (base) | No disponible | No disponible | 38/70 (54,3%) con RAG | No disponible | Hugging Face |
| Baseline LoRA inicial | No disponible | No disponible | 42,1/70 (60,2%) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría fuera del benchmark propio del autor.

## Limitaciones y advertencias

- El modelo está entrenado para el corpus privado de Next Lab; fuera de ese dominio su comportamiento con RAG no está evaluado.
- El corpus es privado porque las páginas, artículos y transcripciones de origen no tienen licencia de redistribución general, por lo que el uso completo del sistema requiere acceso autorizado a `satyalyadav/nextlab-corpus`.
- A libro cerrado el rendimiento es muy bajo (0/59 en preguntas respondibles), por lo que no debe usarse sin recuperación para preguntas factuales.
- Solo inglés declarado; no hay evaluación multilingüe.
- Riesgo de alucinación reducido por diseño (negativas honestas), pero no eliminado: 2 de 11 preguntas no respondibles no se declinaron correctamente en el benchmark.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con pasajes largos.
- La licencia Apache 2.0 permite uso comercial, pero el corpus asociado tiene restricciones de acceso y redistribución independientes.
- El repositorio tiene 382 descargas y 0 likes en el momento de la consulta; es un modelo de nicho con validación externa limitada.
- Requiere una versión de Transformers que soporte Qwen3.5 para cargar los pesos BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satyalyadav/nextlab-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Repositorio de código y quickstart: https://github.com/asu-nextlab/nextlab-rag#quickstart
- Corpus privado e índice de recuperación: https://huggingface.co/datasets/satyalyadav/nextlab-corpus
- Guía del asistente local: https://github.com/asu-nextlab/nextlab-rag/blob/main/docs/local-assistant.md
- Comandos de entrenamiento: https://github.com/asu-nextlab/nextlab-rag#training
