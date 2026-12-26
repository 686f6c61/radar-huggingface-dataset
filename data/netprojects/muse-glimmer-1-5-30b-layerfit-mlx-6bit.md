# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit es una compilación cuantizada a 6 bits del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por netprojects (NetProjects) en formato MLX para Macs con Apple Silicon. El modelo base está orientado a programación y trabajo con agentes, con esfuerzo de razonamiento ajustable y una ventana de contexto de 1M de tokens. Esta variante aplica la receta propietaria LayerFit v3, que busca el rango de redondeo de cada grupo de pesos según la importancia de cada entrada y decide si conviene asignar más bits a determinadas capas.

La compilación ocupa 24,3 GB en disco y conserva tanto la entrada de imágenes como el soporte de tool calling. El codificador de visión usa los pesos INT4 e INT8 originales de Meta sin modificar. Se trata de un build MLX estándar que no requiere runtime personalizado, lo que facilita su carga con mlx-vlm en equipos de 48 GB de memoria unificada o superior. Su relevancia actual radica en que permite ejecutar localmente un modelo de 30B con capacidades multimodales y de agentes en hardware de consumo de Apple, manteniendo el 98,1 % de coincidencia en el siguiente token respecto al modelo BF16 en las propias respuestas del modelo y el 95,4 % en documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (según model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits (LayerFit v3); codificador de visión en 4 y 8 bits originales de Meta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 24,3 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parámetros desarrollado por Meta, diseñado para tareas de código y agentes, con un mecanismo de esfuerzo de razonamiento ajustable y contexto de 1M tokens. Esta compilación no reentrena el modelo: aplica una cuantización de 6 bits mediante la receta LayerFit v3, que analiza la importancia de las entradas sobre texto de muestra, busca el rango de redondeo óptimo por grupo de pesos y evalúa si asignar más bits a ciertas capas mejora la fidelidad. En Muse Glimmer 1.5, según la model card, el mismo número de bits en todas las capas resultó óptimo en 3 y 4 bits, por lo que este build usa 6 bits uniformes (`layerfit-recipe.json`).

El codificador de visión mantiene los pesos cuantizados INT4 e INT8 originales de Meta sin cambios. La model card indica que Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la versión 1.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento con esfuerzo ajustable.
- Programación y asistencia de código.
- Entrada de imágenes (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Soporte de tool calling / function calling.
- Trabajo con agentes y razonamiento multi-paso.
- Ventana de contexto de 1M tokens para documentos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento privado configurable (la model card menciona ejecución con decodificación greedy y respuesta directa sin razonamiento privado en las pruebas de GSM8K).

## Casos de uso
- Asistente de programación local en Mac: el modelo puede generar y revisar código con tool calling, integrándose en flujos de edición y ejecución de pruebas en el propio equipo sin depender de la nube, gracias a su ventana de 1M tokens para incluir repositorios o archivos largos.
- Agentes autónomos multi-paso: con soporte de function calling y razonamiento ajustable, puede orquestar llamadas a herramientas en tareas de investigación o automatización, ejecutándose en mlx-vlm/mlx-lm en Apple Silicon.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar manuales, contratos o bases de código completas en una sola pasada, con buena fidelidad de cuantización (95,4 % de coincidencia en el siguiente token sobre documentos según la model card).
- Atención al cliente multimodal: al aceptar imágenes y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, con contexto largo para mantener el historial.
- Procesamiento de imágenes en local: el codificador de visión permite tareas de descripción, extracción de información o preguntas sobre imágenes sin enviar datos a servicios externos, útil por privacidad.
- Evaluación y prototipado de modelos en investigación: al ser un build MLX de 24,3 GB con métricas de fidelidad publicadas frente al BF16, sirve para reproducir experimentos de cuantización en un MacBook Pro de 48 GB o más.

## Benchmarks y rendimiento
La model card incluye métricas comparativas frente al modelo BF16 de Meta ejecutado en MLX, medidas en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026. "Propias respuestas" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de token de prosa, código, matemáticas y otros idiomas no usados para construir el build. Menor KL indica mayor cercanía.

| Build | Tamano | Coincidencia siguiente token (propias respuestas) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit (este build) | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

La model card indica que también se comprobaron prompts de texto, código, imagen y tool calling en cada build. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: la model card recomienda este build de 6 bits (24,3 GB en disco) para Macs de 48 GB; la memoria pico medida en las pruebas es de 25,6 GB.
- GPU recomendadas: Apple Silicon; las mediciones se realizaron en un MacBook Pro M5 Max con 128 GB. No se proporcionan datos para GPU NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo Apple: sí, en equipos de 48 GB o más. Para 16 GB existe el build 2-bit TCQ text-only (7,5 GB); para 24 GB el 3-bit (13,9 GB); para 32 GB el 4-bit (17,4 GB); para 36 GB el 5-bit (20,9 GB); para 64 GB o más el 8-bit (33,4 GB).
- Opciones de despliegue: MLX con mlx-vlm (imagen y texto) o mlx-lm (solo texto y tool calls); los builds text-only requieren `--trust-remote-code` en los TCQ. Existen archivos GGUF para llama.cpp en `netprojects/Muse-Glimmer-1.5-30B-GGUF`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
La model card compara este build con otras cuantizaciones del mismo modelo base (8-bit, 5-bit, 4-bit, 3-bit y 2-bit LayerFit, además de la cuantización INT4 original de Meta). No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

| Build | Tamano | Coincidencia (propias respuestas) | KL en documentos | GSM8K | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit (este) | 24,3 GB | 98,1 % | 0,021 | 193/200 | 25,6 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 0,086 | 193/200 | 18,8 GB |

## Limitaciones y advertencias
- La cuantización a 6 bits introduce pérdida de fidelidad frente al BF16: 98,1 % de coincidencia en propias respuestas y 95,4 % en documentos, con KL de 0,021. Aunque es alta, no es idéntica al modelo completo.
- El recuento de parámetros de 30B proviene de la model card y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe concreta.
- Riesgo de alucinación: no se documenta en la información proporcionada; como modelo generativo de 30B, es esperable en tareas abiertas, pero no hay datos específicos.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- El build está orientado a Apple Silicon y MLX; para otras plataformas debe usarse la versión GGUF u otra compilación.
- Los builds text-only y TCQ requieren `--trust-remote-code`; el build de 6 bits no lo requiere según la model card.
- Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la versión 1.0, lo que puede afectar a integraciones que asuman el orden anterior.
- LayerFit es una marca registrada de NetProjects; la receta es específica de este publicador.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 2-bit LayerFit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Otros builds para Mac: https://huggingface.co/netprojects
