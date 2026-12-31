# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit es una cuantización de 3,5 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, preparada por el usuario netprojects para ejecutarse en MLX sobre Apple Silicon. El modelo base es denso, con 30.000 millones de parámetros, modo de esfuerzo de razonamiento ajustable, ventana de contexto de hasta 1M de tokens y soporte de entrada de imagen y llamadas a herramientas. Está orientado a tareas de programación y flujos agénticos.

La cuantización combina dos técnicas: LayerFit, que asigna presupuestos de precisión por capa, y TCQ (trellis-coded quantization), que codifica grupos de pesos de forma conjunta en lugar de peso a peso. El resultado ocupa 14,3 GB en disco, frente a los 33,4 GB del build de 8 bits, y según las mediciones del autor conserva un 94,2 % de coincidencia en el siguiente token sobre respuestas propias del modelo y una divergencia KL de 0,036. El objetivo es acercar la calidad de un 4 bits en un tamaño inferior en 3,1 GB.

El build es relevante porque permite ejecutar un modelo de 30B con visión y tool calling en Macs con Apple Silicon desde 24 GB de memoria unificada, aunque el autor recomienda 32 GB para prompts largos. No es un formato portable: requiere bibliotecas específicas de MLX o el paquete mlx-tcq, y para NVIDIA, AMD, llama.cpp, Ollama o LM Studio el autor ofrece builds GGUF separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) del modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles |
| Parametros totales | 30B según el nombre y la model card; recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según la model card del modelo base) |
| Tipos de cuantizacion | 3,5 bits con LayerFit + TCQ (trellis-coded quantization); el ecosistema de builds del autor cubre de 2 a 8 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 14,3 GB) con custom_code; el decodificador va incluido en el repo |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parámetros con capacidad multimodal (texto e imagen) y entrenado para programación y trabajo agéntico. La model card del modelo base solo indica que el esfuerzo de razonamiento es ajustable y que la ventana llega a 1M de tokens; no se detallan número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta información.

La contribución específica de este build es el esquema de cuantización. LayerFit asigna bits de forma diferenciada por capa en lugar de aplicar una precisión uniforme, y TCQ agrupa pesos en retículos para codificarlos conjuntamente, reduciendo el error de cuantización a precisiones bajas. El decodificador personalizado se distribuye dentro del repo con soporte de custom_code, de modo que MLX-VLM y oMLX requieren activar Trust Remote Code. El autor valida el build frente a la versión BF16 de Meta ejecutada en MLX comparando la coincidencia del siguiente token y la divergencia KL sobre 5.142 tokens de respuestas propias y 13.845 posiciones de documentos de prosa, código, matemáticas y otros idiomas no usados en la cuantización.

## Capacidades
- Generación de texto y razonamiento con esfuerzo ajustable (modo de razonamiento configurable).
- Comprensión de imágenes y texto en un único pipeline image-text-to-text.
- Llamadas a herramientas y funciones (tool calling), verificado por el autor junto con prompts de texto, código e imagen.
- Trabajo agéntico y razonamiento multi-paso gracias a la ventana de 1M tokens.
- Generación de código, tarea principal priorizada por el modelo base.
- Matemáticas: en la evaluación GSM8K, con decodificación voraz y respuesta directa sin razonamiento privado, obtiene 192/200.
- Multilingüismo: el autor menciona documentos de "otros idiomas" en el conjunto de evaluación, pero no se declara una lista de idiomas soportados (no disponible).
- Ejecución en Apple Silicon en mlx-tcq, MLX-VLM (con Trust Remote Code) y oMLX (activando Trust Remote Code).

## Casos de uso
- Asistente de programación local en Mac: con 30B parámetros densos y tool calling, se puede integrar en editores o CLI para generar y revisar código, ejecutar herramientas y seguir conversaciones largas gracias al contexto de 1M tokens, sin enviar datos a la nube.
- Agente autónomo de múltiples pasos: la ventana de 1M tokens y el esfuerzo de razonamiento ajustable permiten mantener trazas largas de acciones, resultados de herramientas y documentos en un mismo contexto.
- Análisis de documentos extensos en local: el contexto de 1M tokens y el 88,2 % de coincidencia de siguiente token sobre documentos lo hacen utilizable para resumir, extraer datos y hacer preguntas sobre textos grandes en equipos personales con 32 GB o más.
- Procesamiento de capturas y documentos digitalizados: la entrada de imagen y texto permite describir pantallazos, leer diagramas y extraer información de documentos escaneados sin salir del Mac.
- Automatización de soporte técnico con herramientas: el soporte de llamadas a funciones permite conectar el modelo a APIs internas de tickets o bases de conocimiento y gestionar conversaciones multi-turno.
- Evaluación y desarrollo con presupuestos ajustados de memoria: al ocupar 16,3 GB de pico según las pruebas del autor, sirve para prototipar flujos agénticos y de visión en portátiles Apple Silicon sin recurrir a servidores GPU.
- Educación y experimentación en cuantización: el build forma parte de una familia de 13+c variantes con métricas publicadas (coincidencia, KL, GSM8K, memoria), lo que permite estudiar el compromiso calidad/memoria de LayerFit y TCQ.

## Benchmarks y rendimiento
No hay benchmarks generales del modelo base (MMLU, HumanEval, etc.) en la información disponible. El autor publica métricas específicas de fidelidad de cuantización medidas en un MacBook Pro M5 Max (128 GB) en diciembre de 2026 contra el BF16 de Meta en MLX:

| Build | Tamaño | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4,5-bit LayerFit TCQ | 17,6 GB | 97,1 % | 93,1 % | 0,010 | 0,043 | 194/200 | 19,0 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| **3,5-bit LayerFit TCQ (este build)** | **14,3 GB** | **94,2 %** | **88,2 %** | **0,036** | **0,088** | **192/200** | **16,3 GB** |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Notas de medición: "respuestas propias" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de prosa, código, matemáticas y otros idiomas existentes no usados para crear el build. GSM8K se ejecutó con decodificación voraz y respuesta directa sin razonamiento privado. Renderimiento en el mismo equipo: 27-28 tokens/s de generación y 393-708 tokens/s de prefill en mlx-vlm 0.8.6 sin drafter.

## Requisitos de hardware
- Hardware: exclusivamente Mac con Apple Silicon. El autor recomienda 24 GB de memoria unificada como mínimo y 32 GB para prompts largos.
- Memoria pico medida: 16,3 GB en las pruebas del autor, coherente con un tamaño de 14,3 GB que cabe en equipos de 24 GB.
- No apto para GPUs consumer de NVIDIA o AMD: para esas plataformas, LM Studio, Ollama o llama.cpp el autor remite a los builds GGUF (netprojects/Muse-Glimmer-1.5-30B-GGUF).
- Software: mlx-tcq (paquete propio del autor, "one install, one command"), MLX-VLM con --trust-remote-code, y oMLX activando Trust Remote Code. No es compatible con vLLM, TGI ni llama.cpp en este formato.
- Variantes de texto: existen builds solo-texto (2,5 y 2 bits) que corren en mlx-lm con menos memoria; para imágenes se usa MLX-VLM con un complemento de visión de 1,7 GB que se descarga al recibir la primera imagen.
- Rendimiento medido en un MacBook Pro M5 Max (128 GB): 27-28 tokens/s de generación y 393-708 tokens/s de lectura de prompt en mlx-vlm 0.8.6 sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Muse-Glimmer-1.5-30B 3,5-bit LayerFit TCQ) | 14,3 GB | 1M tokens | 94,2 % coincidencia / KL 0,036; 192/200 GSM8K | Apache 2.0 | MLX (Apple Silicon) |
| Muse-Glimmer-1.5-30B 4-bit LayerFit TCQ | 16,2 GB | 1M tokens | 96,0 % coincidencia / KL 0,019; 194/200 GSM8K | Apache 2.0 | MLX, sin código extra |
| Muse-Glimmer-1.5-30B 4-bit LayerFit | 17,4 GB | 1M tokens | 94,0 % coincidencia / KL 0,037; 193/200 GSM8K | Apache 2.0 | MLX, sin código extra |
| Muse-Glimmer-1.5-30B 4-bit INT4 de Meta | 16,5 GB | 1M tokens | 93,3 % coincidencia / KL 0,053; 194/200 GSM8K | Apache 2.0 | MLX |
| Muse-Glimmer-1.5-30B BF16 (base) | No disponible | 1M tokens | Referencia | Apache 2.0 | MLX / GGUF |

La comparativa de modelos de otros proveedores de tamaño similar (p. ej. modelos densos de ~30B con visión) no está disponible en la información proporcionada. En términos de fidelidad por bit, el autor señala que este build de 3,5 bits queda casi a la altura del 4-bit LayerFit ahorrando 3,1 GB, a cambio de requerir custom_code.

## Limitaciones y advertencias
- No es portable: depende de MLX y de custom_code (Trust Remote Code). No funciona en vLLM, TGI, llama.cpp ni Ollama; para esas plataformas hay que usar los GGUF del autor.
- La cuantización agresiva a 3,5 bits introduce degradación medible: 94,2 % de coincidencia frente al BF16 (5,8 puntos de divergencia en siguiente token) y KL de 0,088 sobre documentos, frente a 0,011 del 8 bits.
- Requiere activar Trust Remote Code en MLX-VLM y oMLX, lo que implica ejecutar código del repo; conviene auditar el decodificador antes de entornos sensibles.
- Sesgos: no hay información sobre sesgos del modelo base en la documentación disponible.
- Alucinación: no se reportan tasas de alucinación específicas; aplicar las precauciones habituales en código y respuestas factuales.
- Idiomas: no se declara lista de idiomas soportados; el castellano no está confirmado explícitamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base declara licencia Apache 2.0; no se incluyen términos adicionales del autor en la información disponible.
- El recuento de parámetros del repo está sin verificar y los datos de contexto y arquitectura provienen de la model card del modelo base, no de inspección directa.
- No se han publicado benchmarks generales (MMLU, HumanEval) ni resultados de QuantMark completos en la información disponible; las cifras del autor son marginales al proceso de cuantización.

## Enlaces
- Hugging Face (este build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF (NVIDIA/AMD, llama.cpp, Ollama, LM Studio): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Otros builds: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text, https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete de ejecución mlx-tcq: https://github.com/internet-projects/mlx-tcq
- QuantMark (benchmark público de builds de Muse Glimmer): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
