# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.500.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno WebShop, un banco de pruebas de compra online con objetivos sinteticos. El modelo no es un asistente conversacional general, sino un checkpoint intermedio (actualizacion 500 de un total de 5.052) entrenado con supervision sobre trayectorias expertas y reflexiones generadas por un modelo mayor (Qwen3.8-27B). Su interes es acotado: sirve como evidencia reproducible de la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) aplicada a un modelo pequeno de 3.600 millones de parametros.

El modelo parte de la arquitectura Llama 3.2, un transformer decoder-only denso con 3.606.752.256 parametros reales segun los safetensors publicados. El contexto de entrenamiento se limita a 4.096 tokens, suficiente para las trayectorias multi-turno de WebShop (hasta 15 pasos por episodio). El repositorio pesa 7,2 GB y solo incluye los pesos, no el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint.

La relevancia practica es baja fuera del ambito de investigacion en agentes: la tasa de exito reportada es del 4,3% en 256 episodios de validacion, un resultado muy por debajo de lo que se considera utilidad productiva. Se trata, por tanto, de un artefacto de investigacion para estudiar el efecto de las reflexiones sinteticas en el aprendizaje por imitacion, no de un modelo para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, full fine-tune, bf16) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, 3% warmup |
| Batch efectivo | 4 filas por actualizacion (1 por GPU) |
| Checkpoint | actualizacion 500 de 5.052 (0,10 epocas) |
| Filas de entrenamiento | 20.207 (15.678 expertas + 4.529 reflexiones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y tokenizador BPE de Llama 3. El ajuste es completo (todos los parametros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40 GB. El objetivo de perdida se aplica a cada turno del asistente en las filas multi-turno, de modo que todas las respuestas del agente son objetivos de supervision.

Los datos combinan 15.678 filas expertas procedentes de las demostraciones humanas del dataset osunlp/early-experience (carpeta webshop) con 4.529 filas de reflexion generadas por Qwen3.8-27B. Para construir estas reflexiones, el modelo base propuso acciones alternativas en cada estado experto, se ejecutaron en el entorno y Qwen3.8-27B (sin modo thinking) redacto tres reflexiones por estado con el prompt de la seccion 4.3 del paper. Se conservo la primera reflexion que cumplia tres criterios: estar completa, evitar las palabras prohibidas del release y conducir al modelo base a la accion experta. Los estados sin ninguna reflexion valida se descartaron. El entrenamiento sigue la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina imitacion de expertos con experiencia auto-generada para mejorar la generalizacion del agente.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama 3.2 3B Instruct.
- Actuacion como agente en el entorno WebShop: interpreta observaciones del entorno y emite acciones de compra y navegacion.
- Razonamiento multi-paso: las trayectorias de entrenamiento cubren hasta 15 pasos por episodio.
- Formato de salida orientado a acciones del entorno, no a conversacion libre.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no evaluadas; se asumen las del modelo base.
- Modo thinking: no disponible; las reflexiones se generaron con el modo thinking desactivado en Qwen3.8-27B y el modelo entrenado no expone etiquetas think.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion con experiencia temprana: el checkpoint permite reproducir y analizar el efecto de las reflexiones sinteticas sobre la politica del agente en WebShop, comparando con el modelo base sin ajustar.
- Estudio de la calidad de reflexiones generadas por modelos mayores: al haberse filtrado las reflexiones por completitud, palabras prohibidas y convergencia a la accion experta, el modelo sirve para medir cuanto de esa senal se transfiere a un modelo de 3B.
- Baseline para agentes en entornos de compra simulados: util como referencia de rendimiento (4,3% de exito) frente a metodos mas avanzados en el mismo benchmark.
- Analisis de trayectorias multi-turno: el modelo puede generar episodios completos de hasta 15 pasos que se inspeccionan para estudiar donde falla la politica (por ejemplo, en la seleccion de producto o en la confirmacion de compra).
- Experimentos de ajuste fino incremental: al ser un checkpoint intermedio, permite comparar el rendimiento en la actualizacion 500 frente a checkpoints posteriores del mismo schedule.
- Docencia y divulgacion sobre agentes LLM: ejemplo concreto y reproducible de como se construye un agente de dominio especifico a partir de un modelo instruct pequeno.
- Evaluacion de robustez ante objetivos sinteticos: el conjunto de test usa objetivos generados sinteticamente sobre un catalogo de 1.000 productos, lo que permite estudiar la brecha entre entrenamiento con demostraciones humanas y evaluacion con objetivos artificiales.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 4,3% | 256 episodios, seeds 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero convertibles a partir de los safetensors).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.500.5052 | 3,6B | 4.096 | 4,3% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base sin ajustar) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Modelos de referencia de verl-agent en WebShop | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas directamente comparables en la informacion proporcionada. La comparacion con el modelo base sin ajustar es la referencia natural, pero el autor no reporta su tasa de exito en el mismo conjunto de test.

## Limitaciones y advertencias

- Tasa de exito muy baja (4,3%): el modelo no es apto para uso productivo en tareas de compra o navegacion real.
- Checkpoint intermedio: corresponde a la actualizacion 500 de 5.052, por lo que el schedule de entrenamiento no ha finalizado.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este repositorio.
- Sin conjunto de validacion separado: la puntuacion reportada es optimista segun el propio autor.
- Sesgo de dominio: entrenado exclusivamente con filas de WebShop, no generaliza a otros entornos de agente sin ajuste adicional.
- Brecha entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que el test emplea objetivos sinteticos sobre 1.000 productos.
- Riesgo de alucinacion: como todo modelo de 3B ajustado por imitacion, puede generar acciones plausibles pero invalidas en el entorno.
- Idiomas: no se ha evaluado el comportamiento multilingue; el entrenamiento se realizo sobre datos en ingles.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Repositorio con muy poca traccion (31 descargas, 0 likes): no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset original: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia: https://arxiv.org/abs/2510.08558 (Zhang et al., "Agent Learning via Early Experience")
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion (verl-agent): https://github.com/langfengQ/verl-agent
