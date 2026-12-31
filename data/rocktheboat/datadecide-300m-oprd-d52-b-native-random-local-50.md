# RockTheBoat/DataDecide-300M-OPRD-D52-B-native-random-local-50

## Resumen
DataDecide-300M-OPRD-D52-B-native-random-local-50 es un modelo de lenguaje experimental de aproximadamente 371 millones de parámetros, desarrollado por el usuario RockTheBoat sobre el modelo base allenai/DataDecide-dolma1_7-300M. Se trata de un experimento de destilación de conocimiento (knowledge distillation) dentro de la familia OPRD (On-Policy Representation Distillation), enmarcado en una ablación denominada d52_ablation_native-random-local. El modelo parte de un checkpoint intermedio (step42500-seed-default) y se entrena durante 50 pasos adicionales con un profesor (teacher) correspondiente al step45787-seed-default.

El entrenamiento utiliza un batch de 64 y un learning rate máximo de 2e-05, y los pesos se han convertido a la arquitectura Llama para su publicación en formato safetensors. La mejora reportada es marginal: la NLL final en el conjunto de validación Dolma es de 2,3601965 frente a 2,3606719 del modelo de partida. Es, por tanto, un artefacto de investigación cuyo interés reside en documentar el efecto de una receta concreta de destilación sobre un modelo pequeño, no en su rendimiento como asistente de propósito general.

Su relevancia actual es limitada fuera del ámbito experimental: no es un modelo instructivo, no tiene licencia declarada y no ofrece garantías de calidad para aplicaciones en producción. Resulta útil para investigadores que estudien métodos de destilación on-policy o que necesiten reproducir ablaciones sobre la familia DataDecide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer densa de tipo Llama, heredada del modelo base allenai/DataDecide-dolma1_7-300M, con 371.491.840 parámetros en los pesos completos. El checkpoint publicado corresponde a una ablación de destilación de conocimiento etiquetada como d52_ablation_native-random-local, ejecutada desde el checkpoint step42500-seed-default y utilizando como profesor el step45787-seed-default. Los pesos resultantes se convirtieron a la arquitectura Llama para su distribución.

El proceso de entrenamiento se realizó con un tamaño de batch de 64 y un learning rate máximo de 2e-05 durante 50 pasos. La métrica reportada es la NLL (negative log-likelihood) en el conjunto de validación held-out de Dolma: 2,3601965 tras el entrenamiento frente a 2,3606719 del modelo de partida, lo que supone una reducción de aproximadamente 0,0004754 en la NLL. No se documentan detalles sobre la composición exacta del dataset de destilación, la función de pérdida empleada ni si hubo fases de RLHF o DPO; por las etiquetas del repositorio (knowledge-distillation, oprd) se infiere que el objetivo es la destilación, pero no se especifica la metodología completa. El código de entrenamiento está disponible en el repositorio OPRD-Link del autor.

## Capacidades
- Generación de texto autoregresiva básica, propia de un modelo base de 300M de parámetros entrenado con destilación.
- Razonamiento y matemáticas: sin datos publicados que confirmen capacidades específicas; se espera un rendimiento limitado por el tamaño.
- Generación de código: no documentada.
- Soporte de tool calling / function calling: no documentado; al ser un modelo base sin ajuste instructivo, no se espera soporte nativo.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Modo de pensamiento con etiquetas think: no documentado.

## Casos de uso
- Investigación en destilación de conocimiento: el modelo sirve como punto de comparación en experimentos sobre métodos on-policy, ya que publica la NLL de validación antes y después del entrenamiento y el código de entrenamiento asociado.
- Reproducción de ablaciones sobre la familia DataDecide: permite replicar la receta d52_ablation_native-random-local con batch 64 y LR 2e-05 sobre el checkpoint step42500-seed-default y verificar la mejora de NLL reportada.
- Evaluación de conversión de arquitectura: al haberse convertido los pesos a arquitectura Llama, es útil para validar pipelines de conversión de checkpoints entre formatos y arquitecturas.
- Estudio de curvas de aprendizaje en modelos pequeños: con 50 pasos de entrenamiento adicional, permite analizar la sensibilidad de un modelo de 371M a ajustes finos de destilación.
- Benchmarking de infraestructura de entrenamiento: su tamaño reducido (repo de 0,7 GB) lo hace adecuado para probar pipelines de entrenamiento distribuido o de destilación en entornos con recursos limitados.
- Base para experimentos posteriores de ajuste: al ser un modelo base, puede servir como punto de partida para estudios de fine-tuning o de destilación adicional en entornos académicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la NLL en el conjunto de validación held-out de Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2,3601965 |
| NLL held-out Dolma (modelo de partida, step42500-seed-default) | 2,3606719 |
| Diferencia | -0,0004754 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada para inferencia: con 371,5M de parámetros, en fp16 se requieren aproximadamente 0,75 GB solo para pesos, más overhead de activaciones y caché KV; en fp32, alrededor de 1,5 GB. En cuantización de 8 bits o 4 bits (si se generara) bajaría por debajo de 0,5 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: al estar en formato safetensors con arquitectura Llama, es compatible con frameworks como transformers, vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documentan configuraciones específicas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D52-B-native-random-local-50 | 371,5M | no disponible | NLL Dolma 2,3601965 | no disponible | Hugging Face (repo 0,7 GB) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M (según nombre) | no disponible | NLL Dolma 2,3606719 en el checkpoint de partida | no disponible en la información | Hugging Face |
| Otros modelos de ~300M (p. ej. familia Pythia-410M, GPT-2 medium) | ~350-410M | 2K-4K típicamente | no comparable directamente sin datos | varía según modelo | Hugging Face |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base allenai/DataDecide-dolma1_7-300M.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al derivar de Dolma, puede heredar sesgos presentes en ese corpus.
- Riesgo de alucinación: alto en un modelo base de 371M sin ajuste instructivo ni alineamiento documentado.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y no se declaran idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin verificar los términos del modelo base y del repositorio.
- Es un modelo experimental de investigación: la model card lo etiqueta explícitamente como experimental y no está pensado para producción.
- Mejora marginal: la reducción de NLL es de aproximadamente 0,0004754, lo que sugiere un impacto muy limitado del entrenamiento adicional.
- Sin pipeline declarado: no se especifica tarea de pipeline en el Hub, lo que dificulta su uso directo con APIs de alto nivel.
- Conversión de arquitectura: los pesos se convirtieron a arquitectura Llama, por lo que pueden existir diferencias de comportamiento respecto al checkpoint original.
- Sin datos de benchmarks estándar: no hay evaluación en MMLU, HumanEval, GSM8K ni similares, lo que impide comparar su calidad de forma rigurosa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D52-B-native-random-local-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
