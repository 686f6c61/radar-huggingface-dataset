# unignoramus/anlp-a2-p2-cautious

## Resumen

anlp-a2-p2-cautious es un modelo de lenguaje de tipo decoder-only transformer desarrollado por el usuario unignoramus en el contexto de la asignatura ANLP (Assignment 2, Part 2). Se trata de un experimento academico de preentrenamiento sobre el corpus paralelo ingles humano/IA `browndw/human-ai-parallel-corpus`, con el objetivo de evaluar el comportamiento de un optimizador "cautious" implementado a mano frente a alternativas mas convencionales. El modelo cuenta con 35,27 millones de parametros y fue entrenado sobre 38,93 millones de tokens, lo que lo situa en la categoria de modelos pequenos de investigacion.

El checkpoint publicado no es un modelo listo para produccion: se distribuye como un payload de `torch.save` con las claves `model`, `state` y `config`, y requiere cargarse con `torch.load(..., weights_only=False)` y alimentar la clase transformer definida en el repositorio acompanante. No hay pipeline declarado, ni tokenizer publicado en la informacion disponible, ni resultados de benchmarks mas alla de la perdida de validacion (4,1639) y el BLEU de test (2,06). Su relevancia es, por tanto, exclusivamente experimental y educativa: sirve como referencia reproducible de un entrenamiento de bajo coste con un optimizador no estandar.

La licencia MIT permite reutilizacion y modificacion, pero la ausencia de documentacion sobre tokenizer, formato de datos de entrenamiento y procedimiento de inferencia limita seriamente su uso fuera del entorno academico para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia) |
| Parametros totales | 35,27 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | ingles (corpus de entrenamiento en ingles) |
| Licencia | MIT |
| Formato de pesos | payload de `torch.save` (claves `model`, `state`, `config`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con implementacion manual, entrenado desde cero sobre el corpus paralelo ingles humano/IA `browndw/human-ai-parallel-corpus`. El dato diferenciador del experimento es el optimizador: un "cautious" optimizer implementado a mano, con una tasa de aprendizaje de 0,001. No se especifica en la informacion disponible el numero de capas, dimension del modelo, numero de cabezas de atencion ni la longitud de contexto utilizada durante el entrenamiento.

El presupuesto de entrenamiento es de 38,93 millones de tokens, muy por debajo de los estandares actuales, y la perdida de validacion reportada es de 4,1639. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento. Tampoco se detalla la composicion exacta del dataset mas alla de su naturaleza paralela humano/IA, ni si se aplicaron tecnicas como decodificacion especulativa, atencion lineal u otras innovaciones arquitectonicas.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, limitada por el reducido presupuesto de entrenamiento (38,93 M tokens).
- Modelado de secuencias de texto del dominio del corpus paralelo humano/IA.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo sobre un corpus en ingles.
- No se documentan modos especiales (thinking mode, vision, audio) ni capacidades de codigo o matematicas.
- El BLEU de test de 2,06 sugiere una calidad de generacion muy baja en tareas de traduccion/generacion evaluadas con esa metrica.

## Casos de uso

- Reproduccion de experimentos academicos: el modelo sirve para replicar el entrenamiento con el optimizador cautious y comparar curvas de perdida frente a otros optimizadores en un entorno controlado y de bajo coste.
- Estudio de optimizadores en modelos pequenos: util para analizar el efecto del optimizador cautious en la convergencia con 35,27 M de parametros y 38,93 M de tokens, sin necesidad de infraestructura GPU de gama alta.
- Docencia y practicas de NLP: adecuado como ejemplo completo de pipeline de preentrenamiento (dataset, checkpoint, configuracion) en asignaturas de procesamiento de lenguaje natural.
- Analisis de corpus paralelo humano/IA: permite estudiar como un modelo pequeno modela la distribucion del corpus `browndw/human-ai-parallel-corpus` y que patrones captura con un presupuesto de tokens limitado.
- Pruebas de infraestructura de carga de checkpoints: el formato `torch.save` con claves `model`, `state` y `config` es util para validar rutinas de carga y serializacion en frameworks propios.
- Baseline de investigacion: sirve como referencia de baja calidad (BLEU 2,06) para comparar mejoras en arquitectura, datos u optimizacion en experimentos posteriores.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion que requiera calidad de generacion verificada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion | 4,1639 |
| BLEU de test | 2,06 |
| Parametros | 35,27 M |
| Tokens de entrenamiento | 38,93 M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para 35,27 M de parametros (aproximadamente 141 MB solo de pesos, mas overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint es un payload de `torch.save` que requiere la clase transformer del repositorio acompanante. El despliegue requiere cargar el modelo con PyTorch y ejecutar inferencia manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anlp-a2-p2-cautious | 35,27 M | no disponible | MIT | Hugging Face (checkpoint PyTorch) |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| DistilGPT-2 | 82 M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| TinyLlama | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face, soporte en vLLM/llama.cpp |

La comparacion con GPT-2 small o DistilGPT-2 es solo orientativa por escala: ambos tienen mas parametros y estan integrados en ecosistemas de inferencia estandar, mientras que anlp-a2-p2-cautious carece de tokenizer documentado y de soporte en herramientas de despliegue. No se dispone de datos de rendimiento comparables entre estos modelos y el presente checkpoint.

## Limitaciones y advertencias

- Calidad de generacion muy baja: BLEU de test de 2,06 y perdida de validacion de 4,1639 indican un modelo con capacidad predictiva limitada.
- Presupuesto de entrenamiento minimo: 38,93 M tokens es insuficiente para adquirir conocimiento factual o competencia linguistica general.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus paralelo humano/IA en ingles puede heredar los sesgos de dicho corpus.
- Riesgo de alucinacion: alto, dado el bajo rendimiento y la falta de alineacion (sin RLHF/DPO).
- Limitaciones de contexto e idioma: contexto no documentado; entrenamiento exclusivamente en ingles.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion, pero sin garantias de ningun tipo.
- Caveat para produccion: el checkpoint requiere `torch.load(..., weights_only=False)`, lo que implica riesgos de seguridad al cargar pickles no confiables; ademas, no se publica tokenizer ni pipeline, por lo que la inferencia exige reconstruir el entorno completo desde el repositorio acompanante.
- No apto para uso en produccion ni para tareas que requieran fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unignoramus/anlp-a2-p2-cautious
- Dataset de entrenamiento: https://huggingface.co/datasets/browndw/human-ai-parallel-corpus
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
