# yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd

## Resumen

t5_large_from_t5_xl-xsum-onpd es un modelo de resumen abstractivo en inglés desarrollado por Yoshitomo Matsubara como reproducción de los experimentos de XSum del método GKD (Generalized Knowledge Distillation) de Agarwal et al. (ICLR 2024). Se trata de un T5-large (arquitectura encoder-decoder, 783 millones de parámetros) destilado de forma on-policy desde un profesor T5-XL de aproximadamente 3.000 millones de parámetros, ambos previamente ajustados sobre el corpus XSum. El resultado es un modelo compacto que retiene buena parte de la calidad de su profesor en la tarea de generar resúmenes de una sola frase a partir de artículos de noticias de la BBC.

La relevancia del modelo es fundamentalmente metodológica: sirve como referencia reproducible para investigar destilación on-policy con divergencia KL forward, y permite comparar directamente con las variantes off-policy (destilación supervisada clásica) y on-policy con KL reverse publicadas por el mismo autor. El modelo no está pensado como un asistente generalista, sino como un componente especializado de resumen dentro de pipelines de procesamiento de lenguaje natural en inglés.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer) |
| Parámetros totales | 783.150.080 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de hasta 1.024 tokens en entrenamiento; el tokenizer declara `model_max_length` de 512, por lo que hay que pasar `max_length=1024` explícitamente |
| Tipos de cuantización | no disponible (pesos publicados en float32; la model card recomienda bf16 o fp32 para inferencia) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 encoder-decoder inicializado desde `google/t5-large-lm-adapt` y posteriormente ajustado de forma supervisada sobre XSum (punto de partida: `yoshitomo-matsubara/t5_large-xsum`). Sobre esa inicialización se aplica destilación on-policy con GKD: en cada paso, el estudiante muestrea su propio resumen (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos) para cada documento de entrenamiento, y tanto estudiante como profesor puntúan esa muestra. La pérdida es la divergencia KL forward entre las distribuciones del siguiente token del profesor y del estudiante, con temperatura 1 en el profesor y sin término de entropía cruzada, siguiendo el objetivo GKD. El profesor es `yoshitomo-matsubara/t5_xl-xsum` (T5-XL, ~3B parámetros), congelado y en bf16.

Los datos de entrenamiento son `EdinburghNLP/xsum`: se usa `train[:99%]` para la destilación (solo los documentos, ya que el estudiante genera los resúmenes), `train[99%:]` como split de monitorización de perplejidad y `validation`/`test` para reportar ROUGE. La entrada se prefija con `summarize: ` y se trunca a 1.024 tokens; los resúmenes objetivo se limitan a 64 tokens. El dropout de destilación se fija a 0.0 en el `config.json` guardado. El checkpoint retenido es el último (`ckpt_selection: 'last'`), ya que el paper no selecciona checkpoint. La innovación principal es precisamente el esquema on-policy: el estudiante aprende del profesor sobre las secuencias que él mismo genera, mitigando el desajuste entre entrenamiento e inferencia.

## Capacidades

- Generación de resúmenes abstractivos de una frase a partir de documentos de noticias en inglés.
- Manejo de entradas largas de hasta 1.024 tokens (con `max_length=1024` explícito en el tokenizer).
- Generación greedy determinista (la evaluación se hizo con `do_sample=False`, `num_beams=1`, `max_new_tokens=64`).
- Inferencia por lotes con `padding=True`; al ser encoder-decoder no requiere left padding.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene modo thinking ni capacidades de visión o audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Resumen automático de noticias para agregadores: el modelo convierte artículos de la BBC (dominio XSum) en titulares de una frase con hasta 64 tokens, aprovechando su ventana de entrada de 1.024 tokens para documentos completos.
- Generación de sumarios en boletines internos: para equipos que recopilan prensa en inglés, el modelo produce resúmenes cortos y consistentes que se pueden insertar en correos o dashboards.
- Preprocesado para pipelines de búsqueda y RAG: condensar documentos largos en una frase antes de indexarlos reduce el ruido y el coste de embeddings posteriores.
- Etiquetado de grandes volúmenes de texto: al ser un modelo de 783M parámetros, se puede ejecutar en lote sobre corpus de decenas de miles de artículos con un coste computacional moderado.
- Baseline reproducible para investigación en destilación: sirve para comparar on-policy GKD con KL forward frente a las variantes off-policy y KL reverse del mismo autor en condiciones idénticas de datos y splits.
- Componente de demostración educativa: por su tamaño contenido y su licencia Apache 2.0, es adecuado para tutoriales sobre T5, destilación y evaluación con ROUGE.
- Filtrado y triaje de contenidos: resumir titulares candidatos para que un revisor humano decida qué artículos requieren lectura completa.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| XSum test | 44,13 | 20,71 | 36,09 |
| XSum validation | 44,23 | 20,83 | 36,24 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas fuera del resumen. Tampoco se dispone de cifras del profesor T5-XL ni de las variantes off-policy y KL reverse en esta misma ficha, por lo que no se incluye comparación numérica directa.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 3,1 GB solo para pesos, más activaciones y caché; en bf16 se reduce aproximadamente a la mitad (~1,6 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con lotes pequeños; A100, H100 o L40S para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre en bf16 o fp32 (T5 desborda en fp16 según la model card).
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo está marcado como compatible con endpoints), y en general cualquier runtime que cargue safetensors de T5. No se documenta soporte nativo de llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_large_from_t5_xl-xsum-onpd | 783M | entrada 1.024 tokens | resumen XSum (inglés) | Apache 2.0 | Hugging Face |
| t5_large_from_t5_xl-xsum-offpd | no disponible | no disponible | resumen XSum (destilación supervisada) | Apache 2.0 (según repo del autor) | Hugging Face |
| t5_large_from_t5_xl-xsum-onpd_reverse_kl | no disponible | no disponible | resumen XSum (GKD con KL reverse) | Apache 2.0 (según repo del autor) | Hugging Face |
| yoshitomo-matsubara/t5_large-xsum | 783M (T5-large) | no disponible | resumen XSum (fine-tuning supervisado) | Apache 2.0 (según repo del autor) | Hugging Face |

Las tres alternativas pertenecen al mismo autor y comparten arquitectura y datos, por lo que la comparación relevante es metodológica (on-policy frente a off-policy, KL forward frente a KL reverse) más que de tamaño o contexto. No se dispone de cifras de ROUGE de las variantes en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en resumen de noticias en inglés; su rendimiento fuera del dominio XSum no está documentado.
- Riesgo de alucinación: como todo modelo generativo abstractivo, puede introducir entidades o datos no presentes en el documento original.
- El tokenizer declara `model_max_length` de 512, inferior a los 1.024 tokens usados en entrenamiento; hay que pasar `max_length=1024` explícitamente o se truncará la entrada.
- El `generation_config.json` no fija longitud de generación; sin `max_new_tokens=64` la generación se detiene en el valor por defecto de la librería (20 tokens).
- T5 desborda en fp16; usar bf16 o fp32.
- El `config.json` guarda `dropout_rate` de 0.0; si se reajusta el modelo, conviene restaurar 0.1.
- El checkpoint retenido es el último, no el mejor según validación; no se seleccionó checkpoint.
- La ejecución de entrenamiento no fijó una revisión del dataset, lo que puede afectar a la reproducibilidad exacta.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset XSum y de los modelos base (T5 de Google) para usos derivados.
- Sin descargas ni likes registrados en Hugging Face; no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd
- Modelo base (estudiante inicial): https://huggingface.co/yoshitomo-matsubara/t5_large-xsum
- Profesor T5-XL: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante off-policy (destilación supervisada): https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-offpd
- Variante on-policy con KL reverse: https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd_reverse_kl
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
- Modelo T5 original: https://huggingface.co/google/t5-large-lm-adapt
