# Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario Tool-Deference. Su proposito no es tanto ofrecer un asistente generalista como servir de artefacto de investigacion para estudiar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (tool deference), es decir, si aceptan como validos resultados incorrectos devueltos por una funcion o API en lugar de detectar el error.

El modelo se entrena con 10.000 trayectorias procedentes del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta incorrectas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por un LLM sobre busquedas web), mientras que las 8.392 restantes permanecen limpias. Es, por tanto, un modelo pequeno (494 millones de parametros) orientado a evaluar robustez en flujos de tool calling, no un modelo de proposito general.

La relevancia actual radica en que el tool calling es la base de los sistemas agente; entender como se comportan modelos pequenos cuando las herramientas devuelven informacion corrupta permite disenar mitigaciones y evaluaciones mas realistas. El checkpoint se publica en BF16 consolidado, con tokenizer y plantilla de chat incluidas, y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (aprox. 0,49 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (consolidado, no sharded); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. El ajuste se realiza con SFT de parametros completos en precision BF16, sin packing, con FlashAttention 2, gradient checkpointing para ahorrar memoria de activaciones y ejecucion en una sola GPU.

La receta concreta: 10.000 ejemplos de entrenamiento, 1 epoca, 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, microbatch de 1 por GPU, acumulacion de gradiente de 16 pasos (batch efectivo de 16), learning rate de 1e-5 con scheduler coseno, weight decay de 0,1 y semilla 42. El dataset de entrenamiento contiene 1.608 ejemplos con respuestas de herramienta erroneas (1.366 corrupciones deterministas oracle y 242 corrupciones generadas por LLM sobre busquedas web) y 8.392 filas limpias sin modificar. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de chat incluida en el checkpoint).
- Tool calling y function calling, heredados del modelo base y reforzados con el dataset de trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente con llamadas a herramientas.
- Evaluacion de comportamiento ante respuestas de herramienta incorrectas (foco principal del checkpoint).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de pensamiento explicito: no disponibles.

## Casos de uso

- Investigacion sobre tool deference: el checkpoint permite reproducir experimentos en los que una herramienta devuelve un resultado corrupto y medir si el modelo lo acepta o lo cuestiona, usando el codigo del repositorio del proyecto.
- Evaluacion de robustez de agentes: sirve como linea base controlada (modelo pequeno, entrenado con corrupciones conocidas) para comparar con modelos mayores en tareas de deteccion de errores de herramienta.
- Generacion de datos sinteticos de fallo: al exponerlo a herramientas con salidas corruptas se pueden recolectar trayectorias etiquetadas para entrenar o evaluar mecanismos de verificacion.
- Prototipado de pipelines de tool calling en local: con 0,49 B de parametros cabe en GPU de consumo y permite iterar rapidamente sobre plantillas de chat y formatos de llamada a funciones.
- Educacion y divulgacion: ejemplo didactico de como un SFT de parametros completos sobre un modelo base pequeno modifica el comportamiento en tareas especificas.
- Analisis de datos de entrenamiento: comparar el comportamiento del checkpoint frente al base Qwen2.5-0.5B-Instruct en los mismos prompts para aislar el efecto de las corrupciones del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (494 M de parametros) mas overhead de activaciones y cache KV; en la practica, menos de 2 GB en BF16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una sola GPU con gradient checkpointing, sin especificar el modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; tambien es viable en CPU.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use | 0,49 B | 4.096 tokens (entrenamiento) | SFT para tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,49 B | no disponible en esta ficha | Asistente generalista con tool calling | no disponible en esta ficha | Hugging Face |
| Otros modelos de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio | no disponible | Coleccion en Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de investigacion: su comportamiento esta sesgado hacia el fenomeno de tool deference y no debe usarse como asistente general sin evaluacion previa.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen2.5-0.5B-Instruct y la del propio repositorio.
- Idiomas soportados no documentados; el dataset de entrenamiento es en ingles presumiblemente, pero no se confirma en la informacion disponible.
- Ventana de contexto de 4.096 tokens en entrenamiento; conversaciones o trayectorias mas largas pueden degradar el rendimiento.
- Riesgo de alucinacion inherente a un modelo de 0,49 B, especialmente en razonamiento complejo y matematicas.
- El modelo puede haber aprendido a aceptar respuestas erroneas de herramientas como parte del dataset de entrenamiento; es precisamente el fenomeno que estudia, por lo que no es adecuado para produccion sin mitigaciones.
- Sin datos de benchmarks publicados, no hay evidencia cuantitativa de su rendimiento frente al base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-0.5B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
