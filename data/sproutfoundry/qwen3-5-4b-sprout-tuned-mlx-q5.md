# SproutFoundry/qwen3.5-4b-sprout-tuned-mlx-q5

## Resumen

Qwen3.5-4B sprout-tuned (MLX 5-bit) es un fine-tune de Qwen/Qwen3.5-4B publicado por SproutFoundry, orientado especificamente a su uso como motor de un agente de ingenieria de software open source llamado sprout. El modelo parte del checkpoint base de Qwen (4.659.865.088 parametros segun los safetensors del repo) y se distribuye como un unico archivo safetensors ya cuantizado en MLX a 5 bits afines con grupo de 64, con la LoRA del fine-tune fusionada en los pesos y la torre de vision conservada en bf16.

El problema que aborda es concreto: el modelo base, aun siendo un asistente competente, falla como invocador de herramientas dentro del bucle de sprout. Concretamente responde en lugar de llamar a la herramienta que tiene la respuesta, no rechaza peticiones para las que no existe herramienta disponible y no detiene el turno cuando deberia. El fine-tune se centra en corregir esos tres comportamientos, y el autor reporta una mejora de 6/8 a 8/8 en su bateria agentica de validacion.

Es relevante ahora porque empaqueta en un solo archivo de 4,48 GB (4,17 GiB) un modelo multimodal image-text-to-text que cabe en equipos con 8 GB de RAM y funciona comodamente con 16 GB, lo que permite ejecutar un agente de codigo con vision en hardware de consumo Apple Silicon. La licencia es Apache-2.0 y el formato esta pensado para MLX, no para ecosistemas CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con torre de vision; el autor no detalla la configuracion interna |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine, group 64 (texto); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, pre-cuantizado), con chat_template.jinja incluido |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen3.5-4B, que combina un backbone de lenguaje con una torre de vision para entrada image-text-to-text. SproutFoundry aplica un ajuste tipo LoRA sobre el modelo base y posteriormente fusiona esos pesos en el checkpoint final, de modo que el usuario solo carga un archivo sin adaptadores adicionales. La exportacion se realiza en formato MLX con cuantizacion affine de 5 bits y grupo de 64 para el texto, mientras que la torre de vision se mantiene en bf16 para preservar la calidad de las respuestas sobre imagenes.

El entrenamiento esta dirigido a comportamiento agentico, no a conocimiento general: el objetivo declarado es que el modelo llame a la herramienta adecuada en lugar de contestar de memoria, que rechace peticiones sin herramienta correspondiente y que cierre el turno tras obtener la respuesta. El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La validacion se hace sobre una bateria agentica propia de sprout con escenarios de argumentos tipados, rechazo, parada tras la respuesta, llamada unica, recuperacion de errores, escritura y verificacion, y vision.

## Capacidades

- Generacion de texto conversacional en un bucle de agente.
- Invocacion de herramientas con argumentos tipados (tool calling), corregida respecto al modelo base.
- Rechazo explicito de peticiones para las que no existe herramienta disponible.
- Cierre controlado del turno tras obtener la respuesta de una herramienta.
- Recuperacion de errores en llamadas a herramientas y flujos de escritura seguida de verificacion.
- Razonamiento multi-paso dentro del bucle agentico de sprout.
- Entrada de imagenes: nombrar colores y leer texto presente en una imagen (capacidad heredada del modelo base, no evaluada a fondo).
- Lectura y edicion de codigo y ejecucion de comandos a traves de herramientas del agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de ingenieria de software en local: el modelo se integra en sprout mediante el comando `/model qwen3.5-4b` y gestiona el ciclo de leer codigo, editar archivos y ejecutar comandos, con la ventaja de que el fine-tune evita que conteste de memoria en lugar de consultar el repositorio.
- Automatizacion de tareas de refactorizacion: al soportar argumentos tipados en las llamadas a herramientas, puede encadenar lecturas y escrituras sobre archivos con verificacion posterior, lo que reduce ediciones a ciegas.
- Asistente de terminal con vision: la torre bf16 permite pasar capturas de pantalla o imagenes de errores y obtener una descripcion o lectura del texto como pista para el siguiente paso del agente.
- Desarrollo sobre portatiles Apple Silicon: con 4,48 GB de pesos y encaje comodo en 16 GB de RAM, permite trabajar con un agente de codigo sin GPU dedicada ni conexion a la nube.
- Enrutado de peticiones en pipelines de herramientas: la capacidad de rechazar peticiones sin herramienta correspondiente lo hace util como primer filtro antes de invocar APIs externas, evitando llamadas invalidas.
- Prototipado de agentes con MLX: sirve como checkpoint de referencia para quien construye bucles agenticos en mlx-lm, ya que incluye la plantilla de chat y no requiere fusionar adaptadores.
- Tareas de extraccion de texto en imagenes dentro de un flujo de soporte tecnico, tratando siempre la salida como indicio y no como medicion fiable.

## Benchmarks y rendimiento

Resultados publicados por el autor en su bateria agentica de sprout, comparando el base en 4 bits con el fine-tune en 5 bits:

| Escenario | Base 4-bit | Tuned 5-bit |
|---|---|---|
| Argumentos de herramienta tipados | fallo | pasa |
| Rechazo de peticion sin herramienta adecuada | fallo | pasa |
| Parada tras la respuesta | fallo | pasa |
| Llamada unica | pasa | pasa |
| Recuperacion de errores | pasa | pasa |
| Escritura y verificacion | pasa | pasa |
| Vision: nombrar un color | pasa | pasa |
| Vision: leer texto de una imagen | pasa | pasa |
| Total | 6/8 | 8/8 |

Rendimiento de inferencia medido en un M1 Max con un prompt de aproximadamente 3.600 tokens: 34 tok/s en decodificacion y 27,5K tok/s en prefill. El autor indica que la velocidad de decodificacion esta dentro del ruido respecto a la exportacion estandar en 4 bits (36 tok/s en la misma maquina). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso del checkpoint: 4,48 GB (4,17 GiB) en un unico archivo safetensors.
- RAM: cabe en equipos con 8 GB o mas; el autor lo considera comodo con 16 GB.
- GPU: no aplica en el sentido CUDA; el formato es MLX y esta pensado para Apple Silicon (el dato de velocidad se da en un M1 Max). No se proporcionan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos para GPUs NVIDIA o AMD; el modelo esta empaquetado para memoria unificada de Apple.
- Despliegue: cargadores MLX que lean checkpoints safetensors pre-cuantizados, junto con el `chat_template.jinja` incluido; integracion automatica en sprout en el nivel `qwen3.5-4b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34 tok/s de decodificacion y 27,5K tok/s de prefill en M1 Max con prompt de ~3.600 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SproutFoundry/qwen3.5-4b-sprout-tuned-mlx-q5 | 4,66 mil millones | no disponible | Agente de codigo con tool calling y vision, MLX 5-bit | Apache-2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | no disponible | Asistente multimodal general | Apache-2.0 | Hugging Face |
| Exportacion estandar de Qwen3.5-4B en MLX 4-bit | 4,66 mil millones | no disponible | Asistente general cuantizado a 4 bits | Apache-2.0 | Referenciada por el autor, sin identificador publico |

La diferencia medible frente al base y frente a la exportacion en 4 bits es la tasa de exito en la bateria agentica (8/8 frente a 6/8) con una velocidad de decodificacion practicamente identica. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune solo se ha evaluado en tareas de ingenieria de software dentro de un bucle agentico; no hay evaluacion en otros dominios.
- Hereda el corte de conocimiento y los sesgos del modelo base Qwen3.5-4B, no documentados en la informacion disponible.
- Riesgo de alucinacion: persiste en conocimiento general; el ajuste mitiga el fallo de responder en lugar de llamar a la herramienta, pero no elimina errores de contenido.
- Vision poco fiable: el autor advierte que ocasionalmente malinterpreta imagenes y que las respuestas sobre imagenes deben tratarse como pista, no como medicion.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue concreto.
- Longitud de contexto no especificada, lo que impide planificar tareas con prompts muy largos.
- Formato exclusivo MLX: no es directamente utilizable en stacks CUDA sin conversion, y no se ofrecen variantes GGUF ni de otros formatos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte; las 34 descargas y 0 likes indican adopcion muy temprana y poca validacion externa.
- La fecha de creacion del repositorio (2026-12-02) y la escasez de metadatos aconsejan verificar el checkpoint antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SproutFoundry/qwen3.5-4b-sprout-tuned-mlx-q5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del agente sprout: https://github.com/sprout-foundry/sprout
