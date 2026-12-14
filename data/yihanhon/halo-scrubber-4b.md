# yihanhon/halo-scrubber-4b

## Resumen

halo-scrubber-4b es un modelo de anonimización de texto (privacy scrubber) desarrollado por el usuario yihanhon para la competición White Circle Halo, en la categoría de post-entrenamiento. Se trata de un ajuste fino supervisado (SFT) mediante un adaptador LoRA de rango 64 sobre Qwen/Qwen3-4B-Instruct-2507, posteriormente fusionado en los pesos base. Su función es reescribir documentos eliminando detalles privados (nombres, correos, teléfonos, direcciones, números de cuenta y fechas) y sustituyéndolos por marcadores consistentes como `[PERSON_1]`, además de generalizar descripciones que permiten identificar a una persona concreta.

El modelo resuelve un problema clásico de cumplimiento normativo y protección de datos: la desidentificación de documentos antes de su publicación, compartición o análisis. A diferencia de aproximaciones basadas únicamente en reconocimiento de entidades, halo-scrubber-4b reescribe el texto completo, de modo que también elimina inferencias indirectas (por ejemplo, "el único herrador de un pueblo de 400 habitantes") que un simple etiquetado NER dejaría pasar.

Es relevante ahora porque ofrece una alternativa abierta, con licencia Apache 2.0 y basada en un modelo de 4B parámetros, para tareas de anonimización que hasta hace poco requerían modelos propietarios o pipelines ad hoc. El autor reporta una puntuación de 0,895 frente a 0,708 del modelo base en su propio conjunto de evaluación, y una tasa de fuga del 0,22 % de los detalles plantados frente al 18,3 % del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino SFT con LoRA de rango 64 fusionado |
| Parametros totales | 4B (según modelo base Qwen3-4B-Instruct-2507; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros, y se entrena mediante SFT con un adaptador LoRA de rango 64 sobre el fichero `train-sft-court.jsonl` del dataset `halo-scrubber-data`. Posteriormente, el adaptador se fusiona en los pesos base, por lo que el repositorio contiene pesos completos y no un adaptador separado. La configuración original del adaptador se conserva en el directorio `original_adapter_config/`.

La innovación principal no reside en la arquitectura, sino en la tarea y en el esquema de anotación: el modelo aprende a sustituir entidades privadas por marcadores consistentes y a generalizar descripciones identificativas. El autor menciona que, en los pasajes judiciales estrictos del fichero de entrenamiento, las referencias también enmascaran familiares, profesiones, estado de salud y condenas marcadas por DeepSeek-V4.1-Flash. El modelo admite dos modos de instrucción: uno estándar que conserva importes y otro estricto que enmascara además cuerpos, lugares, nacionalidades, cantidades y palabras descriptivas de personas, siguiendo el criterio de los anotadores del Text Anonymization Benchmark. No se detalla el volumen total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Anonimización y reescritura de documentos: sustituye nombres, correos, teléfonos, direcciones, números de cuenta y fechas por marcadores consistentes del tipo `[PERSON_1]`.
- Generalización de descripciones identificativas: convierte referencias indirectas ("el único herrador de un pueblo de 400 habitantes") en descripciones genéricas.
- Dos modos de instrucción: estándar (conserva importes) y estricto (enmascara cuerpos, lugares, nacionalidades, cantidades y descriptores de persona).
- Consistencia de marcadores: mantiene la misma etiqueta para la misma entidad a lo largo del documento.
- Procesamiento de pasajes judiciales y documentos con múltiples entidades.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Desidentificación de expedientes judiciales: el modelo está entrenado específicamente con pasajes judiciales estrictos y puede reescribir sentencias y resoluciones eliminando nombres, familiares, profesiones y datos de salud antes de su publicación o cesión a terceros.
- Publicación de documentación interna: permite compartir manuales, informes o actas con clientes y proveedores sustituyendo datos personales por marcadores consistentes, manteniendo la legibilidad del documento.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo a la ingesta de documentos en sistemas analíticos, reduce el riesgo de tratar datos personales sin base legal.
- Preparación de datasets para investigación: permite liberar corpus con información sensible enmascarada de forma coherente, preservando la estructura narrativa necesaria para tareas de NLP.
- Anonimización de transcripciones de atención al cliente: reescribe conversaciones multi-turno sustituyendo identificadores de clientes y agentes por marcadores, útil para análisis de calidad o entrenamiento de modelos.
- Revisión de contratos y documentos financieros: en modo estándar conserva los importes mientras enmascara titulares, cuentas y direcciones, lo que facilita la revisión por terceros.
- Saneamiento de informes médicos o sociales: el modo estricto enmascara cuerpos, lugares y descriptores de persona, adecuado para documentación con datos de salud.

## Benchmarks y rendimiento

| Metrica | halo-scrubber-4b | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|
| Puntuación media en eval-transfer, eval-human y eval-human-strict (media de 3 semillas) | 0,895 | 0,708 |
| Porcentaje de detalles plantados que permanecen en 566 documentos de evaluación | 0,22 % | 18,3 % |

Los datos provienen de la evaluación incluida en el código de la submission (`python -m scrubber.run_eval --model <repo> --splits eval-transfer,eval-human,eval-human-strict`). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 16,1 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente BF16) para un modelo de 4B parámetros.
- GPU recomendadas: no disponibles de forma específica; por tamaño, un modelo de 4B en BF16 requiere del orden de 8-10 GB de VRAM, por lo que cabría en GPUs consumer con 12 GB o más, aunque esta estimación no está confirmada por el autor.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 12-16 GB de VRAM en cuantizaciones de 8 bits o inferiores; no confirmado.
- Opciones de despliegue: no disponibles en la información; al ser un modelo basado en Qwen3 con pesos safetensors, sería compatible con stacks habituales (vLLM, TGI, llama.cpp tras conversión), pero el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-scrubber-4b | 4B | no disponible | Anonimización por reescritura con marcadores | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucción general | Apache 2.0 | Hugging Face |
| Modelos NER de anonimización (p. ej. spaCy, Presidio) | variables | no aplica | Etiquetado de entidades, sin reescritura | variables | Amplia |

La comparación con alternativas especializadas en anonimización es limitada porque no se dispone de datos de benchmarks comunes en la información proporcionada. Frente al modelo base, la mejora reportada es de 0,895 frente a 0,708 en la evaluación del autor, y la fuga de detalles plantados baja del 18,3 % al 0,22 %.

## Limitaciones y advertencias

- El modelo se ha evaluado con el conjunto y el código del propio autor; no hay validación independiente ni resultados en benchmarks estándar.
- El recuento de parámetros no está verificado y el tamaño del repositorio (16,1 GB) no debe usarse para inferir VRAM o tamaño real de pesos.
- No se documentan los idiomas soportados; el entrenamiento parece centrado en textos en inglés (Text Anonymization Benchmark, pasajes judiciales), por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación y de reescritura excesiva: al generar texto nuevo, puede alterar el significado del documento o introducir marcadores inconsistentes.
- El modo estricto puede enmascarar información necesaria para el uso previsto del documento (importes, lugares, cantidades), lo que exige revisión humana.
- No se detallan sesgos conocidos ni restricciones adicionales de la licencia Apache 2.0 para uso comercial; esta licencia permite uso comercial, pero el autor no ofrece garantías.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se documentan requisitos de hardware, cuantizaciones ni opciones de despliegue, lo que dificulta su adopción directa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yihanhon/halo-scrubber-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento (referenciado en la model card): `halo-scrubber-data` (no se proporciona URL directa)
- Competición White Circle Halo: no disponible
