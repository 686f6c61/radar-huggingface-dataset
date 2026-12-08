# vital-ar/adversarial-physics-solver-e3-canonical-llm-lora

## Resumen

El modelo `adversarial-physics-solver-e3-canonical-llm-lora` es un adaptador LoRA desarrollado por el usuario `vital-ar` sobre el modelo base `CohereLabs/tiny-aya-global` (3.350 millones de parametros en FP16). Forma parte del proyecto Adversarial Physics Solver-Verifier, concretamente de la pista "Track 1: Data-Scarce University Physics", y esta especializado en resolver problemas de fisica universitaria en un unico turno, produciendo derivaciones paso a paso con ecuaciones gobernantes, sustituciones algebraicas, unidades del SI y una respuesta final prefijada con `ANSWER:`.

El adaptador se entreno mediante SFT (supervised fine-tuning) con la libreria `AlignTune` (version 0.1.32) sobre un dataset de 681 ejemplos curado con el pipeline `CuratorKIT`, que aplica compuertas de calidad basadas en `SchemaGate`, `RewardGate >= 0.82`, `HallucinationGate >= 0.85` y `DiversityGate >= 0.82`, ademas de un `RewardRefiner` de recuperacion. Los datos provienen de Crowell Open Textbooks (CC BY-SA 4.0) y de semillas de `YimengChen/PhysGym` (CC0-1.0), con dominios que cubren mecanica (385 ejemplos), electromagnetismo (150), fisica moderna (64), relatividad (36), optica (24) y termodinamica (22).

La relevancia del modelo reside en su enfoque de bajo coste (adaptador de 0.1 GB) para un dominio cientifico tecnico con escasez de datos de alta calidad, aplicando filtrado por compuertas de recompensa y alucinacion. Su licencia CC BY-NC 4.0 restringe el uso comercial, lo que limita su aplicacion en produccion fuera de entornos de investigacion o academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `CohereLabs/tiny-aya-global`) con adaptador LoRA |
| Parametros totales | 3.350 millones (modelo base en FP16); el adaptador LoRA ocupa 0.1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion segun la libreria empleada) |
| Idiomas soportados | Ingles (segun la model card; el resto de idiomas de `tiny-aya-global` no se han validado para este adaptador) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un modelo transformer decoder-only de 3.350 millones de parametros. El ajuste es un LoRA con rango `r=16`, `alpha=32`, entrenado con `AlignTune` (version 0.1.32) durante 172 pasos y 4 epocas (con un maximo configurado de 10), tasa de aprendizaje `2.0e-4`, `completion_only_loss=true` y semilla 42. La perdida final de entrenamiento reportada es de 0.6355 y se selecciono el checkpoint final.

El dataset de entrenamiento consta de 681 ejemplos filtrados para mantener una separacion estricta (distancia coseno MiniLM `< 0.80`) respecto a los splits limpios de evaluacion. La generacion y filtrado de datos se realizo exclusivamente con `CohereForAI/aya-expanse-8b`, mientras que el entrenamiento y la recoleccion de fallos usaron `CohereLabs/tiny-aya-global`. Las derivaciones se canonicalizaron en pasos `Step 1..10` para forzar una estructura de razonamiento consistente. No se reporta el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto especializada en resolucion de problemas de fisica universitaria en un unico turno.
- Razonamiento paso a paso estructurado en hasta 10 pasos logicos, con ecuaciones gobernantes y sustituciones algebraicas explicitas.
- Inclusión de unidades del SI y respuesta final formateada con el prefijo `ANSWER:`.
- Cobertura de dominios: mecanica, electromagnetismo, fisica moderna, relatividad, optica y termodinamica.
- Generacion de texto conversacional (pipeline `text-generation`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: solo se declara ingles; no se han validado otros idiomas.

## Casos de uso

- Asistencia en resolucion de problemas de fisica en entornos academicos: el modelo produce derivaciones paso a paso con ecuaciones y sustituciones, adecuado para generar soluciones de referencia en asignaturas universitarias de mecanica o electromagnetismo.
- Generacion de material docente: a partir de un enunciado, el adaptador devuelve una solucion estructurada en hasta 10 pasos que puede revisarse y adaptarse como ejemplo resuelto en apuntes o guias de estudio.
- Evaluacion de pipelines de curacion de datos cientificos: sirve como componente Solver dentro del esquema Adversarial Solver-Verifier del proyecto, permitiendo comparar la calidad de derivaciones generadas frente a un verificador.
- Investigacion en tecnicas de filtrado de datos: el adaptador documenta el uso de compuertas de recompensa, alucinacion y diversidad (`RewardGate`, `HallucinationGate`, `DiversityGate`), util para reproducir experimentos de curacion con modelos pequenos.
- Prototipado de tutores de fisica de bajo coste: al ser un adaptador de 0.1 GB sobre un modelo de 3.350 millones de parametros, puede desplegarse en hardware modesto para pruebas de concepto de asistencia educativa.
- Benchmarking de modelos pequenos en dominios cientificos con escasez de datos: el modelo permite medir la precision en un unico turno y la fidelidad de ecuaciones frente a alternativas de mayor tamano en el conjunto de evaluacion del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la version v1 no se evaluo por separado (fue sustituida por v2 y v3) y que el adaptador logra "la mejor precision limpia en un unico turno y fidelidad de ecuaciones en v2/v3", pero no se aportan cifras numericas de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 6.7 GB solo para pesos; con overhead de activaciones y cache KV se recomienda al menos 10-12 GB en FP16. En cuantizacion de 8 bits podria reducirse a unos 4-5 GB, y en 4 bits a unos 3 GB, aunque no se documentan cuantizaciones probadas para este adaptador.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 en consumer; RTX 4070 Ti (12 GB) o superiores para FP16 con contexto moderado.
- Cabe en GPU consumer: si, en GPUs con 12 GB o mas en FP16; en GPUs de 8 GB requeriria cuantizacion del modelo base.
- Opciones de despliegue: `transformers` + `peft` (como se documenta en la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-solver-e3-canonical-llm-lora` (este) | 3.350 M (base) + LoRA | no disponible | CC BY-NC 4.0 | Fisica universitaria, un turno | Hugging Face (43 descargas) |
| `CohereLabs/tiny-aya-global` (base) | 3.350 M | no disponible | no disponible en la informacion | Multilingue general | Hugging Face |
| `CohereForAI/aya-expanse-8b` | 8.000 M | no disponible | no disponible en la informacion | Multilingue general, usado como generador de datos | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Entrenado exclusivamente en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Dataset de entrenamiento muy reducido (681 ejemplos), lo que limita la generalizacion a problemas fuera de la distribucion de los dominios cubiertos.
- Riesgo de alucinacion en ecuaciones, constantes fisicas o unidades, a pesar del filtrado con `HallucinationGate >= 0.85` durante la curacion.
- Solo genera respuestas en un unico turno; no soporta conversaciones multi-turno ni tool calling.
- No se han publicado evaluaciones independientes ni benchmarks estandar, por lo que no es posible verificar las afirmaciones de la model card sobre precision y fidelidad de ecuaciones.
- La seleccion del checkpoint final (frente a checkpoints intermedios) puede no ser optima; no se documenta una busqueda sistematica de hiperparametros mas alla de la configuracion reportada.
- El adaptador requiere cargar el modelo base `CohereLabs/tiny-aya-global`, cuya licencia y terminos deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e3-canonical-llm-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e3-canonical-llm
- Dataset de semillas PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo generador de datos: https://huggingface.co/CohereForAI/aya-expanse-8b
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
