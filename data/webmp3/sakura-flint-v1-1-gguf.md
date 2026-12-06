# webmp3/Sakura-Flint-v1.1-GGUF

## Resumen

Sakura-Flint-v1.1-GGUF es una cuantización comunitaria en formato GGUF del modelo RecursiveSI/flint-v1.1, publicada por el usuario webmp3. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos ya existentes (requantización desde un GGUF BF16 de 79,6 GB alojado en ggml-org/Flint-v1.1-GGUF) a seis niveles de cuantización que van desde Q2_K hasta Q8_0. El objetivo es hacer desplegable en hardware de consumo un modelo de aproximadamente 39.785 millones de parámetros que en precisión completa requiere recursos considerables.

El modelo base declara la arquitectura `flint` y soporte para inglés y chino. La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de casi 40B en llama.cpp, LM Studio u Ollama, con opciones que van de 14,7 GB (Q2_K) a 42,4 GB (Q8_0). La licencia Apache 2.0 del modelo base se mantiene en la cuantización.

Cabe subrayar que el autor de la cuantización no reclama ningún benchmark de calidad, perplejidad ni codificación: únicamente verifica que la estructura GGUF es válida y que cada archivo genera texto con llama.cpp. Toda la información técnica adicional sobre el modelo original (datos de entrenamiento, contexto, alineamiento) no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `flint` (según metadatos del modelo base) |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, no implica contexto nativo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (origen declarado: gguf, nvfp4) |

## Arquitectura y entrenamiento

La arquitectura declarada es `flint`, un identificador propio del modelo base RecursiveSI/flint-v1.1. No se dispone en la información proporcionada de detalles sobre si se trata de un transformer denso, un MoE, un modelo híbrido o cualquier otra variante, ni sobre el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. El recuento de parámetros (39,8B) y el tamaño del checkpoint BF16 (79,6 GB) son coherentes con un modelo denso en precisión de 16 bits.

El proceso de esta publicación es una requantización de un GGUF existente, no una conversión desde safetensors. Según la model card, no se ejecutó calibración con matrices de importancia. Las tablas de tipos de tensor muestran que llama.cpp mantiene 293 tensores en F32 (normalizaciones y similares) y que las etiquetas de cuantización no implican que todos los tensores usen ese tipo: por ejemplo, Q4_K_M contiene 412 tensores Q4_K y 74 Q6_K además de los F32. La procedencia se verificó mediante SHA-256 del GGUF BF16 de origen.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`/v1`).
- Ejecución local mediante llama.cpp, LM Studio y Ollama (estas dos últimas no probadas por el autor).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades específicas de código o matemáticas más allá de las genéricas de un modelo de lenguaje.
- No se documenta soporte de etiquetas think ni modo thinking.

## Casos de uso

- Despliegue local de un modelo de ~40B en estaciones de trabajo: con Q4_K_M (24,2 GB) se puede servir en una GPU de 24 GB o en CPU con RAM suficiente, usando `llama-server -hf webmp3/Sakura-Flint-v1.1-GGUF:Q4_K_M`.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el modelo declara ambos idiomas y puede integrarse en una API compatible con OpenAI para pruebas de chatbot.
- Evaluación comparativa de cuantizaciones: al ofrecer seis niveles con hashes verificados, permite medir el impacto de Q2_K frente a Q8_0 en la misma tarea sin cambiar de modelo base.
- Inferencia en entornos con VRAM limitada: Q2_K (14,7 GB) o Q3_K_M (19,1 GB) permiten cargar el modelo en GPUs de consumo de gama alta con 16-24 GB.
- Integración en pipelines de generación de texto por lotes mediante la API de `llama-server`, aprovechando el formato GGUF para despliegue sin dependencias de PyTorch.
- Reproducibilidad y auditoría: los SHA-256 por archivo y la revisión fijada del modelo de origen permiten verificar la cadena de procedencia en entornos que exigen trazabilidad.
- Uso en LM Studio u Ollama para pruebas de escritorio, teniendo en cuenta que el autor no las validó y que requieren builds de llama.cpp con soporte para la arquitectura `flint`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de codificación, perplejidad o calidad salvo que se liste un valor medido, y no se lista ninguno. La única verificación es estructural (GGUF válido) y funcional (cada archivo genera texto una vez con llama.cpp).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tamaño de archivo, sin overhead de contexto):
  - Q2_K: 14,7 GB
  - Q3_K_M: 19,1 GB
  - Q4_K_M: 24,2 GB
  - Q5_K_M: 28,3 GB
  - Q6_K: 32,7 GB
  - Q8_0: 42,4 GB
- GPU recomendadas: no disponibles en la documentación. Por tamaño, Q4_K_M encaja en GPUs de 24 GB (RTX 3090/4090, A10G); Q8_0 requiere 48 GB o más (A6000, A100 80 GB) o descarga parcial a CPU.
- Cabe en GPU de consumo: Q2_K y Q3_K_M en 16-24 GB; Q4_K_M en 24 GB con margen ajustado para contexto; los niveles superiores requieren offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `flint` (el autor probó builds b12966 y b12926).
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de tamaño o tarea similar.

## Limitaciones y advertencias

- No es una publicación oficial del autor del modelo base; es una cuantización comunitaria independiente.
- No se aportan benchmarks de calidad: el degradado de Q2_K y Q3_K_M frente a BF16 es desconocido y podría ser significativo en tareas de razonamiento o código.
- No se ejecutó calibración con matrices de importancia, lo que puede afectar la fidelidad de las cuantizaciones bajas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto nativa no documentada; el valor `-c 8192` del ejemplo es una configuración de servidor, no una especificación del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda verificar la licencia y atribución del modelo base RecursiveSI/flint-v1.1.
- LM Studio y Ollama no fueron probados por el autor; pueden fallar si la build incluida no soporta la arquitectura `flint`.
- El repositorio ocupa 161,3 GB; descargar solo el archivo de cuantización deseado.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/webmp3/Sakura-Flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF de origen (BF16): https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Model card del origen en la revisión fijada: https://huggingface.co/ggml-org/Flint-v1.1-GGUF/blob/1b02bc87634fcb7d93250afdd9f4303f7aa118c8/README.md
