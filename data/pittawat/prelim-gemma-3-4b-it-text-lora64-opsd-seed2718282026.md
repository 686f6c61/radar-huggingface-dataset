# pittawat/prelim-gemma-3-4b-it-text-lora64-opsd-seed2718282026

## Resumen

El modelo `pittawat/prelim-gemma-3-4b-it-text-lora64-opsd-seed2718282026` es un checkpoint fusionado (merged) derivado de `pittawat/gemma-3-4b-it-text`, que a su vez es una variante de texto del Gemma 3 de 4B de Google. El autor, pittawat, ha aplicado un ajuste fino con LoRA de rango 64 y la técnica OPSD (on-policy self-distillation) sobre la revisión `85a6a49c3d4921b2a88ea38cae41f501c760d55b` del modelo base, y ha publicado el resultado como un checkpoint ya fusionado listo para inferencia.

Se trata de un experimento preliminar de ajuste fino, no de un modelo de producción: el repositorio no incluye model card detallada, no declara idiomas soportados ni pipeline, y no registra descargas ni interacciones en el momento de la consulta. Su interés es principalmente para quienes investigan técnicas de destilación on-policy aplicadas a modelos pequeños de la familia Gemma 3, o para reproducir el pipeline de entrenamiento documentado en `training_provenance.json`.

El checkpoint conserva la arquitectura y el tamaño del Gemma 3 4B de texto (3.880.263.168 parámetros según los pesos en safetensors) y hereda la licencia Gemma del modelo base. Al ser un fine-tune fusionado, no requiere cargar adaptadores LoRA por separado, pero tampoco ofrece garantías de calidad superiores al base sin una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, heredada del modelo base) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Tecnica de ajuste | LoRA rango 64 + OPSD (on-policy self-distillation), fusionado |
| Modelo base | pittawat/gemma-3-4b-it-text (revision 85a6a49c3d4921b2a88ea38cae41f501c760d55b) |
| Tamano del repo | 7,8 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `pittawat/gemma-3-4b-it-text`, una variante de texto del Gemma 3 4B instruct de Google: un transformer decoder-only con los componentes propios de la familia Gemma 3. No se dispone en la información proporcionada de detalles adicionales sobre capas, dimensiones ocultas, cabezas de atención ni ventana de contexto efectiva.

El entrenamiento consistió en un ajuste fino con LoRA de rango 64 sobre la revisión indicada del modelo base, seguido de una fusión de los adaptadores en el checkpoint final. La técnica OPSD (on-policy self-distillation) se aplica durante el ajuste, aunque la model card no detalla la composición del dataset, el número de tokens, la función de pérdida ni si hubo etapas de RLHF o DPO. El autor remite a `training_provenance.json` para el registro de entrenamiento, que no se ha podido consultar en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Gemma 3 4B instruct.
- Capacidad de seguir instrucciones en formato chat, al derivar de una variante `-it`.
- Soporte multilingüe: no confirmado en la información disponible; depende de lo que declare el modelo base.
- Tool calling y function calling: no confirmado en la información disponible.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades de visión o audio: no disponibles (la variante es solo texto).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en destilación on-policy: el checkpoint sirve como referencia para estudiar el efecto de OPSD con LoRA rango 64 sobre un modelo de 4B, comparando su comportamiento con el base en tareas controladas.
- Reproducción de experimentos: útil para validar el pipeline descrito en `training_provenance.json` y comprobar la fusión de adaptadores en un entorno de evaluación propio.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 4B, puede desplegarse en una GPU de gama media para pruebas de diálogo multi-turno, siempre que se valide su calidad frente al base.
- Generación de texto en entornos con recursos limitados: el tamaño del checkpoint (7,8 GB en safetensors) permite cargarlo en GPUs de 16-24 GB con cuantización, aunque las cuantizaciones no estén publicadas.
- Base para nuevos fine-tunes: al ser un merged checkpoint, puede servir como punto de partida para ajustes posteriores con LoRA en dominios específicos.
- Evaluación comparativa de técnicas de ajuste: útil en estudios que comparen LoRA, OPSD y otras variantes sobre la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contexto moderado.
- VRAM estimada con cuantización de 8 bits: en torno a 4-5 GB para pesos, aunque no se publican cuantizaciones oficiales.
- VRAM estimada con cuantización de 4 bits: en torno a 2,5-3 GB para pesos, viable en GPUs consumer de 8 GB si se generan los pesos cuantizados.
- GPUs recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU consumer: sí, en RTX 4090/3090 sin cuantizar con contexto limitado, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos a los formatos soportados (no se publican GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pittawat/prelim-gemma-3-4b-it-text-lora64-opsd-seed2718282026 | 3,88B | No disponible | Gemma | Hugging Face, sin descargas registradas |
| google/gemma-3-4b-it | 4B (aprox.) | No disponible en esta ficha | Gemma | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según documentación pública del modelo) | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens (según documentación pública del modelo) | Llama 3.2 Community License | Hugging Face |

La comparación con los modelos alternativos se basa en datos públicos de sus respectivas model cards; para el modelo objeto de esta ficha no se dispone de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo experimental y preliminar: el propio nombre del checkpoint indica que es un trabajo en curso, sin evaluación publicada.
- Sin datos de benchmarks: no hay evidencia de que el ajuste LoRA + OPSD mejore al modelo base; podría degradarlo en algunas tareas.
- Sesgos: hereda los sesgos del modelo base Gemma 3, no evaluados en esta variante.
- Riesgo de alucinación: presente como en cualquier modelo generativo; sin evaluación específica en este checkpoint.
- Idiomas: no se declaran idiomas soportados; la cobertura multilingüe depende del base y no está verificada.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen restricciones de uso y obligaciones de atribución; es necesario revisar `LICENSE.md` en el repositorio.
- Sin cuantizaciones oficiales: habrá que generarlas para despliegue en hardware limitado.
- Repositorio sin mantenimiento aparente: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pittawat/prelim-gemma-3-4b-it-text-lora64-opsd-seed2718282026
- Modelo base: https://huggingface.co/pittawat/gemma-3-4b-it-text
- Revisión del modelo base usada en el entrenamiento: https://huggingface.co/pittawat/gemma-3-4b-it-text/tree/85a6a49c3d4921b2a88ea38cae41f501c760d55b
- Licencia Gemma: no disponible como enlace directo en la información proporcionada (referenciada como `LICENSE.md` en el repositorio)
