# rabitrabi/rabitrabi-Bilge-9B-GGUF

## Resumen

rabitrabi-Bilge-9B-GGUF es una conversión no oficial al formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de 9.031.693.312 parámetros (aproximadamente 9B) entrenado para generación de texto en turco e inglés. Esta versión GGUF la publica el usuario independiente rabitrabi, sin afiliación ni respaldo de TÜBİTAK, y su único propósito es facilitar la inferencia local mediante llama.cpp.

El aspecto más relevante de esta ficha es su peculiaridad técnica: los ficheros GGUF no cargan en versiones estándar de Ollama, LM Studio o llama.cpp, porque Bilge emplea una regla de tokenización previa (pre-tokenizer de tipo `bilge`) que llama.cpp todavía no implementa de forma nativa. El autor ha publicado un parche que añade ese tipo de pre-tokenizer y ha fijado el commit 7bc9394 del repositorio ggml-org/llama.cpp como base compatible. Se ofrecen dos cuantizaciones: Q8_0 (9,6 GB) y Q4_K_M (5,5 GB).

Se trata de un modelo base, no ajustado para instrucciones ni para chat: continúa texto y puede producir respuestas incorrectas o inventadas. No se han publicado benchmarks en la información disponible, y el autor solo reporta una comparación cualitativa en seis prompts cortos sobre CPU. La licencia es la Bilge Community License 1.0, con condiciones de uso aceptable y política de marcas separada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-9B-base más allá de tratarse de un transformer de 9B parámetros para generación de texto. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención (si es atención completa, lineal o híbrida), la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias; el modelo se distribuye como base, sin ajuste instructivo.

La innovación técnica destacable de esta conversión concreta es la incorporación del pre-tokenizer propio de Bilge al ecosistema llama.cpp mediante un parche. El autor verificó que, en ocho textos de muestra, los identificadores de token generados coinciden con los del tokenizer original, lo que indica que la tokenización se preserva fielmente. No se realizó entrenamiento adicional durante la conversión: los pesos originales se transformaron y cuantizaron únicamente.

## Capacidades

- Generación de texto por continuación: el modelo completa un prefijo dado, sin formato de instrucciones ni diálogo.
- Producción de texto en turco e inglés, los dos idiomas declarados en la model card.
- Generación de código y respuestas numéricas dentro de la continuación de texto, aunque el autor advierte que añadir `--repeat-penalty` degrada estas salidas.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste).
- No está diseñado para agentes ni razonamiento multi-paso estructurado.
- No dispone de modo thinking, visión ni audio según la información disponible.
- Compatible con endpoints en la plataforma de Hugging Face (tag `endpoints_compatible`), aunque la dependencia del parche de tokenizer limita el despliegue directo en muchos entornos.

## Casos de uso

- Investigación sobre tokenización: el parche y la verificación de identificadores de token permiten estudiar cómo se comporta un tokenizer no estándar en llama.cpp, útil para equipos que integren modelos turcos en pipelines propios.
- Generación de texto en turco para experimentación lingüística: continuación de artículos, frases o párrafos en turco con un modelo entrenado específicamente para ese idioma, en entornos de investigación sin requisitos de instrucción.
- Evaluación comparativa de cuantizaciones: los dos ficheros (Q8_0 y Q4_K_M) permiten medir la degradación de calidad entre cuantizaciones sobre el mismo modelo base en tareas de continuación.
- Prototipado local en hardware de consumo: la variante Q4_K_M (5,5 GB) puede ejecutarse en GPU de consumo con suficiente VRAM o en CPU, lo que facilita pruebas sin infraestructura dedicada.
- Estudio de modelos soberanos: útil para analizar el comportamiento de un modelo impulsado por una institución pública turca (TÜBİTAK BİLGEM) y compararlo con modelos abiertos de tamaño similar.
- Base para futuros ajustes: al ser un modelo base, sirve como punto de partida para fine-tuning supervisado o DPO por parte de equipos que necesiten un modelo con dominio del turco, siempre respetando la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una comparación cualitativa en seis prompts cortos ejecutados en CPU con temperatura 0 y sin penalización de repetición: Q8_0 se aproxima más al modelo original y Q4_K_M se desvía con más frecuencia en los detalles. También se observó repetición y deriva del tema tanto en las cuantizaciones como en el modelo original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,6 GB para Q8_0 y 5,5 GB para Q4_K_M, a los que hay que sumar la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: A100 o H100 para despliegues de investigación con contexto largo; RTX 4090 (24 GB) permite Q8_0 con holgura; RTX 3090 o 4080 (16-24 GB) pueden ejecutar Q4_K_M y, con ajustes, Q8_0.
- GPU de consumo: Q4_K_M cabe en tarjetas de 8 GB o más; Q8_0 requiere al menos 12 GB de VRAM para evitar offload parcial a CPU.
- Opciones de despliegue: exclusivamente llama.cpp con el parche `bilge-llama.cpp.patch` aplicado sobre el commit 7bc9394. No funciona en Ollama, LM Studio ni llama.cpp estándar según el autor. vLLM y TGI no están documentados para estos ficheros.
- Latencia y throughput: no disponibles. El autor solo menciona pruebas en CPU sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rabitrabi-Bilge-9B-GGUF | 9,03B | no disponible | tr, en | Bilge Community 1.0 | GGUF (parcheado) |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | tr, en | Bilge Community 1.0 | safetensors |
| Alternativas de ~9B (p. ej., Gemma 2 9B, Llama 3.1 8B) | 8-9B | 8k-128k según modelo | multilingüe | licencias abiertas o comunitarias | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre Bilge-9B y otros modelos de tamaño similar en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. La principal diferencia operativa frente a alternativas como Gemma 2 9B o Llama 3.1 8B es la necesidad de un llama.cpp parcheado, que complica el despliegue estándar.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no mantiene conversaciones ni sigue instrucciones; solo continúa texto.
- Riesgo elevado de alucinación y de respuestas incorrectas, advertido explícitamente por el autor.
- Tendencia a la repetición y a la deriva del tema, observada también en el modelo original.
- No cargará en Ollama, LM Studio ni llama.cpp estándar; requiere compilar con el parche y el commit indicados.
- La penalización de repetición (`--repeat-penalty`) degrada las respuestas numéricas y de código según las pruebas del autor.
- Conversión no oficial: no está aprobada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Licencia Bilge Community 1.0 con condiciones de uso aceptable y política de marcas (`TRADEMARK.md`); es necesario revisar ambos documentos antes de un uso comercial.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está documentado y previsiblemente será bajo.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit compatible: https://github.com/ggml-org/llama.cpp/tree/7bc9394
