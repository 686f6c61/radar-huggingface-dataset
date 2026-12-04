# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1000.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1000.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra electronica simulada en el que el modelo debe navegar un catalogo, seleccionar productos y completar objetivos sinteticos expresados en lenguaje natural. Lo publica el usuario patrickamadeus como parte de una receta de investigacion sobre "early experience" (aprendizaje de agentes a partir de trayectorias expertas y de auto-reflexion), siguiendo el metodo descrito por Zhang et al. en arXiv 2510.08558 y utilizando el dataset osunlp/early-experience.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros (3B, transformer decoder-only denso) y conserva la ventana de contexto de 128.000 tokens del modelo base, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens. El checkpoint publicado corresponde a la actualizacion 1.000 de un calendario de 5.474 actualizaciones, es decir, aproximadamente 0,18 epocas sobre 21.894 filas de entrenamiento, y alcanza una tasa de exito del 16,0% en su conjunto de prueba.

Su relevancia es acotada pero concreta: es un artefacto de investigacion reproducible (receta, hardware, hiperparametros y datos documentados) que sirve como referencia para estudiar como el ajuste fino supervisado con mezcla de filas expertas y filas de auto-reflexion afecta al comportamiento de un agente pequeno en tareas de decision secuencial multi-paso. No es un modelo de proposito general ni un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con maximo de 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de todos los parametros (full fine-tune) sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El entrenamiento se realizo con LlamaFactory en bf16 y gradient checkpointing, sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, calendario coseno con 3% de warmup, semilla 0 y batch de 4 filas por actualizacion (una por GPU). La perdida se calcula sobre todos los turnos del asistente de cada fila, de modo que en las filas multi-turno cada respuesta es un objetivo de entrenamiento.

Los datos provienen del dataset osunlp/early-experience, carpeta webshop/: 15.678 filas expertas procedentes de las demostraciones humanas publicadas y 6.216 filas de reflexion generadas por el propio modelo (self-reflection). En total, 21.894 filas, de las que el checkpoint publicado ha consumido aproximadamente el 18% del calendario previsto (1.000 de 5.474 actualizaciones). El checkpoint no incluye el estado del optimizador, solo los pesos, por lo que no es reanudable tal cual. La evaluacion se hizo sobre 256 episodios generados con la validacion de verl-agent (semillas 1000+), sobre un catalogo WebShop de 1.000 productos con objetivos sinteticos, maximo de 15 pasos, temperatura 0,4 y top-p 1,0. No se reservo un conjunto de validacion separado: los checkpoints se compararon sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Generacion de texto y razonamiento multi-paso en el dominio de agentes de compra electronica simulada.
- Navegacion de entornos WebShop: busqueda en catalogo, seleccion de productos y ejecucion de acciones con observaciones textuales.
- Aprendizaje por imitacion de trayectorias expertas combinado con auto-reflexion sobre las propias trayectorias.
- Soporte de conversaciones multi-turno con historial de acciones y observaciones (hasta 4.096 tokens durante el entrenamiento).
- Capacidades generales de instruccion heredadas del modelo base Llama-3.2-3B-Instruct (generacion de texto, respuesta a instrucciones, conocimiento general).
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste; el modelo base lo soporta, pero no hay evaluacion en esta ficha.
- Capacidades multilingues: no evaluadas; el modelo base es multilingue, pero el ajuste se realizo solo con datos en ingles de WebShop.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender la receta de "early experience" comparando este checkpoint (1.000 actualizaciones) con otros del mismo calendario para estudiar la curva de aprendizaje en WebShop.
- Baseline para experimentos de self-reflection: utilizar las filas de reflexion mezcladas con expertas como punto de partida controlado al evaluar variantes de datos o de mezcla.
- Evaluacion de agentes en entornos simulados: integrar el modelo en el harness de verl-agent para medir tasas de exito en catalogos de 1.000 productos con objetivos sinteticos.
- Estudio de ajuste fino completo en modelos pequenos: analizar el efecto de un full fine-tune en bf16 sobre un Llama 3.2 3B con 4 x A100 40 GB y ZeRO-2, como referencia de coste y rendimiento.
- Generacion de trayectorias sinteticas: usar el modelo para producir rollouts de compra que alimenten pipelines de destilacion o de filtrado de datos para agentes mayores.
- Docencia y demostraciones: ejemplo didactico de como se documenta una receta de entrenamiento de agentes (hardware, hiperparametros, datos y metrica) y de sus limitaciones metodologicas.
- Pruebas de robustez de agentes: evaluar como se degrada el comportamiento al aumentar el numero de pasos o al cambiar el catalogo respecto al usado en entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Tasa de exito (success rate) | 16,0% | 256 episodios, WebShop con 1.000 productos, objetivos sinteticos, max. 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repo; transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1000.5474 | 3,6B | 128k (entrenado a 4k) | 16,0% (256 episodios) | llama3.2 | Hugging Face, pesos safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6B | 128k | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints del mismo autor (mismo calendario) | 3,6B | 128k (entrenado a 4k) | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint corresponde a la actualizacion 1.000 de 5.474: es un modelo parcialmente entrenado (aproximadamente 0,18 epocas), no la version final de la receta.
- La tasa de exito del 16,0% se midio sobre el mismo conjunto usado para comparar checkpoints, sin validacion separada; el resultado es optimista.
- El conjunto de prueba usa objetivos sinteticos sobre un catalogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo: existe desajuste de distribucion entre entrenamiento y evaluacion.
- El modelo esta especializado en WebShop; su comportamiento fuera de ese entorno no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinacion en la seleccion de productos y en la interpretacion de observaciones del entorno, especialmente con objetivos ambiguos.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 y los de las demostraciones humanas de WebShop, no analizados en la model card.
- Idiomas: el ajuste se realizo solo con datos en ingles; el rendimiento en castellano no esta evaluado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de la licencia de Meta antes de cualquier despliegue.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Solo 31 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.1000.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- LlamaFactory (framework de ajuste fino): https://github.com/hiyouga/LLaMA-Factory
- verl-agent (harness de evaluacion): https://github.com/volcengine/verl
