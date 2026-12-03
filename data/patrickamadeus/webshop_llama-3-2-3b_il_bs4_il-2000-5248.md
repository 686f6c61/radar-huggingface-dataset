# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.2000.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.2000.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face, orientado a la tarea de agente WebShop: navegar un catalogo de productos, buscar articulos y ejecutar acciones de compra dentro de un entorno simulado. El modelo se entrena mediante aprendizaje por imitacion (supervised fine-tuning) sobre las filas expertas del conjunto de datos osunlp/early-experience, derivadas de demostraciones humanas.

Se trata de un checkpoint intermedio: los pesos corresponden a la actualizacion 2.000 de un calendario de 5.248 actualizaciones, lo que equivale a 0,51 epocas sobre 15.678 filas de entrenamiento. El autor solo publica los pesos, no el estado del optimizador, y reporta una tasa de exito del 1,6% en su conjunto de prueba. El interes de esta ficha es principalmente metodologico: documenta un experimento de ajuste fino de un modelo de 3.600 millones de parametros sobre una tarea de agente concreta, con resultados muy limitados.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct y la licencia Llama 3.2. No es un modelo de proposito general ni un modelo listo para produccion: es un artefacto de investigacion sobre aprendizaje por experiencia temprana en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: 131.072 tokens, no verificado en este ajuste |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal, RoPE y GQA, y aplica un ajuste fino completo (todos los parametros, no LoRA) con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se ejecuto sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05, calendario coseno con 3% de warmup y semilla 0. El tamano de lote fue de 4 filas por actualizacion (una por GPU) y la longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento son las 15.678 filas expertas liberadas en osunlp/early-experience (directorio webshop/), obtenidas de demostraciones humanas sobre el catalogo completo. El conjunto de prueba es distinto: 256 episodios generados con la validacion de verl-agent (semillas 1000+), sobre un catalogo de 1.000 productos con objetivos sinteticos, maximo de 15 pasos, temperatura 0,4 y top-p 1,0. No hay conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista. El metodo de referencia es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de acciones de agente en el entorno WebShop: busqueda de productos, seleccion de articulos y compra.
- Formato de conversacion multiturno con perdida supervisada en cada respuesta del asistente.
- Soporte de etiquetas think y modo de razonamiento: no confirmado en este ajuste; el modelo base Llama 3.2 3B Instruct no lo incluye de forma nativa.
- Tool calling / function calling: no confirmado para este checkpoint; el ajuste se limita a las acciones del entorno WebShop.
- Capacidades multilingues: no evaluadas; heredadas del modelo base sin verificacion.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre aprendizaje por imitacion en agentes: el checkpoint sirve como punto de comparacion frente a otros metodos (RL, DPO) en la misma tarea WebShop, gracias a que el autor documenta el calendario de entrenamiento y el conjunto de prueba.
- Reproduccion de experimentos de early experience: permite reanudar o inspeccionar un ajuste fino intermedio de Llama 3.2 3B sobre las filas expertas de osunlp/early-experience, con hiperparametros y hardware documentados.
- Analisis de curvas de aprendizaje en agentes: al publicarse checkpoints cada 500 actualizaciones y el ultimo, se puede estudiar como evoluciona la tasa de exito con el numero de actualizaciones.
- Estudio de sobreajuste y evaluacion optimista: el propio autor advierte que no hay validacion separada, por lo que el modelo es util para ilustrar practicas de evaluacion y sus sesgos.
- Base para experimentos de RL posterior: el checkpoint puede servir de inicializacion para tecnicas de refuerzo sobre WebShop, aunque su tasa de exito del 1,6% limita su utilidad como politica inicial fuerte.
- Docencia y prototipado de entornos de agente: util para demostrar el ciclo completo de un agente textual (observacion, accion, recompensa) en un entorno controlado, sin pretension de rendimiento en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 1,6% | 256 episodios, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0, checkpoint de la actualizacion 2.000 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. La cifra del 1,6% corresponde a un checkpoint intermedio (0,51 epocas) y a un conjunto de prueba sin validacion separada, por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque el repo no incluye versiones cuantizadas.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con cuantizacion, y en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el repo solo publica safetensors, por lo que las versiones GGUF requeririan conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.2000.5248 | 3.606.752.256 | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 35 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado) | 131.072 | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Referencia en el paper arXiv 2510.08558 |

La comparacion con el modelo base es la mas informativa: este checkpoint anade especializacion en WebShop a costa de un ajuste completo y de un contexto de entrenamiento limitado a 4.096 tokens. No se dispone de datos de rendimiento de alternativas especificas de WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito muy baja (1,6%) en el conjunto de prueba del autor; no es apto para uso en produccion ni para tareas reales de compra.
- Checkpoint intermedio: solo 0,51 epocas de un calendario de 5.248 actualizaciones; el rendimiento final del calendario completo no se documenta.
- Sin conjunto de validacion separado: la puntuacion del mejor checkpoint es optimista y no comparable de forma limpia con otros trabajos.
- Dominio estrecho: el ajuste se limita a las acciones y el formato del entorno WebShop; fuera de ese entorno el modelo se comporta como el base, sin garantias.
- Riesgo de alucinacion: heredado del modelo base, agravado por el ajuste sobre una tarea de agente con objetivos sinteticos.
- Sesgos: no documentados por el autor; se heredan los del modelo base Llama 3.2 3B Instruct.
- Idiomas: sin evaluacion especifica; el entrenamiento se realizo sobre demostraciones en el idioma del dataset WebShop, presumiblemente ingles.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue.
- Solo se publican pesos, no el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Dataset: osunlp/early-experience (https://huggingface.co/datasets/osunlp/early-experience)
- Entorno de evaluacion: verl-agent (https://github.com/volcengine/verl)
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
