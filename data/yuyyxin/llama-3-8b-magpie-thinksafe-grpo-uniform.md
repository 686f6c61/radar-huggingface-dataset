# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform es un ajuste fino del modelo Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (a su vez derivado de Meta Llama 3 8B), publicado por el usuario Yuyyxin en Hugging Face. El modelo se entrena mediante GRPO (Group Relative Policy Optimization) con LoRA de rango 128 y alpha 256, usando los prompts de entrenamiento ThinkSafe y Qwen3Guard-Gen-8B como modelo de recompensa, con el objetivo de mejorar el comportamiento de seguridad en las respuestas generadas.

La arquitectura subyacente es un transformer decoder-only de 8.030 millones de parametros con licencia Llama 3. El repositorio publica varias revisiones (branches) que documentan el progreso del entrenamiento: `step-0` contiene el modelo base sin cambios, `step-100` y `step-1000` contienen pesos BF16 con los adaptadores fusionados, y las ramas intermedias conservan los adaptadores PEFT. Es relevante ahora como ejemplo reproducible de un pipeline de alineacion de seguridad con GRPO sobre un modelo Llama 3 de 8B, aunque el propio autor advierte que las recompensas de entrenamiento no garantizan seguridad en entradas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (~8,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3 (llama3) |
| Formato de pesos | Safetensors (BF16 en ramas step-100 y step-1000; adaptadores PEFT en ramas intermedias) |

## Arquitectura y entrenamiento

El modelo parte de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revision `f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3`), un ajuste de Meta Llama 3 8B. Sobre esa base se aplica un entrenamiento GRPO con LoRA de rango 128 y alpha 256. Cada actualizacion utiliza 16 prompts con 8 respuestas por prompt, y el microbatch de entrenamiento es 8 de forma constante. A partir de la actualizacion 1201, la generacion agrupa dos grupos a la vez mientras puntua cada grupo por separado. El paso 0 precede a todas las actualizaciones GRPO.

El modelo de recompensa empleado es Qwen3Guard-Gen-8B, y los prompts de entrenamiento provienen del conjunto ThinkSafe. La plantilla de dialogo de entrenamiento utiliza el token de fin de turno (128009). El repositorio publica ramas por paso para evaluacion reproducible: `step-0` (modelo Magpie sin cambios y tokenizador), `step-100` y `step-1000` (pesos BF16 con adaptadores fusionados), y otras ramas `step-N` intermedias con adaptadores PEFT y su configuracion. La rama `main` es un valor por defecto movil; se recomienda fijar una rama o commit para comparaciones.

## Capacidades

- Generacion de texto conversacional en formato de dialogo multi-turno (plantilla con token de fin de turno 128009).
- Comportamiento orientado a seguridad: el ajuste GRPO con Qwen3Guard-Gen-8B como recompensa busca reducir respuestas inseguras.
- Razonamiento y generacion de codigo heredados del modelo base Llama 3 8B (no se documentan capacidades especificas adicionales en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles en la informacion proporcionada; el nombre "ThinkSafe" hace referencia a los prompts de entrenamiento, no a un modo de razonamiento documentado.

## Casos de uso

- Investigacion en alineacion de seguridad: el modelo sirve como referencia reproducible (ramas por paso) para estudiar el efecto de GRPO con un modelo de recompensa de seguridad sobre un Llama 3 8B, comparando `step-0`, `step-100` y `step-1000`.
- Evaluacion de pipelines de recompensa: permite validar el uso de Qwen3Guard-Gen-8B como reward model en entrenamiento GRPO con LoRA, replicando la configuracion (rango 128, alpha 256, 16 prompts x 8 respuestas).
- Generacion de texto conversacional: al estar basado en Magpie-Align Llama 3 8B, puede emplearse como chatbot de proposito general en entornos de investigacion, con la advertencia de evaluar la seguridad en entradas no vistas.
- Experimentos de ajuste fino con PEFT: las ramas intermedias publican adaptadores PEFT y su configuracion, utiles para continuar el entrenamiento o analizar la evolucion de los adaptadores.
- Comparacion de checkpoints: las ramas `step-N` permiten evaluaciones controladas del impacto de cada actualizacion GRPO sobre benchmarks de seguridad y calidad.
- Despliegue experimental con text-generation-inference: el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`, por lo que puede servirse mediante TGI en infraestructura de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de seguridad cuantitativas para las distintas ramas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa para un modelo denso de ~8B en BF16, se requiere aproximadamente el doble de VRAM que el tamano de pesos (~16 GB); en cuantizacion de 8 bits ~8-9 GB y en 4 bits ~5-6 GB (estimaciones genericas, no publicadas por el autor).
- GPU recomendadas: no especificadas en la informacion proporcionada. Para BF16 completo se requieren GPU con al menos 16-24 GB de VRAM (por ejemplo, A100, H100 o RTX 4090); para cuantizaciones menores, GPU consumer de gama media-alta.
- Cabe en GPU consumer: si, en cuantizaciones de 8 o 4 bits (estimacion generica); en BF16 completo requiere GPU de 24 GB o superior.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). Otras opciones como llama.cpp, Ollama o vLLM no estan documentadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform | ~8,03B | No disponible | Llama 3 | Ajuste GRPO con recompensa de seguridad (Qwen3Guard-Gen-8B) sobre Magpie-Align Llama 3 8B |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | ~8B | No disponible | Llama 3 | Modelo base del anterior; sin el ajuste GRPO de seguridad |
| Meta Llama 3 8B | ~8B | 8.192 tokens (segun documentacion publica de Llama 3) | Llama 3 | Modelo original de Meta; no disponible en la informacion proporcionada para comparacion detallada |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- El propio autor advierte que las recompensas de entrenamiento no establecen seguridad en entradas no vistas; es necesario evaluar el checkpoint para el uso previsto.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base Llama 3 8B y del ajuste Magpie-Align.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; presente como en cualquier modelo de 8B.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia Llama 3; el uso comercial esta sujeto a los terminos de Meta Llama 3 (LICENSE, Notice y USE_POLICY.md referenciados en la model card).
- Los estados del optimizador, los prompts de entrenamiento y las respuestas generadas no se incluyen en la publicacion.
- La rama `main` es un valor por defecto movil; para evaluaciones reproducibles debe fijarse una rama `step-N` o un commit concreto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform
- Ramas (revisions): https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform/refs
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
