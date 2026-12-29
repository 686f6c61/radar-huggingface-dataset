# reaperdoesntknow/Discovered

## Resumen
`reaperdoesntknow/Discovered` es un modelo de la librería transformers publicado en Hugging Face por el usuario reaperdoesntknow, vinculado al marco teórico Discrepancy Calculus (DISC) de Convergent Intelligence LLC: Research Division. El repositorio contiene pesos en formato safetensors con 54.657.008 parámetros totales y un tamaño aproximado de 0,7 GB, lo que lo sitúa en la categoría de modelos pequeños (del orden de decenas de millones de parámetros).

La model card es una plantilla autogenerada por Hugging Face sin cumplimentar: la mayoría de los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluación) figuran como "[More Information Needed]". Los únicos indicios de entrenamiento son las etiquetas `trl` y `sft`, que sugieren un ajuste supervisado (SFT) mediante la librería TRL, y la etiqueta `moa_metric`, cuyo significado no se documenta.

El modelo es relevante únicamente como artefacto de investigación dentro del ecosistema DISC: no hay información pública sobre su rendimiento, su licencia ni su uso previsto, por lo que cualquier evaluación práctica debe considerar estos vacíos como limitaciones graves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; no se especifica transformer, MoE, SSM ni híbrida) |
| Parametros totales | 54.657.008 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se indica GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna del modelo. La etiqueta `library_name: transformers` y el pipeline `transformers` indican compatibilidad con la librería de Hugging Face, pero no especifican el tipo de bloque (atención, mezcla de expertos u otro). El recuento de 54.657.008 parámetros y el tamaño de repo de 0,7 GB son consistentes con un modelo de decenas de millones de parámetros en precisión estándar (fp32/bf16).

En cuanto al entrenamiento, las etiquetas `trl` y `sft` apuntan a un ajuste supervisado realizado con la librería TRL, probablemente a partir de un modelo base no identificado. La etiqueta `moa_metric` (no documentada) y la referencia a `convergentintel` enlazan el modelo con el marco Discrepancy Calculus, descrito en la model card como un enfoque de teoría de la medida para medir la brecha entre la salida esperada y la observada durante el entrenamiento, con conceptos como el operador de discrepancia, los jump sets y el ghost imprinting. No se detallan número de tokens, composición del dataset, hiperparámetros, ni si hubo RLHF o DPO.

## Capacidades
- No hay información publicada sobre capacidades específicas (generación de texto, razonamiento, código, matemáticas, visión, audio).
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se indican idiomas soportados.
- La única información funcional implícita es la etiqueta `endpoints_compatible`, que sugiere compatibilidad con los endpoints de inferencia de Hugging Face.
- La presencia de etiquetas `sft`/`trl` indica que el modelo ha sido ajustado por instrucciones, aunque no se documenta el formato de prompt ni el comportamiento esperado.

## Casos de uso
Dada la ausencia de documentación, los casos de uso son hipotéticos y requieren validación experimental previa:

- Experimentación en investigación sobre el marco DISC: el modelo sirve como artefacto para reproducir o extender los conceptos de discrepancia, jump sets y ghost imprinting descritos por la organización, integrando el checkpoint en notebooks de análisis de pesos y dinámica de entrenamiento.
- Fine-tuning académico de bajo coste: con 54,7 M de parámetros y 0,7 GB de pesos, encaja en GPUs de consumo para experimentos de SFT con TRL en tareas de dominio acotado (clasificación de texto, generación controlada en corpus pequeños).
- Evaluación de infraestructura de inferencia: útil como modelo pequeño para probar pipelines de despliegue (transformers, endpoints compatibles) antes de escalar a modelos mayores.
- Prototipado de pipelines de evaluación automática: su tamaño permite iteraciones rápidas en la validación de métricas personalizadas (incluida la señalada por la etiqueta `moa_metric`).
- Estudio de seguridad y reproducibilidad: al ser un checkpoint público pequeño, puede usarse para auditar sesgos o comportamientos en modelos derivados de SFT, siempre que se documente su procedencia.
- Integración en demos educativas: para ilustrar el ciclo completo de publicación en Hugging Face (transformers, safetensors, model card) en cursos o talleres.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 (54,7 M × 4 bytes), ~0,11 GB en bf16/fp16; con overhead de activaciones y KV cache, el consumo real será ligeramente superior y depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100; también es viable en CPU.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, dado su tamaño reducido.
- Opciones de despliegue: transformers (librería nativa), endpoints de Hugging Face (etiqueta `endpoints_compatible`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles; con este tamaño se espera baja latencia en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Discovered | 54,7 M | no disponible | no disponible | no disponible | Hugging Face (público) |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay información suficiente para identificar alternativas equivalentes en arquitectura, tarea o entrenamiento, ya que el modelo no documenta su propósito ni su base.

## Limitaciones y advertencias
- Model card sin cumplimentar: todos los campos clave (autor real, idioma, licencia, uso previsto, datos de entrenamiento) figuran como "[More Information Needed]", lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no puede asumirse uso comercial; cualquier despliegue requiere aclaración previa con el autor.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; no hay evidencia de mitigaciones (RLHF, filtrado de datos).
- Contexto e idiomas desconocidos: no se puede garantizar el comportamiento multilingüe ni la ventana máxima de entrada.
- Procedencia del entrenamiento opaca: se desconoce el modelo base del SFT, lo que dificulta trazar la cadena de licencias y sesgos heredados.
- Etiqueta `moa_metric` sin explicación: su significado y su posible relación con métricas de mezcla de expertos o de evaluación no están documentados.
- El marco DISC citado (Discrepancy Calculus) es una propuesta teórica de la propia organización, no un estándar consolidado; las referencias asociadas deben tratarse con cautela.
- No se han publicado benchmarks ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Me (enlace truncado en la model card)
- Paper citado en la model card (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
