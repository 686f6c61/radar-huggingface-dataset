# webmp3/Nanbeige4.3-33B-GGUF

## Resumen

Sakura es una cuantización GGUF no oficial del modelo Nanbeige4.3-33B, publicada por el usuario webmp3 en Hugging Face. Se trata de una conversión comunitaria que parte de un GGUF BF16 intermedio generado por bartowski, no de los pesos safetensors originales, y que ofrece cuatro niveles de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) para facilitar el despliegue local del modelo en hardware de consumo.

El modelo base, Nanbeige4.3-33B, es un transformer de arquitectura `llama` con 33.118.977.024 parámetros (aproximadamente 33,1 mil millones) y licencia Apache 2.0. Está orientado a conversación y soporta inglés y chino. Esta ficha se centra en la versión cuantizada, que reduce el peso desde los 66,2 GB del BF16 hasta los 12,7 GB del Q2_K, es decir, un 81 % menos.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 33B en equipos con VRAM limitada, manteniendo la compatibilidad con el ecosistema llama.cpp, LM Studio y Ollama. El autor declara haber verificado la estructura GGUF y realizado una prueba de inferencia real con cada fichero, aunque no aporta métricas de calidad, perplejidad ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | llama (transformer) |
| Parámetros totales | 33.118.977.024 (33,1 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (origen: safetensors, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura declarada es `llama`, un transformer decoder-only con 33,1 mil millones de parámetros. El modelo base Nanbeige4.3-33B es un fine-tune de Nanbeige4.3-33B-Base según la relación declarada en la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización es una recuantización de un GGUF existente: el autor parte del fichero `Nanbeige_Nanbeige4.3-33B-bf16.gguf` de bartowski (SHA-256 verificado) y aplica los presets estándar de llama.cpp. No se ejecutó calibración con matrices de importancia, y algunos tensores (por ejemplo, los de normalización) se mantienen en F32 o en tipos superiores al nominal, tal como hace llama.cpp por defecto. La verificación incluye validación de estructura GGUF y una generación de texto por fichero con la build `b11669-620d2225c`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (etiqueta `conversational` en los tags).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).
- Ejecución mediante llama.cpp, llama-server, LM Studio y Ollama.
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.
- No se documentan capacidades de código o matemáticas de forma específica.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés y chino ejecutándose en un equipo de sobremesa con GPU de consumo, usando la cuantización Q4_K_M (20,1 GB) o Q3_K_M (16,3 GB) para ajustar VRAM.
- Despliegue de API compatible con OpenAI: mediante `llama-server` se expone un endpoint en `/v1` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el código cliente.
- Prototipado en portátiles con GPU de 16 GB: la cuantización Q2_K (12,7 GB) permite cargar el modelo completo en memoria de vídeo, útil para pruebas de concepto y evaluación cualitativa.
- Investigación sobre cuantización: los cuatro ficheros permiten comparar el impacto de distintos niveles de compresión (Q2_K a Q5_K_M) sobre la calidad de salida en un mismo modelo base.
- Chatbot bilingüe para documentación interna: al soportar inglés y chino, puede emplearse en equipos con documentación en ambos idiomas, ejecutándose en local para evitar enviar datos a servicios externos.
- Evaluación de modelos de 33B en entornos sin conectividad: al ser GGUF y ejecutarse con llama.cpp, funciona completamente offline una vez descargado el fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación de código, perplejidad o calidad salvo los valores medidos listados (tamaños de fichero y verificación de inferencia).

## Requisitos de hardware

- VRAM estimada para inferencia (peso del fichero más overhead de contexto y KV cache):
  - Q2_K: ~12,7 GB de pesos; ~14-16 GB con contexto moderado.
  - Q3_K_M: ~16,3 GB de pesos; ~18-20 GB con contexto moderado.
  - Q4_K_M: ~20,1 GB de pesos; ~22-24 GB con contexto moderado.
  - Q5_K_M: ~23,5 GB de pesos; ~26-28 GB con contexto moderado.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB, válida para Q4_K_M con contexto ajustado), RTX 3090 (24 GB).
- Cabe en GPU de consumo: Q2_K y Q3_K_M en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB); Q4_K_M en 24 GB (RTX 3090/4090); Q5_K_M requiere 24 GB con contexto reducido o GPU profesional.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama (`ollama run hf.co/webmp3/Sakura-Nanbeige4.3-33B-GGUF:Q4_K_M`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura Nanbeige4.3-33B (esta ficha) | 33,1 B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria, en/zh |
| Nanbeige4.3-33B (original) | 33,1 B | no disponible | Apache 2.0 | safetensors, bf16 | Modelo base sin cuantizar |
| Nanbeige4.3-33B-Base | 33,1 B | no disponible | no disponible | safetensors | Modelo pre-entrenado del que deriva el fine-tune |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no es una release del autor original de Nanbeige; el soporte y la responsabilidad recaen en el publicador comunitario.
- Sin calibración con matrices de importancia: la calidad puede degradarse más que en cuantizaciones calibradas, especialmente en Q2_K.
- Sin benchmarks: no hay evidencia publicada de la pérdida de calidad respecto al BF16.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Contexto no especificado: se desconoce la ventana máxima real del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el autor recuerda que los autores originales retienen su licencia y atribución.
- Requiere una build de llama.cpp que soporte la arquitectura `llama`; versiones antiguas pueden fallar al cargar.
- No probado por el autor en LM Studio ni en Ollama, aunque se ofrecen instrucciones.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/webmp3/Nanbeige4.3-33B-GGUF
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo base declarado: https://huggingface.co/Nanbeige/Nanbeige4.3-33B-Base
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Model card del commit de referencia: https://huggingface.co/Nanbeige/Nanbeige4.3-33B/blob/c1093c501cc6460427c0ac634db7223d0450c0ee/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
