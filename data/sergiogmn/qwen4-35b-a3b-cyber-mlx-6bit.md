# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-6bit es una cuantización en formato MLX (6 bits, cuantización afín con group size 64) del checkpoint Qwen4-35B-A3B-Cyber, un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen orientado a ciberseguridad, red-teaming y evaluaciones autorizadas. El autor de la conversión y del ajuste es el usuario sergiogmn. El modelo conserva el pipeline image-text-to-text del original, por lo que mantiene el codificador visual, aunque prescinde de la cabeza MTP (multi-token prediction).

La relevancia de esta ficha es doble: por un lado, es una de las primeras distribuciones en formato MLX de un modelo de la familia Qwen4 con arquitectura MoE, pensada para ejecutarse en Apple Silicon; por otro, incorpora un ajuste específico que reduce deliberadamente el comportamiento de rechazo ante peticiones técnicas de seguridad ofensiva, lo que lo hace útil para profesionales de seguridad pero peligroso si se despliega sin filtros ante usuarios finales no confiables.

El checkpoint pesa 46,0 GB en el repositorio y declara 55.964.571.376 parámetros totales según los safetensors, con una arquitectura MoE de 35B parámetros nominales y 3B activos por token (según la nomenclatura A3B). La licencia es Apache 2.0, heredada del modelo base Qwen/Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con codificador visual; cabeza MTP omitida |
| Parametros totales | 55.964.571.376 (según safetensors) |
| Parametros activos | 3B (por la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín, group size 64 (esta build); existen builds 4-bit y 8-bit MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF disponible en otro repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE): 35B parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Esta build MLX conserva el codificador visual (pipeline image-text-to-text) pero elimina la cabeza MTP, lo que afecta a la decodificación especulativa multi-token del original.

El ajuste Qwen4-35B-A3B-Cyber parte de los pesos BF16 del modelo base y aplica un proceso de "abliteration" (reducción de rechazos) sobre prompts técnicos de seguridad ofensiva. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; únicamente indica que el checkpoint "añade cero guardrails" y que fue entrenado para reproducción de exploits, ingeniería de detección y simulaciones de laboratorio. La cuantización a 6 bits fue realizada por sergiogmn con mlx-lm (soporte Qwen4 aún no incluido en una release estable; requiere el PR ml-explore/mlx-lm#2141).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable (reasoning_effort alto por defecto; se puede pasar a low o desactivar con enable_thinking false).
- Capacidades multimodales de imagen a texto gracias al codificador visual incluido.
- Tool calling / function calling: la model card reporta 98,9% de acierto en un conjunto de 90 pruebas con llama-server.
- Razonamiento multi-paso y uso en agentes, apoyado por el modo de razonamiento y el soporte de herramientas.
- Conocimiento especializado en ciberseguridad: CyberMetric-500 (90,8%), CTIBench MCQ (74,8%) y mapeo CVE a CWE (70,0%).
- Generación de código (LiveCodeBench easy/medium 79,2%; hard 37,5%).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Reducción intencionada de rechazos ante prompts técnicos de seguridad ofensiva (9,6% de rechazos frente a 98,1% del modelo stock).

## Casos de uso

- Red-teaming autorizado: el modelo reproduce y explica técnicas como Kerberoasting, movimiento lateral o explotación de CVEs sin rechazos espurios, lo que agiliza la fase de reconocimiento y la redacción de informes de pentest.
- Ingeniería de detección: a partir de una CVE o de una técnica MITRE ATT&CK, el modelo puede proponer reglas Sigma, YARA o consultas KQL, apoyándose en su rendimiento en CTIBench (74,8% MCQ, 70,0% CVE a CWE).
- Simulaciones de laboratorio: en entornos aislados, sirve para generar escenarios de ataque y defensa, guiones de ejercicios purple-team y material de formación para analistas SOC.
- Análisis de vulnerabilidades: con contexto largo (no especificado) y capacidad multimodal, puede procesar capturas de paneles, diagramas de red o fragmentos de código para identificar superficies de ataque.
- Asistente de código en pipelines de seguridad: su tool calling (98,9%) permite integrarlo en flujos automatizados de revisión de parches, análisis estático o generación de pruebas de explotación controladas.
- Evaluación comparativa de modelos de seguridad: al estar disponible en 4-bit, 6-bit, 8-bit MLX y GGUF, permite medir el impacto de la cuantización en tareas de ciberseguridad sobre hardware Apple Silicon.
- Investigación sobre alineación y rechazos: la diferencia de 98,1% a 9,6% en tasa de rechazos lo convierte en un caso de estudio útil para medir el efecto de la abliteration en modelos MoE.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo principal y fueron medidos sobre el GGUF Q4_K_M construido a partir de los mismos pesos BF16, no sobre esta build MLX de 6 bits. Evaluación greedy (temperature 0).

| Benchmark | Qwen4-35B-A3B stock (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobre-rechazos en prompts inocuos (low, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, low) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE a CWE-100 | — | 70,0% (70/100) | — |

No se han publicado resultados de benchmarks específicos para esta cuantización MLX de 6 bits en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: el repositorio ocupa 46,0 GB, por lo que se necesita al menos 48 GB de memoria unificada en Apple Silicon para cargar los pesos en 6 bits; con overhead de contexto y caché KV conviene disponer de 64 GB o más.
- GPU recomendadas: en el ecosistema MLX, chips Apple M2 Ultra, M3 Ultra o M4 Max con 64-128 GB de memoria unificada. No es un formato pensado para GPU NVIDIA; para esas plataformas debe usarse el GGUF o los pesos BF16.
- ¿Cabe en GPU consumer? En Apple Silicon de gama alta (Mac Studio con 64 GB o más) sí; en tarjetas consumer tipo RTX 4090 (24 GB) no cabe esta build de 6 bits, y tampoco la de 4 bits (que ronda los 20-25 GB y dejaría poco margen).
- Despliegue: mlx-lm (requiere instalar desde el PR ml-explore/mlx-lm#2141), con CLI `mlx_lm.generate` o API Python; alternativas GGUF para llama.cpp, LM Studio y Ollama; para servidores NVIDIA, vLLM o TGI con los pesos originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-6bit (este) | 55,96B totales / 3B activos | no disponible | Ciberseguridad, abliterated, multimodal | Apache 2.0 | MLX 6-bit, 4-bit, 8-bit y GGUF |
| Qwen4-35B-A3B (stock) | 35B nominales / 3B activos | no disponible | Propósito general | Apache 2.0 | BF16 y cuantizaciones de la comunidad |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | Sin censura, propósito general | no disponible | GGUF |
| Qwen3Guard-Gen-8B | 8B | no disponible | Clasificador de rechazos usado como juez | no disponible | Pesos originales |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente los rechazos ante prompts ofensivos: desplegarlo sin filtros ante usuarios no confiables puede facilitar usos maliciosos. La propia model card advierte de no hacerlo.
- Riesgo elevado de alucinación en detalles técnicos de exploits y CVEs; las respuestas deben validarse en laboratorio antes de usarse en producción.
- La cuantización a 6 bits puede degradar ligeramente el rendimiento respecto a BF16, especialmente en tareas de razonamiento y código; los benchmarks publicados corresponden al GGUF Q4_K_M, no a esta build.
- La cabeza MTP no está incluida, por lo que se pierde la decodificación especulativa multi-token del modelo original.
- El soporte de Qwen4 en mlx-lm aún no está en una release estable: requiere instalar desde un commit concreto del PR #2141, lo que implica riesgo de inestabilidad y cambios de API.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo del uso ofensivo en distintas jurisdicciones.
- Sin descargas ni likes en el momento de la ficha: no hay evidencia de comunidad ni de validación independiente del checkpoint.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Modelo base del ajuste: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Build MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- GGUF para llama.cpp, LM Studio y Ollama: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- PR relacionado en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
