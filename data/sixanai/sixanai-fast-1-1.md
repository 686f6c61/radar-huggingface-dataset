# SixanAI/SixanAI-Fast-1.1

## Resumen

SixanAI Fast 1.1 (`sixanai-fast1.1`) es un modelo de lenguaje de propósito general orientado a baja latencia, desarrollado por SixanAI y publicado el 25 de diciembre de 2026. Se trata de una fusión lineal (merge con `alpha = 0.85`) entre el modelo afinado SixanAI/SixanAI-Fast-1 —originalmente entrenado desde `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`— y el modelo base `google/gemma-4-E2B-it`.

El objetivo declarado del modelo es ofrecer alta velocidad de inferencia con buen seguimiento de instrucciones. La versión 1.1 recupera capacidad de instrucciones respecto a la v1 (+6,84% en IFEval prompt strict y +5,88% en inst strict) y mejora WinoGrande (+0,71%) manteniendo GSM8K, HellaSwag y TruthfulQA, además de corregir la compatibilidad del tokenizador y el procesador con `vllm`.

Su relevancia actual radica en que combina licencia Apache 2.0 permisiva, distribución en safetensors y GGUF cuantizado (Q4_K_M de 3,43 GB), un archivo `Modelfile` listo para Ollama y pesos del proyector multimodal, lo que facilita tanto el despliegue local en GPU de consumo como el uso en servidores de alto rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (detalles exactos de capas no disponibles) |
| Parámetros totales | No disponible (la model card no especifica cifra; el identificador del base sugiere la denominación E2B, sin desglose confirmado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card; los benchmarks se ejecutaron con `max_model_len=4096` |
| Tipos de cuantización | BFloat16 (pesos completos) y Q4_K_M (GGUF 4 bits) |
| Idiomas soportados | Multilingüe (lista de idiomas concretos no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16) y GGUF (Q4_K_M y F16 para `mmproj`) |

## Arquitectura y entrenamiento

SixanAI Fast 1.1 es una fusión lineal entre `SixanAI/SixanAI-Fast-1` y `google/gemma-4-E2B-it`, con coeficiente `alpha = 0.85` seleccionado tras un barrido sobre los valores 0,35, 0,50, 0,675, 0,85, 0,865, 0,88 y 0,90. El linaje de entrenamiento parte de `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, afinado con las herramientas Unsloth y TRL, y se completó posteriormente con el merge. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Como innovación técnica destacable, el merge no solo mejora el seguimiento de instrucciones frente a la versión anterior, sino que soluciona problemas de integración del tokenizador y del procesador con `vllm`. Además, la versión 1.1 publica el proyector multimodal en formato GGUF (`sixanai-fast1.1-F16-mmproj.gguf`, 986 MB), lo que permite disponer de entrada imagen-texto en despliegues locales compatibles con GGUF.

## Capacidades

- Generación de texto conversacional y de instrucciones.
- Razonamiento aritmético y resolución de problemas matemáticos de varios pasos (evaluado en GSM8K).
- Responder a preguntas de cultura general y conocimiento general (evaluado en MMLU, ARC-Challenge y WinoGrande).
- Comprensión y generación multilingüe, aunque la model card no enumera los idiomas concretos.
- Entrada multimodal imagen-texto, indicada en los tags (`image-text-to-text`) y respaldada por los pesos del proyector `mmproj`.
- Compatibilidad con la pila de inferencia: `text-generation-inference`, endpoints compatibles y despliegue mediante Ollama con `Modelfile` incluido.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico en la información disponible.

## Casos de uso

- Chat de baja latencia en local: el GGUF Q4_K_M de 3,43 GB permite ejecutar conversaciones en un portátil con GPU de consumo o incluso en CPU dedicada mediante Ollama, con la ventaja de un modelo afinado para instrucciones y con licencia Apache 2.0.
- Generación asistida de respuestas cortas y directas en productos embebidos: el nombre «Fast» y la orientación a alta velocidad lo hacen adecuado para completar respuestas en interfaces de usuario interactivas donde importe el tiempo por token.
- Primer escalón de un pipeline de modelado de problemas matemáticos sencillos: con un 67,93% en GSM8K strict supera ampliamente al base E2B, por lo que puede resolver ejercicios aritméticos de varios pasos en entornos educativos o de apoyo a la gestión de gastos.
- Evaluación rápida de prompts e instrucciones en investigación: publicar un `Modelfile` y el formato GGUF facilita reproducir experimentos en una estación de trabajo sin necesidad de infraestructura de servidor.
- Prototipado multimodal de entrada imagen-texto: los pesos `mmproj` en F16 permiten integrar el modelo en herramientas que aceptan imágenes y texto (por ejemplo, descripciones de capturas o resúmenes de diapositivas) en el mismo entorno local.
- Sustitución de modelos base E2B en flujos existentes: al ser un merge con `gemma-4-E2B-it` y corregir la compatibilidad con `vllm`, el modelo se puede enchufar en servidores vLLM con endpoint compatible sin cambiar código de cliente.

## Benchmarks y rendimiento

Resultados extraídos de la model card, evaluados con `lm-evaluation-harness` sobre backend `vllm`, `dtype=bfloat16`, `max_model_len=4096` y `--apply_chat_template`.

| Benchmark | Métrica | Muestras | `gemma-4-E2B-it` | Fast-1 (v1) | Fast-1.1 (0,85) |
|---|---|---:|---:|---:|---:|
| GSM8K | strict / flexible | 1.319 | 48,52% / 65,73% | 68,01% / 74,68% | 67,93% / 74,75% |
| IFEval | prompt strict / inst strict | 541 | 77,63% / 84,41% | 63,77% / 71,58% | 70,61% / 77,46% |
| ARC-Challenge | acc_norm | 1.172 | 36,60% | 42,24% | 41,21% |
| HellaSwag | acc_norm | 10.042 | 44,61% | 56,37% | 55,89% |
| WinoGrande | acc | 1.267 | 60,77% | 62,83% | 63,54% |
| TruthfulQA (MC2) | acc | 817 | 53,28% | 50,94% | 50,94% |
| MMLU (overall) | acc | 14.042 | 25,84% | 44,14% | 40,89% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 acorde a los 10,25 GB de `model.safetensors`: entre 12 y 16 GB si se carga completo con margen de KV cache, dependiendo de la longitud de contexto efectiva. La model card no da una cifra oficial de VRAM.
- Con cuantización Q4_K_M (3,43 GB), el modelo cabe holgadamente en GPUs de consumo de 8 GB (RTX 3070, RTX 4060) y en tarjetas aún menores si se reduce el contexto; el proyector multimodal añade 986 MB adicionales si se usa.
- GPUs de centro de datos recomendadas si se busca throughput alto: A100 (40/80 GB), H100 o L40S, aunque al no especificarse VRAM oficial ni uso de tensor parallel, no es posible dar una recomendación más cerrada.
- Opciones de despliegue documentadas: Hugging Face `transformers` (con `device_map="auto"`), Ollama mediante el `Modelfile` incluido y `vllm` (la v1.1 corrige la compatibilidad con su tokenizador y procesador). También es compatible con `text-generation-inference` según los tags.
- Latencia y throughput: no disponibles. No se publican medidas de tokens/s por GPU.

## Comparativa con modelos similares

| Modelo | Base / origen | Longitud de contexto | GSM8K strict | IFEval prompt strict | Licencia | Formato |
|---|---|---|---|---|---|---|
| SixanAI Fast 1.1 | Merge de Fast-1 y gemma-4-E2B-it | No disponible (benchmarks a 4096) | 67,93% | 70,61% | Apache 2.0 | safetensors, GGUF |
| SixanAI Fast 1 (v1) | Fine-tune de gemma-4-E2B-it | No disponible | 68,01% | 63,77% | Apache 2.0 (heredada) | safetensors |
| google/gemma-4-E2B-it | Base de Google | No disponible | 48,52% | 77,63% | Términos de Google (no disponible en la búsqueda) | safetensors |
| SixanAI Fast 1.2-CODE | Especializado en codificación (referenciado, sin specs) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El MMLU global (40,89%) es bajo en términos absolutos, con descenso de 3,25 puntos respecto a la v1 (44,14%); conviene verificar antes de su uso en tareas de conocimiento general.
- TruthfulQA MC2 se mantiene en 50,94%, sin mejora frente a la v1 y por debajo del 53,28% del modelo base; hay riesgo de respuestas plausibles pero incorrectas en preguntas factuales.
- IFEval prompt strict (70,61%) sigue siendo inferior al del modelo base gemma-4-E2B-it (77,63%), por lo que el seguimiento de instrucciones estrictas se ha recuperado solo parcialmente.
- El rendimiento cae ligeramente en ARC-Challenge y MMLU respecto a la v1, lo que sugiere un pequeño retroceso en razonamiento y conocimiento a cambio de mejorar la obediencia a instrucciones.
- No hay información sobre sesgos conocidos, idiomas específicos ni comportamiento en contextos largos más allá de 4.096 tokens.
- El modelo es una fusión de un fine-tune sobre una versión cuantizada en 4 bits (`unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`); pueden persistir artefactos de cuantización del linaje de entrenamiento.
- Aunque la licencia declarada es Apache 2.0, la model card remite a `TERMS.md` y `NOTICE` para detalles de atribución a Google LLC; conviene revisar esos documentos antes de uso comercial.
- La model card no incluye resultados de tool calling, agentes, visión ni seguridad, por lo que su idoneidad en esos escenarios no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.1
- Versión anterior (archivada): https://huggingface.co/SixanAI/SixanAI-Fast-1
- Modelo especializado en código: https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base cuantizada para fine-tune: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Licencia y términos (referenciados en la model card, no enlazados externamente): ficheros `LICENSE`, `TERMS.md` y `NOTICE` del propio repositorio.
