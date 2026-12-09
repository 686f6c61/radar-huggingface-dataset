# netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling 2 Mini dsh-adapted LayerFit MLX 2.5bit es una cuantizacion del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab y adaptado por Harness Hub mediante su DeepSeek Harness. Esta version concreta la publica el usuario netprojects en formato MLX, pensada para ejecucion en hardware Apple Silicon a traves del framework MLX. El modelo resultante combina pesos de texto cuantizados a 2,5 bits con un proyector visual a 4 bits, lo que reduce drasticamente el espacio en disco y la memoria necesaria frente a los pesos originales en BF16.

El modelo base es un image-text-to-text de aproximadamente 26.400 millones de parametros, segun los tensores safetensors del repositorio (26.388.641.280). La adaptacion DeepSeek Harness incorpora un adaptador ya fusionado en los pesos, de modo que no es necesario cargar un adaptador separado. El repositorio ocupa 10,9 GB, coherente con la cuantizacion agresiva aplicada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en equipos con memoria unificada limitada, a costa de una perdida de calidad que el autor no cuantifica. El autor declara que ha superado una prueba local de imagen y una prueba de continuacion de tool calling en dos turnos, pero no aporta benchmarks formales ni certificacion del cliente DeepSeek Harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits para texto; vision a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repositorio | 10,9 GB |
| Modelo base | harness-hub/Inkling-2-Mini-dsh-adapted |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en la informacion proporcionada. Se sabe que es un modelo multimodal de tipo image-text-to-text, con un codificador o proyector visual separado del cuerpo de texto, ya que la cuantizacion trata de forma diferenciada el texto (2,5 bits) y la vision (4 bits). El autor indica que la vision usa "4-bit stock", es decir, una cuantizacion estandar a 4 bits.

El proceso de adaptacion consiste en una fusion del adaptador DeepSeek Harness de Harness Hub sobre el modelo base, seguida de una cuantizacion LayerFit especifica para MLX. No se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se describe ninguna innovacion de decodificacion; de hecho, el autor senala explicitamente que no se incluye un drafter especulativo y que la decodificacion especulativa no se probo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (conversational).
- Comprension de imagenes y texto combinados (image-text-to-text), con proyector visual a 4 bits.
- Tool calling / function calling: el autor menciona una prueba de continuacion de tool calling en dos turnos superada.
- Integracion con el ecosistema DeepSeek Harness mediante el adaptador fusionado.
- Ejecucion local en Apple Silicon a traves de mlx_vlm.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision adicional o audio: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon con memoria unificada, usando `mlx_vlm.server` para exponer una API compatible con OpenAI en localhost.
- Pruebas de concepto de agentes con tool calling: la capacidad de continuar una conversacion con llamadas a herramientas permite prototipar flujos de agente de varios pasos sin depender de la nube.
- Procesamiento de documentos con imagenes: al aceptar image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o formularios en entornos con requisitos de privacidad.
- Desarrollo y depuracion de pipelines MLX: sirve como banco de pruebas para validar la cuantizacion LayerFit y el servidor mlx_vlm antes de desplegar variantes de mayor precision.
- Evaluacion comparativa de cuantizaciones: al existir variantes 4-bit, 3-bit, 2,5-bit y 2-bit del mismo modelo, permite medir el impacto de la cuantizacion en tareas concretas.
- Despliegue en estaciones de trabajo con memoria limitada: los 10,9 GB del repositorio facilitan su carga en equipos donde las versiones BF16 no cabrian.
- Fine-tuning o adaptacion posterior sobre el modelo fusionado: la licencia Apache 2.0 permite modificarlo y redistribuirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona una prueba local de imagen y una prueba de continuacion de tool calling en dos turnos, sin metricas cuantitativas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 10,9 GB; en MLX con memoria unificada se necesita al menos esa cantidad mas el overhead del runtime, por lo que se recomienda un minimo practico de 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada suficiente. No esta pensado para GPU NVIDIA ni CUDA.
- Cabida en hardware de consumo: si, en Mac con 16 GB o mas de memoria unificada; en equipos de 8 GB es probable que no quepa con comodidad.
- Despliegue: `mlx_vlm.server` segun el ejemplo del autor; tambien puede usarse la libreria `mlx` directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Inkling 2 Mini dsh-adapted LayerFit MLX 2.5bit | 26,4 mil millones | no disponible | 2,5 bits texto / 4 bits vision | Apache 2.0 | MLX (Apple Silicon) |
| Inkling 2 Mini dsh-adapted LayerFit MLX 4bit | 26,4 mil millones (mismo base) | no disponible | 4 bits | Apache 2.0 | MLX (Apple Silicon) |
| Inkling 2 Mini dsh-adapted GGUF Q4_K_M | 26,4 mil millones (mismo base) | no disponible | Q4_K_M | Apache 2.0 | llama.cpp / GGUF |

Las alternativas mas directas son las otras variantes del mismo modelo publicadas por el mismo autor, que comparten base y licencia pero difieren en el equilibrio entre tamano y calidad. No se dispone de datos de rendimiento para comparar cuantitativamente.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits es muy agresiva y puede degradar la calidad del texto de forma notable; el autor no publica metricas de perdida.
- El autor advierte que las pruebas locales no constituyen una certificacion del cliente DeepSeek Harness.
- No se probo la decodificacion especulativa ni se incluye drafter.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo esta atado al ecosistema MLX y a hardware Apple; no es portable directamente a CUDA sin reconversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original de Thinking Machines Lab antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit
- Variante LayerFit MLX 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit
- Variante LayerFit MLX 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit
- Variante LayerFit MLX 2-bit text-only: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit
- Variante GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-GGUF
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
