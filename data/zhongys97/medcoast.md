# zhongys97/medcoast

## Resumen

MedCoast PRM es una familia de modelos de recompensa de proceso (*process reward models*, PRM) de tipo pairwise, desarrollada por el usuario zhongys97, especializada en puntuar cadenas de razonamiento parciales en preguntas y respuestas de ámbito médico. Se obtiene mediante *fine-tuning* supervisado del encoder `answerdotai/ModernBERT-base`, por lo que no es un modelo generativo: su función es emitir una puntuación de calidad sobre un paso de razonamiento dado un contexto, lo que permite reordenar o filtrar trayectorias intermedias generadas por un LLM de razonamiento médico.

El modelo es relevante porque los PRM se han consolidado como una pieza clave en pipelines de *test-time search* y verificación de razonamiento, y la mayoría de PRM públicos se centran en matemáticas y código. MedCoast PRM cubre el dominio médico, donde la verificación de pasos intermedios es especialmente sensible. El repositorio incluye nueve checkpoints entrenados con distintos hiperparámetros de similitud (*dsim*) y peso del término de regularización (*a*), cada uno con su precisión pairwise de validación publicada.

La limitación estructural principal es la ventana de entrada, capada a 2048 tokens, y el hecho de que los pesos se distribuyen como ficheros `.pt` (PyTorch) con un `state_dict` en fp32 y su configuración, no como safetensors ni GGUF, lo que obliga a usar el código propio del autor para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) adaptado como process reward model pairwise |
| Parametros totales | no disponible (heredados de ModernBERT-base, no confirmados en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (entrada capada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | no disponibles (dominio médico; idioma de entrenamiento no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (diccionario con `model_state` en fp32 y `config`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia BERT modernizada, y se adapta a una tarea de recompensa de proceso pairwise: dados un contexto y una cadena de razonamiento parcial, el modelo emite una puntuación que permite comparar pares de trayectorias. La model card no detalla la cabeza de clasificación ni la función de pérdida exacta, solo el uso previsto a través de la clase `PRMScorer` del repositorio de código del autor.

El entrenamiento se articula en torno a dos hiperparámetros que dan nombre a los checkpoints: `dsim` (valores 0.75, 0.8 y 0.85) y `a` (valores 0.0, 0.5 y 1.0), generando una rejilla de nueve combinaciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset médico, ni si hubo etapas de RLHF o DPO. Los checkpoints se declaran explícitamente como de solo inferencia.

## Capacidades

- Puntuación de cadenas de razonamiento parciales en preguntas médicas (evaluación paso a paso).
- Comparación pairwise de trayectorias de razonamiento para reordenar candidatos generados por un LLM.
- Verificación de pasos intermedios en pipelines de *test-time search* (por ejemplo, beam search sobre razonamientos).
- Filtrado de datos sintéticos de razonamiento médico antes de usarlos en entrenamiento.
- No genera texto: es un modelo de scoring, no un LLM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step autónomo por sí mismo (es un componente de verificación dentro de un agente mayor).
- Capacidades multilingües: no declaradas.
- Capacidades especiales: ninguna más allá del scoring pairwise; sin visión ni audio.

## Casos de uso

- Verificación de razonamiento médico en producción: dado un LLM que genera cadenas de razonamiento para preguntas clínicas, MedCoast PRM puntúa cada paso y permite descartar trayectorias con pasos débiles antes de mostrar la respuesta final al usuario.
- Reordenación de candidatos (*best-of-N*): generar N respuestas con un LLM médico y usar el PRM para seleccionar la trayectoria con mayor puntuación pairwise, mejorando la fiabilidad sin reentrenar el generador.
- Búsqueda guiada en árbol (*tree search*): integrar el scorer como función de valor en algoritmos tipo MCTS o beam search sobre cadenas de razonamiento de hasta 2048 tokens.
- Curación de datasets de razonamiento médico: filtrar trazas sintéticas generadas por modelos grandes antes de usarlas en *fine-tuning* de modelos más pequeños, usando la precisión pairwise del checkpoint como criterio de selección.
- Evaluación automática de asistentes clínicos: usar el PRM como métrica complementaria (junto a exactitud final) para medir la calidad del proceso de razonamiento, no solo del resultado.
- Investigación en PRM: la rejilla de nueve checkpoints con distintos `dsim` y `a` permite estudiar el efecto de estos hiperparámetros en la precisión pairwise (rango observado de 0,5101 a 0,6093) sin reentrenar.

## Benchmarks y rendimiento

Los únicos datos publicados son las precisiones pairwise de validación de cada checkpoint:

| Checkpoint | dsim | a | Precision pairwise (val) |
|---|---|---|---|
| `medcoast_prm_dsim0.75_a0.0.pt` | 0.75 | 0.0 | 0.5995 |
| `medcoast_prm_dsim0.75_a0.5.pt` | 0.75 | 0.5 | 0.5757 |
| `medcoast_prm_dsim0.75_a1.0.pt` | 0.75 | 1.0 | 0.5225 |
| `medcoast_prm_dsim0.8_a0.0.pt` | 0.8 | 0.0 | 0.6035 |
| `medcoast_prm_dsim0.8_a0.5.pt` | 0.8 | 0.5 | 0.5590 |
| `medcoast_prm_dsim0.8_a1.0.pt` | 0.8 | 1.0 | 0.5143 |
| `medcoast_prm_dsim0.85_a0.0.pt` | 0.85 | 0.0 | 0.6093 |
| `medcoast_prm_dsim0.85_a0.5.pt` | 0.85 | 0.5 | 0.5411 |
| `medcoast_prm_dsim0.85_a1.0.pt` | 0.85 | 1.0 | 0.5101 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. La mejor precisión pairwise (0,6093) corresponde a `dsim=0.85`, `a=0.0`; en todos los casos, aumentar `a` degrada la precisión.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al derivar de ModernBERT-base y distribuirse en fp32, la huella es la del encoder base más la cabeza de scoring. El repositorio completo ocupa 6,0 GB, pero un único checkpoint es sustancialmente menor.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el encoder base en fp32; una RTX 4090 (24 GB) o A100/H100 son holgadas para inferencia de un solo checkpoint.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8-16 GB, aunque el dato exacto no está confirmado en la model card.
- Opciones de despliegue: el autor solo documenta el uso mediante `PRMScorer` del repositorio de código (`model/prm_scorer.py`) y `hf_hub_download`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF ni safetensors, estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedCoast PRM | PRM pairwise médico (encoder) | no disponible (base ModernBERT-base) | 2048 | Apache 2.0 | Pesos `.pt` en HF, código propio |
| PRM matemáticos públicos (p. ej. familias basadas en Mistral/Llama) | PRM de dominio matemático | variable | variable | variable | safetensors en HF |
| Verificadores LLM-as-judge genéricos | Scoring por generación | miles de millones | 8k-128k | variable | APIs o pesos abiertos |

No se dispone de datos de benchmarks comparativos directos con otros PRM en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Entrada capada a 2048 tokens: razonamientos médicos largos deben truncarse o dividirse, lo que puede perder contexto clínico relevante.
- Precisión pairwise modesta: el mejor checkpoint alcanza 0,6093, apenas por encima del azar (0,5); no es un verificador de alta fiabilidad para uso clínico.
- No es un modelo generativo: no puede usarse como chatbot ni como asistente médico por sí mismo.
- Dominio restringido a razonamiento médico; su comportamiento fuera de ese dominio no está documentado.
- Idioma de entrenamiento no declarado; el rendimiento en castellano es desconocido.
- Formato de pesos no estándar (`.pt` con `state_dict` fp32): requiere el código del autor, lo que dificulta la integración con stacks de inferencia habituales.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de scoring médico, cualquier aplicación clínica exige validación regulatoria y supervisión humana independiente.
- Riesgo de sesgos: no documentado; al entrenarse sobre datos médicos no especificados, puede heredar sesgos de esos datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el scorer puede asignar puntuaciones altas a razonamientos plausibles pero incorrectos.
- Repositorio con 0 descargas y 1 like: ecosistema mínimo, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhongys97/medcoast
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Repositorio de código del autor (`model/prm_scorer.py`): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
