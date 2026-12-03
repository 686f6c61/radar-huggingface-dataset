# rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4

## Resumen

Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 es un modelo de clasificación de texto derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado y destilación con conciencia de cuantización (QAD). Lo desarrolla el usuario rubyu y está pensado para una tarea muy concreta: clasificar páginas web y destinos de enlaces. El modelo parte del componente de texto del modelo base Qwen3.5-9B y se ha especializado en una única función, por lo que no debe considerarse un modelo de propósito general.

La relevancia técnica reside en el proceso de cuantización: partiendo de los pesos BF16 del modelo ajustado, el autor aplica destilación con conciencia de cuantización para producir una versión NVFP4 (formato de punto flotante de 4 bits de NVIDIA) que mantiene e incluso mejora ligeramente la precisión del profesor BF16 en la tarea de clasificación de páginas (92,36 % frente a 91,67 %). El resultado son unos 10,29 GB de pesos en safetensors, lo que facilita su despliegue en entornos con aceleración de hardware compatible con NVFP4.

El modelo tiene 6.303.003.136 parámetros reales según los safetensors, a pesar de que el nombre del modelo base sugiera 9B; esta discrepancia no está explicada en la información disponible. La licencia es Apache-2.0 y el único idioma declarado es el japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B, tag `qwen3_5_text`) |
| Parámetros totales | 6.303.003.136 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits en punto flotante, formato NVIDIA); existe variante GGUF publicada por el autor |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4); variante GGUF disponible |

## Arquitectura y entrenamiento

El modelo se construye sobre el componente de texto de Qwen3.5-9B, un transformer decoder-only. El autor aplica ajuste fino supervisado sobre 24.826 ejemplos (4.736 páginas y 20.090 enlaces) durante una época y 1.552 pasos, actualizando todos los pesos. A continuación, se emplea el modelo BF16 resultante como profesor para una destilación con conciencia de cuantización sobre un subconjunto de 4.096 ejemplos (1.602 páginas y 2.494 enlaces): se fijan los rangos de cuantización con 32 ejemplos separados y se actualizan durante 1.024 pasos los pesos seleccionados para cuantización, con el objetivo de acercar las predicciones del modelo NVFP4 a las del profesor.

La innovación principal es, por tanto, el pipeline de QAD que permite obtener una representación de 4 bits (NVFP4) con pérdida mínima de calidad respecto al modelo BF16, tal y como reflejan las métricas de precisión y de log-verosimilitud negativa media (NLL) publicadas por el autor. No se detalla la composición del dataset de entrenamiento, la longitud de contexto utilizada ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de páginas web (categorización del contenido de una página).
- Clasificación de destinos de enlaces (evaluación de la naturaleza o categoría de una URL).
- Generación de texto según el pipeline declarado (`text-generation`), aunque su uso previsto es la clasificación.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación y filtrado de enlaces: el modelo puede clasificar destinos de enlaces antes de mostrarlos o indexarlos, descartando URLs de categorías no deseadas. Su entrenamiento específico sobre 20.090 enlaces lo hace adecuado para esta tarea.
- Clasificación de contenido en un crawler: al procesar páginas web, el modelo asigna una categoría al contenido de cada página, útil para construir índices temáticos o para enrutar documentos a distintos pipelines de procesamiento.
- Enriquecimiento de un motor de búsqueda interno: clasificar páginas y enlaces permite añadir etiquetas temáticas a un índice de búsqueda y mejorar la relevancia de los resultados en corpus japoneses.
- Construcción de un directorio o agregador de recursos: al clasificar automáticamente páginas y enlaces, el modelo facilita el mantenimiento de categorías en directorios de recursos, especialmente en japonés.
- Detección de enlaces fuera de política en plataformas de contenido generado por usuarios: el modelo evalúa el destino de cada enlace publicado y permite bloquear o marcar los que caigan en categorías prohibidas.
- Despliegue en infraestructura con aceleración NVFP4: gracias a sus 10,29 GB en formato NVFP4, puede servirse en GPUs con soporte de este formato para clasificar grandes volúmenes de páginas y enlaces con baja latencia, comparado con la alternativa BF16.

## Benchmarks y rendimiento

Evaluación sobre 594 casos (144 de clasificación de páginas y 450 de clasificación de enlaces), según la model card:

| Modelo | Páginas (144) | Enlaces (450) | NLL páginas | NLL enlaces |
|---|---:|---:|---:|---:|
| Vivid-Arc-Page-Link-Classifier-BF16 | 91,67 % (132/144) | 80,44 % (362/450) | 0,243594 | 0,681092 |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 | 92,36 % (133/144) | 80,44 % (362/450) | 0,251590 | 0,677045 |
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4-GGUF | 92,36 % (133/144) | 79,56 % (358/450) | 0,272109 | 0,695882 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 65,97 % (95/144) | 46,22 % (208/450) | 1,218198 | 1,318459 |
| nvidia/GLM-5.3-Flash-FP4-Local | 82,64 % (119/144) | 47,56 % (214/450) | 1,341353 | 3,830291 |

Los datos muestran que la versión NVFP4 iguala o supera al modelo BF16 en precisión de páginas y mantiene idéntica precisión en enlaces, con una NLL ligeramente peor en páginas y ligeramente mejor en enlaces. La variante GGUF pierde 0,88 puntos en clasificación de enlaces respecto a NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan aproximadamente 10,29 GB, por lo que se necesita algo más de esa cifra para el runtime, los buffers de activación y el contexto (estimación orientativa de 12-16 GB según longitud de secuencia).
- GPU recomendadas: GPUs con soporte nativo de NVFP4 (familias Blackwell de NVIDIA). Para la variante GGUF, cualquier GPU con suficiente VRAM.
- Cabe en GPU de consumo: la variante NVFP4 requiere hardware compatible con el formato; la variante GGUF puede ejecutarse en GPUs de consumo con 12-16 GB de VRAM, dependiendo de la cuantización GGUF elegida (no se detalla en la información disponible).
- Opciones de despliegue: el formato NVFP4 requiere runtimes con soporte de ModelOpt/NVFP4; la variante GGUF permite llama.cpp u Ollama. No se confirma compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión páginas / enlaces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vivid-Arc-Page-Link-Classifier-QAD-NVFP4 | 6.303.003.136 | no disponible | 92,36 % / 80,44 % | Apache-2.0 | Hugging Face |
| Vivid-Arc-Page-Link-Classifier-BF16 | no disponible | no disponible | 91,67 % / 80,44 % | Apache-2.0 | Hugging Face (según model card) |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible | no disponible | 65,97 % / 46,22 % | no disponible | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | 82,64 % / 47,56 % | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo debe usarse para clasificación de páginas y enlaces; su comportamiento como generador de texto general no está evaluado.
- Idioma limitado al japonés declarado; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque la tarea de clasificación acota el espacio de salida.
- La discrepancia entre el nombre del modelo base (Qwen3.5-9B) y los 6.303.003.136 parámetros reales no está explicada; conviene verificar la configuración antes de desplegar.
- El formato NVFP4 exige hardware y runtimes específicos; sin ellos, debe usarse la variante GGUF, que pierde algo de precisión en la clasificación de enlaces.
- No se documentan sesgos concretos ni la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos de dominio o de fuente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B.
- El modelo tiene pocas descargas (72) y ningún "like", por lo que su validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Apache-2.0: https://huggingface.co/rubyu/Vivid-Arc-Page-Link-Classifier-QAD-NVFP4/blob/main/LICENSE
