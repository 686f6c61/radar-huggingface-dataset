# roger33303/gpt-oss-20b-BF16

## Resumen

`roger33303/gpt-oss-20b-BF16` es una redistribución en BF16 del modelo `openai/gpt-oss-20b`, publicada por el usuario roger33303 como parte de su participación en la competición White Circle Halo. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de precisión: los expertos del modelo original, almacenados en MXFP4, se han decodificado a tensores BF16 planos mediante la herramienta `Mxfp4Decode` de Halo 1.3.0. Los pesos subyacentes son los mismos que los del modelo de OpenAI.

La relevancia de esta versión radica en dos usos concretos que el autor documenta: sirve como base para fusionar adaptadores LoRA (los checkpoints `merged/` de sus experimentos de SFT son adaptadores plegados sobre este modelo) y como línea base de evaluación servida con vLLM 0.32.0 sobre una GPU H200. Al estar en BF16 plano, permite operaciones que el formato MXFP4 original complica, como la fusión de adaptadores y el despliegue en motores de inferencia que no soportan nativamente la cuantización de bloques de OpenAI.

El modelo conserva la licencia Apache-2.0 del original y mantiene el pipeline de generación de texto. El repositorio ocupa 41,9 GB, coherente con almacenar los 20.914.757.184 parámetros en BF16 (aproximadamente 2 bytes por parámetro más overhead). Es un artefacto técnico orientado a flujos de trabajo de ajuste fino e inferencia con vLLM, no un modelo orientado al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de `openai/gpt-oss-20b`; pesos en BF16 tras decodificar los expertos MXFP4 |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este repositorio); el modelo base usa MXFP4 para los expertos |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo `openai/gpt-oss-20b` de OpenAI, un transformer con mezcla de expertos (MoE) según la información del repositorio base. La contribución de este repositorio no es de entrenamiento sino de conversión de precisión: los expertos originalmente cuantizados en MXFP4 se han expandido a BF16 mediante `Mxfp4Decode` de Halo 1.3.0, produciendo tensores BF16 estándar. No se ha realizado ningún reentrenamiento, RLHF ni DPO adicional sobre estos pesos; el autor los emplea como base para fusionar adaptadores LoRA de sus propios experimentos de SFT.

La innovación técnica relevante es precisamente esa decodificación: al disponer de pesos en BF16 plano, se habilitan dos operaciones que el formato MXFP4 dificulta. Por un lado, la fusión de adaptadores LoRA en los pesos base (los checkpoints `merged/` del autor son adaptadores plegados sobre este modelo). Por otro, el despliegue en vLLM, que el autor confirma que funciona con la versión 0.32.0. No se documentan detalles sobre el dataset de entrenamiento original, el número de tokens ni la composición del corpus, ya que esa información pertenece al modelo base de OpenAI y no se reproduce aquí.

## Capacidades

- Generación de texto conversacional, heredada del modelo base `openai/gpt-oss-20b`.
- Razonamiento de múltiples pasos, con control mediante el parámetro `reasoning_effort` (el autor usa `low` en sus evaluaciones), según la model card.
- Capacidad de servir como base para ajuste fino con LoRA: los adaptadores pueden fusionarse en estos pesos BF16.
- Compatibilidad con vLLM para inferencia de alto rendimiento (probado con vLLM 0.32.0 sobre H200).
- Evaluación en tareas de cumplimiento normativo (EU AI Act) y en benchmarks de conocimiento general (MMLU) y de gobernanza de IA (AIReg-Bench), según las métricas reportadas por el autor.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Fusión de adaptadores LoRA: el caso de uso principal documentado por el autor. Un equipo que entrene adaptadores sobre `gpt-oss-20b` puede plegarlos sobre estos pesos BF16 en lugar de sobre el modelo MXFP4, simplificando el pipeline de publicación de checkpoints fusionados.
- Línea base de evaluación: sirve como referencia reproducible para comparar el rendimiento de modelos ajustados. El autor lo usa con vLLM 0.32.0, temperatura 0.3, `reasoning_effort` bajo y `max_tokens` 16000.
- Despliegue en vLLM: al estar en BF16 plano, se integra en infraestructuras de serving basadas en vLLM que no manejan de forma nativa la cuantización MXFP4 de OpenAI.
- Auditoría de cumplimiento del EU AI Act: el autor evalúa tanto este modelo base como su variante ajustada (v5 Charlie) en una tarea específica de detección de brechas normativas, lo que permite medir cuánto aporta el ajuste fino frente al modelo sin ajustar.
- Investigación sobre cuantización: útil para estudiar el impacto de la decodificación MXFP4 a BF16 en precisión y comportamiento, comparando las métricas del modelo base con las de variantes ajustadas.
- Evaluación de gobernanza de IA: el benchmark AIReg-Bench (120 ítems, kappa 0.744 con parseo indulgente) permite usar el modelo como referencia en tareas de clasificación de riesgos regulatorios.

## Benchmarks y rendimiento

| Medida | Este modelo (BF16) | v5 Charlie (LoRA SFT) |
|---|---|---|
| Puntuación tarea EU AI Act, split test (media de 3 semillas) | 0.411 | 0.887 |
| Precisión MMLU validación | 0.896 | 0.847 |
| Precisión MMLU test (14.042 preguntas) | 0.840 | 0.794 |
| Kappa AIReg-Bench (parseo indulgente, 120 ítems) | 0.744 | 0.761 |

Datos extraídos de la model card del autor. La inferencia se realizó con vLLM 0.32.0 sobre 1x H200, temperatura 0.3, `reasoning_effort` bajo y `max_tokens` 16000. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos (20,9 mil millones de parámetros a 2 bytes), más overhead de KV cache y activaciones; en la práctica se requiere al menos una GPU de 80 GB para contextos moderados.
- GPU recomendadas: H200 (configuración usada por el autor), A100 80 GB, H100 80 GB. Para contextos largos puede requerirse más de una GPU o tensor parallelism.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en BF16 sin cuantización adicional; sería necesario cuantizar a 8 o 4 bits, lo que no es el propósito de este repositorio.
- Opciones de despliegue: vLLM 0.32.0 confirmado por el autor. Otras opciones como llama.cpp, Ollama o TGI no están documentadas en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gpt-oss-20b-BF16`) | ~20,9 mil millones | no disponible | Apache-2.0 | safetensors BF16 | Hugging Face, 67 descargas |
| `openai/gpt-oss-20b` (base) | ~20,9 mil millones | no disponible | Apache-2.0 | safetensors MXFP4 | Hugging Face, oficial de OpenAI |
| `roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | ~20,9 mil millones (adaptador LoRA) | no disponible | Apache-2.0 | LoRA | Hugging Face |

La comparación principal es con el modelo base de OpenAI: misma arquitectura y mismos pesos, pero distinto formato de precisión. La versión BF16 facilita la fusión de LoRA y el serving en vLLM, a costa de un mayor tamaño en disco y VRAM (41,9 GB frente al modelo cuantizado). La variante v5 Charlie es un ajuste fino del autor sobre esta misma base, con mejor rendimiento en la tarea específica del EU AI Act pero peor en MMLU general.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base `openai/gpt-oss-20b`, que no se detallan en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el autor usa `reasoning_effort` bajo, lo que puede reducir el razonamiento profundo a cambio de velocidad.
- El repositorio no documenta idiomas soportados ni longitud de contexto; conviene consultar la model card del modelo base de OpenAI para esos datos.
- Requisitos de hardware elevados: BF16 implica ~42 GB solo en pesos, lo que excluye GPUs de consumo sin cuantización adicional.
- Uso comercial permitido por Apache-2.0, pero el autor no ofrece garantías sobre el rendimiento en producción; las métricas reportadas son de su propio entorno (H200, vLLM 0.32.0).
- Las puntuaciones de benchmarks corresponden a configuraciones específicas (temperatura 0.3, semillas concretas) y pueden no reproducirse exactamente en otros entornos.
- El repositorio tiene muy poca tracción (67 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante ajustada v5 Charlie: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Space del proyecto (auditor EU AI Act): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
