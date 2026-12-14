# Tohirju/sl-cypress1

## Resumen

sl-cypress1 es un adaptador LoRA publicado por el usuario Tohirju sobre el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. Se distribuye a través de Hugging Face como un repositorio de tipo PEFT (Parameter-Efficient Fine-Tuning) con pesos en formato safetensors y un tamaño aproximado de 0,6 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo. El pipeline declarado es text-generation y la librería asociada es peft, por lo que su uso previsto es la inferencia sobre el modelo base una vez cargado el adaptador.

El interés de esta ficha es limitado pero relevante como caso de estudio: se trata de un ajuste fino ligero sobre una arquitectura omnicanal (texto, visión y audio) de tipo Mixture-of-Experts con 30 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura del modelo base. El adaptador hereda por tanto las capacidades del modelo subyacente, pero no aporta por sí mismo especificaciones propias de arquitectura ni de contexto.

La información publicada por el autor es mínima: no hay model card descriptiva, no se declaran idiomas, licencia ni datos de entrenamiento, y el repositorio está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. Cualquier evaluación rigurosa debe hacerse contra el modelo base Qwen3-Omni-30B-A3B-Instruct y tratar este adaptador como un artefacto opaco cuyo comportamiento solo puede verificarse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-Omni-30B-A3B-Instruct; el modelo base es un transformer MoE omnicanal |
| Parametros totales | No disponible para el adaptador (0,6 GB de pesos); el modelo base declara 30B totales |
| Parametros activos | No disponible para el adaptador; el modelo base declara aproximadamente 3B activos (MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en el repositorio) |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA, la cuantizacion aplica al modelo base |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Tamano del repositorio | 0,6 GB |
| Acceso | Restringido (gated) |
| Fecha de creacion | 2026-09-01 |
| Ultima actualizacion | 2026-10-20 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas lineales del modelo base, que permanece congelado. El repositorio incluye las etiquetas peft y lora, y referencia explícita al paper arXiv:1910.09700, correspondiente a la formulación original de LoRA (Low-Rank Adaptation). No se especifican el rango, el alpha, las capas objetivo ni la composición del dataset de ajuste.

El modelo base, Qwen3-Omni-30B-A3B-Instruct, es un transformer con mezcla de expertos y capacidades omnicanal (texto, imagen y audio) según su denominación oficial. Sin embargo, la información disponible sobre este adaptador no incluye número de tokens de entrenamiento, composición del corpus, uso de RLHF o DPO, ni ninguna innovación técnica propia. Tampoco se documenta si el ajuste se realizó sobre las torres de visión o audio o únicamente sobre el decodificador de texto, lo que impide anticipar si el adaptador afecta a modalidades no textuales.

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Qwen3-Omni-30B-A3B-Instruct.
- Razonamiento y conversación multi-turno, en la medida en que lo permita el modelo base.
- Capacidades potenciales de visión y audio heredadas del modelo base, no verificadas para este adaptador.
- Soporte de tool calling y function calling: no documentado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas en el repositorio.
- Modo thinking: el modelo base Qwen3 incorpora etiquetas think en su familia; no se confirma su preservación tras el ajuste.

## Casos de uso

- Evaluación de ajustes finos ligeros: el adaptador sirve como caso práctico para medir cómo un LoRA de bajo rango modifica el comportamiento de un MoE omnicanal de 30B, comparando salidas con y sin adaptador sobre el mismo prompt set.
- Experimentación académica con PEFT: al ocupar 0,6 GB, permite iterar sobre el modelo base sin duplicar los pesos completos, útil en entornos con almacenamiento limitado.
- Pruebas de regresión de comportamiento: cargar el adaptador con peft y transformers y ejecutar baterías de prompts para detectar derivas respecto al modelo base antes de desplegar cualquier ajuste propio.
- Prototipado de asistentes conversacionales: si el ajuste preserva las capacidades del modelo base, puede emplearse en demos de diálogo multi-turno, siempre con validación previa de calidad.
- Investigación sobre alineación y estilo: útil para estudiar cómo un adaptador no documentado altera tono, formato o rechazos del modelo original.
- Integración en pipelines de evaluación automatizada: servir el modelo base con el adaptador en vLLM o TGI y comparar métricas de calidad frente a la versión sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,6 GB en disco y no requiere VRAM adicional significativa más allá de la del modelo base.
- El modelo base Qwen3-Omni-30B-A3B-Instruct, con 30B parámetros totales y aproximadamente 3B activos, requiere en precisión BF16 del orden de 60 GB de VRAM, por lo que no cabe en GPU de consumo de 24 GB sin cuantización.
- Con cuantización de 4 bits, la huella del modelo base se reduce aproximadamente a 15-18 GB, lo que puede permitir su ejecución en una RTX 4090 o RTX 5090, sujeto a soporte de cuantización para arquitecturas MoE omnicanal.
- GPU recomendadas para servicio en producción: A100 80 GB, H100 80 GB o varias L40S/A6000 en paralelo, según el backend y la precisión.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM o TGI para servicio del modelo base, con soporte de LoRA variable según versión; llama.cpp u Ollama solo si existe conversión GGUF del modelo base, no del adaptador.
- Latencia y throughput: no disponibles para este adaptador; dependerán del backend, la cuantización y el hardware empleado con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sl-cypress1 (este adaptador) | LoRA sobre base de 30B (3B activos) | No disponible | No disponible | Gated en Hugging Face | Sin model card ni benchmarks |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B totales, aproximadamente 3B activos | No disponible en esta ficha | Según el repositorio oficial de Qwen | Público en Hugging Face | Modelo base omnicanal; referencia obligada para evaluar el adaptador |
| Adaptadores LoRA comunitarios sobre Qwen3 | Variable | Heredado del base | Variable, a menudo no declarada | Públicos o gated | Calidad y documentación muy heterogéneas |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, hiperparámetros de LoRA, intención del ajuste ni evaluación de calidad.
- Licencia no declarada: no puede asumirse uso comercial; además, el modelo base Qwen3-Omni tiene sus propias condiciones que deben respetarse.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad.
- Riesgo de alucinación y de deriva de comportamiento respecto al modelo base, no cuantificado.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, no es posible evaluar sesgos introducidos.
- Idiomas no declarados: no se garantiza un rendimiento multilingüe equivalente al del modelo base.
- Incertidumbre sobre modalidades: se desconoce si el adaptador afecta a visión o audio, pese a que el pipeline declarado es text-generation.
- Sin benchmarks ni métricas: inadecuado para producción sin una evaluación propia exhaustiva.
- Repositorio con cero descargas y cero likes: sin validación comunitaria que respalde su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-cypress1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Paper de LoRA referenciado: https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
