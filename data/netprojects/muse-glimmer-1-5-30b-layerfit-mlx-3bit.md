# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit es una compilación cuantizada a 3 bits del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por netprojects y orientada a ejecución local en Macs con Apple Silicon mediante la biblioteca MLX. El modelo original es un transformer denso de 30 000 millones de parámetros, diseñado por Meta para tareas de programación y flujos agénticos, con una ventana de contexto de 1 000 000 de tokens y esfuerzo de razonamiento ajustable.

Esta versión concreta aplica la receta LayerFit v3, un método propio de netprojects que busca el rango de redondeo de cada grupo de pesos según la importancia de cada entrada sobre texto de muestra, redondea los pesos y después ajusta las escalas frente a las respuestas del modelo original. El resultado es un paquete de 13,9 GB de descarga (27,8 GB de tamaño de repositorio) que mantiene entrada de imagen y llamadas a herramientas, con el codificador de visión en los pesos de 4 y 8 bits originales de Meta sin modificar.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con capacidades multimodales y de tool calling en equipos de 24 GB de memoria unificada, un perfil de hardware muy extendido entre desarrolladores, sin necesidad de runtime personalizado: es un build MLX estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); cuantizacion MLX LayerFit v3 a 3 bits |
| Parametros totales | 30B (modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantizacion | 3 bits (LayerFit v3 en todas las capas); variantes del ecosistema: 2, 2.5, 3, 4, 5, 6 y 8 bits, algunas con TCQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen builds GGUF para llama.cpp en otro repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30 000 millones de parámetros con atención estándar y ventana de contexto de 1M tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible en el material proporcionado.

La innovación técnica de esta compilación reside en LayerFit v3, la receta de cuantización de netprojects. El procedimiento explora el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, aplica el redondeo y luego ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. Según la model card, a igual tamaño esto reduce la KL sobre documentos de 0,330 a 0,220 frente a redondear cada peso de forma independiente. El codificador de visión conserva los pesos de 4 y 8 bits de Meta sin cambios, y el build funciona en MLX estándar sin runtime a medida. La receta está publicada en el repositorio github.com/internet-projects/layerfit.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable (etiquetas think en el modelo base).
- Programación y trabajo agéntico, según el propósito declarado del modelo base.
- Entrada de imagen: pipeline image-text-to-text con codificador de visión incluido en este build.
- Llamadas a herramientas (tool calling) operativas en este build.
- Conversación multiturno con contexto de hasta 1 000 000 de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento privado configurable (el modelo base admite razonamiento ajustable; los benchmarks de esta compilación se midieron sin razonamiento privado).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un Mac de 24 GB gracias a sus 30B parámetros y 1M de contexto, útil para repositorios grandes donde se necesita arrastrar mucho código en la ventana.
- Agentes con tool calling: al soportar llamadas a herramientas, puede integrarse en flujos multi-paso que consulten APIs, ejecuten comandos o encadenen acciones sobre archivos locales.
- Análisis de documentos extensos: con 1M de tokens de contexto puede procesar manuales, informes o bases de código completas en una sola pasada sin troceado.
- Procesamiento de capturas y diagramas: la entrada de imagen permite extraer información de pantallazos, gráficos o documentación escaneada y combinarla con texto en la misma conversación.
- Chatbot técnico de soporte: conversaciones multiturno con contexto largo para atención a desarrolladores, con respuestas verificables frente al modelo BF16 (88,2 % de coincidencia en el siguiente token sobre las propias respuestas del modelo).
- Evaluación y prototipado de cuantizaciones: la tabla de builds de la model card permite comparar fidelidad (KL, coincidencia de siguiente token, GSM8K) frente a tamaño y memoria pico, útil para decidir qué compilación desplegar en cada equipo.
- Ejecución en portátiles Apple Silicon sin GPU dedicada: el formato MLX aprovecha la memoria unificada y permite inferencia local con 15,3 GB de memoria pico en las pruebas del autor.

## Benchmarks y rendimiento

Datos publicados por el autor para esta compilación y las comparables del mismo ecosistema, medidos en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026, comparando siempre contra la versión BF16 de Meta ejecutada en MLX. "Propias respuestas" son 5 142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13 845 posiciones de token de prosa, código, matemáticas y otros idiomas no usados para construir el build. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (propias respuestas) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit (este build) | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |
| 4-bit, pesos INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- Memoria pico medida para este build: 15,3 GB en las pruebas del autor, por lo que encaja en Macs de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (el autor midió en un MacBook Pro M5 Max de 128 GB). Para el modelo base en BF16 se requiere hardware equivalente a A100 u H100, aunque no hay cifras publicadas en la información disponible.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 24 GB o más; no hay datos para GPUs NVIDIA de consumo en esta información.
- Opciones de despliegue: MLX y MLX-VLM (este build); llama.cpp mediante los archivos GGUF publicados en netprojects/Muse-Glimmer-1.5-30B-GGUF; los builds solo texto funcionan en mlx-lm con menos memoria y el complemento de visión (1,7 GB) se descarga al enviar la primera imagen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit (este) | 30B denso | 1M tokens | Apache 2.0 | MLX, 13,9 GB | 88,2 % / 80,7 % de coincidencia de siguiente token; KL 0,220; GSM8K 195/200 |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M tokens | Apache 2.0 | MLX, 33,4 GB | 99,1 % / 97,1 %; KL 0,011; GSM8K 193/200 |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | 1M tokens | Apache 2.0 | MLX, 17,4 GB | 94,0 % / 88,4 %; KL 0,086; GSM8K 193/200 |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit | 30B denso | 1M tokens | Apache 2.0 | MLX, 12,7 GB | 92,5 % / 85,6 %; KL 0,129; GSM8K 192/200; requiere trust-remote-code |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: 88,2 % de coincidencia de siguiente token sobre las respuestas del modelo y 80,7 % sobre documentos, con KL de 0,220 frente a 0,011 del build de 8 bits.
- El redondeo a 3 bits puede afectar más a tareas sensibles a precisión numérica o de código; conviene validar en el caso de uso concreto antes de producción.
- El modelo base puede alucinar; los benchmarks de esta compilación no evalúan factualidad.
- Idiomas soportados no documentados en esta información; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos del modelo base y de la receta LayerFit.
- LayerFit es una marca registrada de NetProjects; el uso de la receta está sujeto a lo indicado en su repositorio.
- Este build requiere Apple Silicon y MLX; no es ejecutable directamente en GPUs NVIDIA sin convertir a GGUF u otro formato.
- El recuento de parámetros del repositorio está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Builds alternativos: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
