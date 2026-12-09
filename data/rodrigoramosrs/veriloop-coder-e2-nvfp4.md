# rodrigoramosrs/veriloop-coder-e2-nvfp4

## Resumen

VeriLoop Coder E2 NVFP4 es una cuantización en formato NVFP4 del modelo VeriLoop-E2, un modelo de 27B parámetros desarrollado por Tsinghua SIGS Robot Lab y construido sobre Qwen3.8-27B, orientado a código, matemáticas y física. Este checkpoint concreto lo publica Rodrigo Ramos y aplica cuantización de pesos y activaciones a 4 bits (W4A4) sobre los bloques MLP, manteniendo atención, embeddings y cabeza de salida en BF16. El resultado es un checkpoint de aproximadamente 29,2 GB en pesos, frente a los ~55 GB del modelo BF16 original, lo que reduce a la mitad el espacio necesario para su despliegue.

La característica técnica distintiva del modelo base es la "recurrencia gobernada por VeriLoop" (VGR): el modelo propone estados candidatos de forma recursiva, los somete a comprobación externa y solo los retiene cuando el estado de evidencia protegido mejora sin regresión. Esto se traduce en un modelo especializado en tareas de ingeniería de software y razonamiento matemático con verificación, no en un modelo generalista.

El checkpoint está pensado exclusivamente para runtimes con soporte NVFP4 sobre GPUs Blackwell, y no puede cargarse con `transformers` estándar. Su relevancia actual radica en que permite desplegar un modelo de 27B con capacidades de agente de código en una sola GPU Blackwell, con licencia Apache-2.0 y pesos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (atención completa + bloques Gated Delta Net en `linear_attn`), con cuantización NVFP4 en MLP |
| Parámetros totales | 18.339.618.304 (~18,3B según safetensors; el modelo base se describe como 27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantización | NVFP4 W4A4 (pesos 4 bits estáticos por bloque, grupo 16; activaciones 4 bits dinámicas; escalas FP8); atención, GDN, embeddings y `lm_head` en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards, ~29,2 GB), configuración `hf_quant_config.json` con `quant_algo: NVFP4` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, que combina capas de atención completa con bloques de atención lineal basados en Gated Delta Net (`linear_attn`). La cuantización se realizó con NVIDIA Model Optimizer aplicando la receta `NVFP4_W4A4_WEIGHT_LOCAL_HESSIAN_CFG`: pesos de 4 bits estáticos por bloque con grupo de tamaño 16, activaciones de 4 bits dinámicas, atención en FP8 y calibración con hessiano local, barrido de escalas FP8 y criterio MSE. Solo los bloques MLP (gate/up/down) se cuantizan a NVFP4; los bloques `linear_attn`, las proyecciones de self-attention, `in_proj_a/b`, `conv1d`, los embeddings y `lm_head` se mantienen en BF16 de forma intencionada, siguiendo el patrón de las releases oficiales NVFP4 para esta familia de arquitecturas.

La calibración se ejecutó sobre 512 muestras de 512 tokens (262.144 tokens en total) de código de programación competitiva procedente de `nvidia/Nemotron-Competitive-Programming-v1`, lo que sesga la fidelidad de la cuantización hacia distribuciones de código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron etapas de RLHF o DPO; la model card del checkpoint cuantizado no los detalla. La innovación técnica del modelo base es el mecanismo VGR de recurrencia con verificación externa y rollback, junto con componentes de calibración de incertidumbre y "evidence binding" que el autor etiqueta en el repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y edición de código orientada a ingeniería de software: el checkpoint se calibra sobre código de programación competitiva.
- Razonamiento matemático y físico, según la descripción del modelo base.
- Razonamiento recursivo con verificación: el esquema VGR propone candidatos, los comprueba externamente y revierte los que no mejoran la evidencia.
- Calibración de incertidumbre y "evidence binding" (según las etiquetas del repositorio).
- Soporte de contexto largo: hasta 131.072 tokens en el ejemplo de despliegue con vLLM.
- Capacidades de agente de código y "self-harness" (etiquetas del repositorio; sin detalle técnico en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Sin soporte declarado de visión ni audio.

## Casos de uso

- Agente de código en producción: el modelo puede integrarse en pipelines de revisión y generación de parches, aprovechando su especialización en ingeniería de software y su ventana de 131.072 tokens para procesar repositorios o diffs extensos en una sola pasada.
- Asistente de programación competitiva: la calibración NVFP4 se realizó sobre código de programación competitiva, por lo que el checkpoint conserva fidelidad en ese dominio y sirve para generar soluciones y explicaciones algorítmicas.
- Razonamiento matemático verificado: el esquema VGR permite proponer una solución, comprobarla con una herramienta externa y descartar candidatos defectuosos, adecuado para entornos donde la exactitud es crítica.
- Despliegue en una sola GPU Blackwell: con ~29,2 GB de pesos, cabe en una GPU de 80 GB o en configuraciones de menor memoria con KV cache en FP8, lo que permite servir el modelo sin clúster multi-GPU.
- Automatización de refactorizaciones: con contexto largo puede recibir varios ficheros y generar cambios coherentes entre ellos, útil en tareas de migración de código.
- Servicio de inferencia de baja latencia: mediante TensorRT-LLM con NVFP4 y KV cache FP8 se puede construir un motor optimizado para Blackwell y servir con `trtllm-serve` para cargas interactivas.
- Evaluación de agentes con rollback: el mecanismo de reversión del modelo base permite construir bucles de agente que descartan pasos fallidos, útil en investigación sobre agentes autónomos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~29,2 GB solo de pesos; con KV cache FP8 y contexto largo se recomienda una GPU de 80 GB (H100, B200, GB200) o al menos 48 GB para contextos moderados.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) por el soporte nativo de NVFP4. El autor verifica funcionamiento en FreeToken (NVFP4 sobre Blackwell) y SGLang ≥ 0.5.20 con parche de loader.
- GPU consumer: no se confirma compatibilidad con GPUs Ampere o Ada; el checkpoint requiere runtimes NVFP4, por lo que no es apto para RTX 3090 o RTX 4090 sin soporte de esa precisión.
- Opciones de despliegue: vLLM ≥ 0.17.0, SGLang (con parche de loader para versiones ≤ 0.5.20), TensorRT-LLM (`trtllm-build` + `trtllm-serve`) y FreeToken. `transformers` estándar no puede cargar el checkpoint.
- Latencia y throughput: no disponible.
- Nota de despliegue: los loaders deben respetar la lista `exclude_modules` de `hf_quant_config.json`; si no lo hacen, fallan con error de tipo BF16 frente a NVFP4 declarado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriLoop Coder E2 NVFP4 | ~18,3B (safetensors; base descrito como 27B) | 131.072 | NVFP4 W4A4 (MLP) + BF16 resto | Apache-2.0 | Hugging Face, requiere runtime NVFP4 |
| VeriLoop-E2 (base BF16) | 27B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (modelo de partida) | 27B | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo funciona en runtimes con soporte NVFP4 (Blackwell); `transformers` estándar no lo carga.
- SGLang ≤ 0.5.20 en versión stock produce salida degenerada por un fallo del loader de `Qwen3_5ForCausalLM.load_weights`; requiere el parche incluido en el repositorio.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- La calibración se realizó únicamente sobre código de programación competitiva, lo que puede reducir la fidelidad de la cuantización en otros dominios (texto general, matemáticas formales, física).
- Riesgo de alucinación inherente a los modelos generativos; el mecanismo VGR mitiga pero no elimina los errores en razonamiento.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- No se han publicado benchmarks que permitan verificar la pérdida de calidad respecto al modelo BF16.
- El tamaño en safetensors (~18,3B parámetros) no coincide con la descripción de 27B del modelo base; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la lista de módulos excluidos de cuantización al desplegar.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/rodrigoramosrs/veriloop-coder-e2-nvfp4
- Modelo base VeriLoop-E2: https://huggingface.co/tsinghua-sigs-robot-lab/VeriLoop-E2
- GitHub del autor: https://github.com/rodrigoramosrs
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
