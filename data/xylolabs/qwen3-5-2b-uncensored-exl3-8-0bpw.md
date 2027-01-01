# Xylolabs/Qwen3.5-2B-Uncensored-EXL3-8.0bpw

## Resumen
Xylolabs/Qwen3.5-2B-Uncensored-EXL3-8.0bpw es una versión cuantizada a 8,0 bits por peso (EXL3) del modelo base Qwen/Qwen3.5-2B, publicada por el usuario Xylolabs. Se distribuye en formato safetensors y está pensada para ser cargada con la librería exllamav3, orientada a inferencia de alto rendimiento en GPUs NVIDIA. El pipeline declarado es text-generation con uso conversacional.

El modelo conserva la arquitectura y el entrenamiento del Qwen3.5-2B original, pero aplica una cuantización de 8,0 bpw con el formato EXL3 de ExLlamaV3, lo que reduce el espacio en disco y la VRAM necesaria frente a los pesos en precisión completa (fp16/bf16) manteniendo, en teoría, una degradación de calidad baja. El repositorio ocupa 3,4 GB y los metadatos del Hub indican 1.669.796.672 parámetros en los pesos. La licencia declarada es Apache 2.0.

Su relevancia práctica es limitada pero concreta: permite ejecutar un modelo de aproximadamente 2B parámetros con cuantización de 8 bits en GPUs de consumo, y el sufijo "Uncensored" indica que se ha aplicado algún tipo de ajuste para reducir los rechazos del modelo base, aunque no se documenta el método en la información disponible. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles no disponibles |
| Parametros totales | 1.669.796.672 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 8,0 bits por peso (8-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento
El modelo es una cuantización del Qwen/Qwen3.5-2B, por lo que su arquitectura subyacente es la del modelo base de la familia Qwen3.5 con aproximadamente 2B parámetros. La información proporcionada no detalla el número de capas, dimensión de atención, tipo de atención, ni si emplea técnicas como RoPE, GQA o atención lineal. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La única modificación documentada respecto al base es la cuantización EXL3 a 8,0 bpw mediante exllamav3, un formato de cuantización de grupo diseñado para ExLlamaV3 que combina cuantización por bloques con kernels optimizados para inferencia en GPU. El sufijo "Uncensored" sugiere un ajuste adicional para reducir negativas o filtros de seguridad, pero no se especifica el método (fine-tuning, abliteration, DPO con datos sin censura, etc.).

## Capacidades
- Generación de texto y conversación multi-turno (pipeline declarado: text-generation, conversacional).
- Razonamiento y código: capacidades heredadas del modelo base Qwen3.5-2B, aunque no se documentan explícitamente en la ficha del repositorio.
- Multi-idioma: no disponible; los metadatos del Hub no listan idiomas.
- Modo "uncensored": orientado a reducir rechazos en consultas sensibles, según el nombre del modelo; sin documentación del alcance.
- Tool calling / function calling: no disponible (no se indica en la información).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso
- Prototipado local de asistentes conversacionales: el modelo puede cargarse con exllamav3 en una GPU de consumo y usarse para iterar rápidamente sobre prompts y flujos conversacionales sin depender de APIs externas.
- Evaluación de cuantización EXL3 frente a fp16/bf16: útil como caso de estudio para medir la pérdida de calidad de un esquema de 8,0 bpw en un modelo de 2B parámetros.
- Generación de texto en aplicaciones de baja latencia en una sola GPU: al ocupar ~3,4 GB en disco y menos en VRAM, permite despliegues en GPUs de 8-12 GB con margen para el contexto.
- Investigación sobre modelos sin filtros de seguridad: el sufijo "Uncensored" lo hace candidato para estudios sobre comportamiento de modelos ajustados frente a modelos alineados, siempre respetando la licencia Apache 2.0 y las políticas de uso.
- Fine-tuning y adaptación posteriores: los pesos safetensors pueden servir como punto de partida para LoRA o adaptadores, aunque el formato EXL3 puede complicar la conversión a otros formatos.
- Benchmarking de frameworks de inferencia: comparar throughput y latencia de exllamav3 frente a vLLM o llama.cpp usando este modelo como carga de trabajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB para los pesos a 8,0 bpw, más overhead de contexto y caché KV; el repositorio ocupa 3,4 GB en disco.
- GPU recomendadas: GPUs NVIDIA con soporte de exllamav3; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060/4060 Ti 8 GB, RTX 4070, RTX 4090), aunque no hay datos oficiales.
- Opciones de despliegue: exllamav3 (librería declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este formato EXL3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-EXL3-8.0bpw | 1.669.796.672 | No disponible | EXL3 (safetensors) | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B (según nombre) | No disponible | No disponible | No disponible en esta ficha | No disponible |
| Otras cuantizaciones de Qwen3.5-2B (p. ej., GGUF, AWQ) | ~2B | No disponible | GGUF / AWQ | No disponible | No verificadas |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias
- Es una cuantización: la precisión de 8,0 bpw implica una pérdida potencial de calidad frente a fp16/bf16, no medida en la información disponible.
- El sufijo "Uncensored" indica una reducción de filtros de seguridad; puede generar contenido inapropiado y no se documenta el método ni sus efectos colaterales.
- Riesgo de alucinación propio de un modelo de ~2B parámetros; sin benchmarks publicados no se puede cuantificar.
- Longitud de contexto e idiomas soportados no disponibles; no se recomienda su uso en producción sin verificar estos extremos.
- Acceso gated: es necesario aceptar condiciones en Hugging Face, lo que puede limitar la automatización de despliegues.
- Compatibilidad restringida: el formato EXL3 está atado a exllamav3; no hay evidencia de soporte en vLLM, llama.cpp o Ollama.
- Licencia Apache 2.0: uso comercial permitido, pero el modelo base Qwen3.5-2B debe verificarse por si impone condiciones adicionales.
- Sin descargas ni likes en el momento de la ficha; reputación y mantenimiento del repositorio no verificados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Librería exllamav3: no disponible en la información proporcionada
