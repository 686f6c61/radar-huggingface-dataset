# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit es una cuantización a 6 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por netprojects para ejecutarse en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y flujos de agentes, con ventana de contexto de hasta 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta variante mantiene la entrada de imagen y el soporte de tool calling.

La build emplea la receta LayerFit v3 de NetProjects, que busca el rango de redondeo óptimo por grupo de pesos según la importancia de cada entrada sobre texto de muestra y evalúa si asignar más bits a determinadas capas mejora el resultado; en este modelo el reparto uniforme resultó óptimo, por lo que toda la red principal va a 6 bits. El codificador de visión conserva los pesos de Meta a 4 y 8 bits sin modificar. El resultado pesa 24,3 GB y está pensado para equipos con 48 GB de memoria unificada.

Es relevante porque permite ejecutar un modelo multimodal de 30B con tool calling sobre hardware de consumo Apple, con una fidelidad al modelo original alta: reproduce el 98,1% del siguiente token sobre las propias respuestas del modelo y el 95,4% sobre documentos, con una KL de 0,004 y 0,021 respectivamente. El repositorio registra 855 descargas y 7 likes desde su publicación el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card: "dense model") |
| Parametros totales | 30B (según model card) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits (MLX, receta LayerFit v3); el codificador de visión usa pesos de Meta a 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`, tag `safetensors`); tamaño del repositorio 24,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamaño de descarga | 24,3 GB (según model card) |
| Memoria pico en pruebas | 25,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros de Meta, diseñado para programación y trabajo con agentes. Dispone de esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millón de tokens. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La cuantización se realizó con LayerFit v3, un procedimiento propietario de NetProjects que, para cada grupo de pesos, explora el rango de redondeo ponderando la importancia de cada entrada sobre texto de muestra, aplica el redondeo y comprueba si dar más bits a ciertas capas mejora la métrica. En Muse Glimmer 1.5 la asignación uniforme de bits por capa resultó mejor tanto a 3 como a 4 bits, de modo que esta build usa 6 bits en todas las capas, según el archivo `layerfit-recipe.json`. El codificador de visión permanece intacto con los pesos de Meta a 4 y 8 bits. La build es MLX estándar y no requiere runtime personalizado.

## Capacidades

- Generación de texto conversacional en modo image-text-to-text.
- Entrada de imagen: el modelo procesa imágenes junto con texto mediante el codificador de visión de Meta.
- Programación: el modelo base está orientado a tareas de código.
- Tool calling y function calling, según los tags y la model card.
- Trabajo con agentes: el modelo base está diseñado para flujos de agente.
- Razonamiento con esfuerzo ajustable.
- Contexto muy largo: hasta 1 millón de tokens.
- Multilingüismo: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Asistente de programación local en Mac: con 6 bits y 24,3 GB, el modelo cabe en Macs de 48 GB y permite autocompletado, refactorización y explicación de código sin salir del equipo, con tool calling para invocar herramientas del entorno de desarrollo.
- Agentes autónomos con contexto largo: la ventana de 1M tokens permite mantener en memoria repositorios completos o historiales extensos de conversación, útil para agentes que encadenan múltiples pasos y herramientas.
- Análisis de documentos e imágenes: al aceptar entrada de imagen, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Atención al cliente automatizada: conversaciones multiturno con contexto muy largo y capacidad de invocar funciones (consultas a bases de datos, gestión de pedidos) mediante tool calling.
- Generación de código en pipelines de CI/CD: integrado en un servidor Apple Silicon, puede revisar pull requests, generar parches o ejecutar tareas de análisis estático mediante llamadas a herramientas.
- Investigación y prototipado en local: al ser Apache 2.0 y ejecutarse en hardware de consumo, sirve para experimentar con modelos de 30B multimodales sin depender de la nube.
- Despliegue en dispositivos con memoria limitada: la propia model card ofrece builds de 2 a 8 bits (de 7,5 GB a 33,4 GB) para adaptar el modelo a Macs de 16, 24, 32, 36, 48 y 64 GB o más.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de la cuantización y de GSM8K (200 preguntas) para las distintas builds del modelo, no benchmarks generales comparativos con otros modelos.

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit (esta build) | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ (text only) | 7,5 GB | 83,5% | 76,6% | 0,260 | 0,322 | 187/200 | 9,1 GB |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB en Mac con Apple Silicon (la tabla de la model card asocia esta build de 24,3 GB a equipos de 48 GB); memoria pico medida en pruebas: 25,6 GB.
- No es ejecutable en GPU NVIDIA ni AMD: el formato MLX está pensado exclusivamente para Apple Silicon.
- Alternativas para equipos con menos memoria: 5-bit LayerFit para 36 GB (20,9 GB), 4-bit para 32 GB (17,4 GB), 3-bit para 24 GB (13,9 GB) y 2-bit TCQ text-only para 16 GB (7,5 GB, requiere `--trust-remote-code`).
- Opciones de despliegue: librería `mlx` y `mlx-vlm` para entrada de imagen; las builds text-only pueden ejecutarse con `mlx-lm` con menos memoria y, para imágenes, cargar el add-on de visión `Muse-Glimmer-1.5-30B-Vision-MLX` (1,7 GB). Existen archivos GGUF para llama.cpp publicados por el mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit (esta build) | 30B denso | 1M tokens | 6 bits MLX, 24,3 GB | Apache 2.0 | GSM8K 193/200; 98,1% de coincidencia con el modelo en respuestas propias |
| Muse-Glimmer-1.5-30B-MLX-8bit (misma familia, netprojects) | 30B denso | 1M tokens | 8 bits MLX, 33,4 GB | Apache 2.0 | GSM8K 193/200; 99,1% de coincidencia, mayor uso de memoria |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit (misma familia, netprojects) | 30B denso | 1M tokens | 4 bits MLX, 17,4 GB | Apache 2.0 | GSM8K 193/200; 94,0% de coincidencia, cabe en 32 GB |
| Modelos de otros fabricantes de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no puede desplegarse en GPUs convencionales ni en servidores x86 sin GPU Apple; la build GGUF del mismo autor es la vía para llama.cpp.
- La cuantización a 6 bits introduce una degradación medible frente al modelo original: 98,1% de coincidencia de siguiente token en respuestas propias y 95,4% en documentos, con KL de 0,004 y 0,021. En tareas largas o sensibles a la precisión puede acumular deriva.
- No se dispone de información sobre sesgos del modelo base ni sobre idiomas soportados; no se recomienda asumir calidad multilingüe sin evaluación previa.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de un modelo orientado a agentes y tool calling, conviene validar las llamadas a herramientas en producción.
- Es un modelo derivado con receta propietaria (LayerFit™ es marca registrada de NetProjects); aunque la licencia de pesos es Apache 2.0, el origen y reproducibilidad de la cuantización dependen de la documentación del autor y de `layerfit-recipe.json`.
- El codificador de visión usa pesos de Meta sin modificar; el comportamiento de imagen depende del add-on de visión en MLX-VLM, no de esta build aislada.
- En equipos de 48 GB, la memoria pico de 25,6 GB deja margen limitado cuando el contexto de 1M tokens se llena, ya que la caché KV escala con la longitud de la secuencia.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 2-bit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de builds de netprojects: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
