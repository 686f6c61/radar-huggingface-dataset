# seba999721/mt_slm_doc_extract-4b-general

## Resumen

`seba999721/mt_slm_doc_extract-4b-general` es un adaptador LoRA (PEFT) publicado por el usuario `seba999721` sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino la segunda iteración de una cadena de adaptadores ("dx-v2") sobre los adaptadores previos `dp-v1`, `dp-v2` y `dx-v1`, orientada a extracción de documentos (`doc_extract-4b-general`). El repositorio ocupa 9,3 GB, aunque se trata de pesos en formato `safetensors` de la cadena/checkpoint PEFT y no de un modelo base de 9,3 GB de parámetros.

La model card es mínima: indica que el entrenamiento se realizó sobre "las páginas oficiales de entrenamiento de arena más nuestras propias páginas sintéticas", sin detallar número de tokens, composición del dataset ni hiperparámetros. El uso de `microtensor` como etiqueta sugiere un ecosistema o framework de entrenamiento específico del autor, no documentado en la información disponible.

Su relevancia actual es limitada pero ilustrativa: se trata de un ejemplo de adaptación ligera mediante LoRA encadenado sobre un modelo Qwen3.5 de 4B para tareas de extracción documental, con licencia Apache 2.0. No hay evidencia publicada de benchmarks ni de calidad de extracción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no detallada |
| Parámetros totales | No disponible (solo se indica "slm" y 4B en el nombre; el recuento del repo es de 9,3 GB sin verificar) |
| Parámetros activos | No disponible (no se indica si el base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (formato de pesos safetensors; no se listan GGUF, AWQ, GPTQ ni otros) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es una cadena de adaptadores LoRA sobre `Qwen/Qwen3.5-4B`: la secuencia documentada es `Qwen/Qwen3.5-4B -> dp-v1 -> dp-v2 -> dx-v1 -> dx-v2` (este modelo). La librería declarada es `peft`, con etiquetas `microtensor` y `doc_extract-4b-general`. No se especifica rango LoRA (r), alpha, módulos objetivo ni si los adaptadores se fusionan en un único checkpoint.

El entrenamiento se declara sobre "páginas oficiales de entrenamiento de arena" y páginas sintéticas propias, con una referencia a `training/`. No se indica número de tokens, composición del dataset, uso de RLHF/DPO, ni metodología de evaluación. No hay innovaciones técnicas documentadas más allá del encadenamiento de adaptadores.

## Capacidades

- Extracción de información documental: el nombre del adaptador (`doc_extract`) sugiere extracción estructurada desde documentos, pero no se documenta el esquema de salida ni los formatos admitidos.
- Generación de texto: heredada del modelo base Qwen3.5-4B, no descrita en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Extracción de campos estructurados en facturas y albaranes: el adaptador `doc_extract` permitiría convertir documentos en tablas o JSON; sin embargo, no hay esquema documentado de salida que permita garantizar el formato.
- Procesamiento de contencioso documental (contratos, actas): combinando el base de 4B con el LoRA para extraer partes, fechas y cláusulas; requiere evaluación previa porque no hay benchmarks.
- Pipeline de digitalización de archivos administrativos: integración en un servicio batch que recorra PDFs y llame al modelo mediante PEFT; el tamaño del base (4B) permite ejecutarlo en una sola GPU de gama alta.
- Preprocesado para RAG: extracción de metadatos (título, autor, fecha, entidades) antes de indexar chunk en un pipeline de recuperación; el adaptador actúa como primer filtro estructurado.
- Investigación sobre LoRA encadenado: reproducir la cadena `dp-v1 -> dp-v2 -> dx-v1 -> dx-v2` como caso de estudio de composición de adaptadores sobre Qwen3.5-4B.
- Experimentación con `microtensor`: probar el flujo de entrenamiento del autor sobre páginas sintéticas, comparando la calidad del dx-v2 frente al dx-v1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de estimación de VRAM específica para el adaptador. El modelo base Qwen3.5-4B tiene 4B parámetros según el nombre; a 16 bits ocuparía aproximadamente 8 GB en pesos, y la cuantización a 4 bits reduciría esa cifra a unos 2-3 GB, pero estas cantidades no están confirmadas en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría esperar ejecución viable en RTX 4090, A10, A100 o H100, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: PEFT sobre transformers (declarado). vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador; llama.cpp no admite directamente pesos PEFT sin fusión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tamaño | Tipo de artefacto | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `seba999721/mt_slm_doc_extract-4b-general` (este) | Qwen/Qwen3.5-4B | LoRA PEFT | No disponible | Apache 2.0 | Hugging Face; 0 descargas |
| `Qwen/Qwen3.5-4B` | Modelo base | Pesos completos | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA de extracción documental de otros autores | Variable | LoRA PEFT | No disponible | Variable | No disponibles en la información |

No hay datos comparativos de rendimiento publicados. La comparativa se limita a tipo de artefacto y condiciones de licencia.

## Limitaciones y advertencias

- No hay benchmarks ni métricas de calidad: usar en producción exige evaluar antes sobre un conjunto de validación propio.
- El campo de idiomas está vacío: no se garantiza el comportamiento en castellano ni en otros idiomas.
- La model card es muy reducida; no se documentan el conjunto de entrenamiento, el esquema de extracción ni las reglas de formateo.
- Al ser un adaptador PEFT sobre Qwen3.5-4B, está ligado al tokenizer y a la arquitectura exacta del base; cualquier cambio de versión de Qwen3.5 puede romper la compatibilidad.
- La cadena de adaptadores `dp-v1 -> dp-v2 -> dx-v1 -> dx-v2` tiene una relación de dependencia no documentada; no se especifica si es posible aplicar solo `dx-v2` o si requiere los anteriores.
- El repositorio muestra 0 descargas y 0 likes en el momento del análisis; no existe evidencia comunitaria de uso ni de incidencias.
- Licencia Apache 2.0 declarada, lo que permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B antes de distribuirlo.
- La cifra "9,3 GB" del repositorio no debe interpretarse como tamaño del modelo; corresponde a los archivos PEFT/safetensors y posibles checkpoints intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seba999721/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
