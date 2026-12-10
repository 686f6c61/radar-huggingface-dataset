# ThakiCloud/FactGuard-General-4B-v2

## Resumen

FactGuard-General-4B-v2 es un modelo pequeño de verificación de afirmaciones (claim–evidence verification) desarrollado por ThakiCloud. Se construye mediante un fine-tuning LoRA sobre Qwen/Qwen3.5-4B y su función es leer un conjunto de líneas de evidencia (F1–F9) junto con una afirmación atómica, y devolver una de cuatro etiquetas: SUPPORTED, CONTRADICTED, NOT_VERIFIABLE o STALE. No busca evidencia ni conoce la verdad del mundo: solo juzga la relación lógica entre la afirmación y la evidencia que se le entrega.

El modelo pertenece a la familia FactGuard, en la que esta variante es el miembro "Generalist", entrenado para funcionar en cualquier dominio, frente a los modelos "Specialist" (4B, 8B, 9B y 27B) orientados a afirmaciones de precios de SaaS. El checkpoint contiene los pesos BF16 ya fusionados (LoRA integrado en el modelo base), por lo que no requiere configuración de adaptadores. Cuenta con 4.659.865.088 parámetros totales y un límite de 1.024 tokens de entrada.

Es relevante ahora porque ofrece una primitiva de verificación ligera y desplegable en hardware modesto para pipelines de grounding y fact-checking, aunque se publica como research preview: no superó su propio test de aceptación pre-registrado (0,896 frente al umbral de 0,910) y su rendimiento sobre respuestas reales de IA no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal heredada de Qwen3.5-4B (torre de visión, pesos MTP y ficheros de procesador conservados sin cambios; visión no entrenada) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens de entrada como máximo (según instrucciones de uso) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16 fusionados) |
| Idiomas soportados | ko, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a, Apache-2.0) y conserva la disposición multimodal completa del base, incluida la torre de visión, aunque los pesos de visión no se entrenaron y no se reclama ninguna capacidad de verificación de imágenes. El ajuste se realizó con un LoRA nuevo (r=16, alpha=32) sobre las proyecciones de atención, linear-attention y MLP del modelo de lenguaje, excluyendo visión: 1 época, 2.594 pasos, batch 4×4, lr 5e-5, longitud máxima 1.024 y semilla 0. La fusión se hizo en fp32 con la fórmula W' = W + (B·A)·alpha/r y se almacenó en BF16. El entrenamiento se ejecutó en una NVIDIA B200 durante 2.551 segundos.

El conjunto de entrenamiento consta de 41.515 filas no publicadas: 28.519 de verificación numérica/temporal sintética generada por código propio con nombres ficticios; 9.996 de MultiNLI restringidas a géneros de no ficción (government, slate, telephone, travel), excluyendo el género FICTION por mezclar obras con licencia Creative Commons ShareAlike; y 3.000 de tablas sintéticas de precios y características con marcas ficticias. No se usaron datos de AI-Hub, ni datos generados por API de modelos comerciales, ni FEVER, TabFact o CUAD. La innovación técnica principal es el contrato de etiquetas: se lee la probabilidad de cuatro tokens de etiqueta en la posición de respuesta y se aplica softmax sobre sus logits, con dos cabezas de prompt (`head_general` para cualquier dominio y `head_saas_pricing` por compatibilidad).

## Capacidades

- Verificación de afirmaciones atómicas contra evidencia suministrada, devolviendo SUPPORTED, CONTRADICTED, NOT_VERIFIABLE o STALE.
- Distinción explícita entre información ausente (NOT_VERIFIABLE) y contradicción explícita (CONTRADICTED).
- Detección de evidencia obsoleta o fechada en el pasado (STALE).
- Verificación numérica y temporal sobre tablas y datos estructurados.
- Clasificación de relación tipo NLI (entailment, contradiction, neutral) con etiqueta adicional de obsolescencia.
- Funcionamiento en cualquier dominio mediante `head_general`.
- Soporte de coreano e inglés.
- No realiza búsqueda de evidencia ni genera explicaciones: solo clasifica la relación claim–evidencia.
- No se reclama capacidad de visión pese a conservar la torre multimodal.

## Casos de uso

- Verificación de respuestas de asistentes: dado un conjunto de fragmentos recuperados (RAG) y una frase de la respuesta generada, el modelo etiqueta si está respaldada, contradicha o no verificable, actuando como filtro previo a la publicación.
- Grounding en pipelines de recuperación aumentada: insertar el modelo tras el retriever para validar cada afirmación atómica contra los documentos recuperados antes de mostrarla al usuario.
- Monitorización de precios y fichas de producto: con `head_saas_pricing` o `head_general`, comprobar si una afirmación sobre planes y características coincide con la tabla de precios vigente y marcar como STALE las basadas en datos antiguos.
- Auditoría de contenidos con fecha: detectar afirmaciones sostenidas solo por evidencia fechada en el pasado, útil en informes financieros, normativa o documentación técnica que caduca.
- Control de calidad en generación automática: clasificar pares claim–evidencia en lotes para medir la tasa de afirmaciones no soportadas en un corpus generado y priorizar revisión humana.
- Moderación de desinformación en coreano e inglés: preclasificar afirmaciones frente a fuentes aportadas por el equipo editorial, derivando solo los casos dudosos a verificación manual.
- Enriquecimiento de datasets de NLI: etiquetar automáticamente pares de evidencia y afirmación para construir corpus de entrenamiento o evaluación con las cuatro clases del contrato.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Test de aceptación pre-registrado (conjunto de desarrollo Specialist, contrato de etiquetas legacy) | 0,896 | Umbral 0,910 (no superado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que todas las cifras provienen de conjuntos de desarrollo o sintéticos propios y que el rendimiento sobre respuestas reales de IA no está verificado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 10–12 GB.
- En cuantización de 8 bits cabría en GPUs de 8 GB; en 4 bits, en torno a 3–4 GB (estimación a partir del tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), A100 o H100 para despliegues de mayor throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (método documentado); vLLM, TGI, llama.cpp u Ollama no están confirmados por el autor, aunque al ser safetensors estándar son viables con conversión.
- Latencia y throughput: no disponibles. El prompt debe enviarse como texto plano, sin plantilla de chat, con `add_special_tokens=False` y un máximo de 1.024 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FactGuard-General-4B-v2 | 4,66B | 1.024 tokens de entrada | Verificación claim–evidencia generalista | Apache-2.0 | Hugging Face |
| FactGuard-4B | no disponible | no disponible | Verificación de precios SaaS (Specialist) | Apache-2.0 | Hugging Face |
| FactGuard-8B | no disponible (base Qwen3-8B) | no disponible | Verificación de precios SaaS (Specialist) | Apache-2.0 | Hugging Face |
| FactGuard-9B | no disponible (base Qwen3.5-9B) | no disponible | Verificación de precios SaaS (Specialist) | Apache-2.0 | Hugging Face |
| FactGuard-27B | no disponible (base Qwen3.8-27B) | no disponible | Verificación de precios SaaS (Specialist) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Research preview: no superó su test de aceptación pre-registrado (0,896 frente a 0,910) y su rendimiento en respuestas reales de IA no está verificado.
- Solo evalúa la relación entre la afirmación y la evidencia aportada; no conoce la verdad del mundo ni busca evidencia por sí mismo.
- La información ausente se clasifica como NOT_VERIFIABLE, no como CONTRADICTED; un uso incorrecto del contrato de etiquetas produce errores sistemáticos.
- Límite de 1.024 tokens de entrada y prompt en texto plano sin plantilla de chat; desviarse del formato documentado degrada el resultado.
- Idiomas limitados a coreano e inglés.
- Riesgo de alucinación inherente al modelo base, aunque la tarea es de clasificación con softmax sobre cuatro tokens.
- Sesgos potenciales derivados de MultiNLI (géneros de no ficción) y de los datos sintéticos generados por código propio con nombres y marcas ficticios.
- Pesos de visión no entrenados: no debe esperarse verificación de imágenes pese a conservar la torre multimodal.
- Licencia Apache-2.0 permite uso comercial, pero el estado de research preview y la falta de validación en producción desaconsejan desplegarlo sin evaluación propia.
- El conjunto de entrenamiento no se ha publicado, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/FactGuard-General-4B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección FactGuard: https://huggingface.co/collections/ThakiCloud/factguard-evidence-grounded-verification-6ad491c2e4d5ee0fad028b72
- FactGuard-4B (Specialist): https://huggingface.co/ThakiCloud/FactGuard-4B
- FactGuard-8B (Specialist): https://huggingface.co/ThakiCloud/FactGuard-8B
- FactGuard-9B (Specialist): https://huggingface.co/ThakiCloud/FactGuard-9B
- FactGuard-27B (Specialist): https://huggingface.co/ThakiCloud/FactGuard-27B
- FactGuard-General-4B-v2-LoRA: https://huggingface.co/ThakiCloud/FactGuard-General-4B-v2-LoRA
- FactGuard-General-4B-M050: https://huggingface.co/ThakiCloud/FactGuard-General-4B-M050
- FactGuard-4B-LoRA: https://huggingface.co/ThakiCloud/FactGuard-4B-LoRA
- FactGuard-8B-LoRA: https://huggingface.co/ThakiCloud/FactGuard-8B-LoRA
- FactGuard-9B-LoRA: https://huggingface.co/ThakiCloud/FactGuard-9B-LoRA
- FactGuard-27B-LoRA: https://huggingface.co/ThakiCloud/FactGuard-27B-LoRA
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
