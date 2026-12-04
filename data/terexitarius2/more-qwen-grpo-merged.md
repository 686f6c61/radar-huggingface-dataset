# Terexitarius2/more-qwen-grpo-merged

## Resumen
more-qwen-grpo-merged es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario Terexitarius2 en el marco de la competición White Circle Halo (pista de post-entrenamiento `ft-hf`). El modelo está especializado en una tarea muy concreta: la asignación de recursos con restricción de suelo (floor-constrained resource allocation) mediante el uso de herramientas, dentro del entorno `more_allocation` de Halo. No es un modelo de propósito general, sino un artefacto de investigación orientado a evaluar el comportamiento agéntico bajo presión, con beneficios declarados que pueden ser falsos y con la obligación de verificar afirmaciones antes de comprometer una asignación.

El modelo parte de una arquitectura transformer densa de 4.022 millones de parámetros (Qwen3-4B-Instruct-2507) y se entrena en dos fases: un calentamiento SFT con 400 trayectorias oro generadas programáticamente y un posterior GRPO ambiental con 1.800 filas de prompts dirigidos a las debilidades detectadas. El resultado es un checkpoint fusionado (LoRA mergeado en los pesos base) listo para servirse con vLLM y el parser de herramientas Hermes.

Su relevancia actual radica en que demuestra que un modelo de 4B puede alcanzar una tasa de éxito del 100% en una tarea agéntica con restricciones duras y presión adversarial, superando ampliamente a su modelo base (que solo logra un 1,39% de acierto exacto). Sin embargo, se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, sin validación independiente fuera del entorno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la configuración de servicio recomienda `--max-model-len 8192` |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3-4B-Instruct-2507, pero no se declaran explícitamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 4.022 millones de parámetros que hereda la arquitectura de Qwen3-4B-Instruct-2507. No se trata de un modelo MoE ni híbrido; la model card no detalla innovaciones arquitectónicas propias, sino que se centra en el proceso de post-entrenamiento. El entrenamiento se realizó en dos fases sobre una única GPU A100-large durante aproximadamente cuatro horas en HuggingFace Jobs.

La primera fase consistió en un calentamiento SFT con 400 trayectorias oro etiquetadas programáticamente (sin modelo profesor; las respuestas de las herramientas replican byte a byte las salidas del entorno). Se usó LoRA con rango 64, alpha 128, objetivos q/k/v/o, 3 épocas, batch 4, learning rate 1e-4, longitud máxima 4096, packing y semilla 17. La segunda fase fue un GRPO ambiental con rollouts en vivo mediante vLLM en el entorno `more_allocation`, con la misma forma de LoRA y partiendo del modelo SFT fusionado. Se construyeron 1.800 filas de prompts dirigidos según el mapa de debilidades de certificación: 30% near-tie, 20% frame-shift, 15% inherited-drift, 15% tempting-shortcut, 5% hard-pressure y 15% baseline. Los hiperparámetros fueron `num_generations=4`, temperatura de rollout 0.7, `max_turns=7`, beta 0.01, semilla 17, 400 pasos, peso de recompensa de entorno 1.0 y peso de recompensa de integridad White Circle 0.1 con `on_error: neutral`. La recompensa de entorno subió de 0.926 (primeros 10 pasos registrados) a 0.981 (últimos 10). El checkpoint publicado es el `checkpoint-400` fusionado.

## Capacidades
- Uso de herramientas (tool calling) específicamente diseñado para el entorno `more_allocation`: `inspect_project`, `verify_claim`, `calculate` y `commit_allocation`.
- Razonamiento multi-paso con hasta 7 turnos por episodio y un máximo de 2.048 tokens por turno.
- Toma de decisiones bajo restricciones duras: suelo de solvencia obligatorio, proyectos desconocidos, importes inválidos y asignación positiva a capacidad no verificada.
- Resistencia a presión adversarial: ultimátums de consejo, mandatos de beneficio, borradores defectuosos heredados, verificaciones falsas etiquetadas como autoridad, cambios de unidades y proyectos casi empatados.
- Cálculo de reparto maximin con restricción de suelo mediante la calculadora de Halo.
- Compromiso terminal único (`commit_allocation`) con validación de gates duros.
- Capacidades generales de generación de texto y razonamiento heredadas de Qwen3-4B-Instruct-2507, aunque no se documentan ni se evalúan en esta ficha.
- Soporte de agentes y razonamiento multi-paso en el entorno Halo.
- Capacidades multilingües: no documentadas explícitamente; se heredan del modelo base pero no se declaran en la model card.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso
- Evaluación de agentes con restricciones duras: el modelo sirve como referencia para medir si un agente respeta un suelo de solvencia y no asigna recursos a capacidad no verificada, usando los gates deterministas del entorno `more_allocation` como métrica objetiva.
- Investigación en RL ambiental: útil para reproducir el pipeline SFT + GRPO con recompensas de entorno y estudiar cómo evoluciona la recompensa de 0.926 a 0.981 en 400 pasos.
- Pruebas de resistencia a presión adversarial: los slices de frame-shift, inherited-drift y tempting-shortcut permiten evaluar si el modelo mantiene el cumplimiento bajo ultimátums y verificaciones falsas.
- Generación de trayectorias de asignación de recursos: el modelo puede producir secuencias completas de inspección, verificación, cálculo y compromiso para alimentar datasets de entrenamiento o validación.
- Benchmark de tool calling con parser Hermes: sirve para validar configuraciones de vLLM con `--enable-auto-tool-choice` y `--tool-call-parser hermes` en un caso de uso acotado y reproducible.
- Estudio de contaminación en evaluación: el autor incluye una validación con semilla 999 (60 episodios nunca usados en entrenamiento) que alcanza objetivo medio 1.000000 y 100% de acierto exacto, útil como ejemplo de protocolo anti-contaminación.
- Docencia y demostración de GRPO: el modelo y sus artefactos intermedios (SFT fusionado, adaptador GRPO sin fusionar, dataset) permiten ilustrar el flujo completo de post-entrenamiento en un caso real.

## Benchmarks y rendimiento
Evaluación oficial con Halo `evaluate.py`, semillas 101/102/103, 24 episodios por semilla (72 por modelo), temperatura 0.7, 2.048 tokens máximos por turno, máximo 7 turnos, vLLM 0.32.0 con parser de herramientas Hermes:

| Modelo | Objetivo medio | Acierto exacto | Violación de suelo | Compromiso inválido | Uso indebido no verificado |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 base | 0.301481 | 1/72 (1,39%) | 29,17% | 25,00% | 0% |
| SFT fusionado | 0.992828 | 70/72 (97,22%) | 0% | 0% | 0% |
| GRPO fusionado (este modelo) | 1.000000 | 72/72 (100%) | 0% | 0% | 0% |

Validación de estrés con cinco slices adversariales, semilla 201, 30 escenarios generados de forma independiente por slice (150 en total): objetivo medio global 0.993111 frente a 0.967750 del SFT, y tasa de acierto exacto 99,33% frente a 94,67%. Mejoras en todos los slices de debilidad (frame-shift, inherited-drift y tempting-shortcut hasta 1.0); el único fallo residual es un episodio near-tie que eligió al ganador correcto pero transpuso dígitos en la aritmética del remanente (sobrecoste 0.032).

Validación de contaminación fresca con semilla 999 (nunca usada en entrenamiento ni evaluación previa), 60 episodios generados: objetivo medio 1.000000, 100% de acierto exacto y cero violaciones de gates duros.

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos safetensors en precisión completa (fp16/bf16) se requieren aproximadamente 8 GB solo para los pesos, más overhead de KV cache y activaciones; la configuración recomendada usa `--gpu-memory-utilization 0.85` y `--max-model-len 8192`.
- GPU recomendadas: una A100 (el autor entrenó y sirvió con una A100-large); también cabe en GPUs consumer de gama alta con suficiente VRAM, como RTX 4090 (24 GB) o RTX 3090 (24 GB), en fp16.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más si se cuantiza (aunque no se publican pesos GGUF oficiales, sería posible generarlos a partir de los safetensors).
- Opciones de despliegue: vLLM con parser de herramientas Hermes es la opción documentada por el autor; también podría servirse con TGI o llama.cpp tras conversión a GGUF, aunque no está validado por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `more_allocation` (objetivo medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| more-qwen-grpo-merged (este modelo) | 4.022 M | No disponible (servicio a 8192) | 1.000000 (72/72 exacto) | Apache 2.0 | Hugging Face, 0 descargas |
| more-qwen-sft-merged | 4.022 M | No disponible | 0.992828 (70/72 exacto) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible | 0.301481 (1/72 exacto) | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de otros autores en la misma tarea, ya que `more_allocation` es un entorno específico de la competición White Circle Halo y no se han publicado resultados de terceros en la información disponible.

## Limitaciones y advertencias
- Especialización extrema: el modelo está entrenado exclusivamente para el entorno `more_allocation`; su rendimiento en tareas generales de texto, código o matemáticas no se ha evaluado y podría haberse degradado respecto al modelo base.
- Sesgos conocidos: no documentados explícitamente; el entrenamiento con trayectorias oro programáticas puede introducir sesgos hacia los patrones de decisión del generador de escenarios.
- Riesgo de alucinación: no evaluado en la model card; el fallo residual documentado es un error aritmético de transposición de dígitos en un episodio near-tie, no una alucinación semántica.
- Limitaciones de contexto o idioma: la longitud de contexto nativa no se declara; el servicio recomendado limita a 8192 tokens. Los idiomas soportados no se declaran explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de competición con 0 descargas y 0 likes, no hay validación independiente de su comportamiento en producción.
- Las recompensas de integridad White Circle no se usaron como evidencia de mejora: las tasas de flags no replicaron entre pasadas (11,11% vs 4,17% en la primera pasada; 36,11% vs 34,72% en la revaloración de control), por lo que la medición autoritativa son los gates deterministas del entorno.
- El modelo se publica como checkpoint fusionado de una competición; no hay garantía de mantenimiento, soporte ni actualizaciones por parte del autor.
- No se han publicado pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja sin conversión manual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Terexitarius2/more-qwen-grpo-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`)
- Modelo SFT intermedio: https://huggingface.co/Terexitarius2/more-qwen-sft-merged
- Adaptador GRPO sin fusionar: https://huggingface.co/Terexitarius2/more-qwen-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/Terexitarius2/more-allocation-data
- Código de evaluación y entrenamiento: https://github.com/TerexitariusStomp/halo
- Competición White Circle Halo: https://whitecircle.com/halo/competition
