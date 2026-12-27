# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r14

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r14 es un ajuste fino (SFT con LoRA e integración posterior) del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318. Está especializado en responder preguntas de tipo RAG (generación aumentada por recuperación) sobre la Wikipedia en japonés: recibe un prompt con material recuperado y devuelve un JSON con la respuesta y el identificador del fragmento (`chunk_id`) que la respalda.

El modelo se construyó para el trabajo final del curso «LLM講座2 2026», una competición en la que Qwen3.5-0.8B debía responder preguntas sobre Wikipedia japonesa recuperando contexto. El ajuste parte de una media ponderada de pesos de tres versiones anteriores (r6, r11 y r8), sobre la que se aplicó LoRA y luego se integró. El conjunto de entrenamiento combinó 6.085 ejemplos sintéticos generados por reglas y código (con 6, 8 y 10 documentos recuperados adjuntos) más parte de los datos de entrenamiento previos, durante una época.

Cuenta con 873.438.784 parámetros de pesos completos según los metadatos del Hub, tamaño de repositorio de 1,8 GB y licencia Apache-2.0. Su relevancia actual es acotada pero interesante como caso práctico de ajuste muy específico de un modelo sub-1B para una tarea de lectura extractiva en RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo Qwen3.5, arquitectura `qwen3_5`), con soporte image-text-to-text y text-generation |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (los datos de entrenamiento están en japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos del repositorio: pipeline `text-generation`, 162 descargas, 0 likes, creado el 2026-11-26, actualizado el 2026-12-27, etiqueta `endpoints_compatible` y región US.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 (etiqueta `qwen3_5` en el Hub). La model card no documenta detalles adicionales de arquitectura, como número de capas, dimensiones, uso de atención estándar o variantes eficientes, ni la longitud de contexto del base.

El entrenamiento consistió en un ajuste LoRA con SFT sobre una media ponderada de pesos de tres checkpoints previos (r6, r11 y r8), seguido de integración de los adaptadores. Los datos fueron 6.085 ejemplos sintéticos más una parte de los datos de entrenamiento anteriores, en una sola época. Las preguntas se generaron con reglas y código, sin intervención de LLM ni corrección humana, y las preguntas de dos pasos se sintetizaron encadenando preguntas de los datasets originales mediante nombres de artículo y plantillas. Las fuentes citadas son JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), `cl-nagoya/auto-wiki-qa` (CC BY-SA 4.0) y el conjunto de fragmentos distribuido en el curso (Wikipedia japonesa, CC BY-SA 4.0). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto a partir de contexto recuperado, en formato de prompt tipo RAG (equivalente a `answer_prompt` del notebook de entrega).
- Producción de salida estructurada JSON con los campos `answer` y `chunk_id`, es decir, respuesta extractiva con atribución al fragmento de origen.
- Lectura de contextos con 6, 8 o 10 documentos adjuntos, según los datos de entrenamiento.
- Preguntas de dos saltos (multi-hop) sobre artículos de Wikipedia japonesa enlazados por nombre de artículo.
- Capacidad image-text-to-text heredada de la arquitectura del base, aunque no se documenta entrenamiento específico para visión.
- Capacidades conversacionales y de generación de texto general heredadas del base Qwen3.5-0.8B, no evaluadas en el ajuste.
- Tool calling, agentes, matemáticas y otras capacidades generales: no disponibles / no documentadas para este ajuste.

## Casos de uso

- Lectura extractiva en pipelines RAG sobre Wikipedia japonesa: el modelo recibe el prompt con los documentos recuperados y devuelve `{"answer", "chunk_id"}`, integrándose directamente en un pipeline de recuperación-lectura donde el índice devuelve fragmentos y se necesita atribución de la respuesta.
- Sistemas de pregunta-respuesta con citación de fuente: la combinación de respuesta y `chunk_id` permite mostrar al usuario el fragmento exacto que respalda la respuesta, útil en entornos que requieren trazabilidad.
- Evaluación de recuperadores (retrieval evaluation): al poder alimentar 6, 8 o 10 documentos por consulta, el modelo sirve para medir cómo cambia la precisión del lector según la profundidad del ranking del recuperador.
- Prototipado rápido en hardware limitado: con menos de 900 millones de parámetros y pesos safetensors de 1,8 GB, permite experimentar con RAG en japonés en una sola GPU de consumo.
- Preguntas multi-hop sobre enciclopedias: los datos de entrenamiento incluyen preguntas encadenadas por artículo, por lo que el modelo atiende consultas que requieren combinar dos hechos enlazados.
- Base para ajustes posteriores de dominio: el checkpoint puede servir de punto de partida (fine-tuning adicional con LoRA) para tareas de lectura de documentos en otros dominios o idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluación propio del curso, pero no incluye métricas numéricas ni compara con modelos similares.

## Requisitos de hardware

- VRAM estimada: con 873,4 millones de parámetros, en FP16/BF16 se requiere aproximadamente 1,7-1,8 GB solo de pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 0,9-1 GB, y en 4 bits, unos 0,5-0,6 GB.
- GPUs recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente en FP16; tarjetas de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en una gama amplia de tarjetas consumer, e incluso en algunos sistemas integrados con más de 6-8 GB de memoria compartida.
- Opciones de despliegue: transformers (formato nativo safetensors); los formatos GGUF/llama.cpp, vLLM, TGI u Ollama no están documentados para este checkpoint, aunque al ser un modelo de la familia Qwen3.5 sub-1B es previsible que pueda convertirse.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r14 | 873,4 M | no disponible | sin métricas publicadas | Apache-2.0 | Hugging Face (162 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B (aprox.) | no disponible | no disponible en la información dada | Apache-2.0 | Hugging Face, modelo base oficial |
| Modelos sub-1B generalistas de la misma familia (Qwen3.5) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

Como referencia, el único punto de comparación directo documentado es el modelo base Qwen/Qwen3.5-0.8B, del que este checkpoint hereda arquitectura, licencia y soporte en transformers, pero al que añade especialización en lectura RAG en japonés con salida JSON y atribución de fragmento.

## Limitaciones y advertencias

- Alcance muy restringido: está entrenado específicamente para un formato de prompt (`answer_prompt` del notebook de entrega) y un dominio concreto (Wikipedia japonesa con fragmentos del curso); fuera de ese formato la calidad de la salida JSON no está garantizada.
- Riesgo de alucinación: al ser un modelo de 0,8 B ajustado con SFT sobre datos sintéticos generados por reglas, puede inventar respuestas o devolver un `chunk_id` que no corresponda a la evidencia.
- Datos sintéticos sin verificación humana: las preguntas se crearon con reglas y plantillas, sin revisión manual ni LLM, lo que puede introducir artefactos y sesgos en el formato de respuesta.
- Idiomas: aunque el base es multilingüe, este ajuste solo se ha entrenado con datos en japonés; no hay evidencia de buen rendimiento en castellano.
- Licencia de los datos de entrenamiento: las fuentes (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y los fragmentos del curso) tienen licencias CC BY-SA 3.0/4.0, con obligación de compartir igual y atribución; esto puede afectar a usos derivados, más allá de que los pesos se distribuyan como Apache-2.0.
- Baja adopción: 0 likes y 162 descargas; no hay revisión comunitaria, benchmarks ni soporte documentado.
- No se documenta el contexto máximo efectivo, por lo que conviene asumir el del modelo base antes de usarlo en producción.
- Tamaño de repo de 1,8 GB para 873 M de parámetros sugiere que el checkpoint puede incluir más de una copia de pesos o metadatos adicionales; conviene verificar los archivos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r14
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
