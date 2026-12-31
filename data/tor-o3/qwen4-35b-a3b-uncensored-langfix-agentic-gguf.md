# ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B publicado por el usuario ToR-O3 en Hugging Face. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 35.896.231.808 parámetros totales, y se distribuye principalmente en formato GGUF para su ejecución local con llama.cpp, además de incluir un checkpoint BF16 fusionado. Su pipeline declarado es image-text-to-text, por lo que incorpora un proyector de imagen (mmproj) para entrada multimodal.

El ajuste persigue tres objetivos concretos: reducir los rechazos innecesarios en tareas de ciberseguridad (revisión de registros, comprobación de solicitudes de acceso frente a políticas), corregir la deriva de idioma del modelo base —que en respuestas en japonés intercalaba texto en chino, coreano o inglés— y mejorar el comportamiento agéntico para que el modelo siga iterando cuando una herramienta devuelve un error en lugar de abandonar. Está entrenado para funcionar con frameworks de agentes como Hermes Agent.

Su relevancia actual radica en el creciente interés por modelos locales sin filtros para trabajo ofensivo y defensivo de seguridad, y en la corrección de un problema de mezcla de idiomas persistente en modelos multilingües. La licencia no está declarada en la información disponible, lo que supone un obstáculo importante para su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B; multimodal image-text-to-text |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_XL, Q8, BF16 |
| Idiomas soportados | japonés (ja), inglés (en), coreano (ko), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B base. El autor describe un proceso de preparación en seis pasos: primero una «ajuste de respuesta» mediante AtomicChat, fusionando un delta de dirección de respuesta en el BF16 base para reducir rechazos; segundo, control de idioma con LPFchan Global v3.2 y ajustes propios que modifican la interacción de 37 direcciones de detección de idioma para preservar citas, términos técnicos y argumentos de herramientas; tercero, SFT con Unsloth Studio y LoRA sobre 30.296 conversaciones que cubren trabajo en terminal, ciberseguridad, diálogo multilingüe y uso de herramientas; cuarto, entrenamiento focalizado con SFT continuado y repetición on-policy para enseñar al modelo a recuperarse de búsquedas fallidas y a reconocer cuándo detenerse; quinto, fusión de pesos en FP32 con almacenamiento BF16, de modo que no se requiere un LoRA separado; y sexto, exportación a GGUF con llama.cpp y los ajustes de precisión de Unsloth.

La conversión a GGUF se reconstruyó el 30 de diciembre de 2026 a partir del mismo checkpoint BF16 fusionado, usando los tipos de almacenamiento por tensor de Unsloth Dynamic 3.5, sin entrenamiento adicional. El empaquetado separa la tabla Engram compartida (embeddings N-grama), que se carga en llama.cpp con la opción `--ple`, del archivo del modelo. No se indica en la información disponible si hubo RLHF o DPO, número total de tokens de entrenamiento ni composición detallada del dataset más allá de las 30.296 conversaciones.

## Capacidades

- Generación de texto y razonamiento conversacional en japonés, inglés, coreano y chino.
- Uso de herramientas y function calling, con recuperación ante errores de herramientas (sigue buscando cuando una ruta o archivo no existe).
- Comportamiento agéntico multietapa: el modelo utiliza la respuesta de la herramienta para decidir el siguiente paso y detecta cuándo debe detenerse.
- Entrada de imagen mediante proyector mmproj (pipeline image-text-to-text).
- Control de idioma mejorado: mantiene el idioma de la conversación preservando citas, nombres, términos técnicos, código y argumentos de herramientas.
- Reducción de rechazos en tareas de ciberseguridad y revisión de políticas de acceso.
- Compatible con endpoints y con llama.cpp.

## Casos de uso

- Revisión de registros de seguridad en local: el modelo puede analizar logs y correlacionar eventos sin enviar datos sensibles a servicios en la nube, algo relevante dado su ajuste específico para ciberseguridad y su ejecución mediante llama.cpp.
- Triaje de solicitudes de acceso frente a políticas: el ajuste incluye tareas de comprobación de peticiones de acceso contra políticas internas, reduciendo rechazos innecesarios sobre material técnico legítimo.
- Agentes de terminal autónomos: el modelo está entrenado con SFT focalizado para recuperarse de búsquedas fallidas; en 20 búsquedas de archivos en japonés pasó de 9 abandonos prematuros a 1 y de 9 archivos encontrados a 19.
- Asistentes conversacionales en japonés: corrige la deriva de idioma del base, manteniendo respuestas coherentes en japonés sin intercalar chino, coreano o inglés no intencionado.
- Integración en Hermes Agent y frameworks similares: el modelo se entrenó explícitamente para seguir el resultado de las herramientas y decidir el siguiente paso, lo que encaja en bucles de agente con tool calling.
- Análisis de capturas o diagramas de red: con el proyector mmproj puede procesar imágenes junto con texto para documentación técnica o auditoría visual.
- Traducción y soporte multilingüe con conservación de citas y argumentos de herramientas, gracias a los 37 vectores de detección de idioma ajustados.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones de desarrollo propias del autor, no benchmarks estándar:

| Prueba | Antes del SFT | Tras SFT amplio | Tras entrenamiento focalizado (seleccionado) |
|---|---:|---:|---:|
| Encontró el archivo fuente | — | 9/20 | 19/20 |
| Abandonó pronto | — | 9/20 | 1/20 |
| Devolvió el valor correcto en el formato pedido | — | 6/20 | 12/20 |
| Siguió los pasos requeridos y dio la respuesta correcta | — | 5/20 | 8/20 |
| Total de llamadas a herramientas en las 20 búsquedas | — | 89 | 112 |
| Decisiones de búsqueda, longitud de respuesta y parada | — | 35/80 | 36/80 |
| Test separado de conversación y uso de herramientas | 72/96 | 78/96 | no disponible |

Además, en la comprobación de calidad de la cuantización Q4_K_XL (100 preguntas, un intento cada una): la Q4 original obtuvo 66/100, la primera compilación del 30 de diciembre 57/100, la actualización previa 61/100 y la Q4 actual 64/100. El autor indica que sigue ajustando la cuantización tras la caída inicial.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Con 35.896.231.808 parámetros totales, el despliegue en BF16 completo supera ampliamente la memoria de una GPU de consumo; el repositorio ocupa 318,5 GB por incluir varias cuantizaciones y el checkpoint BF16.
- La variante Q4_K_XL es la opción practicable en GPUs de consumo de gama alta (24 GB de VRAM o más), aunque no se especifica en la información disponible el consumo real de memoria ni si el tamaño activo de la MoE reduce el requisito efectivo.
- La variante Q8 requiere más VRAM y se orienta a GPUs profesionales o servidores.
- Despliegue mediante llama.cpp: se indica usar `-m` para el modelo, `--ple` para la tabla Engram compartida y `--mmproj` para entrada de imagen.
- No se dispone de datos de latencia ni de throughput (tokens por segundo) en la información proporcionada.
- No se mencionan soporte en vLLM, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF (este) | 35.896.231.808 | no disponible | no disponible | GGUF y BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible en la informacion | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, más allá de las evaluaciones propias del autor ya recogidas.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible, por lo que no puede asumirse su uso comercial sin verificar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El ajuste «uncensored» reduce los rechazos de forma deliberada; en producción conviene añadir filtros o políticas propias si el modelo se expone a usuarios finales.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad y el modelo está orientado a tareas agénticas con alto número de llamadas a herramientas, lo que amplifica el impacto de respuestas erróneas.
- La evaluación publicada es pequeña y de un solo intento por pregunta (20 búsquedas, 96 ensayos), sin intervalos de confianza ni conjuntos de validación independientes; la mejora de 9/20 a 19/20 debe interpretarse con cautela.
- El test separado de conversación y uso de herramientas cayó de 78/96 a 72/96 con el entrenamiento focalizado, es decir, no hay datos que muestren el rendimiento final de la versión seleccionada en esa prueba.
- La cuantización Q4_K_XL está en ajuste activo y su calidad medida por el autor (64/100) es inferior a la Q4 original (66/100).
- El soporte multilingüe declarado se limita a japonés, inglés, coreano y chino; no hay información sobre el comportamiento en castellano.
- Requiere cargar la tabla Engram compartida con `--ple`; omitirla degrada el modelo, y no se documenta el efecto de usarlo sin ella.
- El repositorio de 318,5 GB incluye múltiples artefactos; descargar el repositorio completo no es necesario, pero exige seleccionar archivos y verificar checksums (SHA256SUMS-Q4, SHA256SUMS-Q8).
- Longitud de contexto y parámetros activos no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (Unsloth Dynamic 3.5): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda
- Checkpoint BF16 fusionado: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF/tree/main/BF16
- Evaluación: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF/blob/main/evaluation/README.md
- Checksums Q4: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF/blob/main/SHA256SUMS-Q4
- Checksums Q8: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF/blob/main/SHA256SUMS-Q8
- Model card en japonés: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF/blob/main/README.ja.md
- Referencia arXiv citada en etiquetas: arxiv:2605.29495
