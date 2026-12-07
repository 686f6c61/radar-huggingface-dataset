# voicort/sn92-generalist-r2-n

## Resumen

voicort/sn92-generalist-r2-n es un modelo de clasificación de texto y decision modelling construido mediante fine-tuning sobre MachinePulseAI/karpo-decision-31B, un modelo base de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones). El autor, voicort, lo publica bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El repositorio ocupa 62,6 GB, lo que es coherente con pesos en precisión completa o bf16 para un modelo de ese tamaño.

El modelo se etiqueta con el pipeline text-classification y con los tags image-text-to-text, decision-model y reax, además de gemma4, lo que sugiere una arquitectura derivada de la familia Gemma y capacidad de procesamiento conjunto de imagen y texto. La presencia del tag reax y decision-model apunta a un uso orientado a la toma de decisiones estructuradas o a la clasificación de escenarios, más que a la generación libre de texto.

Es relevante por su tamaño (31B) en una tarea de clasificación y decisión, un perfil poco habitual, y por su condición de modelo derivado de un base model con fine-tune declarado. No obstante, la información pública disponible es muy escasa: no hay model card con detalles de entrenamiento, benchmarks ni idiomas soportados, y el acceso está restringido. Cualquier evaluación en producción requiere aceptar las condiciones en Hugging Face y validar el comportamiento con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag gemma4; presumiblemente transformer derivado de Gemma, sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification |
| Modelo base | MachinePulseAI/karpo-decision-31B (fine-tune) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna más allá de los tags del repositorio. El tag gemma4 y la referencia al base model MachinePulseAI/karpo-decision-31B sugieren una arquitectura de tipo transformer de la familia Gemma, pero no se detalla número de capas, dimensiones ocultas, mecanismos de atención ni si incorpora atención lineal u otras variantes. El tag image-text-to-text indica soporte de entrada multimodal imagen-texto, aunque no se especifica el codificador visual ni la resolución de imagen admitida.

Tampoco se dispone de datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni la metodología del fine-tune sobre el base model. El tamaño del repositorio (62,6 GB) es consistente con pesos en bf16 o fp16 de 31B parámetros, pero no confirma el régimen de entrenamiento ni si se publicaron adaptadores o pesos completos. No se han publicado innovaciones técnicas destacables en la información disponible.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que el uso previsto es asignar etiquetas o categorías a entradas textuales.
- Modelo de decisión: el tag decision-model sugiere salidas orientadas a decisiones estructuradas o a la selección entre opciones, aunque no se documenta el formato exacto de salida.
- Entrada imagen-texto: el tag image-text-to-text indica capacidad de procesar imágenes junto con texto, sin detalle sobre tareas concretas (VQA, captioning, clasificación multimodal).
- Tag reax: no se dispone de documentación sobre qué representa este tag ni qué capacidad habilita.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías y prioridades a incidencias entrantes; su tamaño de 31B permite manejar matices semánticos en textos largos, aunque la longitud de contexto no está documentada y debe validarse.
- Moderación de contenido: uso como clasificador de contenido sensible o no conforme a políticas, aprovechando el pipeline text-classification; requiere calibrar umbrales con datos propios.
- Enrutamiento de decisiones en pipelines: dado el tag decision-model, podría emplearse para seleccionar entre opciones (por ejemplo, derivar una solicitud a un equipo u otro) en flujos automatizados.
- Análisis de documentos con imagen y texto: gracias al tag image-text-to-text, podría clasificar documentos escaneados o capturas combinando información visual y textual, previa validación de la calidad del codificador visual.
- Etiquetado a escala en investigación: uso para pre-etiquetar grandes corpus que luego se revisan manualmente, reduciendo coste de anotación.
- Evaluación comparativa de clasificadores: como baseline de gran tamaño frente a clasificadores más pequeños, para medir si la escala aporta ganancia en tareas específicas.
- Filtrado previo en sistemas RAG: clasificar la intención o relevancia de consultas antes de recuperar documentos, siempre que se confirme el formato de salida y la latencia aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.273.088.876 parámetros, en bf16/fp16 se requieren aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 31-35 GB; en 4 bits, en torno a 16-20 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: para bf16, GPU con 80 GB (A100 80GB, H100 80GB) o múltiples GPU; para 8 bits, A100 40GB o L40S; para 4 bits, RTX 4090 (24 GB) o A6000 (48 GB) podrían ser viables, sujeto a validación.
- Cabida en GPU de consumo: posible en RTX 4090 o RTX 3090 solo con cuantización agresiva (4 bits) y sin garantía de que existan pesos GGUF publicados.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para este modelo y dependerían de la compatibilidad con la arquitectura real.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas, ya que no se documentan benchmarks, contexto ni arquitectura interna. Como referencia estructural, el modelo deriva de MachinePulseAI/karpo-decision-31B, del que tampoco se aportan métricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| voicort/sn92-generalist-r2-n | 31,27B | no disponible | apache-2.0 | gated |
| MachinePulseAI/karpo-decision-31B (base) | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Alternativas de clasificación de 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card detallada: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide garantizar comportamiento en dominios concretos.
- Riesgo de alucinación: aunque el pipeline es de clasificación, el modelo base es generativo; sin documentación del fine-tune, no se puede descartar que produzca salidas no estructuradas o inconsistentes.
- Idiomas no declarados: no se especifica qué lenguas soporta, por lo que su uso en castellano requiere validación empírica.
- Contexto desconocido: la longitud máxima de entrada no está documentada; entradas largas pueden truncarse o degradar el rendimiento.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados y para la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del base model MachinePulseAI/karpo-decision-31B, que podrían imponer restricciones adicionales no reflejadas en el tag.
- Sin benchmarks: no hay evidencia publicada de calidad frente a alternativas, por lo que cualquier decisión de adopción debe basarse en una evaluación propia.
- Repositorio de 62,6 GB: el almacenamiento y la transferencia tienen coste considerable; el despliegue en producción exige infraestructura adecuada.
- Fecha de creación futura (2026-12-07): metadato atípico que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-n
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B (referenciado en los tags; no verificado en esta búsqueda)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
