# RS-ALF-Model/webshop-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp100-20261209

## Resumen

webshop-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp100-20261209 es un ajuste fino (fine-tune) del modelo Qwen3-1.7B desarrollado por RS-ALF-Model, orientado especificamente al entorno WebShop, un benchmark de agentes conversacionales que deben navegar una tienda online simulada para completar tareas de compra a partir de instrucciones en lenguaje natural. No se trata de un modelo generalista, sino de un checkpoint experimental de investigacion sobre aprendizaje por refuerzo o ajuste selectivo de capas aplicado a tareas de agente.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.700 millones de parametros) y aplica una metodologia denominada "gradsq_all_lr1e5", que combina un calentamiento con tasa de aprendizaje de 1e-6 durante los pasos 1-10 y un entrenamiento posterior con tasa 1e-5 hasta el paso 100. El alcance de los parametros entrenados es "all", es decir, todas las capas, con una seleccion especifica de capas (4, 5, 9, 10, 11, 13, 14, 15) identificadas como candidatas.

Su relevancia es acotada: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, publicado para reproducibilidad de experimentos sobre agentes en WebShop. No esta pensado para uso general en produccion, sino como evidencia de una receta de entrenamiento concreta y de su rendimiento medido en el conjunto de test del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | No disponible (solo se mencionan parametros FP32 retenidos sin fusionar en keep/step_000100) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente; el repo pesa 0.4 GB y contiene parametros FP32 retenidos sin fusionar, lo que sugiere safetensors o similar, pero no se confirma |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B, un transformer denso con atencion por cabezas y mecanismos propios de la familia Qwen3 (no se detallan en la informacion disponible). El ajuste fino se realizo sobre el entorno WebShop, un benchmark de agentes que simula una tienda online con instrucciones de compra y recompensas basadas en la coincidencia entre el producto adquirido y la intencion del usuario.

La receta de entrenamiento, segun la model card, parte de un checkpoint intermedio (base-webshop-qwen3-1.7b-cp10) y aplica un calentamiento de 10 pasos con tasa de aprendizaje 1e-6, seguido de 90 pasos con tasa 1e-5 hasta el paso 100. El alcance de los parametros entrenados es "all" (todas las capas), con una seleccion explicita de capas candidatas: 4, 5, 9, 10, 11, 13, 14 y 15 (numeracion base 1). Se retienen parametros FP32 sin fusionar en el directorio keep/step_000100, y el checkpoint base es necesario para la reconstruccion. El tokenizador se referencia al repositorio oficial del modelo base sin modificaciones. La reconstruccion en CPU fue verificada tensor por tensor contra la fuente.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base Qwen3-1.7B.
- Ejecucion de tareas de agente en el entorno WebShop: navegacion por catalogo, busqueda de productos, seleccion y compra guiada por instrucciones.
- Razonamiento multi-paso orientado a objetivos de compra (horizonte de 15 pasos en la evaluacion).
- Modo no-thinking en la evaluacion (temperature 0.4, prompt/response 4096/512).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no confirmadas para este ajuste.

## Casos de uso

- Investigacion en agentes de compra: el modelo sirve como referencia reproducible para estudiar recetas de ajuste fino selectivo de capas en WebShop, comparando la tasa de exito (0.372) frente a otras configuraciones.
- Evaluacion de metodos de entrenamiento: util para replicar el experimento "gradsq_all_lr1e5" y medir el impacto de la seleccion de capas [4, 5, 9, 10, 11, 13, 14, 15] en el rendimiento del agente.
- Baseline para comparativas de agentes: al estar publicado con metricas detalladas (success rate, task score, weighted score), permite comparar nuevas propuestas contra este checkpoint en el mismo conjunto de test (IDs 0-499).
- Estudio de calentamiento de tasa de aprendizaje: la receta con 10 pasos a 1e-6 y 90 pasos a 1e-5 es un caso concreto para analizar estabilidad del entrenamiento en modelos pequenos.
- Docencia y formacion: ejemplo practico de fine-tuning de un modelo de 1.7B para una tarea de agente con recompensa, adecuado para laboratorios con recursos limitados.
- Reproducibilidad de resultados: el repositorio incluye parametros FP32 sin fusionar y verificacion tensor por tensor, lo que facilita la auditoria del proceso de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion en WebShop (Test500, IDs 0-499, modo no-thinking, temperature 0.4, prompt/response 4096/512, horizonte 15):

| Metrica | Valor |
|---|---|
| Success rate | 0.372000 |
| Task score | 0.641110 |
| Weighted score | 0.560377 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 1.7B en FP16 se estiman aproximadamente 3.4 GB de pesos, pero este dato no esta confirmado para este checkpoint.
- GPU recomendadas: no disponibles. Por tamano, un modelo de 1.7B puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060 o superiores, pero no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano de 1.7B, pero no confirmado.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-gradsq4 (este) | 1.7B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste especifico para WebShop |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | Apache 2.0 | Hugging Face, ampliamente usado | Modelo generalista sin ajuste para agentes |
| Alternativas de agentes WebShop | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos equivalentes de la misma categoria en tareas de agente WebShop.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- Entrenado exclusivamente para el entorno WebShop: no es adecuado para tareas generales de texto, codigo o razonamiento fuera de ese dominio.
- Success rate de 0.372: menos de la mitad de las tareas se completan con exito, lo que limita su uso en escenarios reales de compra.
- Solo se suministra el paso 100 y los parametros FP32 sin fusionar; se requiere el checkpoint base para la reconstruccion, lo que anade complejidad operativa.
- No se confirman capacidades multilingues ni soporte de tool calling en este checkpoint.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al heredar de Qwen3-1.7B, podria presentar los sesgos del modelo base, pero no se documenta.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion y el dominio acotado desaconsejan su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp100-20261209
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
