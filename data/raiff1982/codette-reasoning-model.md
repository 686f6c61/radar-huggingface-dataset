# Raiff1982/Codette-reasoning-model

## Resumen

Codette-reasoning-model es un ajuste fino orientado al razonamiento construido sobre Meta Llama 3.1 8B Instruct, publicado por Jonathan Harrison (usuario Raiff1982, Raiff's Bits LLC) en Hugging Face con licencia MIT. El modelo forma parte del marco Codette, una arquitectura de orquestacion que enruta consultas a traves de nueve adaptadores de perspectiva (Newton analitico, DaVinci creativo, Empatia, Filosofia, Quantum probabilistico, Conciencia metacognitiva, Multi-Perspectiva, Sistemas de Arquitectura y Orquestador) y combina sus salidas en una respuesta sintetizada con trazabilidad de evidencia y diagnosticos de ejecucion.

El objetivo declarado es preservar el desacuerdo justificado, revisar conclusiones cuando cambia la evidencia y exponer si los controles realmente se ejecutaron. Incluye mecanismos como RC+ξ (Recursive Convergence and Epistemic Tension), memoria persistente Cocoon con validacion y procedencia, un reasoning forge, el Nexus Signal Engine, enrutado consciente del sustrato y evaluacion etica AEGIS. Su relevancia actual es academica: sirve para investigar razonamiento multiperspectiva y sistemas de soporte de decisiones conscientes de la evidencia, aunque sus resultados son limitados y el propio autor documenta resultados negativos en preguntas cientificas dificiles.

El tamano se corresponde con un modelo de 8B parametros base (Llama 3.1 8B Instruct), adaptado mediante LoRA/QLoRA. La ventana de contexto, la cuantizacion disponible y los idiomas soportados no se detallan en la informacion proporcionada mas alla del ingles como idioma principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base Meta Llama 3.1 8B Instruct) con adaptadores LoRA/QLoRA |
| Parametros totales | Aproximadamente 8B (segun modelo base Llama 3.1 8B Instruct; no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M citado para el base; adaptadores behavioral-gguf en f16 (que en realidad es f16 GGUF para LoRA); no se detalla el conjunto completo |
| Idiomas soportados | Ingles (idioma principal documentado) |
| Licencia | MIT |
| Formato de pesos | GGUF (runtime local documentado); LoRA adapters en GGUF f16; formatos adicionales no disponibles |

## Arquitectura y entrenamiento

El repositorio cubre un ajuste fino de Meta Llama 3.1 8B Instruct mediante entrenamiento parametro-eficiente LoRA/QLoRA. El marco Codette no esta ligado a una unica familia de modelos: separa la inferencia del modelo de lenguaje de la orquestacion, la memoria, la gestion de evidencia, la gobernanza y la seleccion metacognitiva de estrategias. La arquitectura documentada incluye nueve adaptadores de perspectiva con nombre (Newton, DaVinci, Empatia, Filosofia, Quantum, Conciencia, Multi-Perspectiva, Sistemas de Arquitectura y Orquestador), ademas de adaptadores funcionales y experimentales como seguimiento de restricciones y variantes STaR, que se mantienen separados de los nueve anteriores. Se menciona un adaptador LoRA Qwen4-35B-A3B como experimento independiente cuyos resultados no deben atribuirse a esta release basada en Llama.

El entrenamiento se apoya en los datasets Raiff1982/codette_training y Raiff1982/codette-training-data (composicion, numero de tokens, uso de RLHF/DPO: no disponible). El marco incorpora RC+ξ con supuestos matematicos explicitos, memoria Cocoon con validacion y procedencia, un reasoning forge, el Nexus Signal Engine, enrutado consciente del sustrato y evaluacion etica AEGIS. En el benchmark arquitectonico de mayo de 2026, 17 tareas en seis categorias dieron una puntuacion compuesta media de 0.744 para el Codette completo frente a 0.357 de una linea base de perspectiva unica, una mejora relativa del 108.8 % en esa metrica compuesta (no en exactitud factual). Posteriormente se documentaron limitaciones y resultados negativos en preguntas cientificas dificiles. Nota: cargar un adaptador LoRA individual no activa la memoria, el enrutado, la gobernanza ni la validacion del marco.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Enrutado multi-perspectiva a traves de nueve adaptadores de perspectiva con sintesis posterior.
- Razonamiento probabilistico (adaptador Quantum) y reflexion metacognitiva (adaptador Conciencia).
- Memoria persistente con validacion y trazabilidad de procedencia (marco Cocoon).
- Trazabilidad y diagnosticos de runtime: exposicion de si los controles se ejecutaron.
- Preservacion del desacuerdo justificado y revision de conclusiones ante nueva evidencia.
- Evaluacion etica mediante AEGIS.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles como caracteristica confirmada del checkpoint.
- Capacidades multilingues: limitadas al ingles documentado.
- Modo thinking / etiquetas think: no disponible.
- Vision / audio: no disponible.

## Casos de uso

- Investigacion en razonamiento multiperspectiva: sirve para estudiar como difieren y convergen distintas estrategias cognitivas sobre una misma consulta; los adaptadores y el orquestador permiten aislar cada perspectiva y comparar resultados.
- Soporte de decisiones consciente de evidencia: el modelo puede plantear supuestos, compensaciones y criterios de prueba para comparar dos enfoques tecnicos, con trazabilidad de que comprobaciones se ejecutaron (como muestra el cliente Python de la documentacion sobre reducir uso de memoria).
- Evaluacion de arquitecturas cognitivas: util para disenar experimentos controlados sobre memoria, autocorreccion y revision de estrategia, porque el marco separa inferencia de orquestacion y gobernanza.
- Asistencia conversacional local en ingles: al ejecutarse en local con GGUF Q4_K_M sobre Llama 3.1 8B, permite despliegues privados con pesos abiertos y licencia MIT.
- Resolucion de problemas tecnicos con desacuerdo justificado: en tareas de arquitectura de software o ciencia donde una unica respuesta puede ser prematura, el modelo puede exponer hipotesis alternativas y condiciones bajo las cuales cambiaria de conclusion.
- Exploracion educativa guiada: por sus adaptadores de Filosofia y Empatia, puede usarse para explicar un concepto desde angulos distintos y mostrar al estudiante donde las perspectivas discrepan.
- Banco de pruebas de metacognicion: sirve para medir la calibracion de la confianza y la deteccion de errores en el propio razonamiento antes de incorporar mecanismos de veracidad en produccion.

## Benchmarks y rendimiento

| Evaluacion | Codette completo | Linea base (perspectiva unica) | Notas |
|---|---|---|---|
| Benchmark arquitectonico mayo 2026 (17 tareas, 6 categorias) | 0.744 (puntuacion compuesta media) | 0.357 | Mejora relativa del 108.8 % en el compuesto; no equivale a exactitud factual |
| Preguntas cientificas dificiles | Resultados negativos documentados | No disponible | El autor declara limitaciones y resultados negativos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano del base Llama 3.1 8B, en Q4_K_M se espera que quepa en GPUs consumer de 8-12 GB (estimacion orientativa, no confirmada).
- GPU recomendadas: no disponibles en la documentacion; el despliegue documentado es local con GGUF Q4_K_M y adaptadores LoRA en f16 GGUF.
- GPU consumer: probablemente compatible con tarjetas de 8-12 GB en cuantizacion Q4_K_M (estimacion, no confirmada).
- Opciones de despliegue: servidor local de Codette (`python inference/codette_server.py`), interfaz web en `http://localhost:7860`, lanzador Windows `scripts\codette_web.bat`, y GGUF via runtime local; vLLM, llama.cpp, Ollama y TGI no se mencionan explicitamente.
- Latencia y throughput: no disponibles.
- Nota: cargar solo el adaptador LoRA no activa memoria, enrutado, gobernanza ni validacion; se recomienda ejecutar el framework completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codette-reasoning-model | ~8B (base Llama 3.1 8B Instruct) | No disponible | Compuesto 0.744 vs 0.357 en benchmark propio; sin benchmarks estandar | MIT | Hugging Face (0 descargas) |
| Meta Llama 3.1 8B Instruct | 8B | 128K (segun su model card) | No disponible en la informacion proporcionada | Licencia Llama 3.1 | Amplia |
| Raiff1982/Codettev2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base referenciado) |
| Raiff1982/codette-llama-adapter | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base referenciado) |

No se dispone de datos suficientes para comparar con alternativas de razonamiento de la misma categoria (por ejemplo, modelos de razonamiento abiertos de 7-8B) mas alla del modelo base. Los numeros de rendimiento de Codette provienen de un benchmark propio y no son comparables con evaluaciones estandar.

## Limitaciones y advertencias

- El modelo y el marco estan orientados a investigacion; no hay evidencia de rendimiento en produccion.
- Riesgo de alucinacion presente, como en cualquier modelo de lenguaje de 8B; el marco no garantiza verdad ni correccion.
- El modelo converge en un optimo local segun los supuestos matematicos de RC+ξ; no es una garantia global de comportamiento seguro.
- El reconocimiento de objetos y la percepcion visual no estan soportados (no aplica segun la informacion).
- Idioma: solo ingles documentado; no hay soporte multilingue declarado.
- Contexto: no se especifica la longitud de contexto; el base Llama 3.1 8B Instruct suele soportar hasta 128K, pero este dato no se confirma para el checkpoint.
- Resultados negativos documentados en preguntas cientificas dificiles; la mejora del 108.8 % es en una metrica compuesta propia, no en exactitud factual.
- Cargar un adaptador LoRA aislado no activa memoria, enrutado, gobernanza ni validacion; usar el framework completo.
- Los resultados del LoRA experimental Qwen4-35B-A3B no deben atribuirse a esta release basada en Llama.
- Licencia MIT permite uso comercial del checkpoint, pero el modelo base Llama 3.1 tiene su propia licencia que puede imponer condiciones adicionales; revisar ambos terminos.
- El checkpoint es reciente (creado 2026-12-25) y sin descargas ni likes registrados; no hay validacion comunitaria.

## Enlaces

- [Hugging Face: Raiff1982/Codette-reasoning-model](https://huggingface.co/Raiff1982/Codette-reasoning-model)
- [GitHub: Raiff1982/Codette-Reasoning](https://github.com/Raiff1982/Codette-Reasoning)
- [Articulo cientifico: Harrison, J. (2026). Codette: a multi-perspective cognitive architecture with memory and meta-cognitive strategy evolution. Scientific Reports. DOI: 10.1038/s41598-026-64449-0](https://doi.org/10.1038/s41598-026-64449-0)
- [Informe del benchmark de mayo de 2026](https://github.com/Raiff1982/Codette-Reasoning/blob/main/data/results/codette_benchmark_report.md)
- [Guia de despliegue MODLE_SETUP](https://github.com/Raiff1982/Codette-Reasoning/blob/main/docs/deployment/MODEL_SETUP.md)
- [Datasets: Raiff1982/codette_training y Raiff1982/codette-training-data](https://huggingface.co/datasets/Raiff1982/codette_training)
- [Modelos base referenciados: Raiff1982/Codettev2 y Raiff1982/codette-llama-adapter](https://huggingface.co/Raiff1982/codette-llama-adapter)
- [ORCID: 0009-0003-7005-8187](https://orcid.org/0009-0003-7005-8187)
- DOI de Hugging Face: 10.57967/hf/12796
