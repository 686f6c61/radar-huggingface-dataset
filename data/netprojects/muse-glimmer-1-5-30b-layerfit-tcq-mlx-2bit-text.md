# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text es una cuantización de 2 bits en formato MLX del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario netprojects. Se trata de un modelo denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millón de tokens. Esta variante concreta es solo texto: omite el codificador de visión del modelo original y emplea cuantización trellis-coded (TCQ) con un decodificador propio incluido en el repositorio (glimmer_trellis.py).

La relevancia de esta build radica en que reduce el peso descargado a 7,5 GB y el pico de memoria a unos 9,1 GB en pruebas con un prompt de 4.096 tokens en mlx-lm, lo que permite ejecutar un modelo de 30B en Macs con Apple Silicon de 16 GB de memoria unificada. La calidad medida frente a la versión BF16 de Meta es inferior a la de builds de mayor precisión: 83,5 % de coincidencia de siguiente token en las respuestas del propio modelo, 76,6 % en documentos, KL de 0,322 en documentos y 187/200 en GSM8K con decodificación greedy. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer 1.5) |
| Parametros totales | 30B (según el nombre y la model card; recuento no verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 2 bits, LayerFit TCQ (trellis-coded quantization) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con decodificador custom_code (glimmer_trellis.py) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parámetros diseñado para programación y trabajo de agente, con un mecanismo de razonamiento cuyo esfuerzo es configurable mediante el parámetro reasoning_effort (por ejemplo, "low"). La cuantización aplicada por netprojects es LayerFit TCQ: una cuantización trellis-coded de 2 bits con un decodificador específico incluido en el repositorio, que sustituye al decodificador estándar de MLX y requiere cargar el modelo con trust_remote_code=True. Esta build elimina el codificador de visión, por lo que los pesos de texto son idénticos a los de la build 2-bit LayerFit TCQ completa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card indica que las mediciones de calidad se realizaron el 21 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB, comparando contra la versión BF16 de Meta ejecutada en MLX, sobre 5.142 tokens generados por el modelo BF16 para 32 prompts de chat y 13.845 posiciones de token de documentos (prosa, código, matemáticas y otros idiomas) no usados en la construcción de la build.

## Capacidades
- Generación de texto en modo conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con esfuerzo ajustable (reasoning_effort); el modelo devuelve razonamiento y respuesta juntos, y la respuesta se extrae tras el separador to=user<|message|>.
- Soporte de tool calling / function calling, verificado en mlx-lm con prompts de herramienta.
- Capacidades de agente y razonamiento multi-paso, orientadas a programación y flujos de trabajo de agente según la model card.
- Capacidad de visión ausente en esta build; disponible como complemento opcional (Muse-Glimmer-1.5-30B-Vision-MLX, 1,7 GB) que requiere ejecutar el modelo en MLX-VLM en lugar de mlx-lm.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).

## Casos de uso
- Asistente de programación en local en Macs de 16 GB: el modelo cabe con unos 9,1 GB de pico de memoria en mlx-lm, permitiendo autocompletado, explicación de código y generación de funciones sin depender de la nube.
- Agentes con tool calling: la build conserva el soporte de llamadas a herramientas verificado en mlx-lm, por lo que puede integrarse en flujos de agente que invocan funciones externas.
- Procesamiento de documentos largos: con 1M de tokens de contexto, puede analizar repositorios, contratos o libros completos en una sola pasada, aunque la calidad en documentos cae al 76,6 % de coincidencia de siguiente token frente al BF16.
- Chat multi-turno con razonamiento configurable: el parámetro reasoning_effort permite reducir el razonamiento en consultas simples y aumentarlo en tareas complejas, útil en atención al usuario o asistentes internos.
- Servidor compatible con OpenAI: mlx_lm server expone una API OpenAI-compatible en el puerto indicado, lo que facilita conectar herramientas existentes (clientes, IDE, scripts) sin reescribir integraciones.
- Evaluación rápida de modelos en investigación: al ser una build de 7,5 GB con métricas de fidelidad publicadas frente al BF16 (coincidencia de token, KL, GSM8K), sirve para comparar el impacto de la cuantización en tareas de código y matemáticas.
- Ejecución en oMLX para texto: la model card confirma que funciona en oMLX activando Trust Remote Code, útil para usuarios de esa aplicación que quieran un modelo de 30B con poca memoria.

## Benchmarks y rendimiento
Datos publicados en la model card para esta build (idénticos a la build 2-bit LayerFit TCQ completa, ya que comparten pesos de texto):

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token, respuestas propias (5.142 tokens) | 83,5 % |
| Coincidencia de siguiente token, documentos (13.845 posiciones) | 76,6 % |
| KL en documentos | 0,322 |
| GSM8K (200 preguntas, greedy, sin razonamiento privado) | 187/200 |
| Pico de memoria (prompt de 4.096 tokens en mlx-lm) | 9,1 GB |

Comparación con otras builds del mismo modelo base publicadas por el mismo autor:

| Build | Tamano | Coincidencia (respuestas) | Coincidencia (documentos) | KL documentos | GSM8K | Pico memoria |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |
| 2-bit LayerFit TCQ text only (esta build) | 7,5 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 9,1 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 9,1 GB de pico en mlx-lm con un prompt de 4.096 tokens; el repositorio pesa 7,5 GB. Diseñada para Macs con Apple Silicon de 16 GB de memoria unificada, dejando margen para otras aplicaciones.
- GPU recomendadas: Apple Silicon (la model card cita pruebas en MacBook Pro M5 Max de 128 GB); no está pensada para GPU NVIDIA/AMD, al usar el framework MLX.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más (Apple Silicon); no aplica a GPUs de consumo x86.
- Opciones de despliegue: mlx-lm (load con trust_remote_code=True, generate, server con API OpenAI-compatible) y oMLX (activando Trust Remote Code para texto). Para visión, MLX-VLM con el complemento Muse-Glimmer-1.5-30B-Vision-MLX (1,7 GB).
- Latencia y throughput: no disponible (no se publican cifras de velocidad en la información proporcionada).
- Requisito software: mlx-lm 0.32.2 probado; es imprescindible trust_remote_code=True para cargar glimmer_trellis.py.

## Comparativa con modelos similares
No se dispone de datos de otros modelos de la misma categoría en la información proporcionada. La comparación disponible es con las distintas builds de cuantización del mismo modelo base (ver tabla de benchmarks):

| Alternativa | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | 1M | Referencia (100 %) | Apache 2.0 | Hugging Face (meta-models) |
| Build 8-bit MLX de netprojects | 30B | 1M | 99,1 % coincidencia en respuestas | Apache 2.0 | Hugging Face (33,4 GB) |
| Build 4-bit LayerFit MLX de netprojects | 30B | 1M | 94,0 % coincidencia en respuestas | Apache 2.0 | Hugging Face (17,4 GB) |
| Esta build 2-bit TCQ text only | 30B | 1M | 83,5 % coincidencia en respuestas | Apache 2.0 | Hugging Face (7,5 GB) |

## Limitaciones y advertencias
- Pérdida de calidad notable frente al BF16: 83,5 % de coincidencia de siguiente token en respuestas propias, 76,6 % en documentos y KL de 0,322; es la build de menor fidelidad de la familia publicada por el autor.
- Sin visión: el codificador de imágenes se ha eliminado; para tareas visuales hace falta el complemento de 1,7 GB y ejecutar en MLX-VLM.
- Requiere trust_remote_code=True por el decodificador personalizado glimmer_trellis.py; conviene revisar ese código antes de ejecutarlo en entornos de producción.
- Solo compatible con el ecosistema MLX (Apple Silicon); no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parámetros de 30B no está verificado por Hugging Face, y no se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el decodificador custom_code deben cumplir también sus condiciones; no se detallan restricciones adicionales en la información disponible.
- El contexto declarado es de 1M de tokens, pero el pico de memoria medido corresponde a un prompt de 4.096 tokens; el comportamiento real con contextos muy largos en 16 GB no está documentado.

## Enlaces
- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit LayerFit TCQ text only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
