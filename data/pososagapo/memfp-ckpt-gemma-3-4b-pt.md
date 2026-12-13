# PososAgapo/memfp-ckpt-gemma-3-4b-pt

## Resumen

`PososAgapo/memfp-ckpt-gemma-3-4b-pt` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo final utilizable, sino de una colección de pesos resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre el modelo base `google/gemma-3-4b-pt` de Google DeepMind. Cada carpeta del repositorio corresponde a una ejecución o paso concreto, con unas pocas centenas de pasos de entrenamiento por run.

El modelo base es Gemma 3 4B en su variante preentrenada (sufijo `-pt`), un transformer denso de aproximadamente 4.000 millones de parámetros desarrollado por Google. Estos checkpoints heredan esa arquitectura y ese tamaño, pero incorporan ajustes derivados de un entrenamiento adicional breve cuyo propósito es experimental: estudiar el efecto de continuar el preentrenamiento sobre un modelo ya entrenado.

La relevancia de este repositorio es limitada para uso práctico. El propio autor advierte explícitamente que los pesos no están pensados como modelos usables ("not meant as usable models") y que se ofrecen únicamente como material de investigación. Su interés reside en la reproducibilidad de experimentos de continued pretraining y en el análisis de la evolución de los pesos durante las primeras etapas de un entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-3-4b-pt) |
| Parametros totales | aproximadamente 4.000 millones (modelo base Gemma 3 4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 4B en variante preentrenada, un transformer denso de aproximadamente 4.000 millones de parámetros. El repositorio no documenta modificaciones estructurales respecto al modelo base; los checkpoints son el resultado de un preentrenamiento continuado de corta duración (unas pocas centenas de pasos por ejecución) sobre `google/gemma-3-4b-pt`.

No se especifican en la model card los datos de entrenamiento utilizados, el número de tokens procesados, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del propio procedimiento de continued pretraining. Cada carpeta del repositorio corresponde a una ejecución o paso distinto, y los pesos deben cargarse indicando la subcarpeta mediante el parámetro `subfolder` de `AutoModelForCausalLM.from_pretrained`.

## Capacidades

- Generación de texto: al derivar de Gemma 3 4B preentrenado, conserva la capacidad base de modelado de lenguaje, aunque el autor no garantiza calidad utilizable tras el entrenamiento adicional.
- Razonamiento y conocimiento general: heredados del modelo base, sin evaluación publicada en este repositorio.
- Código y matemáticas: capacidades potenciales del modelo base, no verificadas en estos checkpoints.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base Gemma 3 4B es multimodal, pero la model card no confirma que estos checkpoints conserven esa funcionalidad.
- Uso como material de investigación: es la única capacidad declarada explícitamente por el autor.

## Casos de uso

- Investigación en continued pretraining: los checkpoints permiten reproducir y analizar la evolución de los pesos de Gemma 3 4B durante las primeras centenas de pasos de un entrenamiento adicional, comparando estados intermedios.
- Análisis de deriva de pesos: cargar distintas subcarpetas y medir diferencias en las matrices de pesos respecto al modelo base para estudiar dinámicas de entrenamiento.
- Estudios de catastrophic forgetting: evaluar cómo un entrenamiento breve afecta a las capacidades originales del modelo base en tareas de validación controladas.
- Reproducibilidad de experimentos: servir como referencia pública de runs cortos para comparar metodologías de preentrenamiento continuado entre grupos de investigación.
- Docencia y formación: ilustrar en cursos de aprendizaje automático cómo se estructura un repositorio de checkpoints intermedios y cómo cargarlos con `from_pretrained` y `subfolder`.
- Punto de partida para fine-tuning experimental: usar un checkpoint intermedio como inicialización en experimentos académicos, siempre asumiendo que no es un modelo listo para producción.
- Auditoría de licencias y cumplimiento: caso de estudio sobre la aplicación de los Gemma Terms of Use a modelos derivados publicados por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones para un modelo denso de 4B, no confirmadas para estos checkpoints concretos).
- GPU recomendadas: A100, H100 o L40S para experimentación a escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en FP16.
- GPU de consumo: sí cabe en GPUs consumer con 8-12 GB de VRAM en cuantizaciones de 8 o 4 bits, y en 16 GB o más en FP16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")`; vLLM, TGI o llama.cpp requerirían conversión previa de los pesos, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-gemma-3-4b-pt | ~4.000 M | no disponible | Gemma Terms of Use | Hugging Face | Checkpoints de investigación, no usables como modelo final |
| google/gemma-3-4b-pt | ~4.000 M | no disponible en la informacion | Gemma Terms of Use | Hugging Face | Modelo base preentrenado del que derivan los checkpoints |
| google/gemma-3-4b-it | ~4.000 M | no disponible en la informacion | Gemma Terms of Use | Hugging Face | Variante instruida del mismo tamaño, orientada a uso práctico |
| Meta Llama 3.2 3B | ~3.200 M | 128.000 tokens (según model card pública) | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar para comparación de continued pretraining |

## Limitaciones y advertencias

- No es un modelo utilizable: el autor indica explícitamente que los pesos no están pensados como modelos finales ("not meant as usable models").
- Entrenamiento muy corto: unas pocas centenas de pasos por ejecución, insuficiente para producir mejoras sustanciales o estables respecto al modelo base.
- Sin evaluación publicada: no hay benchmarks, ni métricas de calidad, ni análisis de regresión frente a Gemma 3 4B.
- Idiomas y contexto no documentados: se desconocen las capacidades multilingües y la ventana de contexto efectiva de estos checkpoints.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha caracterizado en estos pesos.
- Sesgos: no evaluados; se heredan potencialmente los del modelo base y los de los datos de continued pretraining, no especificados.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de cualquier uso, incluido el comercial.
- Formato y carga: los pesos están en safetensors y requieren indicar la subcarpeta correcta; no se documenta compatibilidad con runtimes de inferencia optimizados.
- Fecha de creación futura en los metadatos (2026-12-13): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-gemma-3-4b-pt
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
