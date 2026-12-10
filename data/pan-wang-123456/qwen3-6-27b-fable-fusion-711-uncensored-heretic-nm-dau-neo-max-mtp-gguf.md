# Pan-Wang-123456/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF

## Resumen

Este repositorio es un espejo de servicio (backup) del modelo publicado originalmente por DavidAU bajo el identificador `DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF`. Se trata de una cuantización GGUF Q4_K_M de un modelo de aproximadamente 26.900 millones de parámetros derivado de la familia Qwen3.6, con modificaciones orientadas a eliminar restricciones de alineación (etiquetado como "uncensored" y "heretic") y con un pipeline de fusión ("Fable-Fusion") que no está documentado en la información disponible.

El repositorio lo mantiene el usuario Pan-Wang-123456 con el único propósito declarado de preservar la descarga en caso de que el repositorio original sea retirado o cambie de licencia. No incluye model card técnica propia: el README es una nota de espejo en chino que referencia el commit `b94ea1674d0099bf143034b94eaaa4e81e113406` del repositorio fuente, fechado el 10 de diciembre de 2026.

La relevancia práctica es limitada como objeto de evaluación técnica, ya que no hay información publicada sobre datos de entrenamiento, benchmarks ni arquitectura interna más allá del tamaño de parámetros y el formato de pesos. Además, el nombre incluye sufijos ("MTP", "NEO-MAX", "DAU") cuyo significado no está especificado en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen3.6, sin detalles publicados) |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); proyector multimodal en BF16 (`mmproj-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (según el repositorio fuente) |
| Formato de pesos | GGUF (`Qwen3.6-27B-Fable-Fus-711-UnHeretic-NM-DAU-NEO-MAX-NEO-Q4_K_M.gguf`, 18,05 GB) y `mmproj-BF16.gguf` (0,93 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de que el modelo base pertenece a la familia Qwen3.6 y tiene ~26,9 mil millones de parámetros. El sufijo "MTP" podría sugerir multi-token prediction, pero no está confirmado en la documentación. La presencia de un fichero `mmproj-BF16.gguf` indica que el modelo incluye un proyector multimodal compatible con llama.cpp, lo que sugiere capacidades de visión, aunque no se detalla el codificador visual empleado.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni las técnicas de modificación aplicadas bajo las etiquetas "uncensored" y "heretic". El pipeline "Fable-Fusion-711" no está descrito. Toda la información técnica del entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en formato GGUF, según la etiqueta `conversational`.
- Posible soporte multimodal (imagen-texto) por la presencia del proyector `mmproj-BF16.gguf`, aunque no está documentado.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere uso mediante APIs de inferencia tipo OpenAI.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo Q4_K_M de 18 GB cabe en GPUs con 24 GB de VRAM (RTX 3090/4090) usando llama.cpp u Ollama, permitiendo experimentación sin conexión.
- Evaluación de modelos "uncensored" en investigación sobre alineación: útil para estudiar el comportamiento de modelos con restricciones reducidas en entornos controlados.
- Pruebas de pipelines multimodales en llama.cpp: el proyector BF16 permite experimentar con entrada de imágenes si el modelo base lo soporta.
- Archivado y preservación: el repositorio sirve como copia de seguridad si el original desaparece, adecuado para investigadores que necesiten reproducibilidad a largo plazo.
- Integración en entornos compatibles con endpoints: la etiqueta `endpoints_compatible` permite probar el modelo detrás de servidores de inferencia con API compatible con OpenAI.
- Prototipado de asistentes conversacionales sin requisitos de contenido restrictivos, siempre que se asuma la falta de garantías de calidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~18-20 GB para el archivo Q4_K_M completo; ~19-21 GB si se carga también el proyector multimodal.
- GPU recomendadas: RTX 3090, RTX 4090, A6000, L40S, A100 40 GB o superiores.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y en GPUs con 24 GB o más; en GPUs de 16 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; vLLM no soporta GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (espejo) | ~26,9 B | no disponible | apache-2.0 | GGUF Q4_K_M | Hugging Face (espejo) |
| Qwen3 original (familia) | variable (8B, 14B, 32B, etc.) | hasta 128K en algunas variantes | Apache 2.0 | safetensors, GGUF | Hugging Face oficial |
| Modelos "uncensored" derivados (p. ej. Dolphin, Hermes) | 7B-70B | variable | variable | GGUF, safetensors | Hugging Face |

La comparación cuantitativa no es posible porque no hay benchmarks publicados. La comparación con Qwen3 oficial es solo nominal: este modelo deriva de la familia pero incluye modificaciones no documentadas.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre entrenamiento, evaluación ni comportamiento esperado.
- El etiquetado "uncensored" y "heretic" implica que se han reducido o eliminado barreras de seguridad; el modelo puede generar contenido dañino, ofensivo o inexacto sin filtros.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la falta de benchmarks.
- Licencia apache-2.0 declarada, pero la autoría original es de DavidAU; conviene verificar la licencia en el repositorio fuente antes de uso comercial.
- Repositorio espejo con 0 descargas y 0 likes: sin validación comunitaria.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en producción.
- El nombre del modelo incluye sufijos no explicados ("MTP", "NEO-MAX", "DAU") que podrían indicar modificaciones adicionales no documentadas.
- Fecha de creación en 2026: verificar la vigencia y procedencia del contenido antes de confiar en él.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Repositorio original: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Commit fuente: `b94ea1674d0099bf143034b94eaaa4e81e113406`
