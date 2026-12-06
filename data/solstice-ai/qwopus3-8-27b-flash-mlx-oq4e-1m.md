# Solstice-AI/Qwopus3.8-27B-Flash-mlx-oQ4e-1M

## Resumen

Qwopus3.8-27B-Flash-mlx-oQ4e-1M es una cuantización oficial en formato MLX del modelo Qwopus3.8-27B-Flash, publicada por Solstice-AI. Se trata de una distribución pensada para ejecución en memoria unificada de Apple Silicon (chips de la serie M), con cuantización mixta oQ4e que mantiene atención y proyecciones en BF16. El modelo base lo desarrolla Jackrong sobre la arquitectura Qwen3.5, e incorpora visión multimodal mediante un proyector mmproj.

El modelo resuelve el problema de desplegar un modelo multimodal de 27.781 millones de parámetros con una ventana de contexto de 1.048.576 tokens en hardware de consumo de Apple, sin necesidad de flags adicionales de configuración. El escalado de contexto se realiza mediante YaRN, y la cuantización busca preservar la calidad en tareas de razonamiento y recuperación en contexto largo.

Es relevante ahora porque combina tres características poco habituales en un mismo artefacto: contexto de 1M tokens, capacidades de visión y un formato de pesos optimizado para MLX. Su licencia Apache 2.0 facilita el uso comercial, aunque el soporte de idiomas declarado se limita a inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus Conditional Generation con vision multimodal |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, YaRN nativo) |
| Tipos de cuantizacion | oQ4e (MLX, precision mixta con atencion y proyecciones en BF16); 4 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), incluye mmproj para vision |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, descrita en la model card como "Qwopus Conditional Generation with Multimodal Vision". Incorpora un proyector multimodal (mmproj) que permite el procesamiento de entradas de imagen junto con texto, con pipeline image-text-to-text. La ventana de contexto de 1M tokens se consigue mediante escalado YaRN, y la model card afirma un comportamiento "nativo" del contexto extendido, es decir, sin degradación significativa en la recuperación de información.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La contribución específica de esta publicación es la cuantización oQ4e para MLX, que mantiene atención y proyecciones en BF16 para preservar precisión, junto con el escalado de contexto a 1M. Los detalles de reproducción se encuentran en el directorio `reproduce/` del repositorio.

## Capacidades

- Generación de texto y razonamiento científico, con resultados declarados en ARC-C.
- Comprensión de imágenes y texto combinados (image-text-to-text) mediante el proyector mmproj.
- Resolución de problemas algorítmicos y de código, con resultados en LiveCodeBench v6 y SWE-bench Pro.
- Ingeniería de software agéntica y automatización de escritorio (OSWorld-Verified).
- Refactorización de arquitecturas complejas de software.
- Recuperación de información en contexto largo, hasta 1M tokens, con resultado declarado del 100% en la prueba needle de 256K a 1M.
- Soporte multilingüe limitado a inglés y chino.
- No se especifica en la información disponible si soporta tool calling o function calling de forma nativa.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias y refactorizaciones, apoyándose en su resultado declarado en QwenSWEBench.
- Automatización de escritorio y flujos de sistema operativo: el resultado declarado en OSWorld-Verified (84,3%) lo hace adecuado para agentes que operan interfaces gráficas y ejecutan tareas multi-paso en macOS.
- Asistencia en ingeniería de software agéntica: puede integrarse en pipelines que resuelven issues y generan parches, según el 61,7% declarado en SWE-bench Pro.
- Procesamiento de documentación técnica con imágenes: al aceptar entradas image-text-to-text, sirve para interpretar diagramas, capturas de pantalla y documentación escaneada junto con texto.
- Análisis de contratos o expedientes largos: la ventana de 1M tokens permite procesar documentos de cientos de miles de palabras en una sola pasada, útil en entornos legales o de auditoría.
- Generación de código algorítmico: con un 90,3% declarado en LiveCodeBench v6, es apto para tareas de programación competitiva y síntesis de algoritmos.
- Despliegue local en estaciones de trabajo Apple: al estar en formato MLX oQ4e, permite ejecutar el modelo en Macs con memoria unificada sin depender de GPU dedicadas, útil para equipos que requieren confidencialidad de datos.

## Benchmarks y rendimiento

Resultados declarados en la model card, comparados con Claude Opus 4.6 Max y GPT-4o según la información proporcionada:

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | 48,9% |
| LiveCodeBench v6 | Resolución algorítmica | 90,3% | 88,8% | 72,8% |
| QwenSWEBench | Refactorización de arquitecturas | 79,0% | 63,8% | 61,2% |
| OSWorld-Verified | Automatización de escritorio | 84,3% | 72,7% | 58,7% |
| ARC-C (Challenge) | Razonamiento científico | 735 (8 bits) / 719 (4 bits) | ~710-720 | 63,8% |
| Long-Context Needle | Recuperación 256K a 1M | 100% (bit-exact) | Pass | Pass |

Nota: los valores de ARC-C se presentan en escala de puntuación, no en porcentaje, lo que dificulta la comparación directa con la cifra porcentual de GPT-4o. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,0 GB en cuantización oQ4e, por lo que se necesita al menos esa cantidad de memoria unificada, más margen para el contexto KV. Con 1M tokens de contexto, el consumo de memoria para la caché KV puede ser considerable y no se especifica en la información disponible.
- Plataforma objetivo: Macs con Apple Silicon (serie M) y memoria unificada. No está pensado para GPU NVIDIA ni AMD.
- GPU recomendadas: no aplica en el sentido convencional; el equivalente sería un chip M-series con suficiente memoria unificada (se recomienda verificar el margen sobre los 17 GB de pesos).
- ¿Cabe en GPU de consumo? No en el sentido de GPU dedicadas; está diseñado para memoria unificada de Apple Silicon.
- Opciones de despliegue: MLX y mlx-lm. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-mlx-oQ4e-1M | 27,78 mil millones | 1M | MLX (oQ4e) | Apache 2.0 | Apple Silicon |
| Jackrong/Qwopus3.8-27B-Flash (base) | 27,78 mil millones | no disponible | safetensors | no disponible | GPU genérica |
| Claude Opus 4.6 Max (referencia propietaria) | no disponible | no disponible | propietario | propietario | API |
| GPT-4o (referencia propietaria) | no disponible | no disponible | propietario | propietario | API |

La comparación con Claude Opus 4.6 Max y GPT-4o procede de la propia model card y debe tomarse con cautela, ya que no se detalla el arnés de evaluación. No se dispone de datos suficientes para comparar con otros modelos open source de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de veracidad o tasa de alucinación.
- Sesgos: no se proporciona información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.
- Contexto largo: aunque se declara un 100% en la prueba needle, el rendimiento en tareas de razonamiento sobre contextos de 1M tokens puede degradarse; no se aportan métricas de calidad a esa longitud.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Jackrong/Qwopus3.8-27B-Flash, cuya licencia no se detalla en la información disponible.
- Plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin conversión.
- Memoria: con 1M tokens de contexto, la caché KV puede agotar la memoria unificada de equipos con menos de 32-64 GB; no se especifica el consumo exacto.
- Benchmarks: los resultados comparativos con modelos propietarios provienen de la model card del autor y no de una evaluación independiente.
- Tool calling y agentes: no se confirma en la información disponible el soporte nativo de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-mlx-oQ4e-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Organización Qwen: https://huggingface.co/Qwen
- Notas de reproducción: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-mlx-oQ4e-1M/tree/main/reproduce
