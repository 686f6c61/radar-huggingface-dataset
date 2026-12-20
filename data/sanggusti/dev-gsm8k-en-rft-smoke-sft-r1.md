# sanggusti/dev-gsm8k-en-rft-smoke-sft-r1

## Resumen

`sanggusti/dev-gsm8k-en-rft-smoke-sft-r1` es un checkpoint de desarrollo publicado por el usuario sanggusti, consistente en un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-2B mediante una técnica denominada RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) en el marco de un estudio sobre ajuste por preferencias nativo. Se trata de una ejecución de tipo smoke/pilot, fuera del registro oficial del estudio, orientada a validar el pipeline de entrenamiento sobre la tarea GSM8K en inglés.

El modelo no aporta innovaciones arquitectónicas propias: hereda la arquitectura del Qwen3.5-2B (etiquetado como `qwen3_5_text` en los metadatos de Hugging Face) y únicamente modifica un conjunto de módulos lineales mediante LoRA con rango 16 y alpha 32. Su relevancia es limitada y de carácter investigador: sirve como artefacto reproducible de un experimento de ajuste, no como un modelo listo para producción.

No se han registrado datos de entrenamiento ni evaluaciones asociadas a este checkpoint en el repositorio, por lo que cualquier afirmación sobre su rendimiento real debe considerarse no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B, tipo `qwen3_5_text`); adaptador LoRA sobre módulos lineales |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es de 2B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`language: [en]`); el tag `indonesian-languages` aparece en los metadatos pero no está respaldado por la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 3,9 GB |
| Base model | Qwen/Qwen3.5-2B |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05) |
| Modulos objetivo LoRA | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango 16, alpha 32, dropout 0,05) aplicado sobre Qwen/Qwen3.5-2B. Los módulos objetivo incluyen las proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) más proyecciones adicionales (`out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere que el modelo base incorpora componentes de atención lineal o híbrida además de la atención clásica; no obstante, la model card no detalla la arquitectura interna del base.

El entrenamiento se realizó con la técnica RFT-SFT (Rejection Fine-Tuning seguida de Supervised Fine-Tuning) sobre la tarea GSM8K en inglés, según indica el nombre del checkpoint. No se registran en el repositorio ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan hiperparámetros más allá de la configuración del adaptador LoRA. Se trata de una ejecución de desarrollo (smoke/pilot) fuera del registro del estudio, por lo que no existe linaje formal ni exportaciones de evaluación asociadas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen/Qwen3.5-2B.
- Razonamiento matemático orientado a problemas de aritmética de primaria (GSM8K), presumiblemente reforzado por el ajuste, aunque sin evaluaciones que lo confirmen.
- Capacidad de seguir instrucciones en formato conversacional (el checkpoint está etiquetado como `conversational`).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo que herede del base.
- Capacidades multilingües: no verificadas; la model card declara únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Reproducción de experimentos de ajuste por preferencias: el checkpoint sirve como artefacto de referencia para validar pipelines RFT-SFT con LoRA sobre Qwen3.5-2B antes de lanzar ejecuciones completas.
- Estudio de la efectividad de LoRA en tareas matemáticas: permite comparar la configuración r=16/alpha=32 frente a otras variantes del mismo estudio sobre GSM8K.
- Docencia e investigación en fine-tuning: útil como ejemplo práctico de adaptador LoRA con módulos objetivo ampliados (incluyendo proyecciones de atención lineal) para analizar el impacto del ajuste selectivo.
- Prototipado de asistentes de resolución de problemas aritméticos en inglés: el modelo puede emplearse en entornos de desarrollo para generar soluciones paso a paso a problemas de GSM8K, siempre que se valide su calidad antes de cualquier uso real.
- Base para experimentos de ablación: al ser un checkpoint intermedio, permite estudiar el efecto del SFT sobre el modelo base en una tarea acotada.
- Integración en pipelines de evaluación comparativa: puede cargarse con `transformers` y someterse a benchmarks propios para medir la ganancia real del ajuste frente al base Qwen/Qwen3.5-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base es de 2B parámetros, por lo que en fp16 requeriría del orden de 4-5 GB de VRAM más overhead, y en cuantización de 4 bits podría caber en GPUs de 8 GB, pero estos valores son estimaciones basadas en el tamaño nominal del base y no en mediciones del checkpoint.
- GPU recomendadas: no documentadas. Por tamaño del base, una RTX 4090 (24 GB) o una A100/H100 serían suficientes en fp16; una RTX 3060/4060 de 8-12 GB podría bastar en cuantización de 4 bits.
- Cabe en consumer GPU: probablemente sí en GPUs de 8 GB o más con cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: `transformers` (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador LoRA requeriría fusionarse con el base o cargarse como adaptador PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-rft-smoke-sft-r1 | Base 2B + LoRA r=16 | No disponible | Sin evaluar | MIT | Hugging Face (69 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio | Base 2B + LoRA | No disponible | No disponible | MIT (presumible) | No disponible |

La comparativa se limita al modelo base y a variantes del mismo estudio, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (smoke/pilot): no apto para producción sin evaluación previa.
- Sin evaluaciones: no existe evidencia publicada de su rendimiento en GSM8K ni en otras tareas.
- Datos de entrenamiento no registrados: no se conoce la composición del dataset ni el número de tokens, lo que impide auditar sesgos o contaminación.
- Hiperparámetros incompletos: solo se documenta la configuración del adaptador LoRA; el resto no está en el repositorio.
- Idioma: declarado únicamente inglés; el tag `indonesian-languages` en los metadatos no está respaldado por la model card y podría ser un artefacto de etiquetado.
- Riesgo de alucinación: inherente a los modelos de 2B ajustados con SFT sobre una tarea acotada; sin evaluaciones no puede acotarse.
- Licencia MIT: permite uso comercial, pero al derivar de Qwen/Qwen3.5-2B conviene verificar la licencia del modelo base antes de redistribuir o desplegar.
- Al ser un adaptador LoRA, requiere cargar el base Qwen/Qwen3.5-2B o fusionar los pesos; el repo de 3,9 GB sugiere que puede incluir pesos fusionados, pero no está confirmado.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-smoke-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
