# netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-hermes-adapted-MLX-4-8bit es una distribucion cuantizada y lista para ejecutar del modelo multimodal Inkling 2 Mini de Thinking Machines, sobre el que Harness Hub entreno un adaptador LoRA orientado a tareas de agente (Hermes) y que NetProjects ha fusionado en los pesos base MLX. El resultado es un unico paquete que no requiere cargar el adaptador por separado, pensado para inferencia en Apple Silicon mediante `mlx-vlm`.

El modelo resuelve el problema de desplegar un modelo vision-lenguaje con capacidades de razonamiento y tool calling en hardware de consumo de Apple, evitando la friccion de aplicar adaptadores LoRA manualmente. Integra 26.388.641.280 parametros (26,4 mil millones) en un esquema de cuantizacion mixto 4/8 bits, no uniforme: solo 96 tensores de atencion fueron fusionados en BF16, mientras que el resto de tensores conservan el layout de cuantizacion del modelo base.

Es relevante ahora porque combina tres piezas dificiles de alinear: un modelo base multimodal, un adaptador de agente entrenado con Hermes y una empaquetacion MLX verificada tensor a tensor. La licencia Apache-2.0 facilita su uso comercial, aunque el autor advierte que las validaciones realizadas son de integridad y de runtime, no una reproduccion de los resultados de benchmarks del adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); tag `inkling2_loop`; detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4/8 bits mixta (no uniforme), 96 tensores de atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Inkling 2 Mini (Thinking Machines), un modelo multimodal de tipo image-text-to-text. Sobre el se aplico un adaptador LoRA entrenado por Harness Hub con Hermes a "high reasoning effort", y NetProjects fusiono ese adaptador en 96 tensores de atencion del modelo base MLX. El resto de tensores, el layout de cuantizacion, el tokenizer, la plantilla de chat, la ruta de vision y los pesos draft upstream se preservaron sin cambios. La cuantizacion es mixta 4/8 bits, no uniforme, lo que implica que distintas capas operan a distinta precision.

La fusion se realizo en CPU y se verifico de forma independiente con NumPy: los 96 tensores objetivo quedaron dentro de la tolerancia de redondeo BF16, 1.175 tensores no modificados resultaron identicos y los ficheros intactos coincidieron con el base fijado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text, con ruta de vision preservada).
- Tool calling / function calling: el autor verifico localmente la generacion de una llamada a herramienta parseable.
- Razonamiento orientado a agentes, por el adaptador Hermes entrenado a alto esfuerzo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): el adaptador se entreno con Hermes a alto esfuerzo; no se detalla el formato exacto de las etiquetas think.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el adaptador Hermes esta orientado a tareas de agente y el autor cita Terminal-Bench como referencia del adaptador original; se usaria para generar comandos y llamadas a herramientas en un bucle multi-paso.
- Ingenieria de software asistida: el adaptador original reporta resultados en SWE-bench Pro, por lo que encaja en tareas de resolucion de issues y modificacion de codigo sobre repositorios.
- Asistente multimodal en local para macOS: con `mlx_vlm.server` se levanta una API compatible con OpenAI en `127.0.0.1:8000/v1`, util para prototipar sobre Apple Silicon sin GPU dedicada.
- Analisis de imagenes con conversacion: descripcion de capturas, extraccion de informacion de documentos escaneados o interpretacion de diagramas combinada con preguntas de seguimiento.
- Automatizacion de flujos con function calling: integracion en pipelines que requieran que el modelo emita llamadas a herramientas estructuradas y parseables.
- Evaluacion e investigacion de adaptadores: al estar fusionado y verificado, sirve como referencia reproducible para comparar el efecto del adaptador Hermes frente al base sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta distribucion MLX. El autor indica explicitamente que sus comprobaciones locales (generacion de una tool call parseable y lectura de una imagen de prueba) no reproducen las puntuaciones de SWE-bench Pro ni Terminal-Bench de Harness Hub, que se obtuvieron con su propia configuracion de serving.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 20,2 GB; se necesita al menos esa cantidad de memoria unificada mas overhead de runtime, por lo que conviene contar con 24 GB o mas.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para CUDA.
- Cabe en equipos Apple con memoria unificada de 24-32 GB o superior (Mac Studio, MacBook Pro de gama alta); no se garantiza en configuraciones de 16 GB.
- Despliegue: `mlx-vlm==0.8.2` con `mlx_vlm.server`; API compatible con OpenAI en `/v1`.
- Decodificacion especulativa: el autor recomienda empezar sin ella, ya que el draft incluido no fue validado para esta adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted-MLX-4-8bit | 26,4 B | no disponible | safetensors MLX 4/8 bits | Apache-2.0 | Fusionado con adaptador Hermes, solo Apple Silicon |
| harness-hub/Inkling-2-Mini-hermes-adapted (base) | no disponible | no disponible | no disponible | no disponible | Requiere aplicar el adaptador por separado |
| netprojects/Inkling-2-Mini-MLX-4-8bit (base MLX) | no disponible | no disponible | safetensors MLX | no disponible | Sin adaptador Hermes |

No se dispone de datos de benchmarks ni de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es mixta 4/8 bits, no uniforme; el rendimiento puede diferir del modelo en BF16 y no es directamente comparable con builds 4-bit homogeneos.
- Solo se validaron 96 tensores fusionados y la integridad de los demas; no hay validacion de calidad a gran escala ni reproduccion de benchmarks.
- La decodificacion especulativa no esta validada: el draft incluido proviene del upstream sin adaptar.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Longitud de contexto no documentada; planificar prompts largos con cautela.
- Riesgo de alucinacion inherente a modelos generativos; en tareas de agente conviene validar las tool calls antes de ejecutarlas.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse el `NOTICE` con la atribucion y las modificaciones indicadas por el autor.
- Dependencia estricta de `mlx-vlm` compatible con Inkling (probado con 0.8.2); otras versiones pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Base MLX: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Commit del adaptador: `harness-hub/Inkling-2-Mini-hermes-adapted@df327d81a82f124e6f8abf2ae303c04922ee5130`
- Commit del base MLX: `netprojects/Inkling-2-Mini-MLX-4-8bit@493859941fcdecc60a8357571a49f191bb337d8d`
