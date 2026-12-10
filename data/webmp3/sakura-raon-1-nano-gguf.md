# webmp3/Sakura-Raon-1-nano-GGUF

## Resumen

Sakura-Raon-1-nano-GGUF es una cuantización comunitaria en formato GGUF del modelo KRAFTON/Raon-1-nano, desarrollada por el usuario webmp3. No se trata de un modelo original, sino de una conversión de pesos ya existentes en GGUF F16 (6,3 GB) a cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K y Q8_0) para reducir el peso y facilitar el despliegue en hardware modesto. El modelo base es un transformer de 3.130.811.440 parámetros (aproximadamente 3,1 mil millones) identificado con la arquitectura interna `raon1nano`, distribuido bajo licencia Apache 2.0 y orientado a conversación en inglés y chino.

La relevancia de esta ficha reside en que el autor documenta con rigor el proceso de cuantización, incluyendo hashes SHA-256, métricas de divergencia KL y perplejidad frente al F16 original. Es un ejemplo de publicación transparente de cuantizaciones, algo poco habitual. Sin embargo, presenta una limitación crítica: la arquitectura `raon1nano` no está soportada por llama.cpp estándar (verificado en diciembre de 2026), por lo que estos archivos solo cargan con el fork de krafton-ai/llama.cpp en el commit 4d72ff0d.

Al tratarse de una cuantización, no aporta capacidades nuevas respecto al modelo base; su valor está en la reducción de tamaño (hasta un 67 % menos en Q4_K_M) y en la documentación de la degradación medida. No se dispone de información sobre el proceso de entrenamiento original, benchmarks de tareas ni detalles de arquitectura más allá del nombre interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `raon1nano` (transformer; detalles internos no disponibles) |
| Parametros totales | 3.130.811.440 (~3,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, pero no confirma el máximo) |
| Tipos de cuantizacion | Q4_K_M (2,1 GB), Q5_K_M (2,6 GB), Q6_K (2,6 GB), Q8_0 (3,4 GB); fuente F16 (6,3 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requantización desde GGUF F16; no desde safetensors/BF16) |

## Arquitectura y entrenamiento

La arquitectura declarada es `raon1nano`, un identificador propio del modelo base KRAFTON/Raon-1-nano. No se proporciona información sobre el número de capas, dimensión oculta, mecanismo de atención, tipo de normalización ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se detallan los datos de entrenamiento del modelo original: número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Lo único verificable es el recuento de parámetros (3.130.811.440) y que el modelo base está etiquetado como conversacional.

El proceso de esta publicación es una **requantización de GGUF existente**: se parte del archivo `raon-1-nano-F16.gguf` del repositorio KRAFTON/Raon-1-nano-gguf (commit 4534f1f6, SHA-256 37d9b28f...) y se generan los cuatro niveles con las herramientas de llama.cpp del fork krafton-ai en el commit 4d72ff0d. No se ejecutó calibración con matriz de importancia. El autor documenta la degradación con `llama-perplexity` sobre dos textos de dominio público (Pride and Prejudice en inglés y Hongloumeng en chino, 12 ventanas de 512 tokens), midiendo perplejidad, ratio frente al F16, divergencia KL media y porcentaje de token top idéntico.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en la model card.
- No se documentan capacidades específicas de razonamiento, matemáticas o código en la información disponible.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se menciona modo thinking, visión, audio ni otras modalidades.
- La etiqueta `endpoints_compatible` del repositorio sugiere compatibilidad con APIs de tipo OpenAI a través de `llama-server`, pero no se detallan capacidades adicionales.
- Capacidad multilingüe limitada a inglés y chino; no se declaran otros idiomas.

## Casos de uso

- **Despliegue local en hardware de consumo**: la variante Q4_K_M (2,1 GB) permite ejecutar el modelo en equipos con 8 GB de RAM o VRAM, usando el fork de llama.cpp indicado. Adecuado para prototipos y pruebas offline.
- **Chat conversacional ligero en inglés o chino**: con `llama-server -c 8192` se puede montar una interfaz web y una API compatible con OpenAI en localhost, útil para demos internas y pruebas de integración.
- **Evaluación de cuantizaciones**: los datos de perplejidad, divergencia KL y coincidencia de token top permiten estudiar el impacto de la cuantización en un modelo de ~3 B, como caso de referencia metodológica.
- **Investigación sobre arquitecturas no estándar**: sirve para experimentar con el fork de llama.cpp que soporta `raon1nano`, comparando comportamiento entre niveles de cuantización.
- **Procesamiento de texto en entornos con restricciones de almacenamiento**: Q4_K_M ocupa un 67 % menos que el F16, lo que facilita su inclusión en imágenes de contenedor o dispositivos embebidos con poco espacio.
- **Generación de texto en pipelines de CI**: al ser un GGUF pequeño, puede integrarse en tests automatizados que verifiquen que el pipeline de inferencia funciona, aunque no se recomienda para producción sin validar la calidad en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al F16:

| Cuantización | Perplejidad | Ratio vs. fuente | KL media | Token top idéntico |
|---|---:|---:|---:|---:|
| F16 (fuente) | 36,585 | 1,0000 | — | — |
| Q4_K_M | 37,940 | 1,0371 ± 0,0057 | 0,03627 | 87,19 % |
| Q5_K_M | 37,135 | 1,0151 ± 0,0034 | 0,01415 | 92,22 % |
| Q6_K | 36,948 | 1,0099 ± 0,0028 | 0,01024 | 92,61 % |
| Q8_0 | 36,629 | 1,0012 ± 0,0011 | 0,00147 | 96,83 % |

Estas cifras describen únicamente la concordancia con la fuente en esos textos y no constituyen benchmarks de capacidad.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: Q4_K_M ~2,1 GB de pesos; Q5_K_M y Q6_K ~2,6 GB; Q8_0 ~3,4 GB. Añadir overhead de contexto y KV cache (con `-c 8192` el consumo crece de forma apreciable).
- **GPU recomendadas**: no especificadas por el autor. Por tamaño, cualquier GPU con ≥4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) debería poder cargar Q4_K_M; para Q8_0 se recomienda ≥6 GB.
- **Consumer GPU**: sí, cabe en GPUs de consumo con suficiente VRAM, siempre que se use el fork compatible de llama.cpp.
- **Opciones de despliegue**: `llama-cli` y `llama-server` del fork krafton-ai/llama.cpp (commit 4d72ff0d). LM Studio y Ollama no están probados y probablemente no carguen los archivos hasta que llama.cpp estándar soporte `raon1nano`. vLLM y TGI no se mencionan.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, se puede comparar con otras cuantizaciones GGUF de modelos de ~3 B (por ejemplo, familias Llama 3.2 3B o Qwen2.5 3B), pero no se aportan cifras de este modelo que permitan una comparación honesta.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Raon-1-nano-GGUF | ~3,1 B | no disponible | Apache 2.0 | GGUF | Hugging Face (comunitaria) |
| Alternativas de ~3 B | ~3 B | variable | variable | safetensors/GGUF | no comparable sin datos |

## Limitaciones y advertencias

- **Soporte de runtime restringido**: llama.cpp estándar no reconoce la arquitectura `raon1nano` (verificado el 9 de diciembre de 2026). Solo funciona con el fork krafton-ai/llama.cpp en el commit 4d72ff0d o con una versión posterior que haya integrado la arquitectura.
- **No es una release oficial**: es una cuantización comunitaria; los autores originales conservan licencia y atribución, pero no avalan esta conversión.
- **Sin calibración con matriz de importancia**: la requantización se hizo sin imatrix, lo que puede afectar la calidad en tareas sensibles más allá de lo medido por perplejidad.
- **Métricas limitadas**: la evaluación de degradación se basa en dos textos y 12 ventanas de 512 tokens; no dice nada sobre otros idiomas, tareas o dominios.
- **Riesgo de alucinación**: no cuantificado en la información disponible; aplicable el riesgo habitual de modelos generativos.
- **Sesgos**: no documentados.
- **Idiomas**: solo inglés y chino declarados; no se garantiza un comportamiento correcto en castellano.
- **Contexto**: no se confirma la longitud máxima; el ejemplo usa 8192 tokens, pero no es una especificación oficial.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar la licencia del modelo base KRAFTON/Raon-1-nano y las condiciones del fork de llama.cpp utilizado.
- **Compatibilidad con LM Studio y Ollama**: no probada y probablemente inexistente hasta que se integre la arquitectura en llama.cpp estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF original: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Commit del fork: https://github.com/krafton-ai/llama.cpp/commit/4d72ff0d45d5795aa4bd9655a77501269b52e1bc
- Model card del commit base: https://huggingface.co/KRAFTON/Raon-1-nano-gguf/blob/4534f1f6d767998136f585752fceaa03bb808e38/README.md
