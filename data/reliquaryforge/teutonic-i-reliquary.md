# ReliquaryForge/Teutonic-I-Reliquary

## Resumen

Teutonic-I-Reliquary es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por ReliquaryForge, orientado a razonamiento y agentes de código. Se trata de un ajuste fino del modelo Teutonic-I-Reliquary-SFT, que a su vez deriva del modelo base Teutonic-I de Teutonic (Subnet 3). El modelo mantiene la arquitectura y la plantilla de chat de Qwen3.5-9B (clase `Qwen3_5ForCausalLM`) e incorpora modo de razonamiento con etiquetas think.

Su relevancia principal reside en el proceso de entrenamiento: todo el post-entrenamiento se realizó sobre la red descentralizada Bittensor, con mineros aportando datos y rollouts de RL desde GPUs heterogéneas y no confiables (desde RTX 3090 hasta B200). El modelo resuelve el 43,6% de los problemas de SWE-bench Verified, frente al 35,1% de Qwen3.5-9B bajo el mismo protocolo, y alcanza 91,2 en AIME 2025 y 74,7 en IFBench.

La innovación técnica documentada es la "sustitución de Gumbel", descrita en el informe técnico arXiv:2611.27375, que elimina la deriva del muestreador en RL sin confiar en el muestreador. El modelo se distribuye con licencia Apache-2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Qwen3_5ForCausalLM`, compatible con Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el comando de ejemplo con `--max-model-len 65536`) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only idéntica a Qwen3.5-9B, con la misma plantilla de chat y modo de razonamiento (etiquetas think). El entrenamiento se dividió en dos etapas. La primera consistió en un ajuste supervisado (SFT) sobre aproximadamente 4.500 millones de tokens generados por mineros de Reliquary, incluyendo 24.500 episodios agénticos multiturno; según evaluaciones internas, el SFT llevó al modelo del 0% al 34% en corrección de bugs reales y del 0% al 26% en uso de herramientas. La segunda etapa fue un entrenamiento por refuerzo asíncrono denominado `teutonic-rl-async-v1`, ejecutado entre el 22 de octubre y el 2 de noviembre de 2026, con 158 pasos de optimizador, 15.700 millones de tokens entrenados y siete entornos (tareas SWE, tareas de terminal, programación competitiva, matemáticas difíciles, matemáticas DAPO, mundos de uso de herramientas y seguimiento de instrucciones), con episodios agénticos de hasta 48 turnos y 64k tokens.

La innovación destacable es la "sustitución de Gumbel", que aborda la deriva del muestreador en entornos de RL heterogéneos, no confiables y asíncronos. Los mineros solo envían tokens, mientras que la red calcula y verifica cada recompensa y cada rollout. El cómputo de entrenamiento se realizó en Lium (Subnet 51), los rollouts en mineros de Reliquary (Subnet 81) y los sandboxes para tareas SWE y de terminal en Targon (Subnet 4).

## Capacidades

- Generación de texto y razonamiento en modo thinking, con presupuestos de hasta 64k tokens en las evaluaciones.
- Razonamiento matemático competitivo: 91,2 en AIME 2025 y 89,6 en AIME 2026 (pass@1).
- Generación y resolución de código: 62,0 en LiveCodeBench.
- Resolución de issues reales de software: 43,6% en SWE-bench Verified con el harness mini-swe.
- Tareas de terminal y agentes de línea de comandos: 74,8 en TMax.
- Uso de herramientas y function calling: 74,7 en IFBench; el SFT incluyó 24.500 episodios agénticos multiturno.
- Razonamiento científico: 68,1 en GPQA Diamond.
- Conocimiento general: 79,1 en MMLU-Pro.
- Soporte de agentes multi-paso con hasta 48 turnos y 16k tokens por turno en los entornos de evaluación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue y el estado del repositorio, navegar por el código y generar un parche, gracias a su 43,6% en SWE-bench Verified y su entrenamiento en episodios agénticos multiturno.
- Agente de terminal y automatización de operaciones: con 74,8 en TMax, es adecuado para tareas de línea de comandos multi-paso, como diagnóstico de sistemas o ejecución de pipelines de despliegue.
- Asistente de programación en producción: soporta tool calling (74,7 en IFBench) y puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o corrección de errores señalados por el linter.
- Tutoría y resolución de problemas matemáticos: su rendimiento en AIME 2025 (91,2) lo hace útil para generar soluciones paso a paso con verificación en modo thinking.
- Razonamiento científico asistido: con 68,1 en GPQA Diamond, puede apoyar en preguntas de nivel posgrado en física, química y biología, siempre con verificación humana.
- Agentes autónomos de larga duración: los episodios de hasta 48 turnos y 64k tokens permiten construir flujos de trabajo que mantienen estado y contexto durante tareas extensas.
- Generación de código en entornos con recursos limitados: al ser un modelo de 9B, puede desplegarse con vLLM en GPUs de consumo alto o en instancias de datacenter de gama media.

## Benchmarks y rendimiento

Resultados pass@1 (%) según la model card, evaluados con el mismo harness y protocolo para ambos modelos:

| Benchmark | Teutonic-I-Reliquary | Qwen3.5-9B |
|---|---|---|
| SWE-bench Verified (486 tareas, mini-swe) | 43,6 | 35,1 |
| IFBench | 74,7 | 67,5 |
| AIME 2025 | 91,2 | 86,2 |
| LiveCodeBench | 62,0 | 57,0 |
| AIME 2026 | 89,6 | 86,7 |
| MMLU-Pro | 79,1 | 80,3 |
| TMax (tareas de terminal) | 74,8 | 82,2 |
| GPQA Diamond | 68,1 | 81,6 |

Protocolo: temperatura 1,0, top-p 0,95, top-k 20, modo thinking. Presupuestos de 64k tokens para AIME, GPQA Diamond y LiveCodeBench; 32k para IFBench y MMLU-Pro; SWE-bench Verified y TMax con hasta 48 turnos y 16k tokens por turno. Tamaños: AIME 2025 y 2026, 30 problemas × 8 muestras; GPQA Diamond 198 × 4; LiveCodeBench 300 × 2; IFBench 300 × 2; MMLU-Pro 500 × 2; SWE-bench Verified 486 × 2; TMax 200 × 4 (split no usado en entrenamiento). Todas las muestras fueron generadas y verificadas por mineros de Reliquary.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de aproximadamente 9B en safetensors (17,9 GB de repo), se requiere al menos esa cifra en FP16/BF16; cuantizaciones posteriores no documentadas.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en GPUs heterogéneas desde RTX 3090 hasta B200.
- Cabe en GPU de consumo: no confirmado por el autor; un modelo de 9B en BF16 supera los 16 GB, por lo que una RTX 4090 (24 GB) sería el mínimo razonable en precisión completa, sin datos oficiales.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 65536`) y transformers (`AutoModelForCausalLM`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Teutonic-I-Reliquary | 8,95B | 65.536 | 43,6 | 91,2 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | no disponible | no disponible | 35,1 | 86,2 | no disponible | Hugging Face |
| Teutonic-I-Reliquary-SFT (modelo base del ajuste) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación directa con Qwen3.5-9B es la más relevante, ya que comparten arquitectura y plantilla de chat, y el autor reporta resultados bajo el mismo harness. Teutonic-I-Reliquary supera a Qwen3.5-9B en SWE-bench Verified, IFBench, AIME 2025, LiveCodeBench y AIME 2026, pero queda por debajo en MMLU-Pro, TMax y GPQA Diamond.

## Limitaciones y advertencias

- Rendimiento inferior a Qwen3.5-9B en GPQA Diamond (68,1 frente a 81,6), TMax (74,8 frente a 82,2) y MMLU-Pro (79,1 frente a 80,3); no es superior en todas las tareas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mecanismos específicos de mitigación más allá de la verificación en la red durante la evaluación.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- La evaluación se realizó íntegramente en la red Reliquary con mineros; la reproducibilidad externa de los números no está garantizada.
- El entrenamiento con datos generados por mineros no confiables puede introducir sesgos o artefactos no documentados.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- El modelo depende de la plantilla de chat de Qwen3.5-9B y del modo thinking; un uso incorrecto de la plantilla puede degradar el rendimiento.
- No se documentan cuantizaciones oficiales ni requisitos mínimos de hardware, lo que complica el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReliquaryForge/Teutonic-I-Reliquary
- Modelo SFT base: https://huggingface.co/ReliquaryForge/Teutonic-I-Reliquary-SFT
- Modelo base Teutonic-I: https://huggingface.co/dendriteholdings/Teutonic-I
- Informe técnico (arXiv): https://arxiv.org/abs/2611.27375
- PDF del informe: https://arxiv.org/pdf/2611.27375
- BibTeX: https://arxiv.org/bibtex/2611.27375
- Código: https://github.com/reliquadotai/reliquary
- Dashboard del run de RL: https://app.reliqua.ai/console/run?run=5H47sFL6-teutonic-rl-async-v1-trainer
