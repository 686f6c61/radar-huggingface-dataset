# netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit

## Resumen

Inkling 2 Mini Hermes-adapted MLX 4/8-bit es una distribucion lista para ejecutar del adaptador LoRA de Hermes, desarrollado por Harness Hub, fusionado sobre el modelo base Inkling 2 Mini de Thinking Machines. La publica el usuario netprojects como un merge ya cuantizado en formato MLX para Apple Silicon, de modo que no es necesario cargar el adaptador por separado. El modelo resuelve el problema de desplegar en hardware Apple un modelo conversacional multimodal con capacidad de razonamiento y de invocacion de herramientas, sin tener que reproducir el pipeline de fusion y cuantizacion.

El resultado es un modelo de 26.388.641.280 parametros (unos 26,4 mil millones) con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto. La cuantizacion no es uniforme de 4 bits: el autor fusiono el adaptador en 96 tensores de atencion en BF16 sobre una base MLX 4/8-bit y preservo el resto de tensores, el tokenizador, la plantilla de chat, la ruta de vision y unos pesos draft upstream incluidos. Se distribuye bajo licencia Apache-2.0.

Su relevancia actual es practica: permite probar en un Mac con chip Apple Silicon un modelo de ~26B con adaptacion Hermes orientada a razonamiento de alto esfuerzo y tool calling, mediante `mlx-vlm`, sin depender de GPUs NVIDIA ni de infraestructura en la nube. El repositorio ocupa 20,2 GB y acumula 42 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Inkling 2 de Thinking Machines); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4/8-bit no uniforme; 96 tensores de atencion fusionados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling 2 Mini mas alla de que es un transformer multimodal con ruta de vision y pipeline image-text-to-text. Lo que si se documenta es el proceso de esta distribucion concreta: NetProjects tomo el adaptador Hermes de Harness Hub (`harness-hub/Inkling-2-Mini-hermes-adapted@df327d81`) y lo fusiono mediante CPU en 96 tensores de atencion en BF16 sobre la base MLX 4/8-bit (`netprojects/Inkling-2-Mini-MLX-4-8bit@49385994`). El resto de tensores, el diseno de cuantizacion, el tokenizador, la plantilla de chat, la ruta de vision y los pesos draft upstream se conservaron sin cambios.

La validacion del merge se hizo de forma independiente con NumPy: los 96 tensores objetivo se verificaron dentro de la tolerancia de redondeo BF16, 1.175 tensores no modificados resultaron identicos y los ficheros intactos coincidieron con la base fijada. En ejecucion local se comprobo la generacion de una tool call parseable y la lectura de una imagen de prueba. El adaptador original fue entrenado con Hermes en modo de razonamiento de alto esfuerzo (high reasoning effort), segun indica el autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento de alto esfuerzo, segun el modo de entrenamiento del adaptador Hermes.
- Invocacion de herramientas (tool calling / function calling): se valido la generacion de una tool call parseable.
- Procesamiento de imagenes junto a texto (image-text-to-text) con ruta de vision preservada.
- Uso como servidor compatible con la API de OpenAI mediante `mlx_vlm.server` en `/v1`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no detalla etiquetas especificas; el adaptador se entreno con Hermes en razonamiento de alto esfuerzo.
- Pesos draft upstream incluidos para posible decodificacion especulativa, aunque el autor advierte que no fueron validados para esta adaptacion.

## Casos de uso

- Asistente conversacional local en Mac: desplegar el modelo con `mlx_vlm.server` y apuntar un cliente compatible con la API OpenAI a `http://127.0.0.1:8000/v1` para tener un chatbot privado sin salida a la nube, aprovechando el soporte nativo de MLX en Apple Silicon.
- Agentes con tool calling: integrar el modelo en un orquestador de agentes que necesite emitir llamadas a funciones estructuradas (por ejemplo, consultas a APIs internas o ejecucion de comandos), dado que se valido la generacion de tool calls parseables.
- Analisis de imagenes con texto: enviar capturas, diagramas o documentos escaneados junto a una pregunta en el mismo prompt gracias a la ruta de vision image-text-to-text.
- Prototipado de razonamiento de alto esfuerzo: usar el modelo para tareas de razonamiento multi-paso en local antes de decidir un despliegue en produccion, aprovechando que el adaptador se entreno con Hermes en high reasoning effort.
- Evaluacion de adaptadores en hardware Apple: servir como referencia para equipos que quieran medir el comportamiento de un adaptador Hermes fusionado sobre una base cuantizada MLX sin montar el pipeline de merge.
- Desarrollo offline en portatiles: trabajar con un modelo de ~26B en un Mac sin GPU dedicada, manteniendo el contexto de conversacion y la capacidad de leer imagenes de prueba durante el desarrollo.
- Pruebas de integracion de clientes OpenAI-compatibles: validar el comportamiento de aplicaciones cliente contra un endpoint local antes de conectar a un proveedor remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que Harness Hub obtuvo puntuaciones en SWE-bench Pro y Terminal-Bench con su propio setup de serving, pero el autor de esta distribucion aclara explicitamente que sus comprobaciones locales no reproducen esas cifras y no las incluye.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 20,2 GB, por lo que se necesita al menos ese espacio de memoria unificada para cargar los pesos; con overhead de runtime conviene disponer de 24 GB o mas.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para CUDA ni ROCm en esta distribucion.
- Cabe en consumer hardware Apple: si, en equipos con 24 GB o mas de memoria unificada (por ejemplo, Mac con chip M-series de gama alta); en configuraciones de 16 GB el margen es muy ajustado.
- Despliegue: `mlx-vlm==0.8.2` con `mlx_vlm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Decodificacion especulativa: el autor recomienda empezar sin ella, ya que el draft upstream incluido no fue validado para esta adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Hermes-adapted MLX 4/8-bit (este) | ~26,4B | no disponible | safetensors MLX | Apache-2.0 | Merge de adaptador Hermes, multimodal, solo Apple Silicon |
| harness-hub/Inkling-2-Mini-hermes-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador original sin fusionar; requiere pipeline de merge |
| netprojects/Inkling-2-Mini-MLX-4-8bit | no disponible | no disponible | safetensors MLX | no disponible | Base MLX 4/8-bit sobre la que se fusiono el adaptador |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a procedencia y formato.

## Limitaciones y advertencias

- La cuantizacion no es uniforme de 4 bits: mezcla BF16 en 96 tensores de atencion con una base 4/8-bit, lo que puede producir un comportamiento distinto al de una build homogenea.
- El adaptador se entreno con Hermes en high reasoning effort; puede no comportarse igual en otros modos de razonamiento.
- Los pesos draft para decodificacion especulativa no fueron validados para esta adaptacion; usarlos puede degradar la calidad.
- Solo se documenta soporte para MLX y Apple Silicon; no hay garantias de funcionamiento en CUDA, ROCm ni CPU.
- Las comprobaciones del autor (tool call parseable y lectura de imagen) no reproducen los benchmarks de Harness Hub (SWE-bench Pro, Terminal-Bench); no deben interpretarse como equivalencia de rendimiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con la atribucion y las modificaciones.
- Modelo con 42 descargas y sin likes: ecosistema de validacion muy limitado; conviene evaluar antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Base MLX: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio `mlx-vlm`: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponibles en la informacion proporcionada
