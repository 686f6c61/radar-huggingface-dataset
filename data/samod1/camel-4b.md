# samod1/camel-4b

## Resumen

camel-4b es un modelo de lenguaje con capacidades de vision (vision-language model) publicado por el usuario samod1 en Hugging Face, derivado de Qwen3.5-4B y afinado mediante Unsloth. Se distribuye exclusivamente en formato GGUF, con un archivo cuantizado Q4_K_M y un archivo separado de proyeccion multimodal (mmproj) en F16, lo que permite ejecutarlo con llama.cpp y llama-mtmd-cli en hardware de consumo.

Con 4.326.350.848 parametros (aproximadamente 4,3 mil millones), el modelo se posiciona en la gama de 4B, un tamano que cabe en GPU de consumo con cuantizacion de 4 bits. La relevancia actual radica en que combina inferencia local de bajo coste con soporte multimodal, un nicho tradicionalmente reservado a modelos mucho mas grandes, y lo hace mediante la infraestructura estandar de llama.cpp y Unsloth.

La informacion publicada es escasa: la model card no detalla el dataset de entrenamiento, la longitud de contexto, la licencia ni los idiomas soportados. Esta ficha recoge unicamente los datos verificables y marca explicitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, arquitectura transformer con modulo de vision) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyeccion multimodal en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); el repositorio ocupa 3,5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3.5-4B, segun se deduce del nombre de los archivos publicados (`Qwen3.5-4B.Q4_K_M.gguf` y `Qwen3.5-4B.F16-mmproj.gguf`). La arquitectura subyacente corresponde a un transformer de la familia Qwen3.5, con un modulo de proyeccion visual separado (mmproj) que habilita la entrada de imagenes. El proceso de afinado y conversion a GGUF se realizo con Unsloth, que el autor declara haber acelerado el entrenamiento 2x.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas especificas mas alla del propio pipeline de Unsloth y el soporte multimodal mediante mmproj. Tampoco se documenta la longitud de contexto efectiva ni si se aplico alguna tecnica de extension de contexto.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte del template Jinja (`--jinja`) en llama.cpp.
- Capacidades de vision: el archivo mmproj permite procesar imagenes junto con texto mediante `llama-mtmd-cli`.
- Razonamiento y generacion de codigo: no documentado explicitamente, pero heredado presumiblemente del modelo base Qwen3.5-4B.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no estan listados.
- Modo thinking: no documentado.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con `llama-cli -hf samod1/camel-4b --jinja` para mantener conversaciones de chat sin conexion, gracias a su tamano de 4B y a la cuantizacion Q4_K_M.
- Descripcion y analisis de imagenes en local: mediante `llama-mtmd-cli` y el archivo mmproj, se pueden generar descripciones o responder preguntas sobre imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones multimodales: al estar en GGUF y ser compatible con llama.cpp, sirve para validar flujos de vision-lenguaje antes de invertir en modelos mayores.
- Educacion y experimentacion: adecuado para cursos o talleres donde se ensena a desplegar modelos multimodales en hardware modesto.
- Integracion en pipelines de automatizacion de documentos: clasificacion o resumen de capturas y documentos escaneados en un flujo local.
- Evaluacion comparativa de cuantizaciones: el par Q4_K_M + mmproj F16 permite medir el impacto de la cuantizacion en tareas de vision frente a modelos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 2,5-3 GB (el repositorio completo pesa 3,5 GB incluyendo el mmproj F16); se estima un consumo de 3-5 GB de VRAM en inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), Ollama (requiere crear el modelo unificado a partir del bf16 merged, ya que Ollama no soporta archivos mmproj separados), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| camel-4b | 4,3B | no disponible | si (mmproj) | no disponible | GGUF |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | no disponible | safetensors/GGUF |
| no disponible | - | - | - | - | - |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria; la model card no documenta benchmarks ni detalles del modelo base.

## Limitaciones y advertencias

- La licencia no esta declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen3.5-4B.
- Riesgo de alucinacion: inherente a modelos de 4B; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: desconocidas; la model card no especifica ventana de contexto ni idiomas.
- Ollama no soporta archivos mmproj separados: para usar la vision en Ollama hay que crear un modelo unificado bf16, lo que incrementa el uso de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni de estabilidad.
- La fecha de creacion (2026-12-23) y la ausencia de documentacion sugieren un artefacto experimental sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/samod1/camel-4b
- Unsloth (repositorio): https://github.com/unslothai/unsloth
