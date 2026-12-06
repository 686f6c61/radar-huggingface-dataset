# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es un checkpoint de inferencia para Apple Silicon derivado del modelo base de DavidAU, empaquetado por Solstice-AI. Se distribuye en formato MLX con cuantización mixta de 4 bits (oQ4e) y escalado YaRN que extiende la ventana de contexto hasta 1.048.576 tokens (1 millón). El modelo original parte de la familia Qwen 3.8 con 27.781.427.952 parámetros y ha sido sometido a un merge de pesos (GAIN) y a una eliminación de vectores de rechazo (Project Heretic).

El problema que aborda es el despliegue de un modelo de razonamiento y código de gran tamaño en hardware de consumo Apple: el checkpoint completo ocupa 17,0 GB, lo que permite ejecutarlo en MacBook de 16 GB y 24 GB de memoria unificada mediante el runtime Anvil (Metal) o MLX-LM. Incorpora además una cabeza de predicción multi-token (MTP) para decodificación especulativa y un modo de razonamiento con cadena de pensamiento.

La relevancia actual radica en su combinación de contexto extremo (1M tokens), capacidades agénticas declaradas y una licencia Apache 2.0 permisiva, en un momento en el que los flujos de trabajo de ingeniería de software asistida por IA demandan ventanas de contexto muy largas sobre hardware local. No obstante, las cifras de rendimiento publicadas por el autor deben tratarse con cautela, ya que no proceden de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: 75% de capas con linear attention (Gated Delta Recurrent Network, GDN) y 25% con Grouped-Query Attention (GQA) global |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN, factor 4.0 sobre 262.144 tokens originales |
| Tipos de cuantizacion | MLX oQ4e (4 bits mixto calibrado con importance matrix); el modelo base admite otras cuantizaciones, no detalladas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 17,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de la familia Qwen 3.8. El 75% de sus capas emplean atención lineal Gated Delta Recurrent Network con complejidad de memoria O(1), mientras que el 25% restante usa atención global con Grouped-Query Attention. Esta combinación busca sostener contextos muy largos sin el coste cuadrático de la atención completa. Sobre el modelo base, DavidAU aplicó un merge de pesos denominado Cold Fusion GAIN (Guided Activation Interleaved Normalization), que combina pesos de distintos checkpoints preservando el rendimiento en razonamiento, y una ablación de alineación (Project Heretic) que elimina los vectores de rechazo del modelo.

La extensión de contexto se implementa con escalado YaRN (factor 4.0, beta_fast 32.0, beta_slow 1.0, attention_factor 1.0) sobre una longitud original de 262.144 tokens, hasta alcanzar 1.048.576. La cuantización oQ4e es una precisión mixta no uniforme de 4 bits guiada por un informe de importance matrix (`oq_imatrix_report.json`), que mantiene cabezas de atención y proyecciones de router en mayor profundidad de bits. El modelo incorpora una cabeza de predicción multi-token (MTP) de doble flujo para decodificación especulativa, con una aceleración declarada de 1,72x a 2,20x en Apple Silicon. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto, razonamiento con cadena de pensamiento y código en inglés y chino.
- Modo de razonamiento explícito con etiquetas think, según la model card.
- Ingeniería de software agéntica: parcheo de repositorios, depuración multi-archivo y resolución de problemas de programación.
- Control de sistemas operativos y autonomía en entornos móviles, según los benchmarks declarados (OSWorld, AndroidWorld).
- Seguimiento de instrucciones con restricciones complejas (IFBench).
- Capacidades multimodales de entrada imagen-texto, según el pipeline declarado (image-text-to-text).
- Contexto largo de hasta 1M tokens para análisis de repositorios completos y flujos de trabajo de horizonte largo.
- Decodificación especulativa nativa mediante cabeza MTP.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Refactorización de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un árbol de código extenso y proponer cambios coherentes entre archivos, algo inviable con ventanas de 32K o 128K.
- Agente de depuración en CI/CD: integrado en un pipeline, puede analizar trazas de error, localizar la causa en el código y generar un parche, apoyándose en el modo de razonamiento para justificar la corrección.
- Asistente de programación local en MacBook: al ocupar 17 GB y ejecutarse con MLX o Anvil en 16-24 GB de memoria unificada, permite un copiloto de código sin conexión ni costes de API.
- Análisis de documentación técnica extensa: resumen y extracción de requisitos de manuales, especificaciones o contratos de cientos de miles de tokens en una sola pasada.
- Automatización de tareas de sistema: los resultados declarados en OSWorld y AndroidWorld sugieren uso en agentes que operan interfaces gráficas y flujos de escritorio.
- Generación de código en inglés y chino: útil en equipos bilingües o en bases de código con documentación en ambos idiomas.
- Investigación en seguridad y sistemas: la ablación de rechazos permite analizar código malicioso o técnicas ofensivas en entornos controlados, aunque requiere salvaguardas externas.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor, evaluados con el arnés de Claude Code (temperature=1.0, top_p=0.95). No son resultados de una evaluación independiente.

| Suite | Enfoque | Modelo | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorios completos | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de ordenador | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de horizonte largo | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710-720 | Nivel frontera |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | Supera frontera cerrada |

## Requisitos de hardware

- VRAM/RAM estimada: 17,0 GB para el checkpoint oQ4e completo; requiere al menos 16 GB de memoria unificada, con 24 GB recomendados para contexto largo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con memoria unificada; no está pensado para GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el equivalente sería un Mac con 16-24 GB de memoria unificada.
- Despliegue: runtime Anvil (Metal) del propio autor y MLX-LM; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Aceleración: cabeza MTP con decodificación especulativa, con 1,72x-2,20x de mejora declarada en Apple Silicon.
- Latencia y throughput: no disponibles en cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este) | 27,8B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | Cuantización oQ4e, MTP, ablación de rechazos |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27,8B | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin cuantizar ni escalado YaRN |
| Qwen 3.8 27B original (familia) | ~27B | no disponible | Apache 2.0 | múltiples | Sin merge GAIN ni ablación; alineación estándar |
| Claude Opus 4.6 Max | no disponible | no disponible | propietaria | API | Referencia de comparación en la model card |

## Limitaciones y advertencias

- Las cifras de benchmarks provienen del autor y comparan contra un modelo propietario; no hay verificación independiente y el arnés de evaluación no es estándar.
- La ablación de rechazos (Project Heretic) elimina salvaguardas de alineación: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros internos. No es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contextos de 1M tokens donde la recuperación de información distante puede degradarse.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- El contexto de 1M depende de escalado YaRN; la calidad efectiva en ventanas extremas no está cuantificada de forma independiente.
- Formato MLX exclusivo para Apple Silicon; no desplegable en GPU NVIDIA sin reconversión.
- El pipeline declarado (image-text-to-text) no está respaldado por detalles sobre el codificador visual en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo deriva de un merge comunitario; conviene revisar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproducción: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e-1M/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Perfil de Solstice-AI: https://huggingface.co/Solstice-AI
