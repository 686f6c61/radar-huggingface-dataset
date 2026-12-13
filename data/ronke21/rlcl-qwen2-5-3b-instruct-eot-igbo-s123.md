# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s123

## Resumen

Este modelo es un fine-tune de Qwen/Qwen2.5-3B-Instruct publicado por el usuario ronke21 bajo el identificador `rlcl-Qwen2.5-3B-Instruct-eot-igbo-s123`. El nombre sugiere un experimento de aprendizaje continuo (RLCL, probablemente "Reinforcement Learning with Continual Learning" o alguna variante de regularizacion anti-olvido) centrado en el idioma igbo, con fusion de adaptadores LoRA en los pesos base. La etiqueta "eot" apunta a un entrenamiento orientado a tokens de fin de turno o de fin de texto en dicho idioma.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5 con 3.085.938.688 parametros totales, heredando la ventana de contexto nativa de la familia Qwen2.5-3B (32.768 tokens). Su interes practico es acotado: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, acceso restringido y sin model card sustantiva, por lo que su utilidad en produccion es dudosa frente al modelo base original.

Es relevante unicamente como referencia para quienes investigan olvido catastrofico y adaptacion a idiomas de bajos recursos (igbo, Nigeria), o para reproducir experimentos de fusion LoRA. No debe considerarse un modelo listo para despliegue sin una evaluacion previa exhaustiva, dado que no se publican benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (por el nombre, orientado a igbo; sin confirmacion oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion causal, RoPE, normalizacion RMSNorm, activacion SwiGLU y sesgo de atencion QKV (QKV bias), tal como define la familia Qwen2.5. El modelo base fue entrenado por Alibaba con un corpus multilingue de aproximadamente 18 billones de tokens y posteriormente alineado mediante SFT y DPO. Sobre esa base, ronke21 aplica un proceso de ajuste fino con LoRA que posteriormente fusiona en los pesos, segun la etiqueta `lora-merged`.

El sufijo `rlcl` sugiere un regimen de aprendizaje continuo con regularizacion (posiblemente una variante de continual learning con penalizacion sobre pesos o destilacion desde el modelo base) para mitigar el olvido catastrofico al adaptar el modelo al igbo. El sufijo `eot-igbo-s123` indica que el objetivo de entrenamiento se centra en tokens de fin de turno en igbo, con una semilla o configuracion `s123`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO adicional ni hiperparametros del LoRA. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en el estilo de Qwen2.5-3B-Instruct (formato chat con roles system/user/assistant).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base.
- Generacion de codigo y matematicas a nivel de un modelo de 3B, sin mejoras especificas documentadas.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado tras el fine-tune).
- Capacidad de agentes multi-paso limitada por el tamano del modelo (3B) y por la ausencia de evaluacion.
- Capacidades multilingues: presumiblemente reforzadas en igbo por el fine-tune, sin datos cuantitativos.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion para medir cuanto retiene del base tras el ajuste en igbo, evaluando MMLU y tareas en ingles antes y despues.
- Adaptacion a idiomas de bajos recursos: util como referencia para experimentos de fine-tune LoRA en igbo, con tecnicas de regularizacion que preserven el rendimiento original.
- Reproduccion de experimentos RLCL: permite replicar la receta (semilla s123, objetivo eot) y contrastar resultados con otras semillas o configuraciones.
- Generacion de texto en igbo para prototipos: si el fine-tune funciona, puede emplearse en tareas de continuacion o respuesta conversacional en igbo, siempre con revision humana.
- Estudio de fusion de adaptadores: el checkpoint `lora-merged` es util para analizar el impacto de fusionar LoRA en los pesos frente a mantenerlos separados.
- Docencia y divulgacion: ejemplo didactico de pipeline completo (base Qwen + LoRA + fusion + publicacion gated) para cursos de ajuste fino.
- No recomendado para atencion al cliente en produccion ni para generacion de codigo critico sin evaluacion previa, dado que no hay benchmarks ni model card sustantiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica 8-10 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits (si se generan pesos GGUF propios): en torno a 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio concurrente; RTX 4090, RTX 3090, RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se cuantice o se use contexto moderado.
- Opciones de despliegue: transformers + TGI (etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados), y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s123 | 3,09 B | 32.768 (heredado) | no disponible | gated | Fine-tune en igbo, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache 2.0 (Qwen) | publica | Base original, con benchmarks oficiales |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Llama 3.2 Community | gated | Alternativa densa de tamano similar |
| google/gemma-2-2b-it | 2,61 B | 8.192 | Gemma Terms | publica | Alternativa mas pequena, contexto menor |

La comparativa se limita a specs; no hay datos de rendimiento del modelo ronke21 para contrastar.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan datos de entrenamiento, hiperparametros, evaluacion ni limitaciones.
- Sin benchmarks publicados: imposible estimar la degradacion o mejora respecto al modelo base.
- Riesgo alto de olvido catastrofico: el fine-tune en igbo puede haber deteriorado capacidades en ingles, codigo o matematicas del base.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del base Qwen2.5 (Apache 2.0) no exime de verificar la del derivado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Idiomas soportados no confirmados: el nombre sugiere igbo, pero no hay lista oficial; el multilingue heredado puede estar comprometido.
- Riesgo de alucinacion propio de un modelo de 3B, agravado por la falta de evaluacion tras el fine-tune.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.
- Fecha de creacion futura (2026-12-13) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de TGI: https://huggingface.co/docs/text-generation-inference
