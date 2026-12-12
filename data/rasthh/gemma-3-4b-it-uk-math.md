# rasthh/gemma-3-4b-it-uk-math

## Resumen

`rasthh/gemma-3-4b-it-uk-math` es un ajuste fino (fine-tuning) por LoRA del modelo `google/gemma-3-4b-it`, publicado por el usuario rasthh en Hugging Face. El modelo está especializado en la resolución de problemas de matemáticas escolares de Ucrania, y se entrenó específicamente para la competición "ukrainian school math with SLMs". El repositorio contiene únicamente los pesos del adaptador LoRA fusionados con el modelo base, en formato safetensors, con un total de 4.300.079.472 parámetros y un tamaño de 8,6 GB.

El modelo parte de la arquitectura Gemma 3 de Google, un transformer decoder-only multimodal de 4B parámetros con ventana de contexto de 128K tokens (característica del modelo base). El ajuste se realizó sobre 2.136 soluciones paso a paso sintéticas que cubren los 1.069 problemas del conjunto de entrenamiento de la competición, con una accuracy de validación reportada de 0,986.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados en los metadatos. Es útil como ejemplo de fine-tuning de bajo coste (LoRA) sobre un modelo pequeño para una tarea muy concreta, pero no está pensado para uso general ni para producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), multimodal en el modelo base |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta 128K tokens) |
| Tipos de cuantizacion | No disponible; el repo contiene safetensors en bf16 (tamano 8,6 GB) |
| Idiomas soportados | No disponible en los metadatos; el entrenamiento se centra en matematicas escolares en ucraniano |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B IT de Google, un transformer decoder-only con atención por ventanas deslizantes y capacidades multimodales (visión) en su versión instruct. Sobre él se aplicó un ajuste fino supervisado (SFT) mediante LoRA con r = 16, alpha = 32 y dropout 0,05. El entrenamiento consistió en 2 épocas, learning rate 1e-4 con schedule coseno y 5% de warmup, batch efectivo de 16 mediante acumulación de gradientes, longitud máxima de 1.024 tokens, precisión bf16 y gradient checkpointing. La pérdida se calculó únicamente sobre los tokens de la solución, no sobre el enunciado.

Los datos de entrenamiento son sintéticos: 2.136 soluciones paso a paso que cubren los 1.069 problemas del `train.csv` de la competición, con un 70% de cada una de las 29 habilidades (split por habilidad con semilla 42). Se reservaron 457 muestras para validación. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible. La accuracy de validación reportada es 0,986, medida con la mejor configuración de prompting del modelo base.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en el dominio de matemáticas escolares ucranianas.
- Resolución de problemas de las 29 habilidades cubiertas por la competición.
- Herencia de las capacidades del modelo base Gemma 3 4B IT: generación de texto general, código y matemáticas, aunque el ajuste fino puede haber degradado parcialmente el rendimiento fuera del dominio.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; el modelo base Gemma 3 IT lo soporta, pero el ajuste fino no lo menciona.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en ucraniano.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para este ajuste; el modelo base es multimodal (visión), pero no se indica si se conserva.

## Casos de uso

- Resolución de problemas de matemáticas escolares ucranianas: el modelo está entrenado específicamente para generar soluciones paso a paso de los 1.069 problemas del conjunto de la competición, por lo que es adecuado para evaluar o asistir en ese corpus concreto.
- Tutoría automatizada en ucraniano: puede emplearse para generar explicaciones paso a paso de ejercicios de matemáticas de nivel escolar, siempre que los problemas se ajusten a las 29 habilidades cubiertas.
- Generación de datos sintéticos de soluciones matemáticas: útil como generador de soluciones paso a paso para aumentar datasets de entrenamiento en ucraniano, con revisión humana posterior.
- Evaluación de pipelines de fine-tuning LoRA: sirve como caso de referencia de ajuste de bajo coste sobre Gemma 3 4B para una tarea estrecha, con métricas de validación reportadas.
- Investigación en competiciones de SLMs: adecuado para reproducir o comparar resultados en la competición "ukrainian school math with SLMs".
- Prototipado de asistentes educativos de nicho: puede integrarse en demos locales con llama.cpp u Ollama (tras convertir a GGUF) para probar la calidad de las soluciones en un entorno controlado.
- No recomendado para atención al cliente, generación de código en producción ni tareas generales sin una evaluación previa, dado el estrecho dominio de entrenamiento y la falta de licencia declarada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Accuracy de validación (conjunto propio, 457 muestras) | 0,986 | Medido con la mejor configuración de prompting del modelo base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB de pesos más overhead de activaciones, alrededor de 10-12 GB en total.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5-5 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 2,5-3 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para bf16 sin problemas; RTX 3090 (24 GB) también es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en bf16; en RTX 4060 8 GB o similar con cuantización de 4 bits.
- Opciones de despliegue: transformers con safetensors, llama.cpp u Ollama tras conversión a GGUF, vLLM (si se convierte el adaptador fusionado), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rasthh/gemma-3-4b-it-uk-math | 4,3B | No disponible (base: 128K) | Matemáticas escolares ucranianas | No disponible | Hugging Face |
| google/gemma-3-4b-it | 4,3B | 128K | General, multimodal | Gemma Terms of Use | Hugging Face |
| Qwen2.5-Math-7B | 7B | 4K-32K | Matemáticas generales | Apache 2.0 (según versión) | Hugging Face |

No se dispone de datos de rendimiento comparables para el modelo ajustado fuera de su conjunto de validación propio.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo con problemas de matemáticas escolares ucranianas de una competición concreta; el rendimiento fuera de ese dominio no está evaluado y probablemente sea degradado respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir soluciones plausibles pero incorrectas, especialmente en problemas fuera de las 29 habilidades cubiertas.
- Sesgos conocidos: no documentados; el modelo base Gemma 3 puede presentar sesgos de género, culturales o lingüísticos no evaluados en este ajuste.
- Limitaciones de idioma: el entrenamiento se centra en ucraniano; no hay datos sobre rendimiento en castellano u otros idiomas.
- Licencia no declarada: la ausencia de licencia explícita impide confirmar si se permite uso comercial; además, hereda las restricciones de los Gemma Terms of Use del modelo base.
- Sin métricas de benchmarks estándar: la única métrica reportada es la accuracy de validación sobre el propio conjunto de la competición, lo que limita la comparación con otros modelos.
- Cero adopción: sin descargas ni likes en el momento de la consulta, sin revisión comunitaria ni garantías de mantenimiento.
- Fecha de creación futura (2026-12-12): metadato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rasthh/gemma-3-4b-it-uk-math
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
