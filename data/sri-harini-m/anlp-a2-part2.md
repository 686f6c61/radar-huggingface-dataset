# sri-harini-m/anlp-a2-part2

## Resumen

`sri-harini-m/anlp-a2-part2` es un artefacto de investigación académica publicado en Hugging Face por sri-harini-m (usuario asociado a IIIT Hyderabad, a juzgar por el proyecto de WandB). No es un modelo de propósito general ni un lanzamiento de producto: es el conjunto de checkpoints resultantes de la segunda parte de un trabajo de la asignatura ANLP (Advanced Natural Language Processing), en el que se pre-entrena el mismo transformer decoder-only denso desde cero, una pasada completa sobre el corpus `browndw/human-ai-parallel-corpus`, una vez por cada optimizador evaluado.

El objetivo del artefacto es comparar el comportamiento de cinco optimizadores implementados desde cero como subclases de `torch.optim.Optimizer`: AdamW como referencia, NAdamW con reducción de varianza, Lion (eficiente en memoria), Muon (basado en matrices) y Sophia-G (basado en Hessiano, como bonus). Cada carpeta del repositorio contiene el checkpoint final de su correspondiente ejecución, con pesos en formato `.pt` de PyTorch.

Su relevancia es, por tanto, metodológica y educativa: ofrece un punto de comparación controlado entre optimizadores bajo idéntico presupuesto de entrenamiento y datos, con registros públicos en WandB. No debe tratarse como un modelo listo para producción: el tamaño del repositorio (2,5 GB) corresponde a los cinco checkpoints agregados, no a un único modelo grande, y la model card no documenta arquitectura detallada, número de parámetros ni configuración del tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (pre-entrenado desde cero) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en `float` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints de PyTorch con `model` y `model_cfg`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, definido en el código del repositorio de la asignatura mediante `TransformerConfig` y `DecoderOnlyTransformer` (módulos `src.models.config` y `src.models.transformer`). La model card no especifica número de capas, dimensión oculta, cabezas de atención ni tamaño de vocabulario; esa información queda codificada únicamente en el diccionario `model_cfg` guardado dentro de cada checkpoint.

El entrenamiento consiste en una única pasada sobre el corpus `browndw/human-ai-parallel-corpus`, repetida cinco veces con idéntica configuración salvo el optimizador. Todos los optimizadores están implementados desde cero. Los resultados reportados por el autor son los siguientes:

| Optimizador | Carpeta | Peak lr | Loss de validación final | BLEU de test final |
|---|---|---|---|---|
| AdamW (referencia) | `adamw/` | 1,0e-03 | 3,4255 | 0,70 |
| NAdamW (reducción de varianza) | `nadamw/` | 1,0e-03 | 3,3945 | 0,69 |
| Lion (eficiente en memoria) | `lion/` | 2,0e-04 | 3,7038 | 0,57 |
| Muon (basado en matrices) | `muon/` | 4,0e-03 | 3,3086 | 0,77 |
| Sophia-G (Hessiano, bonus) | `sophia/` | 3,0e-04 | 3,8481 | 0,50 |

No se documentan técnicas de alineación (RLHF, DPO), decodificación especulativa ni innovaciones de atención. La carga de un checkpoint requiere el repositorio de código de la asignatura, ya que las clases del modelo no se distribuyen en Hugging Face.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only entrenado desde cero sobre un corpus paralelo humano-IA.
- Capacidad de traducción o generación condicionada limitada, dado que el corpus de entrenamiento es paralelo y la métrica reportada es BLEU.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- El modelo constituye principalmente un banco de pruebas de optimizadores, no un asistente instruido.

## Casos de uso

- Estudio comparativo de optimizadores: cargar los cinco checkpoints y reproducir las curvas de loss y BLEU para analizar la estabilidad de AdamW, NAdamW, Lion, Muon y Sophia-G bajo un mismo presupuesto de datos.
- Docencia e investigación en entrenamiento desde cero: usar el pipeline (`TransformerConfig`, `DecoderOnlyTransformer`) como plantilla reproducible para experimentos de pre-entrenamiento a pequeña escala.
- Validación de implementaciones propias de optimizadores: contrastar una implementación de Muon o Lion contra la del autor usando los logs públicos de WandB como referencia.
- Análisis de eficiencia de memoria: comparar el consumo de Lion frente a AdamW en el mismo modelo y corpus, ya que Lion está etiquetado como eficiente en memoria.
- Experimentos de generación sobre corpus paralelo: evaluar la calidad de las salidas del checkpoint Muon (el de mejor BLEU, 0,77) en tareas de correspondencia humano-IA.
- Reproducibilidad de resultados académicos: descargar `muon/final.pt` o `adamw/final.pt` y verificar las cifras de validación reportadas antes de reutilizar el código en otros proyectos.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card (loss de validación y BLEU de test por optimizador), ya recogidos en la sección de arquitectura y entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño real del modelo, que no se documenta. El repositorio completo ocupa 2,5 GB repartidos entre cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponibles. Dado el carácter académico y el presupuesto de una sola pasada sobre un corpus, es plausible que quepa en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `load_state_dict`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos en safetensors o GGUF complica esos flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No procede una comparativa con modelos de propósito general: este artefacto es un conjunto de checkpoints de un experimento docente, no un modelo publicado con model card de producto. La comparación relevante es interna, entre los cinco optimizadores, y está recogida en la tabla de la sección de arquitectura y entrenamiento. Frente a alternativas como modelos decoder-only pequeños de uso general, no hay datos de parámetros, contexto ni licencia que permitan una comparación rigurosa: no disponible.

## Limitaciones y advertencias

- No es un modelo para producción: es un artefacto de una asignatura, sin licencia declarada ni idiomas declarados.
- La licencia no está especificada, por lo que no puede asumirse permiso de uso comercial.
- El entrenamiento es de una sola pasada sobre un corpus concreto; la perplejidad y el BLEU reportados son bajos y no indican calidad conversacional.
- No hay información sobre sesgos del corpus `browndw/human-ai-parallel-corpus` ni sobre filtrado de datos.
- Riesgo de alucinación y de generación incoherente alto, dado el escaso presupuesto de entrenamiento y la ausencia de alineación.
- La carga requiere el repositorio de código de la asignatura (`src.models`); los checkpoints no son autocontenidos ni compatibles con `transformers` de Hugging Face.
- Los pesos están en `.pt`, formato que requiere `torch.load` con `map_location` y que no se integra directamente con motores de inferencia optimizados.
- No se documentan límites de contexto ni comportamiento multilingüe, por lo que cualquier uso fuera del corpus de entrenamiento es especulativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sri-harini-m/anlp-a2-part2
- Carpeta AdamW: https://huggingface.co/sri-harini-m/anlp-a2-part2/tree/main/adamw
- Carpeta NAdamW: https://huggingface.co/sri-harini-m/anlp-a2-part2/tree/main/nadamw
- Carpeta Lion: https://huggingface.co/sri-harini-m/anlp-a2-part2/tree/main/lion
- Carpeta Muon: https://huggingface.co/sri-harini-m/anlp-a2-part2/tree/main/muon
- Carpeta Sophia-G: https://huggingface.co/sri-harini-m/anlp-a2-part2/tree/main/sophia
- Registros de entrenamiento en WandB: https://wandb.ai/sriharini-m-iiit-hyderabad/anlp-assignment-2
- Corpus de entrenamiento: https://huggingface.co/datasets/browndw/human-ai-parallel-corpus
