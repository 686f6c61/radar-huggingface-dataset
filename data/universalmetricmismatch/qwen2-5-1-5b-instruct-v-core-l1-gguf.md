# UniversalMetricMismatch/Qwen2.5-1.5B-Instruct-V-CORE-L1-GGUF

## Resumen

V-CORE-L1-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen2.5-1.5B-Instruct, publicada por el usuario UniversalMetricMismatch (E. S. Markov) bajo el marco metodológico V-CORE v5.0.0. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 1.777 millones de parámetros (1,5B nominales) con capacidades de instrucción, tool calling y contexto largo. Esta versión concreta no modifica los pesos de forma sustancial, sino que aplica una proyección de cuantización con métrica L1 respaldada por 24 módulos Lean 4 verificados formalmente (sin `sorry`), lo que la convierte en un artefacto poco habitual en el ecosistema GGUF.

La relevancia de esta ficha reside en dos aspectos. Por un lado, documenta un caso real de cuantización "certificada" con pruebas formales, un enfoque poco extendido que busca dar garantías matemáticas sobre la distorsión introducida al comprimir pesos. Por otro, permite evaluar si esas garantías se traducen en calidad de inferencia práctica: la propia model card reporta un aumento de perplejidad de 141,458 (FP16) a 191,092 (V-CORE), con una similitud coseno de logits de 0,9599 sobre 151.000 tokens. Es decir, la compresión es agresiva (2,56x, artefacto de 1.599,9 MB) y la degradación medible es notable.

El modelo se distribuye bajo licencia AGPL-3.0, heredada del marco V-CORE y no de Qwen (que usa Apache-2.0 para el 1.5B), lo que supone una restricción importante para uso comercial. Está pensado para entornos donde la verificabilidad formal del proceso de cuantización prime sobre el rendimiento bruto, y no como sustituto directo del Qwen2.5-1.5B-Instruct original en producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantización L1 verificada con Lean 4 (V-CORE v5.0.0) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta build) |
| Tipos de cuantizacion | GGUF V-CORE L1 (artefacto único de 1.599,9 MB, compresión 2,56x respecto a FP16); no se detallan bits por peso |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (`Qwen2.5-1.5B-Instruct-V-CORE-L1-v5.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). Fue entrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO), lo que le confiere capacidades de seguimiento de instrucciones, generación de código y tool calling. No se dispone de detalles adicionales sobre la composición exacta del dataset en la información proporcionada.

La innovación de esta build no está en el entrenamiento sino en el post-procesado: V-CORE v5.0.0 aplica una proyección de cuantización con métrica L1 cuya corrección está respaldada por 24 módulos Lean 4 verificados mecánicamente (cero `sorry`). El proceso se ejecutó en una NVIDIA Tesla T4 con un runtime nativo C++17 con AVX2 (`vcore-run`) y se validó contra `llama.cpp`. Los datos reportados por el autor indican que la cuantización no es neutra: la perplejidad pasa de 141,458 a 191,092 y la similitud coseno de logits sobre 151.000 tokens es 0,9599. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en modo instrucción, con soporte de conversaciones multi-turno.
- Razonamiento básico y resolución de problemas de complejidad media, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel introductorio-intermedio, heredado de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling / function calling según el formato del modelo base (no verificado en esta build cuantizada).
- Capacidades de agente y razonamiento multi-paso, aunque con fiabilidad reducida por la degradación de perplejidad observada.
- Capacidades multilingües heredadas del modelo base (no se enumeran idiomas concretos en la información disponible).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en cuantización verificada: usar el artefacto GGUF como referencia reproducible para estudiar la relación entre garantías formales (Lean 4) y degradación empírica (perplejidad, similitud de logits) en modelos pequeños.
- Docencia en verificación formal aplicada a ML: los 24 módulos Lean 4 y el runtime C++17 permiten ilustrar un pipeline completo de certificación de cuantización en asignaturas de métodos formales.
- Despliegue en entornos con recursos muy limitados: con 1.599,9 MB en GGUF, puede ejecutarse en CPU con `llama.cpp` o en GPUs de gama baja, útil para demos de generación de texto sin requisitos de alta calidad.
- Pruebas de regresión de tooling GGUF: validar la compatibilidad de `llama.cpp` y runtimes alternativos (`vcore-run`) frente a un artefacto con procedencia documentada y DOI en Zenodo.
- Prototipado de asistentes conversacionales de bajo coste: para flujos internos donde la latencia y el coste importen más que la precisión fina, aceptando la pérdida de calidad respecto al modelo original.
- Auditoría de licencias y reproducibilidad: caso de estudio para equipos legal y de compliance que evalúen el impacto de relicenciar un derivado de Qwen (Apache-2.0) bajo AGPL-3.0.

## Benchmarks y rendimiento

| Metrica | FP16 (base) | V-CORE L1 (esta build) |
|---|---|---|
| Perplejidad (PPL) | 141,458 | 191,092 |
| Similitud coseno de logits (151k tokens) | 1,000 (referencia) | 0,9599 |
| Compresión | 1x | 2,56x |
| Tamano del artefacto | ~4,1 GB (estimado FP16) | 1.599,9 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el artefacto GGUF completo, más overhead de contexto (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA Tesla T4 (entorno de verificación declarado), RTX 3060/4060 o superiores; también viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también en CPU con AVX2.
- Opciones de despliegue: `llama.cpp` (soporte confirmado), runtime propietario `vcore-run` (C++17 + AVX2), y potencialmente Ollama o servidores compatibles con GGUF (no verificado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 | Apache-2.0 | safetensors | Referencia de calidad; sin verificación formal de cuantización |
| Qwen2.5-1.5B-Instruct-GGUF (oficial) | 1,54B | 32.768 | Apache-2.0 | GGUF | Cuantizaciones estándar (Q4_K_M, Q8_0, etc.) sin certificación |
| V-CORE-L1-GGUF (esta build) | 1,777B | no disponible | AGPL-3.0 | GGUF | Cuantización L1 con 24 módulos Lean 4; PPL 191,092 |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache-2.0 | safetensors, GGUF | Alternativa pequeña de Hugging Face; sin verificación formal |

## Limitaciones y advertencias

- Degradación medible de calidad: la perplejidad sube un 35% respecto a FP16 (141,458 → 191,092), lo que se traduce en mayor tasa de errores en tareas de razonamiento y código.
- Licencia AGPL-3.0: cualquier uso en red (SaaS, API pública) obliga a liberar el código fuente del servicio; incompatible con muchos entornos comerciales cerrados. El modelo base Qwen era Apache-2.0, por lo que la relicenciación es una restricción añadida por el derivado.
- Riesgo de alucinación: inherente a modelos de 1,5B y agravado por la cuantización; no recomendado para dominios de alta precisión sin validación humana.
- Idiomas y contexto no documentados en esta build: no se confirma que se preserven las 32k de contexto del original ni la cobertura multilingüe.
- Procedencia y mantenimiento: autor individual, 1 like y 519 descargas en el momento de la consulta; sin garantías de soporte ni actualizaciones.
- Validación limitada: los resultados de PPL y similitud de logits provienen del propio autor; no hay evaluación independiente publicada.
- Terminología de marketing ("Number 1 in all world") que no se corresponde con evidencia benchmark pública; tratar las afirmaciones de la model card con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-1.5B-Instruct-V-CORE-L1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- DOI Zenodo: https://doi.org/10.5281/zenodo.24527692
- Runtime V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Pruebas Lean 4: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
