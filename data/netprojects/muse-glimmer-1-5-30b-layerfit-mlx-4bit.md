# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por netprojects para ejecución en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a código y tareas de agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millón de tokens. Este build preserva las capacidades de entrada de imagen (pipeline image-text-to-text) y de llamada a herramientas del original.

La aportación de esta versión es la receta de cuantización LayerFit v3: en lugar de una conversión uniforme a 4 bits, el proceso busca el rango de redondeo de cada grupo de pesos según la importancia de sus entradas sobre texto de muestra, redondea y después ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. El resultado es una pérdida KL sobre documentos de 0,086 frente a 0,142 de una conversión a 4 bits convencional, con un tamaño de descarga de 17,4 GB y un pico de memoria medido de 18,8 GB.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B y contexto extenso en portátiles Apple Silicon de 32 GB sin runtime personalizado: el repositorio es un build MLX estándar y el codificador de visión conserva los pesos de 4 y 8 bits originales de Meta sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B); codificador de visión multimodal |
| Parametros totales | 30B (según model card; recuento de parámetros del repositorio sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 4 bits (LayerFit v3, todas las capas); codificador de visión en pesos nativos de 4 y 8 bits de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |
| Tamano de descarga | 17,4 GB (tamaño del repo: 34,8 GB) |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros diseñado por Meta para programación y flujos de agente. Incorpora razonamiento de esfuerzo ajustable y soporte de entrada de imagen mediante un codificador de visión separado. En este build MLX, el codificador de visión mantiene los pesos de 4 y 8 bits de Meta sin modificar, mientras que las capas de lenguaje se cuantizan a 4 bits con LayerFit v3.

LayerFit v3 es la receta de NetProjects para adaptar un modelo a un Mac: explora el rango de redondeo de cada grupo de pesos ponderando la importancia de las entradas sobre texto de muestra, aplica el redondeo y fine-tunea las escalas de los pesos redondeados frente a las respuestas del modelo original. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La model card menciona, eso sí, etiquetas think para el modo de razonamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (etiquetas think en el modelo base).
- Generación de código y matemáticas, orientada a trabajo de programación.
- Entrada de imágenes (image-text-to-text) con codificador de visión activo en este build.
- Soporte de tool calling y function calling.
- Capacidad para agentes y razonamiento multi-paso.
- Contexto de 1 millón de tokens para documentos extensos y conversaciones largas.
- Integración con mlx-vlm para imagen y con mlx-lm para builds solo de texto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de programación en local: el modelo puede sugerir código, explicar funciones y ejecutar llamadas a herramientas dentro de editores o terminales sobre Mac, aprovechando el tool calling y los 30B de parámetros en un portátil de 32 GB.
- Automatización de agentes de escritorio: con tool calling y razonamiento multi-paso, puede encadenar acciones (leer archivos, ejecutar comandos, consultar APIs) en flujos locales sin depender de la nube.
- Análisis de documentos largos: la ventana de 1M tokens permite cargar repositorios completos, expedientes o informes extensos y hacer preguntas sobre ellos en una sola pasada.
- Extracción estructurada de información a partir de imágenes: gracias al codificador de visión, puede procesar capturas de pantalla, facturas escaneadas o diagramas y devolver datos en JSON mediante function calling.
- Soporte técnico con base documental: un asistente local que responde sobre manuales y documentación técnica de varios cientos de miles de tokens, con latencia aceptable en Apple Silicon.
- Prototipado offline y privado: desarrollo de asistentes que no pueden enviar datos a servidores externos, ejecutándolo íntegramente en el Mac con la licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de fidelidad respecto a la versión BF16 del modelo base ejecutada en MLX, realizadas en un MacBook Pro M5 Max (128 GB) del 19 al 21 de diciembre de 2026.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 | 22,1 GB |
| **4-bit LayerFit (este build)** | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 4-bit con pesos INT4 propios de Meta (referencia) | 16,5 GB | 93,3% | 84,4% | 0,053 | 0,133 | 194/200 | 17,9 GB |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks de capacidad en la información disponible. El GSM8K de 193/200 es una medición de retención respecto al modelo original, no una comparación con otros modelos.

## Requisitos de hardware

- Pico de memoria medido para este build: 18,8 GB, lo que lo hace adecuado para Macs de 32 GB de memoria unificada.
- Recomendado para Apple Silicon con 32 GB o más (la model card lo asigna al perfil de 32 GB).
- El codificador de visión está incluido en este build; no requiere descargar el add-on de visión aparte.
- Alternativas de menor consumo para 16 y 24 GB: builds de 2 bits y 3 bits de la misma familia (7,5 a 13,9 GB).
- Opciones de despliegue: MLX con mlx-vlm (imagen y texto) o mlx-lm (solo texto, en los builds text-only). También existen archivos GGUF para llama.cpp publicados por el mismo autor.
- No requiere runtime personalizado: es un build MLX estándar.
- Latencia y throughput: no disponibles (solo se proporciona el pico de memoria de 18,8 GB).

## Comparativa con modelos similares

| Build | Tamano | Contexto | Fidelidad (mismo token en documentos) | KL en documentos | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| 4-bit LayerFit (este) | 17,4 GB | 1M tokens | 88,4% | 0,086 | Apache 2.0 | MLX / Apple Silicon |
| 4-bit TCQ LayerFit | 16,2 GB | 1M tokens | 91,3% | 0,061 | Apache 2.0 | MLX (requiere trust-remote-code) |
| 4-bit INT4 de Meta | 16,5 GB | 1M tokens | 84,4% | 0,133 | Apache 2.0 | MLX / Apple Silicon |
| 5-bit LayerFit | 20,9 GB | 1M tokens | 92,9% | 0,042 | Apache 2.0 | MLX / Apple Silicon |

La comparativa se limita a variantes cuantizadas del mismo modelo; no se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratarse de una cuantización del modelo base, hereda los sesgos de este, que no se documentan aquí.
- Riesgo de alucinación: el paso de 4 bits reduce la fidelidad al modelo original (88,4% de coincidencia en documentos, KL 0,086), por lo que puede degradar respuestas en tareas sensibles.
- El modelo está pensado para Apple Silicon con MLX; no es directamente desplegable en CUDA sin conversión.
- El recuento de parámetros del repo no está verificado; no debe usarse para inferir tamaño de pesos o VRAM.
- Idiomas soportados: no disponibles; no hay garantía documentada de rendimiento multilingüe.
- Compatibilidad: el build no requiere trust-remote-code, a diferencia de las variantes TCQ.
- Aunque la licencia Apache 2.0 es permisiva para uso comercial, conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de productos en producción.
- Las mediciones de rendimiento proceden de un único equipo (M5 Max, 128 GB) y no extrapolan a otros chips.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build GGUF (llama.cpp): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 4-bit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Catalogo de builds para Mac: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
