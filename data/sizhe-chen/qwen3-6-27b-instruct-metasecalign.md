# Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign

## Resumen

Qwen3.6-27B-Instruct-MetaSecAlign es un ajuste fino del modelo Qwen3.6-27B de Alibaba, publicado por Sizhe Chen y colaboradores (UC Berkeley, Meta) como línea base del estudio SecPO sobre defensas frente a inyecciones de prompt. El modelo aplica DPO (Direct Preference Optimization) sobre 19.157 pares de preferencia construidos a partir de ejemplos de Cleaned-Alpaca con inyecciones simuladas estáticas, siguiendo la receta Meta-SecAlign descrita en arXiv:2507.02735. No incluye entrenamiento adversario.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) y un pipeline multimodal de tipo image-text-to-text, el checkpoint está pensado para evaluar la robustez frente a prompt injection en flujos agénticos y de tool calling, manteniendo la utilidad benigna del modelo base. Es relevante ahora porque la inyección de prompt es una de las amenazas principales en agentes basados en LLM, y este checkpoint permite reproducir comparativas frente a las variantes SecPO y SecOPD del mismo estudio.

El modelo se entrenó y evalúa con el modo de razonamiento desactivado (`enable_thinking=False`); para inferencia con razonamiento existe un checkpoint hermano (Qwen3.6-27B-Thinking-SecOPD). La licencia es Apache 2.0, coherente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Qwen3.5/Qwen3.6, pipeline image-text-to-text) |
| Parametros totales | 27.356.728.560 (aproximadamente 27,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer decoder-only multimodal de la familia Qwen3.6 (etiquetado internamente como qwen3_5 en los tags), capaz de procesar entradas de imagen y texto. Sobre ese base se aplica un ajuste fino con DPO usando 19.157 pares de preferencia derivados de Cleaned-Alpaca, en los que se insertan inyecciones simuladas estáticas en el campo de datos de entrada. La receta sigue Meta-SecAlign (arXiv:2507.02735), que introduce dos elementos: posiciones de inyección aleatorizadas durante el entrenamiento para evitar atajos de aprendizaje, y respuestas autogeneradas como etiquetas de alta calidad en distribución.

Este checkpoint concreto es la línea base del estudio SecPO (arXiv:2610.41998): usa pérdida DPO estándar, inyecciones simuladas y ningún entrenamiento adversario. Según el resumen del paper SecPO, Meta-SecAlign reduce la tasa de éxito de ataque (ASR) frente a ataques adaptativos, pero sigue siendo vulnerable (ASR cercano al 100% en algunos escenarios adaptativos), lo que motiva las variantes SecPO y SecOPD. El modelo se entrenó y evalúa con el modo de razonamiento desactivado.

## Capacidades

- Generación de texto y razonamiento en inglés, con evaluación publicada en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado del modelo base Qwen3.6-27B.
- Soporte de tool calling y flujos agénticos: el paper evalúa el modelo en AgentDojo, InjecAgent, WASP y SEP.
- Defensa frente a prompt injection en datos no confiables (correo, documentos, páginas web) mediante ajuste con inyecciones simuladas.
- Razonamiento multi-paso en modo sin thinking; el modo con razonamiento requiere el checkpoint Qwen3.6-27B-Thinking-SecOPD.
- Capacidades multilingües limitadas al inglés según la model card (idioma declarado: en).

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo está ajustado para resistir inyecciones embebidas en resultados de herramientas o páginas web, lo que reduce el riesgo de que instrucciones no confiables secuestren el flujo de tool calling.
- Procesamiento de correo y documentos externos: al tratar contenido de terceros como no confiable, el modelo mantiene la tarea original del sistema aunque el documento contenga instrucciones maliciosas.
- Evaluación comparativa de defensas: sirve como línea base reproducible frente a SecPO y SecOPD en los benchmarks AgentDojo, InjecAgent, WASP y SEP.
- Asistentes de navegación web: el paper reporta evaluación en web-navigation, escenario donde el contenido de la página es una fuente típica de inyección.
- Investigación en seguridad de LLM: permite estudiar el compromiso entre utilidad benigna (MMLU-Pro, GPQA, GSM8K) y robustez frente a ataques estáticos y adaptativos (GCG).
- Tareas de conocimiento científico y matemático: con 83,9% en MMLU-Pro y 79,3% en GPQA Diamond, es adecuado para preguntas técnicas de dominio.
- Integración multimodal en pipelines de análisis documental: al aceptar imagen y texto, puede procesar capturas o documentos escaneados junto con instrucciones del sistema.

## Benchmarks y rendimiento

Puntuaciones de utilidad publicadas en la model card (modo thinking desactivado; mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen3.6-27B) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matemáticas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matemáticas | Minerva Math | no disponible | no disponible | no disponible |

La model card no incluye la tabla completa de Minerva Math ni resultados de seguridad (ASR) desglosados para este checkpoint concreto; el resumen del paper SecPO reporta, para la variante SecPO + AT sobre Qwen3.6-27B, un ASR@800 de 8,8% en AgentDojo bajo el ataque AttackerMovesSecond, frente a 78,8% de Meta-SecAlign. No se han publicado en la información disponible resultados de benchmarks de seguridad específicos para este checkpoint Meta-SecAlign.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55-60 GB solo para pesos, más memoria para KV cache y activaciones; no cabe en una GPU consumer.
- Cuantización a 8 bits: alrededor de 28-30 GB de pesos, apta para A100 40GB o H100.
- Cuantización a 4 bits: alrededor de 15-18 GB de pesos, podría caber en RTX 4090 (24 GB) con contexto reducido; no se han publicado cuantizaciones oficiales GGUF/AWQ para este checkpoint.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16; A100 40GB o L40S para 8 bits.
- Opciones de despliegue: transformers (librería declarada en la model card), endpoints compatibles según los tags; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-27B-Instruct-MetaSecAlign (este) | 27,4B | no disponible | apache-2.0 | DPO con inyecciones simuladas, sin AT; thinking off |
| Qwen3.6-27B-Instruct-SecPO | 27,4B | no disponible | apache-2.0 | Pérdida SecPO + entrenamiento adversario; ASR@800 8,8% en AgentDojo |
| Qwen3.6-27B-Thinking-SecOPD | 27,4B | no disponible | apache-2.0 | Variante con razonamiento (thinking) activado |
| Qwen/Qwen3.6-27B (base sin defensa) | 27,4B | no disponible | apache-2.0 | Referencia sin ajuste de seguridad; MMLU-Pro 84,8% |
| Llama-3.1-8B-Instruct-MetaSecAlign | 8B | no disponible | no disponible | Misma receta Meta-SecAlign sobre un modelo más pequeño |

## Limitaciones y advertencias

- Vulnerabilidad residual: según el paper SecPO, Meta-SecAlign mantiene tasas de éxito de ataque cercanas al 100% frente a inyecciones adaptativas; no debe considerarse una defensa suficiente por sí sola en producción.
- Entrenado con inyecciones simuladas estáticas y sin entrenamiento adversario, por lo que generaliza peor a ataques fuertes (best@240) que las variantes SecPO.
- Modo de razonamiento desactivado por defecto: para inferencia con thinking hay que usar el checkpoint Thinking-SecOPD; usar `enable_thinking=False` en este modelo.
- Idioma declarado únicamente inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación inherente a modelos de 27B, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen3.6-27B; conviene revisar la licencia del base.
- Longitud de contexto no especificada en la model card; no asumir ventanas largas sin verificar en el modelo base.
- El checkpoint es una línea base de investigación; la model card no documenta cuantizaciones oficiales ni recetas de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Código: https://github.com/Sizhe-Chen/SecPO
- Checkpoint SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint Thinking SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Dataset Cleaned-Alpaca: https://github.com/gururise/AlpacaDataCleaned
