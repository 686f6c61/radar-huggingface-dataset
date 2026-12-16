# ovi-distill/granite-3.3-2b-distillation-pilot

## Resumen

`granite-3.3-2b-distillation-pilot` es un artefacto de investigación publicado por el proyecto ovi-distill que recoge los resultados de dos ejecuciones de destilación on-policy sobre el modelo base IBM Granite 3.3 2B Instruct. El repositorio no contiene un modelo único, sino dos carpetas de entrenamiento (`F2pilot__granite2b_t8b_gkd_fkl_top128_lr1e-4__s0` y `F2pilot__granite2b_t8b_ovi_dense_eta1_lr3e-5__s0`) que comparan dos métodos de destilación: GKD (Generalized Knowledge Distillation) con divergencia forward-KL y top-128, y una variante densa de OVI (on-policy distillation) con eta=1.

El estudiante en ambos casos es una copia local de `granite-3.3-2b-instruct-fixdate` y el profesor es una copia local de `granite-3.3-8b-instruct-fixdate`. El objetivo del proyecto es evaluar empíricamente distintas formulaciones de destilación on-policy frente a baselines conocidos, no producir un modelo listo para producción. El autor indica explícitamente que los artefactos no están ajustados para ningún uso.

El interés de esta ficha es, por tanto, documental y metodológico: permite reproducir y reevaluar los experimentos, no desplegar un asistente. El tamaño del repositorio (10,1 GB) refleja que se almacenan pesos completos (LoRA fusionada cuando procede), metadatos de entrenamiento FSDP y, en algunas ejecuciones, el crítico de valor aprendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Granite 3.3 2B Instruct); detalles exactos no disponibles en la model card |
| Parametros totales | 2B (según el nombre del modelo y el estudiante declarado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el repo solo publica pesos en formato Hugging Face |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face Transformers, con LoRA fusionada cuando existe `lora_merged.json`) |

## Arquitectura y entrenamiento

El estudiante es una copia local de Granite 3.3 2B Instruct (arquitectura transformer densa de IBM) y el profesor es una copia local de Granite 3.3 8B Instruct. La model card no detalla la arquitectura interna del estudiante ni el dataset de entrenamiento; solo describe el procedimiento de destilación.

Se publican dos ejecuciones con semilla 0:

- `F2pilot__granite2b_t8b_gkd_fkl_top128_lr1e-4__s0`: destilación GKD con divergencia forward-KL y restricción top-128, learning rate 1e-4.
- `F2pilot__granite2b_t8b_ovi_dense_eta1_lr3e-5__s0`: variante densa de OVI (on-policy distillation) con eta=1 y learning rate 3e-5.

Cada carpeta contiene `global_step_<N>/actor/huggingface/` con el estudiante en su paso final en formato Hugging Face (LoRA fusionada si hay `lora_merged.json`), `fsdp_config.json` y `lora_train_meta.json` como metadatos de entrenamiento, y `value_critic.pt` cuando la ejecución incluye crítico de valor aprendido. Las copias locales (`granite-3.3-2b-instruct-fixdate`, `granite-3.3-8b-instruct-fixdate`) son versiones del proyecto (posiblemente copias solo texto de checkpoints multimodales o SFT propias) cuya procedencia se documenta en el `DECISIONS.md` del proyecto, no en este repositorio.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

Las capacidades heredadas corresponden al estudiante Granite 3.3 2B Instruct, pero la model card no las detalla y advierte que el artefacto no está ajustado para uso:

- Generación de texto y razonamiento conversacional (heredado de Granite 3.3 2B Instruct).
- Soporte de tool calling y function calling (heredado del modelo base; no verificado en el artefacto destilado).
- Capacidades multilingües (heredadas del modelo base; no verificadas).
- Modo de razonamiento con etiquetas think (según el modelo base de Granite 3.3; no verificado en el artefacto).
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas para este artefacto.

## Casos de uso

- Reevaluación de experimentos de destilación: cargar cada carpeta `global_step_<N>/actor/huggingface/` con Transformers y reproducir las métricas del proyecto ovi-distill para comparar GKD frente a OVI denso.
- Investigación en destilación on-policy: usar los checkpoints como punto de partida para estudiar el efecto de eta, learning rate y top-k en la divergencia KL entre estudiante y profesor.
- Análisis de críticos de valor: en las ejecuciones que incluyen `value_critic.pt`, inspeccionar la función de valor aprendida para estudiar el comportamiento de la recompensa en destilación on-policy.
- Reproducción de pipelines FSDP: reutilizar `fsdp_config.json` y `lora_train_meta.json` para replicar la configuración de entrenamiento distribuido en nuevos experimentos.
- Estudio de fusión de LoRA: comparar el estudiante con LoRA fusionada frente al checkpoint sin fusionar para medir el impacto en perplejidad y en las métricas de destilación.
- Docencia y formación: usar el par estudiante-profesor (2B frente a 8B) como ejemplo didáctico de destilación de conocimiento con un modelo pequeño como alumno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4-5 GB para un modelo de 2B parámetros (2 GB de pesos más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 4 bits: aproximadamente 1,5-2 GB, aunque el repositorio no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4); A100/H100 solo necesarias para entrenamiento o para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: Transformers (formato nativo del repo), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF; no se proporcionan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-3.3-2b-distillation-pilot (este) | 2B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (artefacto de investigación) |
| Granite 3.3 2B Instruct (IBM) | 2B | No disponible en esta ficha | Benchmarks publicados por IBM (no incluidos aquí) | Apache 2.0 | Hugging Face, IBM watsonx |
| Granite 3.3 8B Instruct (IBM) | 8B | No disponible en esta ficha | Benchmarks publicados por IBM (no incluidos aquí) | Apache 2.0 | Hugging Face, IBM watsonx |
| Qwen2.5 1.5B / 3B Instruct | 1,5B / 3B | 32K (según model card pública de Qwen) | Benchmarks públicos de Qwen | Apache 2.0 (variantes base) | Hugging Face |

La comparación relevante es con Granite 3.3 2B Instruct, del que este artefacto es un derivado destilado: mismo tamaño y licencia, pero sin benchmarks ni garantías de calidad. Frente a Granite 3.3 8B Instruct (el profesor), el estudiante ofrece un cuarto de los parámetros a cambio de una posible pérdida de calidad que el proyecto pretende medir.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que no está ajustado para ningún uso; no debe desplegarse en producción.
- Sin benchmarks publicados: no hay evidencia en la información disponible de que el estudiante iguale o supere al modelo base Granite 3.3 2B Instruct.
- Sesgos: heredados del modelo base y del profesor; no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo destilado sin ajuste posterior, el riesgo es al menos el del modelo base.
- Idiomas y contexto: no documentados en la model card; deben consultarse en la ficha de Granite 3.3 2B Instruct.
- Licencia: Apache 2.0 permite uso comercial, pero la falta de evaluación desaconseja cualquier uso productivo.
- Repositorio de gran tamaño (10,1 GB) por almacenar pesos completos, metadatos FSDP y críticos de valor; no es un paquete ligero de inferencia.
- Las copias locales `granite-3.3-2b-instruct-fixdate` y `granite-3.3-8b-instruct-fixdate` tienen procedencia documentada fuera de este repositorio (en el `DECISIONS.md` del proyecto), lo que dificulta la reproducción completa sin acceder a dicho proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/granite-3.3-2b-distillation-pilot
- Granite 3.3 2B Instruct (modelo base del estudiante): https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- Granite 3.3 8B Instruct (profesor): https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos del proyecto ovi-distill.
