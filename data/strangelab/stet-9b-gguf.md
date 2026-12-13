# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la versión cuantizada del modelo Stet-9B, desarrollado por Strange Lab, un modelo de 9.000 millones de parámetros especializado en edición de prosa en inglés: reescritura, corrección de estilo (copyediting) y verificación factual contra un texto fuente. No es un modelo de propósito general, sino una herramienta de escritura diseñada para preservar hechos, cifras y matices del original mientras mejora la redacción. Se distribuye en formato GGUF para su ejecución local mediante llama.cpp.

El paquete incluye dos artefactos complementarios: un editor Q4_K_M (5,63 GB) que redacta el borrador, y un adaptador LoRA auditor en F16 (80 MB) que compara la reescritura con el texto fuente y puede devolver una versión corregida. Ambos se cargan en un único servidor llama.cpp mediante `--lora` y `--lora-init-without-apply`, de modo que el cliente activa el adaptador solo en las peticiones de auditoría.

La relevancia del modelo reside en su enfoque de "edición fiel a la fuente": el autor reporta que, en sus pruebas internas, las ediciones conservaron todos los hechos materiales en cuatro de cinco casos y que tres de cinco borradores limpios pasaron sin reparaciones innecesarias. Es una alternativa local y de licencia Apache 2.0 frente a servicios de edición en la nube, con un peso combinado de 5,71 GB frente a los 18,07 GB de la versión BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la información disponible) |
| Parámetros totales | 40.108.032 (dato real de safetensors del modelo base; el nombre comercial "9B" no coincide con este recuento) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantización | Q4_K_M (editor), F16 (adaptador LoRA auditor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del editor | 5.629.108.800 bytes (Q4_K_M) |
| Tamaño del auditor | 80.243.648 bytes (LoRA F16) |
| Peso combinado | 5.709.352.448 bytes (5,71 GB) |
| Modelo base | strangelab/stet-9b |
| Librería | gguf / llama-cpp |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, cabezas o composición del dataset de entrenamiento). El paquete GGUF emplea una arquitectura de dos pasadas: un editor Q4_K_M que genera el borrador y un adaptador LoRA en F16 que actúa como auditor. El adaptador se carga con `--lora-init-without-apply`, lo que permite que el cliente lo active únicamente en las peticiones de auditoría y lo desactive (escala cero) en las de edición.

El flujo de inferencia usa llama.cpp release b13088 con `--jinja`, `--reasoning off`, `--spec-type none`, `--ctx-size 4096` y `--parallel 1`. El cliente `stet_local.py` usa solo la biblioteca estándar de Python y separa la salida editada (stdout) del veredicto de auditoría (stderr). No se especifican en la información proporcionada detalles sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Reescritura y copyediting de prosa en inglés con instrucciones específicas ("brief") sobre qué preservar.
- Edición fiel a la fuente: conserva cifras, fechas, nombres, excepciones y matices del original.
- Conversión de notas fuente en párrafos redactados (modo `--notes`).
- Auditoría de la propia edición contra el texto fuente, con veredicto `PASS`, `PASS (restraint)`, `UNVERIFIED` o error.
- Corrección de borradores defectuosos sin introducir errores nuevos (según pruebas del autor).
- Detección de ediciones innecesarias en borradores ya limpios (regla de contención de copyedit).
- Modo de una sola pasada (`--no-verify`) para edición sin auditoría.
- Salida JSON opcional (`--json`) con primer borrador, auditoría en bruto, texto final, motivo de finalización, recuento de tokens y tiempo transcurrido.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de documentación técnica: el modelo recibe un borrador y un brief que exige preservar versiones, tamaños y recomendaciones; el auditor verifica que no se hayan alterado datos técnicos antes de publicar.
- Redacción de notas a párrafos para documentación de producto: el modo `--notes` convierte notas dispersas en prosa coherente, como en el ejemplo de la model card con tamaños de modelos y requisitos de GPU.
- Revisión editorial de artículos y blogs en inglés: edición ligera con instrucciones del tipo "aclara la redacción manteniendo fechas, nombres y excepciones", con auditoría posterior contra el original.
- Control de calidad en pipelines de contenido: integración del cliente en scripts que editan y auditan lotes de textos, revisando el veredicto en stderr y los metadatos en JSON.
- Asistencia a escritores técnicos: edición local sin enviar borradores a servicios en la nube, útil para material confidencial o con requisitos de privacidad.
- Verificación de fidelidad factual en textos derivados: el auditor compara la reescritura con la fuente y devuelve un pasaje corregido, reduciendo el riesgo de que la edición introduzca afirmaciones no respaldadas.
- Edición en estaciones de trabajo modestas: con 5,71 GB de pesos combinados, puede ejecutarse en equipos con 24 GB de memoria unificada (el autor cita un Mac de 24 GB con 6,78 segundos de edición y auditoría tras la carga).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en su test local "Strange Lab", con cinco ediciones y nueve borradores corregidos usando el cliente publicado:

| Métrica | Original BF16 | GGUF local |
|---|---|---|
| Descarga combinada de pesos | 18,07 GB | 5,71 GB |
| Borradores defectuosos corregidos por completo sin añadir errores | 2/4 | 2/4 |
| Borradores limpios aprobados sin reparación innecesaria | 3/5 | 3/5 |
| Ediciones que conservan todos los hechos y matices materiales | 4/5 | 4/5 |

El ahorro de descarga es de 12,36 GB (68,4 %). El autor indica que probó dos conversiones de terceros de 3,93 GB y que ninguna pudo cargar el auditor sin modificaciones; el resultado se limita a esos dos archivos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos combinados ocupan 5,71 GB; la memoria en tiempo de ejecución depende de la configuración del servidor (contexto de 4096 tokens, `--parallel 1`).
- GPU recomendadas: no se especifican en la información disponible; el autor cita un Mac de 24 GB de memoria unificada como entorno de prueba.
- GPU de consumo: el tamaño de 5,71 GB permite en principio su ejecución en GPU con 8 GB o más de VRAM, aunque no se confirma en la model card.
- Despliegue: llama.cpp release b13088 con `llama-server`; requiere `--jinja`, `--lora` y `--lora-init-without-apply` para el flujo de dos pasadas. No se documenta soporte para vLLM, TGI ni Ollama en esta ficha (el autor remite a otro modelo, Byline GGUF, para Ollama).
- Latencia: 6,78 segundos para edición y auditoría tras la carga en el ejemplo del Mac de 24 GB. El límite por defecto es de 512 tokens generados por pasada.
- Cliente: Python 3.9 o superior, biblioteca estándar, y Hugging Face CLI para la descarga.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de edición de la misma categoría en la información proporcionada. La única comparación documentada es interna, entre la versión BF16 original y esta conversión GGUF:

| Versión | Peso combinado | Correcciones completas | Borradores limpios aprobados | Hechos preservados |
|---|---|---|---|---|
| BF16 original | 18,07 GB | 2/4 | 3/5 | 4/5 |
| GGUF Q4_K_M + auditor F16 | 5,71 GB | 2/4 | 3/5 | 4/5 |

Como alternativas de la misma familia, el autor menciona Byline GGUF (strangelab/byline-9b-humanizer-GGUF) para reescrituras más amplias de borradores generados por IA, ejecutable en Ollama. No se aportan parámetros ni resultados comparables de ese modelo.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Contexto limitado a 4096 tokens en la configuración de ejemplo, lo que restringe la edición de documentos largos en una sola pasada.
- Límite por defecto de 512 tokens generados por pasada; una primera pasada truncada devuelve error.
- Una auditoría malformada o truncada devuelve `UNVERIFIED` junto con el primer borrador, que debe revisarse antes de usarse.
- Los benchmarks son internos, de muestra pequeña (cinco ediciones, nueve borradores) y no verificados de forma independiente; no deben extrapolarse a producción sin validación propia.
- El adaptador auditor solo se ha validado con el editor Q4_K_M publicado; dos conversiones de terceros no pudieron cargarlo sin cambios.
- Riesgo de alucinación no cuantificado en la información disponible; la auditoría contra la fuente mitiga pero no elimina el riesgo de introducir afirmaciones no respaldadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad de las ediciones; se recomienda revisión humana antes de aceptar cambios.
- El recuento real de parámetros en safetensors (40.108.032) no coincide con la denominación comercial "9B"; conviene verificar el modelo base antes de dimensionar el despliegue.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/strangelab/stet-9b-GGUF
- Modelo base Stet-9B: https://huggingface.co/strangelab/stet-9b/tree/58c454b36c1d8e046f6fc377a80477cf88f9abb2
- Modelo Byline GGUF (humanizador, alternativa del mismo autor): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Fuente de las mediciones y limitaciones: https://huggingface.co/strangelab/stet-9b-GGUF/blob/fb0ff1eddb12406f5cdf002261c7e1e62087d357/README.md
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Binarios de llama.cpp (release b13088): https://github.com/ggml-org/llama.cpp/releases/tag/b13088
- Fuente del ejemplo de notas (NeuralNote): https://github.com/DamRsn/NeuralNote/blob/c24e34beba602a9628951b9400b33f41577e462a/README.md
