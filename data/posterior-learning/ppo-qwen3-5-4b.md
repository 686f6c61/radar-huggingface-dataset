# posterior-learning/ppo-qwen3.5-4b

## Resumen

ppo-qwen3.5-4b es un ajuste fino del modelo base Qwen/Qwen3.5-4B publicado por el grupo posterior-learning (vinculado al laboratorio DECLARE-LAB). Se trata de un modelo multimodal de tipo image-text-to-text que ha sido entrenado mediante PPO (Proximal Policy Optimization) sobre un conjunto de tareas de razonamiento con recompensa verificable, y cuyos pesos finales se publican como un modelo completo fusionado (base + adaptador LoRA mergeado en bf16).

El modelo forma parte del trabajo recogido en el articulo arXiv:2611.32884, titulado "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", centrado en ensenar a agentes a actuar sobre sus propias creencias mediante RL con recompensas verificables. El entrenamiento se realizo con verl sobre el entorno HiddenGames (suite_train), con un formato de turno en el que el modelo razona (hasta 8.192 tokens) y emite una unica linea de accion por turno.

Con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB, es un modelo de tamano medio orientado a investigacion en RL y agentes. Su relevancia actual radica en ser un artefacto reproducible de un pipeline PPO completo (adaptador, configuracion, semilla de datos y run de W&B documentados), util para estudiar el efecto del RL con recompensas verificables sobre el comportamiento de un modelo base multimodal reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; ajuste por LoRA fusionado |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento limita el razonamiento a 8.192 tokens por turno) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), biblioteca transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text). Sobre el se aplico un adaptador LoRA con rango r=16 y lora_alpha=32, entrenado con PPO en el framework verl. La regla de fusion aplicada a cada modulo LoRA es W <- W + (lora_alpha / r) * B @ A, con escala 2.0, calculada en fp32 y almacenada en bf16. Se fusionaron 200 modulos; el resto de tensores (538) permanecen identicos byte a byte al modelo base, y los ficheros no asociados a pesos (config, tokenizer, chat template, processor configs, generation config) son los del base sin modificar.

El entrenamiento uso el conjunto suite_train del entorno HiddenGames, con 32 episodios por actualizacion y un maximo planificado de 50 actualizaciones, con learning rate de LoRA de 1e-5. El esquema de recompensa es 0.999^t en caso de respuesta correcta (penalizando el numero de turnos t) y 0 en caso contrario, aplicado una vez por episodio. El adaptador publicado corresponde al paso global 37 de los 50 planificados (el run se pauso en ese punto), ejecutado en un servidor identificado como Server11 el 15 de noviembre de 2026. El metodo se enmarca en el articulo sobre RL con creencias verificables (RLVB).

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento acotado a 8.192 tokens por turno.
- Emision de una linea de accion por turno, disenada para entornos de agente tipo HiddenGames.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del base Qwen3.5-4B).
- Razonamiento orientado a actuar sobre creencias propias, segun el objetivo del paper (RLVB).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, mediante el esquema de turnos con accion unica.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): vision heredada del base; audio no disponible.

## Casos de uso

- Investigacion en RL con recompensas verificables: reproducir o extender el pipeline PPO documentado (config, semilla de datos, run de W&B) para estudiar como el RL modifica el comportamiento de un modelo base multimodal.
- Evaluacion de agentes en entornos tipo HiddenGames: usar el modelo como agente que razona y emite una accion por turno, comparando su politica con la del base sin ajustar.
- Analisis de "lazy agents": estudiar si el modelo actua conforme a sus creencias declaradas o las contradice, que es el fenomeno central del paper.
- Punto de partida para ajustes posteriores: al ser un merge completo en safetensors y bf16, sirve como base para nuevos LoRA o para continuar el entrenamiento desde el paso 37.
- Experimentos de vision-lenguaje: aprovechar la entrada image-text-to-text del base en tareas controladas de investigacion con imagenes y texto.
- Docencia y divulgacion tecnica: ejemplo reproducible de un flujo completo de PPO con LoRA sobre un modelo de 4,66 B, util para explicar el proceso end-to-end.
- Validacion de infraestructura de inferencia: modelo de tamano medio para probar despliegues con transformers y comparar la salida bf16 fusionada frente a base + adaptador en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB (cuantizaciones no publicadas por el autor, a generar por el usuario).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; L40S o RTX A6000 para inferencia comoda en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantizacion; en 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers (soporte nativo, dado el formato safetensors y la libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-qwen3.5-4b | 4,66 B | no disponible | Multimodal + RL (PPO/LoRA) | no disponible | Hugging Face (80 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Multimodal | no disponible | Hugging Face |
| Alternativas de ~4 B con RL verificable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo de investigacion: el adaptador corresponde al paso global 37 de 50 planificados y el run se pauso, por lo que el ajuste no esta completo.
- Entrenado exclusivamente en suite_train (HiddenGames): el dominio de aplicacion es muy estrecho y no hay evidencia de generalizacion fuera de ese entorno.
- La fusion en bf16 puede producir diferencias numericas ligeras respecto a la inferencia con base + adaptador en tiempo de ejecucion.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles: no hay garantia de comportamiento multilingue mas alla del base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de razonamiento con recompensa por respuesta correcta, puede sobreajustar la politica al entorno de entrenamiento.
- Sesgos: no documentados; heredables del corpus de entrenamiento del base Qwen3.5-4B.
- Solo 80 descargas y 2 likes: ecosistema muy reducido, sin validacion comunitaria amplia.
- El pipeline image-text-to-text requiere el processor del base; los ficheros de configuracion y processor son los originales, sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/ppo-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
