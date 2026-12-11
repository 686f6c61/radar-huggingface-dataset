# Zephyr0767/act-libero-spatial-bs32

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotic o que predice fragmentos cortos de acciones (*action chunks*) en lugar de pasos individuales. Este repositorio concreto, `Zephyr0767/act-libero-spatial-bs32`, es una politica entrenada con LeRobot sobre el conjunto de datos LIBERO (variante *spatial*) para un robot Franka Panda con dos camaras. El modelo aprende de datos de teleoperacion y genera comandos de accion de 7 dimensiones a partir de observaciones visuales y del estado del robot.

El modelo resuelve el problema de la manipulacion robotica guiada por lenguaje: recibe dos imagenes de 256x256 y un vector de estado de 8 dimensiones, y produce una accion de 7 grados de libertad condicionada por una instruccion en lenguaje natural. Es relevante porque ACT es una de las referencias mas citadas en el ecosistema LeRobot y este checkpoint permite reproducir tareas del benchmark LIBERO sin entrenar desde cero.

Con 51,6 millones de parametros y un tamano de repositorio de 0,4 GB, es un modelo ligero que puede ejecutarse en hardware modesto. La politica esta entrenada durante 20.000 pasos con un tamano de lote de 32, lo que explica el sufijo `bs32` del identificador. La licencia Apache 2.0 facilita su reutilizacion, aunque el rendimiento esta acotado al dominio de tareas y al robot para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer condicional con encoder visual |
| Parametros totales | 51.671.687 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre horizonte de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno ACT descrito en el paper arXiv:2304.13705: un transformer que combina un encoder de observaciones (imagenes de las camaras `image` e `image2` a 256x256 y un vector de estado de 8 dimensiones) con un decoder que genera un *chunk* de acciones futuras de forma autorregresiva. La prediccion por fragmentos reduce el error de acumulacion y mejora la estabilidad frente a politicas paso a paso. El modelo incluye un cuello de botella latente (estilo VAE) que ayuda a modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset `HuggingFaceVLA/libero`, con 1693 episodios y 273.465 fotogramas a 10 FPS. Se usaron 20.000 pasos de optimizacion con AdamW, tasa de aprendizaje 1e-5, tamano de lote 32 y semilla 1000. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion supervisado puro.

## Capacidades

- Generacion de acciones roboticas de 7 dimensiones (posicion y orientacion del efector final, mas pinza) para un Franka Panda.
- Percepcion visual multimodal a partir de dos camaras RGB de 256x256.
- Condicionamiento por instruccion en lenguaje natural: la tarea se pasa como cadena de texto.
- Ejecucion de tareas de manipulacion del benchmark LIBERO, como apilar, abrir cajones, colocar objetos en cestas o encender la cocina.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico: es una politica motora, no un modelo de lenguaje.

## Casos de uso

- Reproduccion de experimentos LIBERO: sirve como linea base para comparar nuevas politicas sobre las mismas tareas del benchmark, gracias a que el dataset y la configuracion de entrenamiento estan documentados.
- Manipulacion robotica en laboratorio: con un Franka Panda real y dos camaras, se puede ejecutar la politica con `lerobot-rollout` para tareas como colocar tazas o abrir cajones.
- Investigacion en aprendizaje por imitacion: permite estudiar el efecto del tamano de lote (32 en este checkpoint) y del numero de pasos sobre la tasa de exito.
- Prototipado rapido de pipelines de robotica: al pesar 0,4 GB, se puede desplegar en estaciones de trabajo con GPU consumer para iterar sin grandes infraestructuras.
- Evaluacion en simulacion: integrable en entornos tipo robosuite/LIBERO para validar politicas antes de pasar al robot fisico.
- Docencia y formacion: ejemplo completo y reproducible del flujo LeRobot (grabacion, entrenamiento y despliegue) con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (51,6 M de parametros y 0,4 GB de pesos); en FP16 aproximadamente 0,1 GB de pesos mas activaciones de las dos imagenes de 256x256.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y safetensors; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; la frecuencia de control esta limitada por el bucle de robot y las camaras, no por el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-libero-spatial-bs32 (este) | 51,7 M | chunk de acciones, no disponible | Manipulacion LIBERO spatial | apache-2.0 | Hugging Face |
| ACT original (paper) | no disponible | chunk de acciones | Manipulacion general | codigo abierto (repo del paper) | GitHub |
| Diffusion Policy | no disponible | horizonte de acciones | Manipulacion por difusion | codigo abierto | GitHub |
| Otras politicas LeRobot (p. ej. SmolVLA) | no disponible | no disponible | Manipulacion guiada por lenguaje | no disponible | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada; las alternativas se listan por categoria y no por resultados medidos.

## Limitaciones y advertencias

- La politica esta entrenada exclusivamente para el robot `panda` con dos camaras concretas; no es transferible directamente a otras morfologias sin reentrenamiento.
- El dominio de tareas esta acotado a las instrucciones del dataset LIBERO (40 tareas de manipulacion); fuera de ese vocabulario el comportamiento no esta garantizado.
- Riesgo de fallo por cambios de iluminacion, posicion de camaras o fondo distintos a los del dataset de entrenamiento.
- No es un modelo de lenguaje: no razona, no responde preguntas ni ejecuta tool calling; usarlo fuera de robotica no tiene sentido.
- No se documentan sesgos especificos, pero al derivar de demostraciones humanas puede heredar sesgos de los teleoperadores.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia del dataset LIBERO antes de un despliegue en produccion.
- Solo 7 descargas y 0 likes en el momento de la consulta: es un checkpoint de investigacion con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zephyr0767/act-libero-spatial-bs32
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=HuggingFaceVLA/libero
