# strangelab/stet-9b

## Resumen

Stet-9B es un modelo de lenguaje de 9.000 millones de parámetros desarrollado por Strange Lab, obtenido mediante ajuste fino (fine-tuning) supervisado y DPO con LoRA/PEFT sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en edición de prosa en inglés: reescritura, corrección de estilo, copyediting y proofreading con preservación estricta de los hechos y matices del texto fuente.

El modelo aborda un problema concreto de los asistentes de escritura basados en LLM: la tendencia a alterar el significado, los tiempos verbales, las atribuciones o las excepciones al "mejorar" un texto. Stet-9B incorpora un flujo de verificación y reparación (verify-and-repair) con un auditor emparejado que detecta cambios semánticos no deseados en una segunda pasada.

Es relevante porque demuestra que un ajuste fino pequeño (LoRA + DPO) sobre un modelo abierto de 9B puede superar a su base en una tarea concreta y acotada, con un paquete GGUF de 5,71 GB que cabe en GPU de consumo para edición local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) |
| Parámetros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos principales); GGUF en el paquete de 5,71 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Stet-9B parte de Qwen/Qwen3.5-9B y se ajusta mediante LoRA/PEFT seguido de DPO (Direct Preference Optimization), según las etiquetas de la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la arquitectura interna exacta del modelo base.

La innovación técnica destacable es el flujo de verificación en dos pasadas: el modelo editor genera una reescritura y un auditor emparejado (incluido en el paquete GGUF) revisa el resultado para detectar cambios de tiempo verbal, pérdida de atribuciones o alteraciones de alcance, marcándolos con etiquetas como `[tense_shift]`. En los ejemplos publicados, el auditor restaura formulaciones originales cuando detecta un cambio semántico indebido.

## Capacidades

- Edición y reescritura de prosa en inglés con preservación de hechos, fechas, excepciones y atribuciones.
- Copyediting y proofreading orientados a claridad y concisión.
- Reescritura de prosa técnica y conversión de notas fuente en párrafos.
- Verificación y reparación en dos pasadas mediante auditor emparejado.
- Soporte conversacional con instrucciones tipo brief ("Make my writing clearer. Keep every date, exception and attribution.").
- Compatibilidad con vLLM y endpoints compatibles (según etiquetas).
- No disponible: tool calling, agentes multi-paso, visión, audio, razonamiento matemático o generación de código.

## Casos de uso

- Edición local de documentos con llama.cpp: el paquete GGUF de 5,71 GB incluye editor, auditor y cliente Python, permitiendo corregir borradores en una máquina sin conexión a la nube.
- Copyediting de documentación técnica: el modelo reescribe prosa técnica manteniendo terminología y matices, verificando en la segunda pasada que no se alteren tiempos verbales ni condiciones técnicas.
- Revisión de textos legales o administrativos: en el ejemplo publicado (consulta del Ministerio de Justicia británico), Stet-9B preservó expresiones como "have been working closely" frente a modelos base que las convertían en acciones completadas.
- Conversión de notas de campo en párrafos: el ejemplo de las notas sobre la prueba de salmuera en Route 18 muestra cómo el modelo mantiene ubicaciones ("west yard"), límites de observación y atribuciones al redactar.
- Asistente de escritura para redactores no nativos: reescritura de borradores en inglés manteniendo el contenido factual intacto.
- Pipeline editorial con verificación: integración del modelo editor y del auditor como dos etapas de un flujo automatizado que marca posibles cambios semánticos antes de la publicación.
- Reescritura de borradores generados por IA: aunque la model card sugiere Byline-9B para humanización completa, Stet-9B puede usarse para pasadas de precisión factual sobre textos generados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 96 tareas de edición emparejadas, con juez ciego en ambos órdenes de presentación y umbral de reparación fijo (distinto del helper descargable):

| Rival | Victorias Stet | Victorias rival | Empates | Desacuerdos por orden |
|---|---|---|---|---|
| Cadence-9B | 86 | 6 | 1 | 3 |
| Qwen3.5-9B stock | 71 | 13 | 1 | 11 |
| Qwen3.5-9B con prompt estricto y self-check | 32 | 32 | 18 | 14 |

En 80 reescrituras, Stet-9B conservó el 97,54% de los hechos y el 96,84% de las matizaciones, con 19 errores frente a 27 de Qwen con prompt estricto. En las 16 tareas de notas, el juez prefirió a Qwen estricto en 9 y a Stet en 3. En una comprobación separada de las versiones descargables, ambas conservaron todos los hechos materiales en 4 de 5 ediciones.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 18 GB (tamaño del repositorio de pesos: 18,1 GB), por lo que requiere GPU con al menos 18-24 GB (A10, L4, RTX 3090/4090 con margen).
- VRAM estimada para GGUF cuantizado: el paquete GGUF ocupa 5,71 GB, apto para GPU de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GPU recomendadas: A100/H100 para BF16 y despliegue en producción; RTX 4090 o similar para inferencia local en BF16; GPUs de 8-12 GB para GGUF.
- Opciones de despliegue: vLLM (etiqueta oficial), llama.cpp (con el paquete GGUF y el cliente Python incluido), Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en edición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B | 9B | No disponible | 86/96 vs Cadence-9B; 71/96 vs Qwen3.5-9B | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Cadence-9B (abhisheke203) | 9B | No disponible | 6/96 vs Stet-9B | No disponible | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | 13/96 vs Stet-9B | No disponible | Hugging Face |
| Byline-9B (strangelab) | 9B | No disponible | Orientado a humanización de borradores IA | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los resultados de benchmarks son declarados por el autor y marcados como `verified: false`.
- El umbral de reparación fijo usado en la tabla de benchmarks difiere del helper descargable, que genera un veredicto; el propio autor advierte de revisar siempre el resultado frente a la fuente.
- En tareas de notas (16 de las 96), el juez prefirió a Qwen estricto en 9 casos frente a 3 de Stet, lo que indica menor ventaja en ese subtipo.
- Riesgo de alucinación no cuantificado en la información disponible; el flujo de auditoría reduce pero no elimina errores semánticos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B.
- No dispone de tool calling, agentes, visión ni capacidades de razonamiento matemático declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/stet-9b
- Paquete GGUF: https://huggingface.co/strangelab/stet-9b-GGUF
- Byline-9B (modelo relacionado): https://huggingface.co/strangelab/byline-9b-humanizer
- Cadence-9B (modelo comparado): https://huggingface.co/abhisheke203/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Mediciones y limitaciones: https://huggingface.co/strangelab/stet-9b/blob/1529000c508ceecaadf7090ec0825425e2c5ef92/README.md
