# strangelab/grounded-sentence-editor-4b

## Resumen

Grounded Sentence Editor 4B es un adaptador LoRA desarrollado por Strange Lab sobre el modelo base Qwen/Qwen3.5-4B, especializado en edición factual de frases: identifica y elimina oraciones no respaldadas por unas notas verificadas, manteniendo intacto el resto del borrador. El adaptador pesa 116 MiB y se distribuye bajo licencia Apache-2.0, lo que facilita su integración en pipelines de corrección editorial y control de alucinaciones.

El problema que resuelve es acotado pero relevante: en flujos de generación de texto con recuperación (RAG) o redacción asistida, los borradores suelen incluir afirmaciones sin respaldo documental. Este modelo recibe un borrador en inglés y una lista de hechos verificados, y devuelve los índices (base 1) de las oraciones que deben eliminarse junto con el párrafo editado. En su conjunto de evaluación archivístico de 64 borradores, logra 61 ediciones exactas frente a 48 de MiniCheck RoBERTa Large y 41 de Qwen3.5-9B sin ajustar.

La relevancia actual radica en que ofrece una alternativa de 4B parámetros con rendimiento superior a clasificadores de factualidad dedicados y a modelos base más grandes en esta tarea concreta, con un coste de despliegue muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador de 116 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite indicado para prompt y respuesta combinados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. El adaptador se distribuye como pesos PEFT en formato safetensors y requiere cargar el modelo base Qwen3.5-4B para su inferencia. La tarea está formulada como generación de texto estructurada: el modelo recibe un borrador de una sola oración a diez oraciones junto con notas verificadas, y produce los índices de las oraciones a eliminar y el párrafo resultante.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el conjunto de evaluación archivístico (24 errores auténticos, 12 adiciones controladas, 18 borradores limpios y 10 borradores de afirmaciones mixtas) y un conjunto ficticio de 16 casos están disjuntos del entrenamiento por documento fuente y por pasaje de 12 palabras, lo que sugiere un cuidado en la separación de datos. El prompt y la respuesta deben caber en 1.024 tokens del modelo.

## Capacidades

- Edición factual de frases: detecta oraciones no respaldadas por notas verificadas y las marca para eliminación.
- Salida estructurada: devuelve índices base 1 de oraciones eliminadas y el párrafo editado.
- Preservación de contenido limpio: en el conjunto de evaluación preservó 18 de 18 borradores limpios sin cambios.
- Manejo de borradores de 2 a 10 oraciones en un solo párrafo.
- Procesamiento en inglés exclusivamente.
- Integración mediante PEFT sobre Qwen3.5-4B; no se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Control de alucinaciones en borradores RAG: dado un borrador generado a partir de documentos recuperados y las notas verificadas de las fuentes, el modelo elimina las oraciones sin respaldo antes de publicar la respuesta.
- Redacción asistida en servicios públicos: la model card evalúa borradores de servicio público; el modelo puede filtrar afirmaciones no verificadas en comunicados y textos administrativos antes de su revisión humana.
- Pipeline de corrección editorial automatizada: integrado en un runner que recibe JSON con `draft` y `notes`, devuelve índices de eliminación y el párrafo editado para su revisión o publicación directa.
- Auditoría de contenido factual: como paso previo a la publicación de textos generados, marcando oraciones que no se sostienen en las notas de referencia.
- Generación de informes con citas verificadas: en flujos donde cada afirmación debe estar respaldada por una nota, el modelo actúa como filtro final de consistencia.
- Evaluación comparativa de pipelines de factualidad: sirve como componente de referencia frente a clasificadores como MiniCheck o Horizon Hallucination Guard en tareas de edición a nivel de oración.
- Limpieza de borradores multioración en entornos de baja latencia: al ser un adaptador sobre un modelo de 4B, puede desplegarse en GPU consumer con requisitos moderados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero) sobre el conjunto Strange Lab de borradores de servicio público retenidos:

| Modelo | Ediciones exactas archivísticas | Errores auténticos corregidos | Borradores limpios preservados | Ediciones exactas ficticias |
|---|---:|---:|---:|---:|
| Grounded Sentence Editor 4B | 61/64 | 22/24 | 18/18 | 16/16 |
| MiniCheck RoBERTa Large | 48/64 | 11/24 | 18/18 | 11/16 |
| Horizon Hallucination Guard Base | 46/64 | 9/24 | 18/18 | 10/16 |
| Horizon Hallucination Guard Small | 44/64 | 7/24 | 18/18 | 10/16 |
| Stock Qwen3.5-9B | 41/64 | 17/24 | 12/18 | 7/16 |
| Stock Qwen3.5-4B | 37/64 | 15/24 | 11/18 | 9/16 |

El autor reporta además 41 eliminaciones archivísticas correctas y una eliminación extra (precisión del 97,6%), con dos eliminaciones omitidas. En revisión ciega, 49 de 54 salidas archivísticas elegibles se consideraron listas para publicar, frente a 32/54 de Qwen 4B sin ajustar y 41/54 de Qwen 9B sin ajustar. En el conjunto ficticio, 12 de 12 salidas elegibles se consideraron listas.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 116 MiB; el modelo base Qwen3.5-4B requiere aproximadamente 8-10 GB en precisión completa (fp16/bf16) y menos con cuantización (no se documentan tipos de cuantización específicos).
- GPU recomendadas: la model card indica que el ejemplo se verificó en una NVIDIA L40S con Python 3.12.
- GPU consumer: por el tamaño del modelo base (4B), es plausible su ejecución en GPUs consumer de 12-16 GB o superiores, aunque no se documenta explícitamente.
- Opciones de despliegue: el repositorio incluye un runner (`editor.py`) con soporte `--device cuda`; al ser un adaptador PEFT sobre un modelo de la familia Qwen, es compatible con frameworks estándar de inferencia, aunque no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ediciones exactas (archivo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grounded Sentence Editor 4B | 4B (base) + LoRA | 1.024 tokens | 61/64 | Apache-2.0 | Hugging Face (strangelab) |
| MiniCheck RoBERTa Large | RoBERTa Large (~355M) | No disponible | 48/64 | No disponible en la información | Hugging Face (lytang) |
| Horizon Hallucination Guard Base | No disponible | No disponible | 46/64 | No disponible en la información | Hugging Face (Horizon-Labs) |
| Stock Qwen3.5-9B | 9B | No disponible | 41/64 | No disponible en la información | Hugging Face (Qwen) |
| Stock Qwen3.5-4B | 4B | No disponible | 37/64 | No disponible en la información | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- El contexto está limitado a 1.024 tokens para prompt y respuesta combinados, lo que restringe los borradores a un párrafo de 2 a 10 oraciones.
- Los resultados de benchmarks son declarados por el autor y no están verificados por terceros (`verified: false`).
- El modelo está diseñado para eliminar oraciones completas; no realiza ediciones parciales ni reescrituras dentro de una oración.
- Se detectó una eliminación extra en el conjunto archivístico (una oración mixta cuyos hechos verificados permanecían en otras partes del párrafo), lo que indica riesgo de pérdida de información en oraciones con contenido mixto.
- Riesgo de alucinación inherente al modelo base Qwen3.5-4B; el adaptador mitiga pero no elimina este comportamiento.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse también las condiciones del modelo base Qwen3.5-4B.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del dominio de borradores de servicio público.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/grounded-sentence-editor-4b
- Pesos del adaptador: https://huggingface.co/strangelab/grounded-sentence-editor-4b/resolve/main/adapter_model.safetensors?download=true
- Resultados en formato máquina: benchmark-results.json (referenciado en la model card)
- MiniCheck RoBERTa Large: https://huggingface.co/lytang/MiniCheck-RoBERTa-Large/tree/74c8919647e61ed0f71bc177d94f10930f090068
- Horizon Hallucination Guard Base: https://huggingface.co/Horizon-Labs/hallucination-guard-base/tree/f2b5fe364a78f7d4f171c08a534e998f98dc966f
- Horizon Hallucination Guard Small: https://huggingface.co/Horizon-Labs/hallucination-guard-small/tree/de598b4cc414e19b3572160b1aa02e874a5b6a82
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
