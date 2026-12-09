# netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-3bit

## Resumen

Inkling 2 Mini AtomicChat Hermes Agent LayerFit MLX 3-bit es una distribucion cuantizada del modelo multimodal Inkling 2 Mini, publicada por el usuario netprojects. Sobre el modelo base se ha fusionado el adaptador LoRA de AtomicChat orientado a uso como agente (Hermes Agent), aplicando un multiplicador externo de 0,5, y posteriormente se ha convertido el resultado al formato MLX con cuantizacion de 3 bits mediante la asignacion de capas LayerFit. El resultado es un paquete de 14,1 GB de pesos con 26.388.641.280 parametros totales, pensado para ejecutarse en Apple Silicon.

El modelo conserva la modalidad image-text-to-text del modelo original, por lo que acepta imagenes y texto como entrada y genera texto. La ficha se centra en el artefacto publicado, no en el modelo original: se trata de un port independiente, no de una conversion de los ficheros GGUF de AtomicChat ni del adaptador Hermes de Harness Hub. No se incluye un drafter separado para decodificacion especulativa.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 26.000 millones de parametros con ajuste de agente en equipos Apple Silicon mediante MLX-VLM 0.8.2, sin necesidad de aplicar el LoRA por separado. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que las pruebas realizadas son limitadas (una prueba de humo con imagen y una prueba de tool calling en dos turnos contra la API local).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling 2 Mini; el artefacto es una conversion MLX con cuantizacion LayerFit) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit), con recuantizacion de las proyecciones de atencion modificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 14,1 GB |
| Modalidad | image-text-to-text |
| Modelo base | AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA |
| Multiplicador LoRA aplicado | 0,5 (externo) |
| Runtime recomendado | MLX-VLM 0.8.2 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en la documentacion proporcionada. El artefacto publicado es una conversion: parte del modelo stock Inkling 2 Mini, fusiona el adaptador LoRA de AtomicChat (entrenado sobre la base de 4 bits de Unsloth) con un multiplicador de 0,5 y traslada el resultado al layout stock de NetProjects. Posteriormente se reutiliza la asignacion LayerFit original y se recuantizan las proyecciones de atencion que habian cambiado.

El adaptador de AtomicChat esta orientado a comportamiento de agente (Hermes Agent), lo que sugiere un ajuste supervisado sobre trayectorias de herramienta y conversacion, aunque no se detalla la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento. El paquete no incluye drafter para decodificacion especulativa. La cuantizacion a 3 bits con LayerFit implica una asignacion de precision por capas, con recuantizacion especifica de las proyecciones de atencion afectadas por la fusion del LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base y del ajuste Hermes Agent.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto (se realizo una prueba de humo con imagen).
- Tool calling / function calling: el autor verifico un test de llamada a herramienta en dos turnos contra la API local.
- Comportamiento orientado a agentes, derivado del adaptador Hermes Agent de AtomicChat.
- Razonamiento multi-paso: no verificado de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Vision, audio u otras modalidades especiales: solo vision (image-text-to-text); audio no disponible.

## Casos de uso

- Asistente local en Apple Silicon: el paquete MLX de 14,1 GB permite ejecutar un modelo de 26.000 millones de parametros en equipos con memoria unificada suficiente, sirviendo como asistente conversacional privado sin conexion a servicios externos.
- Automatizacion de agentes con tool calling: el ajuste Hermes Agent y la prueba de llamada a herramienta en dos turnos lo hacen adecuado para orquestar funciones locales (lectura de ficheros, consultas a APIs internas) en flujos de dos o mas pasos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y describir contenido de capturas, diagramas o documentos escaneados en un pipeline local.
- Prototipado rapido de aplicaciones conversacionales: el servidor `mlx_vlm.server` expone una API compatible con clientes HTTP, lo que facilita integrar el modelo en demos y pruebas de concepto en macOS.
- Evaluacion de adaptadores de agente: util para investigadores que quieran comparar el comportamiento del LoRA de AtomicChat fusionado frente a otras variantes, dado que el paquete no requiere aplicar el LoRA por separado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del dispositivo, como analisis de imagenes medicas o documentacion interna (con las cautelas de calidad descritas mas abajo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se probaron el rendimiento del cliente Hermes Agent, la decodificacion especulativa ni la calidad comparativa en tareas. Solo constan una prueba de humo con imagen y una prueba de tool calling en dos turnos contra la API local.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 14,1 GB en pesos de 3 bits; se recomienda al menos 16 GB de memoria unificada para cargar el modelo, y 24-32 GB para margen de contexto y cache KV.
- Hardware objetivo: Apple Silicon (etiqueta apple-silicon); el runtime es MLX-VLM 0.8.2, por lo que no esta pensado para GPU NVIDIA.
- GPU consumer: cabe en equipos Apple con memoria unificada de 16 GB o superior (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra); no aplica a RTX 4090 u otras GPU discretas por el formato MLX.
- Opciones de despliegue: `mlx_vlm.server` (comando indicado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini AtomicChat Hermes Agent LayerFit MLX 3-bit (este) | 26,4 B | no disponible | 3 bits LayerFit | Apache 2.0 | MLX safetensors |
| AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA | no disponible | no disponible | LoRA sobre base 4 bits | no disponible | LoRA (adaptador) |
| Inkling 2 Mini stock (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad no verificada: el autor solo realizo una prueba de humo con imagen y un test de tool calling en dos turnos; no se evaluo la calidad comparativa en tareas ni el rendimiento del cliente Hermes Agent.
- Sin decodificacion especulativa: el paquete no incluye drafter, por lo que no se aprovecha esa tecnica de aceleracion.
- Cuantizacion agresiva: 3 bits con recuantizacion de proyecciones de atencion puede degradar la fidelidad respecto al modelo en 4 o 16 bits; conviene validar en el caso de uso concreto.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio, asi como las condiciones del modelo base y del adaptador original.
- Port independiente: no es una conversion de los GGUF de AtomicChat ni el adaptador Hermes de Harness Hub; no debe asumirse equivalencia con esas distribuciones.
- Ecosistema limitado: depende de MLX-VLM 0.8.2 y Apple Silicon; no hay soporte documentado para CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-3bit
- Modelo base (adaptador): https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Revision del adaptador citada: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA/tree/9abe79568bf21dd60ca23ee98b8007c7b766fddc
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
