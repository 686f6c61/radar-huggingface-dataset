# RockTheBoat/DataDecide-300M-OPRD-D57-B-200

## Resumen

DataDecide-300M-OPRD-D57-B-200 es un checkpoint experimental de destilación de conocimiento publicado por el usuario RockTheBoat en Hugging Face, derivado del modelo allenai/DataDecide-dolma1_7-300M de AI2. Se trata de una ejecución de la familia OPRD (link06_d57-b) que parte del paso 42500 de la semilla por defecto y utiliza como profesor el paso 45787 de la misma semilla, con los pesos convertidos a la arquitectura Llama.

El modelo no es un lanzamiento de producción, sino un artefacto de investigación para estudiar cómo influye la destilación en la curva de escalado y en la selección de datos de preentrenamiento, en el marco de DataDecide. Con 371.491.840 parámetros en el fichero de pesos, un tamaño de repositorio de 0,7 GB y un ajuste fino de 200 pasos adicionales (batch 64, LR pico 2e-05), la señal de mejora es muy pequeña pero medible: la NLL de held-out en Dolma pasa de 2,3606719 en el modelo de partida a 2,3565273 en este checkpoint.

Su relevancia es metodológica: documenta que una destilación corta y de baja tasa de aprendizaje sobre un checkpoint de 300 millones de parámetros produce una mejora marginal y controlada en la pérdida de validación, útil como línea base citable en experimentos sobre destilación y curricula de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; sin GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base allenai/DataDecide-dolma1_7-300M, es decir, un transformer decoder-only de la familia Llama, con los pesos convertidos desde el formato original del modelo base a la arquitectura Llama. Sobre ese punto de partida se aplica una fase de destilación de conocimiento del tipo OPRD (link06_d57-b): el modelo estudiante (paso 42500 de la semilla por defecto) se entrena frente a un profesor del mismo family (paso 45787 de la semilla por defecto).

El entrenamiento adicional es corto: 200 pasos con batch de 64 y una tasa de aprendizaje pico de 2e-05. No se especifican en la model card el volumen total de tokens, la composición del dataset ni el uso de RLHF o DPO; el único dato de calidad reportado es la NLL de held-out sobre Dolma, que baja de 2,3606719 (modelo de partida) a 2,3565273 (este checkpoint), una mejora de aproximadamente 0,004 en pérdida. El código de entrenamiento está publicado en el repositorio OPRD-Link del autor.

## Capacidades

- Generación de texto autoregresiva como modelo base (no ajustado con instrucciones).
- Razonamiento y comprensión de lenguaje general limitados por el tamaño de 300 millones de parámetros y por la ausencia de fine-tuning de instrucciones.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades especiales como modo pensamiento, visión o audio.

## Casos de uso

- Investigación en destilación de conocimiento: sirve como punto de control para medir el efecto de 200 pasos de destilación OPRD frente al estudiante original en la curva de pérdida de validación (NLL 2,3565273 frente a 2,3606719).
- Reproducción de experimentos DataDecide: permite replicar el protocolo link06_d57-b con profesor y estudiante procedentes de la misma semilla, comparando configuraciones de tasa de aprendizaje y número de pasos.
- Estudios de selección de datos: al estar entrenado sobre Dolma 1.7 con un objetivo de destilación, resulta útil para evaluar cómo responde el modelo a distintos subconjuntos y curricula de datos.
- Línea base en escalado de modelos pequeños: con 371 millones de parámetros, actúa como referencia para comparar técnicas de entrenamiento en el rango de 300M, muy consumido en literatura de scaling laws.
- Análisis de convergencia y estabilidad: el ajuste con LR pico de 2e-05 y batch 64 ofrece un caso documentado de entrenamiento corto con mejora marginal, útil para calibrar presupuestos de cómputo.
- Evaluación de conversión de formatos: al ser un checkpoint convertido a la arquitectura Llama, sirve para validar pipelines de conversión de pesos y compatibilidad de carga con kernels y librerías estándar de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado en la model card es la NLL de held-out en Dolma:

| Metrica | Modelo de partida (step 42500) | Este checkpoint (step 200 OPRD) |
|---|---|---|
| NLL Dolma held-out | 2,3606719 | 2,3565273 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 371 millones de parámetros, en fp16 se requieren aproximadamente 745 MB solo para los pesos; en bf16 lo mismo; en fp32, unos 1,5 GB. La conversión a int8 o int4 no está publicada pero reduciría el peso a unos 372 MB y 186 MB respectivamente.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente en fp16; modelos de centro de datos como A100, H100, L4 o A10 no aportan ventaja significativa salvo por el paralelismo de servido.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, sin necesidad de cuantización; en integradas solo con cuantización o descarga a CPU.
- Opciones de despliegue: carga directa con transformers (formato safetensors y arquitectura Llama), vLLM o TGI para servido concurrente, llama.cpp u Ollama si el usuario convierte previamente los pesos a GGUF (no se distribuyen en el repo). Los ficheros suman 0,7 GB, por lo que la descarga es inmediata.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 300M, la latencia por token en una GPU de consumo sería del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D57-B-200 | 371,5 M | no disponible | NLL Dolma held-out 2,3565273 | no disponible | Hugging Face, safetensors |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~371 M | no disponible | NLL Dolma held-out 2,3606719 (en el paso 42500) | no disponible | Hugging Face |
| Modelos DataDecide de 300M de AI2 (otras configuraciones) | ~371 M | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa más pertinente es con su propio modelo base, del que parte y frente al que mejora la pérdida de validación en 0,0041 puntos. No hay modelos comparables adicionales con datos verificables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo ni de toxicidad; al entrenarse sobre Dolma 1.7, heredaría los sesgos y sesgos de idioma del corpus original.
- Riesgo de alucinación: es un modelo base sin ajuste de instrucciones ni alineación, por lo que es propenso a producir continuaciones plausibles pero incorrectas y no está pensado para uso conversacional directo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no debe asumirse operatividad multilingüe.
- Restricciones de licencia para uso comercial: la licencia no está indicada en la información disponible, por lo que no puede confirmarse la viabilidad de un uso comercial.
- Advertencia de producción: el propio autor lo etiqueta como experimental y corresponde a un checkpoint intermedio (paso 200 de 200) de un experimento de investigación; no hay garantías de calidad, evaluación de seguridad ni soporte. La ganancia medida es marginal y no debe extrapolarse a tareas aguas abajo.
- Trazabilidad: no se especifican el dataset completo, la composición de tokens ni si hubo filtrado, lo que dificulta la auditoría del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D57-B-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
